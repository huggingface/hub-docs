# /// script
# requires-python = ">=3.11"
# dependencies = ["vllm", "datasets"]
#
# [tool.hf-jobs]
# flavor  = "a10g-small"
# timeout = "30m"
# secrets = ["HF_TOKEN"]
# ///
"""Generate answers for the prompts of a chat dataset, with vLLM.

Loads the model once, runs the prompts through it in chunks, and writes one
JSON Lines file per chunk to the output directory. A chunk whose file already
exists is skipped, so rerunning the same command after a timeout or a cancel
carries on where it stopped. Chunks are matched by position only: start a new
output directory when you change the split, the chunk size, the model or the
sampling settings.

On Jobs, mount a bucket so the answers outlive the Job:
https://huggingface.co/docs/hub/jobs-inference#run-a-batch-over-a-dataset
"""

import argparse
import json
import os
from pathlib import Path

from datasets import load_dataset
from vllm import LLM


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="Qwen/Qwen2.5-0.5B-Instruct")
    parser.add_argument("--dataset", default="trl-lib/Capybara")
    parser.add_argument("--split", default="train[:20]")
    parser.add_argument("--max-tokens", type=int, default=128)
    parser.add_argument("--max-model-len", type=int, default=4096)
    parser.add_argument("--tensor-parallel-size", type=int, default=1)
    parser.add_argument("--chunk-size", type=int, default=1000)
    parser.add_argument("--output-dir", default="/output")
    args = parser.parse_args()

    dataset = load_dataset(args.dataset, split=args.split)

    llm = LLM(
        model=args.model,
        max_model_len=args.max_model_len,
        tensor_parallel_size=args.tensor_parallel_size,
    )
    # Start from the sampling settings in the model's generation_config.json and
    # change only the length, so a rerun is not silently re-tempered.
    sampling_params = llm.get_default_sampling_params()
    sampling_params.max_tokens = args.max_tokens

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
        conversations = [[{"role": "user", "content": row["messages"][0]["content"]}] for row in rows]
        outputs = llm.chat(conversations, sampling_params)

        lines = [
            json.dumps(
                {
                    "row": start + offset,
                    "prompt": conversation[-1]["content"],
                    "answer": output.outputs[0].text,
                }
            )
            for offset, (conversation, output) in enumerate(zip(conversations, outputs))
        ]
        # Write to a temporary name, then rename: a chunk is only ever visible
        # once it is complete, so a Job killed mid-write does not leave a
        # partial file that a rerun would treat as done.
        tmp_path = path.with_suffix(".jsonl.tmp")
        tmp_path.write_text("\n".join(lines) + "\n")
        os.replace(tmp_path, path)
        print(f"wrote {len(outputs)} rows to {path.name}")
        written += 1

    print(f"{written} chunks written, {skipped} skipped, output in {output_dir}")


if __name__ == "__main__":
    main()
