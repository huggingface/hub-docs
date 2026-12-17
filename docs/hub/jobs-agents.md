# Jobs for Agents

AI agents can use Jobs for compute that goes beyond the machine they run on: training, batch inference, evaluations, data processing, temporary inference servers, and self-contained sandboxes.

The `hf` CLI Skill covers available commands and flags; this page covers setup, a practical launch-and-monitor workflow, and common patterns.

## Set up your agent

- **Coding agents** (Claude Code, Codex, Cursor, and others) use the `hf` CLI and its Skill. See [Hugging Face CLI for AI Agents](./agents-cli).
- **Open-model and local agents** (such as [Pi](https://pi.dev) or [Hermes Agent](https://hermes-agent.nousresearch.com/) with `llama.cpp`) can run the same `hf` CLI loop on open models. See [Local Agents](./agents-local).
- **Chat assistants** use the [Hugging Face MCP Server](./agents-mcp) with Jobs or Sandboxes tools enabled.
- **Custom agents** use the [`huggingface_hub` Python client](https://huggingface.co/docs/huggingface_hub/guides/jobs) or the [HTTP API](./jobs-overview#run-jobs-from-anywhere).

Before giving an agent access to Jobs:

- **Credits and token scope.** Your account or organization needs a positive [credit balance](https://huggingface.co/settings/billing) (see [Pricing and Billing](./jobs-pricing)), and the agent needs a token with permission to start Jobs (see [Authentication](./jobs-configuration#authentication)). Prefer a [fine-grained token](./security-tokens) with only the permissions the workflow needs — include repo write and create permissions if the Job will push models or datasets, since `-s HF_TOKEN` forwards that token into the container. To bill and run under an organization, pass `--namespace <org>` on launch and on follow-up commands (`ps`, `logs`, `stats`, `wait`, `inspect`, `cancel`).
- **Agent output mode.** When the CLI detects a coding agent, it switches to non-interactive plain output. Pass `--format agent` if your agent is not detected. In agent mode, `hf auth login` does not prompt: it prints a code to approve in your browser, then waits until you approve it.

## A practical workflow

1. **Start small.** When a script can run locally, test it first with `uv run` on a tiny input to catch missing dependencies and bugs before using remote compute. For GPU-only workloads (such as vLLM or CUDA-dependent training) or unfamiliar container images, run a quick `cpu-basic` probe if you need to check installed tools, versions, or `--help`, then launch a short smoke-test Job on a small slice of data before scaling up.
2. **Plan data in and data out.** A Job's local disk is ephemeral, so connect inputs and outputs directly to the Hub. Mount datasets or [Storage Buckets](./storage-buckets) with `-v hf://...` (datasets are read-only; buckets are read-write by default), push final models or datasets to a Hub repo with `-s HF_TOKEN`, and print key metrics to the logs. See [Volumes](./jobs-configuration#volumes) and [Persist your results](./jobs-manage#persist-your-results).
3. **Check live hardware, price, and availability.** Run `hf jobs hardware` instead of guessing flavor names or prices from memory. Check the `AVAILABILITY` column (`available`, `low`, `not_available`) and prefer `available` flavors when the workload is flexible.
4. **Inspect the resolved config with `--dry-run`.** `--dry-run` prints the resolved configuration without submitting anything. It does not fail on unset secrets (shown as `<not set>`) or validate flavor names, credits, or token permissions — those are checked on a real launch.
5. **Launch detached, with timeouts that fit the job.** Pass `--detach` (`-d`) so the agent gets the Job ID back right away instead of blocking. Set `--timeout` to match how long the run should take (the default is `30m`, including image pull and setup), and pair it with `--scheduling-timeout` (or `scheduling_timeout=` in Python) depending on whether the agent needs quick fallback or is happy to wait in the queue.
6. **Monitor cleanly.** `hf jobs logs -f` stops whenever the log stream ends, whether the Job succeeded or failed — use `hf jobs wait` or `hf jobs inspect` for the final status, and `hf jobs stats <job_id>` to check CPU/GPU utilization. Give `hf jobs wait` a `--timeout` shorter than your agent's tool-call limit; a `wait` timeout doesn't cancel the Job, so call `wait` again or `inspect` it rather than starting a duplicate Job.
7. **Verify outputs.** `COMPLETED` only means the command exited with code `0`. Before moving on, check that the expected files landed in your bucket or Hub repo and inspect a few actual outputs.

Match `--scheduling-timeout` to the workload:

| Workload | `--scheduling-timeout` | Why |
| -------- | ---------------------- | --- |
| Interactive loops, quick evals, temporary `--expose` servers and sandboxes | Short (e.g. `2m`–`5m`) | Fails fast if the flavor is congested so the agent can immediately fall back to another `available` flavor instead of waiting. |
| Long training or large batch runs needing a specific GPU (e.g. `h200`, `a100-large`) | Unset (defaults to `24h`) | Gives the Job up to a day to get the requested hardware. |

```bash
# 1. Test locally first when the script can run on your machine
>>> uv run train.py --max-samples 10

# 2-4. Create an output bucket once, check live availability, and inspect the resolved config
>>> hf buckets create your-username/runs --private --exist-ok
>>> hf jobs hardware
>>> hf jobs uv run --dry-run --flavor <flavor> --timeout 20m --scheduling-timeout 5m \
...   -v hf://buckets/your-username/runs:/out -s HF_TOKEN -- train.py --max-samples 100 --out /out/smoke

# 5. Smoke test detached, failing fast if the chosen flavor is congested
>>> hf jobs uv run -d --flavor <flavor> --timeout 20m --scheduling-timeout 5m \
...   -v hf://buckets/your-username/runs:/out -s HF_TOKEN -- train.py --max-samples 100 --out /out/smoke

# 6. Check progress while running
>>> hf jobs logs --tail 50 <job_id>
>>> hf jobs stats <job_id>

# Wait for completion (exits non-zero on failure OR wait timeout — run `hf jobs inspect` before retrying)
>>> hf jobs wait --timeout 2m <job_id>

# Scale up to the full run on a specific GPU, leaving --scheduling-timeout unset to wait in the queue
>>> hf jobs uv run -d --flavor h200 --timeout 2h \
...   -v hf://buckets/your-username/runs:/out -s HF_TOKEN -- train.py --out /out/full
```

> [!TIP]
> Options before `--` configure the Job; everything after it goes to your script or container command. See [Passing arguments](./jobs-configuration#passing-arguments).

## Common agent patterns

- **Temporary inference servers (`--expose`).** Spin up an OpenAI-compatible vLLM or `llama.cpp` server on an `available` GPU (`--detach --expose 8000 --scheduling-timeout 3m --timeout 1h`), poll `hf jobs logs --tail 50 <job_id>` until the server is ready, and connect with `HF_TOKEN`. [Exposed ports](./jobs-pricing#exposed-ports) cost extra, so run `hf jobs cancel <job_id>` as soon as you are done. See [Serve Models on Jobs](./jobs-serving) and [Expose Ports](./jobs-configuration#expose-ports).
- **Sandboxes.** For interactive, isolated environments where an agent executes commands, copies files, or manages pools of environments on Jobs, use `hf sandbox` or the Python `Sandbox` API ([Sandboxes guide](https://huggingface.co/docs/huggingface_hub/guides/sandbox)), or enable the Sandboxes tool on the [MCP Server](./agents-mcp).
- **Start from tested scripts (or mount local code).** Starting from a tested script is usually faster than writing one from scratch — check [uv-scripts](https://huggingface.co/uv-scripts) for OCR, classification, transcription, and batch inference, or [Train Models on Jobs](./jobs-training) for training commands. For custom code, use a single-file [UV script](./jobs-configuration#uv-jobs) (with optional [in-script launch config](./jobs-configuration#define-the-launch-config-in-the-script)), or mount a local folder with `-v ./src:/code` ([Local directories](./jobs-configuration#local-directories); read-only by default — write scratch files to `/tmp` and durable outputs to a bucket or Hub repo, or pass `:rw` and pull results back with `hf buckets sync`).
- **Prefer prebuilt images for heavy stacks.** When a workload needs system tools (`ffmpeg`, `nvcc`) or prebuilt CUDA stacks (`cr.hf.co/vllm/vllm`, `huggingface/trl`, `pytorch/pytorch`), use `hf jobs run <image> ...` to run against the image's preinstalled packages directly (or `hf jobs uv run --image <image>` when the image includes `uv` and you need uv-managed dependencies), and store custom images in a [Container Repo](./containers) (`cr.hf.co`). See [Using Docker images](./jobs-images).
- **Parallel fan-out.** Launch multiple detached Jobs over a shared bucket or dataset with a common label (such as `--label run=eval-1`), then track the whole batch — including finished and failed shards — with `hf jobs ps -a --label run=eval-1 --limit 0` (`-a` includes all statuses; `--limit 0` removes the default 100-Job cap). See [Filter Jobs](./jobs-manage#filter-jobs).

## Examples from real agent sessions

- [ICML 2026 agent reproduction challenge](https://huggingface.co/spaces/ICML-2026-agent-repro/challenge): public logbooks from coding agents reproducing ICML papers, many using Jobs.
- [Two agents, one prompt](https://danielvanstrien.xyz/posts/2026/agent-race/): Claude Code and Pi with Kimi each fine-tune a classifier from a one-line prompt on Jobs, with public [session traces](https://huggingface.co/datasets/davanstrien/agent-race-traces).
- [OCR-ing papers with Codex and Jobs](https://huggingface.co/blog/nielsr/ocr-papers-jobs): Codex launches and monitors 16 parallel GPU Jobs.
- [Hyperparameter search with Claude Code and Jobs](https://huggingface.co/blog/chrisvoncsefalvay/claude-hf-jobs-optuna): Claude Code runs Optuna sweeps as Jobs.
- [Autoresearch optimizer findings](https://huggingface.co/datasets/mishig/autoresearch-optimizer-findings): Claude Code designs, launches, and evaluates 27 experiments on Jobs.

Has your agent used Jobs and kept a public logbook, [trace](./agent-traces), or write-up? [Open a PR](https://github.com/huggingface/hub-docs/edit/main/docs/hub/jobs-agents.md) to add it to this list.
