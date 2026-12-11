# Run LLM Inference on Jobs

A lot of inference is a batch with an end: building a synthetic dataset, labelling or scoring rows, running an evaluation, or checking what a model answers before you [fine-tune it](./jobs-training). A Job loads the model on a GPU or a CPU, runs your prompts through it, writes the answers to storage that outlives it, and stops. You pay for the minutes it runs, and it carries on when you close your laptop. If you have not run a Job before, start with the [Quickstart](./jobs-quickstart).

The examples here are plain Python files with a [PEP 723](https://peps.python.org/pep-0723/) header, so one command runs them: `hf jobs uv run` takes the script as a local file or a URL, installs in the Job whatever the header declares, and starts on the flavor the header asks for.

> [!TIP]
> For an endpoint that answers requests instead of a run that generates and exits, use [Serve Models](./jobs-serving) for a temporary server on an exposed port, or [Inference Endpoints](https://huggingface.co/docs/inference-endpoints) for a managed endpoint with autoscaling and a stable URL.

## Run a batch over a dataset

[The script](https://github.com/huggingface/hub-docs/blob/main/examples/jobs/vllm_batch_generate.py) runs the prompts of a dataset through [vLLM](https://docs.vllm.ai): it reads [trl-lib/Capybara](https://huggingface.co/datasets/trl-lib/Capybara), loads [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) once, generates a chunk at a time, and writes the answers as JSON Lines. A chunk whose file already exists is skipped, so rerunning the same command after a timeout or a `hf jobs cancel` carries on where it stopped.

Start with a bucket to write to, since a Job's disk is discarded when it ends — whether it finished, failed or timed out. Replace `your-username` with your Hub username or an organization you can write to ([Storage Buckets](./storage-buckets)):

```bash
hf buckets create your-username/inference-output --exist-ok
```

Then submit the Job. This runs the script from a URL; pass a path to run your own copy instead, and everything else stays the same. The CLI answers with the Job id and the command to follow it:

```bash
hf jobs uv run \
  -v hf://buckets/your-username/inference-output:/output \
  https://raw.githubusercontent.com/huggingface/hub-docs/main/examples/jobs/vllm_batch_generate.py --chunk-size 10

hf jobs logs -f <job_id>
```

Read the answers back when it finishes:

```bash
hf buckets sync hf://buckets/your-username/inference-output ./answers
```

```json
{"row": 0, "prompt": "Recommend a movie to watch.\n", "answer": "Sure! What kind of movie do you prefer? I can recommend movies based on your interests or preferences."}
```

The command is short because the script carries its own setup in its header:

```python
# /// script
# requires-python = ">=3.11"
# dependencies = ["vllm", "datasets"]
#
# [tool.hf-jobs]
# flavor  = "a10g-small"
# timeout = "30m"
# secrets = ["HF_TOKEN"]
# ///
```

- **`dependencies`** is what uv installs in the Job, at the start of every run. `vllm` comes with its own compiled CUDA stack as wheels, so nothing is compiled in the Job — but the install is still paid per run, which is the cost to keep in mind when you decide how big a Job should be.
- **`[tool.hf-jobs]`** is read by `hf jobs uv run` (and ignored by plain `uv run`), so the flavor, the timeout and the token forward themselves. The timeout is the real cost cap — the Job is stopped when it runs out, minutes billed while it Starts and Runs ([Jobs pricing](./jobs-pricing)). A flag on the command line always wins, and `--dry-run` prints the resolved configuration before you spend anything. See [Define the launch config in the script](./jobs-configuration#define-the-launch-config-in-the-script).
- **`secrets = ["HF_TOKEN"]`** sends your token along. Jobs get no Hugging Face token by default, and this is what lets a run read gated or private weights; the bucket mount is authorized by your token at submit time, so it works without this line. See [Environment variables and secrets](./jobs-configuration#environment-variables-and-secrets).
- **`-v hf://buckets/your-username/inference-output:/output`** is the only thing on the command line that is not in the script, because the output location is yours rather than the script's. Anything written to a mounted bucket outlives the Job; anything left on the Job's own disk does not. See [Volumes](./jobs-configuration#volumes) and [Persist your results](./jobs-manage#persist-your-results).
- **`--chunk-size 10`** and every other argument after the script belong to the script. Here they cap the run: the default split is `train[:20]` and the default chunk is 1000 rows. Put a `--` before the script if one of its arguments would otherwise read as an `hf` flag — `--timeout`, `--token` — as the SGLang command further down does.

That run spends most of its time getting ready. The 20 prompts took 178 seconds of running, and generation was a few of them: uv installed 207 packages first, the weights came down, and vLLM spent the rest initializing the engine and sizing its cache — it reported 1.65M tokens of KV cache on `a10g-small`, room for far more prompts than this run sent. Scheduling took 87 seconds finding a node, and a repeat run of the same command landed in 4; either way there is no engine image to wait for, which is what makes uv the cheaper way in. The same script through the `vllm/vllm-openai` image spent over four minutes in `SCHEDULING` pulling the image and 78 seconds running ([Using Docker images](./jobs-images)).

Everything after that set-up is nearly free inside a Job, so give one Job the whole slice of data rather than one Job per batch of rows.

## Point it at your data

The same command, with the script's own arguments pointing at your data. `--dataset` and `--split` go straight to `load_dataset` as-is, so any Hub dataset and any slice works, and `--output-dir` keeps runs from writing over each other:

```bash
hf jobs uv run \
  -v hf://buckets/your-username/inference-output:/output \
  ./vllm_batch_generate.py --dataset your-username/your-dataset --split train --output-dir /output/my-run
```

Local data still needs a mount, since only the script travels with the Job — pass the directory with `-v ./prompts:/data` and point the script at `/data`. And to cover one dataset in several Jobs, give each one its own `--split` slice *and* its own `--output-dir`: the script resumes by looking for the files it already wrote, so Jobs sharing an output directory resume over each other's chunks.

Three things to edit in the script itself:

- **The row → prompt mapping.** The line building `conversations` reads the first message of each row's `messages` column; point it at your own columns, e.g. `[{"role": "user", "content": row["prompt"]}]`. `llm.chat()` applies the model's chat template and starts from the sampling settings in its `generation_config.json`.
- **Reasoning models.** Thinking tokens count toward `--max-tokens`, so budget for them or disable thinking where the template allows it (`llm.chat(..., chat_template_kwargs={"enable_thinking": False})`).
- **One bad row.** In offline `llm.chat()`, a row the engine rejects fails the whole call. Serving `vllm serve` inside the Job and generating over HTTP isolates the failure to that request — the pattern several [uv-scripts](./jobs-examples#uv-scripts) recipes use, and close to what [Serve Models](./jobs-serving) does with an exposed port.

For data too large for the Job's disk, stream or mount it instead of downloading: see [Process Large Datasets](./jobs-large-datasets).

## Pick an engine

| Engine | On Jobs | Reach for it when |
| --- | --- | --- |
| [vLLM](https://docs.vllm.ai) | `hf jobs uv run`, with `vllm` in the header | the default for a batch. `LLM` and `LLM.chat()` push a list of prompts through one model load, with the widest model and quantization coverage and tensor parallelism across several GPUs. |
| [SGLang](https://docs.sglang.ai) | `hf jobs uv run --image lmsysorg/sglang` | the same offline batch, through `sgl.Engine`. Its RadixAttention reuses the prefix a batch of prompts shares, so a long system prompt or a few-shot block costs once. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | `hf jobs uv run` | you have or want a GGUF quant. A Q4_K_M file holds a 7-8B model in about 5 GB, so it runs without a GPU at all. |
| [Transformers](https://huggingface.co/docs/transformers) | `hf jobs uv run` | the model is small and the run is a one-off. The [Quickstart](./jobs-quickstart) generates text this way. |

The [batch above](#run-a-batch-over-a-dataset) is the shape every one of them has on a Job: a script, a mounted bucket, one model load for a whole slice. The two sections below are the small versions of it — SGLang's own example on four prompts, and the batch script pointed at a GGUF file — so you can compare the engines on the same tiny run.

### SGLang

This runs SGLang's [offline batch example](https://github.com/sgl-project/sglang/blob/v1.0.0/examples/runtime/engine/offline_batch_inference.py), which builds an `sgl.Engine` in the process and calls `generate()` with a list of prompts. The upstream file carries no header of its own, so the command adds three things to borrow the engine from its image: `--image`, `--python` for the image's interpreter, and `PYTHONPATH` so `import sglang` resolves to the image's build instead of uv's empty environment ([Reuse the image's packages and add dependencies with uv](./jobs-images#reuse-the-images-packages-and-add-dependencies-with-uv)). The URL is pinned to the same tag as the image:

```bash
hf jobs uv run --image lmsysorg/sglang:v1.0.0 \
  --python /opt/sglang/bin/python3 \
  -e PYTHONPATH=/opt/sglang/lib/python3.12/site-packages \
  --flavor a10g-small --timeout 30m -s HF_TOKEN -- \
  https://raw.githubusercontent.com/sgl-project/sglang/v1.0.0/examples/runtime/engine/offline_batch_inference.py \
  --model-path Qwen/Qwen2.5-0.5B-Instruct
```

It generates four prompts and prints them, so read the run with `hf jobs logs <job_id>`. Or keep your own script, declare `sglang` in its header, and skip those three flags — the same trade the vLLM script makes, with the install paid per run rather than the pull.

`--model-path` is the Hub repo id and is required; the engine's own startup flags come from the same parser, so `--context-length`, `--tp-size`, `--quantization` and `--chat-template` are all available here. The engine claims a share of the card up front for weights plus KV cache; `--mem-fraction-static` sets that share when the default needs adjusting. Its [offline engine API docs](https://docs.sglang.ai/basic_usage/offline_engine_api.html) cover `generate()`, which takes the same list of prompts the vLLM script hands to `llm.chat()` — wrap it in that script's chunk-and-skip loop and mount a bucket, and this engine writes chunks too.

### llama.cpp for a GGUF quant

The batch script again, this time through [llama-cpp-python](https://github.com/abetlen/llama-cpp-python) reading a Q4_K_M GGUF from the Hub. It declares a CPU flavor, which is the point: a quantized file small enough for 16 GB of RAM does not need a GPU, and `cpu-basic` costs a fraction of a cent a minute.

```bash
hf jobs uv run \
  -v hf://buckets/your-username/inference-output:/output \
  https://raw.githubusercontent.com/huggingface/hub-docs/main/examples/jobs/llama_cpp_batch_generate.py --chunk-size 10
```

PyPI carries llama.cpp as a source distribution, so uv compiles it inside the Job: expect a few minutes of install before the first token, more on two cores than on a wider CPU flavor. That run took ten minutes of running on `cpu-basic` and cost two tenths of a cent — most of it compiling llama.cpp and then generating on two cores; a wider CPU flavor costs more per minute and finishes sooner. The build uv compiles is CPU-only, so `n_gpu_layers` stays at `0`. For GPU offload you need a CUDA build of llama.cpp — the prebuilt wheel for your CUDA release, or an image that ships one — and the file explains what that costs in its header, in a few lines that are not specific to Jobs.

[`Llama.from_pretrained(repo_id, filename)`](https://github.com/abetlen/llama-cpp-python) downloads one file from a [GGUF repo](https://huggingface.co/models?library=gguf) — several quantizations of the same weights, and `filename` picks one. What each file type stores is on [GGUF quantization types](./gguf#quantization-types). For an HTTP server on a GGUF instead of a Python call, llama.cpp's own image does it in one command: [Serve GGUF models with llama.cpp](./jobs-serving#serve-gguf-models-with-llamacpp).

## Fit the model on the hardware

`hf jobs hardware` lists every flavor with its accelerator and VRAM, its RAM, its ephemeral disk, its price and how much of it is free right now, live:

```bash
hf jobs hardware
```

Four estimates tell you which flavors a model can run on. They are arithmetic, so they hold for a model you have never run, and everything they need is in the model's `config.json` — hand these formulas plus the output of `hf jobs hardware` to a coding agent, and it can pick the flavor for you.

- **Weights: `parameters × bytes per parameter`.** 2 bytes in bf16 or fp16, about 1 in FP8, and 0.5-0.6 for a nominal 4-bit checkpoint once block scales and the layers left at higher precision are counted. So an 8B model is about 16 GB in bf16 and 4-5 GB at 4-bit; a 70B is about 140 GB and about 40.
- **KV cache: `2 × layers × kv_heads × head_dim × bytes per element`, per token**, times the context each sequence reaches, times the sequences in flight. [Llama-3.1-8B](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) — 32 layers, 8 KV heads, head dimension 128 — costs 128 KB per token in bf16: 1 GB for one 8K sequence, 16 GB at the model's full 128K. Attention that shares KV heads across query heads (GQA, MQA) makes a model far cheaper to hold than its parameter count suggests, and a lower-precision cache (`--kv-cache-dtype fp8`) halves the figure again. Weights are paid for first and the cache gets the rest: on a 24 GB card with a couple of GB gone to the CUDA context and the engine's buffers, 16 GB of weights leaves about 6 for the cache.
- **Speed: prefill is compute-bound, decoding is bandwidth-bound.** Prefill costs about `2 × active parameters` FLOPs per prompt token, so its throughput scales with the card's TFLOPs. Each decoded token reads the active weights once, so one sequence runs at roughly `memory bandwidth ÷ bytes of active weights` tokens per second, and a batch multiplies that until the card turns compute-bound — the reason a batch is nearly free after the first prompt. Treat both as order-of-magnitude checks, not quotes.
- **MoE: memory follows total parameters, speed follows the active ones.** Every expert sits in memory even though a few fire per token, so a 30B-A3B model needs about 60 GB in bf16 and runs at roughly 3B speed. Quantization, not the small active count, is what makes these cheap to hold.

Read the RAM and disk columns with the same numbers: the weights land on the Job's disk before they reach the GPU, system RAM holds them on the way, and so does everything uv installs — the environment it builds for vLLM is 207 packages and runs into gigabytes. A 70B is 140 GB of files before the first token, which is more disk and more RAM than the small flavors have; the cheap cards are the tight ones, not just the memory-starved ones. For data larger than the disk, stream or mount instead of downloading ([Process Large Datasets](./jobs-large-datasets)).

### When it does not fit

- **Cap the context.** The cache is sized by the context length, not by the prompts you actually send. `--max-model-len 4096` in vLLM and `--context-length 4096` in SGLang hand the difference back to the weights, and both engines then print the cache they got — vLLM's `GPU KV cache size: N tokens` line is the one to read.
- **Take a quantized checkpoint.** Pre-quantized repos usually need no flag: vLLM and SGLang read the `quantization_config` in `config.json` and pick the kernel themselves. Which formats each engine supports, at what precision and on which GPUs, is on the engine's own quantization page and changes with each release: [vLLM](https://docs.vllm.ai/en/latest/features/quantization/), [SGLang](https://docs.sglang.ai/advanced_features/quantization.html), [Transformers](https://huggingface.co/docs/transformers/quantization/overview). For GGUF, what each file type stores is on [GGUF quantization types](./gguf#quantization-types). llama.cpp is the engine a GGUF was built for: vLLM can read one too, but that path is experimental and slower.
- **Split across GPUs.** Flavors ending in `x2`, `x4` or `x8` give several GPUs on one machine, and the `hf jobs hardware` VRAM figure for them is the total, not per card. Tensor parallelism splits the weights across the cards, so 45 GB of weights on `a10g-largex2` is 22.5 GB on each, with nothing left over: `--tensor-parallel-size 2` in vLLM (`--tp-size 2` in SGLang), on an `x2` flavor, changes nothing else in the command. The split has a price of its own — pairs without NVLink pay a PCIe round trip per layer — so one card with enough memory usually beats two that only just fit. Multi-GPU flavors are also the scarcest hardware on the platform: `hf jobs hardware` says what is free right now, and a Job can sit in `SCHEDULING` for a long while waiting for one.

## Troubleshooting

- **`CUDA out of memory` while the engine loads.** Lower `--max-model-len` (vLLM) or `--context-length` / `--mem-fraction-static` (SGLang): the cache is what overflows, not the weights. If the weights alone do not fit, quantize or move up a flavor, or split across GPUs. For llama.cpp on a CUDA build, lower `n_gpu_layers`.
- **Out of disk, or out of RAM, before the model loads.** The uv environment, the weights and the dataset all land on the same ephemeral disk, and the weights pass through system RAM on their way to the GPU. `hf jobs hardware` has the numbers per flavor; [Process Large Datasets](./jobs-large-datasets) covers not downloading data you can stream.
- **The Job hits its timeout before generating much.** Installation, weight download and engine initialization are all billed and all happen before the first token, so a tight timeout can spend its whole budget on set-up. Read the elapsed time in the logs, then raise `timeout` in the header or with `--timeout`.
- **A package imports the wrong build.** When you reuse an image's preinstalled engine with `PYTHONPATH`, that path is searched before uv's environment, so the image's version shadows whatever your header pins. Trim the header to what the image lacks ([Reuse the image's packages](./jobs-images#reuse-the-images-packages-and-add-dependencies-with-uv)).
- **The Job sits in `SCHEDULING`.** Wait for hardware, or pick another flavor. Multi-GPU flavors run out first, and `hf jobs hardware` shows what is free right now.

## Going further

- [Jobs Quickstart](./jobs-quickstart) — the smallest first Job, and how the `uv` and `docker` flavors of `hf jobs` differ
- [UV Jobs](./jobs-configuration#uv-jobs) and [Define the launch config in the script](./jobs-configuration#define-the-launch-config-in-the-script) — dependency headers, `[tool.hf-jobs]`, and what a flag overrides
- [Using Docker images](./jobs-images) — engine images, and reusing the packages an image preinstalls
- [Serve Models](./jobs-serving) — `vllm serve`, llama.cpp's server, and any engine on an exposed port
- [Manage Jobs](./jobs-manage) — logs, waiting, cancelling, and persisting results
- [Jobs examples](./jobs-examples#uv-scripts) — batch scoring and synthetic-data recipes that run over HTTP
- [Process Large Datasets](./jobs-large-datasets) and [Storage Buckets](./storage-buckets) — getting data in and results out
- [Jobs pricing](./jobs-pricing) — per-flavor prices, and what does and does not get billed
