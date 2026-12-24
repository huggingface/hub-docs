# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "llama-cpp-python",
#     "datasets",
#     "huggingface-hub",
# ]
#
# [tool.hf-jobs]
# flavor  = "cpu-basic"
# timeout = "30m"
# secrets = ["HF_TOKEN"]
# ///
"""Generate answers for the prompts of a chat dataset, with a GGUF file and llama.cpp.

The same shape as `vllm_batch_generate.py`: load once, generate in chunks, write
one JSON Lines file per chunk, and skip a chunk whose file already exists so a
rerun carries on where it stopped.

Run it on Jobs:

    hf jobs uv run -v hf://buckets/YOUR_USERNAME/inference-output:/output \
        https://raw.githubusercontent.com/huggingface/hub-docs/main/examples/jobs/llama_cpp_batch_generate.py

PyPI has llama.cpp as a source distribution, so uv compiles it inside the Job:
expect a few minutes of install before the first token, and more on the two cores
of `cpu-basic` than on a wider CPU flavor. The compiled build is CPU-only, which
suits the flavor above and this 1.5B Q4_K_M file: `cpu-basic` costs a fraction of a
cent a minute, so the whole run - compile, download and four prompts - came to two
tenths of a cent.

To put llama.cpp on a GPU, you need a CUDA build instead of this one: either the
prebuilt wheel for your CUDA release from
https://abetlen.github.io/llama-cpp-python/ (it does not bundle the CUDA
libraries, so `import llama_cpp` comes only after loading them with `ctypes`, as
the project's README shows), or an image that ships one. Then raise
`n_gpu_layers` from 0 to `-1` to offload every layer, and watch for
`offloaded N/N layers to GPU` in the log.

The inference call follows
https://github.com/abetlen/llama-cpp-python/blob/main/examples/high_level_api/high_level_api_inference.py.
`verbose=False` keeps the `llama_print_help: try '--help' for more info` banner out
of the way: it is llama.cpp's own startup message, not a Job error, and with a
model loaded it is always followed by real work.
"""

import argparse
import json
import os
from pathlib import Path

from datasets import load_dataset
from llama_cpp import Llama


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-id", default="bartowski/Qwen2.5-1.5B-Instruct-GGUF")
    parser.add_argument("--filename", default="Qwen2.5-1.5B-Instruct-Q4_K_M.gguf")
    parser.add_argument("--dataset", default="trl-lib/Capybara")
    parser.add_argument("--split", default="train[:20]")
    parser.add_argument("--max-tokens", type=int, default=128)
    parser.add_argument("--n-gpu-layers", type=int, default=0)
    parser.add_argument("--chunk-size", type=int, default=1000)
    parser.add_argument("--output-dir", default="/output")
    args = parser.parse_args()

    dataset = load_dataset(args.dataset, split=args.split)

    llm = Llama.from_pretrained(
        repo_id=args.repo_id,
        filename=args.filename,
        n_gpu_layers=args.n_gpu_layers,  # -1 offloads every layer, on a CUDA build
        verbose=False,
    )

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    written = skipped = 0
    for start in range(0, len(dataset), args.chunk_size):
        path = output_dir / f"answers-{start:08d}.jsonl"
        if path.exists():
            print(f"skipping {path.name}, already written")
            skipped += 1
            continue

        rows = dataset.select(range(start, min(start + args.chunk_size, len(dataset))))
        # One chat message per row, from the first message of the row's `messages`
        # column. Change this line to match the columns of your own dataset.
        prompts = [row["messages"][0]["content"] for row in rows]

        answers = []
        for prompt in prompts:
            result = llm(prompt, max_tokens=args.max_tokens)
            answers.append(result["choices"][0]["text"])

        lines = [
            json.dumps({"row": start + offset, "prompt": prompt, "answer": answer})
            for offset, (prompt, answer) in enumerate(zip(prompts, answers))
        ]
        # Renamed into place, so a chunk is only visible once it is complete and a
        # Job killed mid-write does not leave a partial file a rerun would trust.
        tmp_path = path.with_suffix(".jsonl.tmp")
        tmp_path.write_text("\n".join(lines) + "\n")
        path.parent.mkdir(parents=True, exist_ok=True)
        os.replace(tmp_path, path)
        print(f"wrote {len(answers)} rows to {path.name}")
        written += 1

    print(f"{written} chunks written, {skipped} skipped, output in {output_dir}")


if __name__ == "__main__":
    main()
