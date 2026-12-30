# Jobs for Agents

AI agents can use Jobs for compute beyond the machine they run on: training, batch inference, evaluations, data processing, temporary inference servers, and experimental sandboxes.

## Set up your agent

- **Coding agents** (Claude Code, Codex, Cursor, and open-source agents like [Pi](https://pi.dev) and [OpenCode](https://opencode.ai)) use the `hf` CLI and its Skill. See [Hugging Face CLI for AI Agents](./agents-cli).
- **Local agents** (such as [Hermes Agent](https://hermes-agent.nousresearch.com/) with `llama.cpp`) run the same `hf` CLI loop on local models while offloading heavy compute to Jobs. See [Local Agents](./agents-local).
- **Chat assistants** use the [Hugging Face MCP Server](./agents-mcp) with **Run and Manage Jobs** or **Sandboxes** enabled.
- **Custom agents** use the [`huggingface_hub` Python client](https://huggingface.co/docs/huggingface_hub/guides/jobs) or the [HTTP API](./jobs-overview#run-jobs-from-anywhere).

Before giving an agent access to Jobs:

- **Credits and token scope.** You need a positive [credit balance](./jobs-pricing) and a token with permission to start and manage Jobs ([Authentication](./jobs-configuration#authentication)). Prefer a [fine-grained token](./security-tokens) scoped to what the workflow needs; pass `--namespace <org>` on launch and follow-up commands to run under an organization.
- **Agent output mode.** `hf` switches to non-interactive plain output when it detects a coding agent (or pass `--format agent`). In agent mode, `hf auth login` prints a browser approval code instead of prompting.

## Workflow

1. **Test small and connect Hub storage.** Test scripts locally with `uv run` on a tiny input first (or probe unfamiliar GPU images on `cpu-basic`). A Job's local disk is ephemeral, so mount datasets (read-only) or [Storage Buckets](./storage-buckets) (read-write by default) with `-v hf://...` ([Volumes](./jobs-configuration#volumes), [Persist your results](./jobs-manage#persist-your-results)). Mounts use your HF identity automatically; pass `-s HF_TOKEN` when the script itself needs authenticated Hub access (private or gated downloads, or pushing to a repo).
2. **Check live hardware.** Run `hf jobs hardware` instead of guessing flavors, prices, or availability (`available`, `low`, `not_available`).
3. **Launch detached with matching timeouts.** Pass `-d` so the agent gets a Job ID immediately instead of blocking. Set `--timeout` to fit the run (default `30m`, including setup). For interactive runs or quick evals, add a short `--scheduling-timeout` (e.g. `3m`–`5m`) so the agent fails fast and can retry on an `available` flavor; leave it unset (default `24h`) when waiting for a specific GPU.
4. **Monitor without duplicating Jobs.** `hf jobs logs -f` exits when the stream ends regardless of pass or fail — use `hf jobs wait` or `hf jobs inspect` for final status, and `hf jobs stats <job_id>` for utilization. Keep `hf jobs wait --timeout` shorter than the agent's tool-call limit; a `wait` timeout does not cancel the Job, so `wait` again or `inspect` rather than launching a duplicate.
5. **Verify outputs before scaling up.** `COMPLETED` only means exit code `0`. Check that files landed in your bucket or repo before launching a full run.

This example assumes a local `train.py` accepting `--max-samples` and `--out`. Put [Job options before `--`](./jobs-configuration#passing-arguments).

```bash
# Test locally, create a bucket once, and check live hardware availability
>>> uv run train.py --max-samples 10
>>> hf buckets create your-username/runs --private --exist-ok
>>> hf jobs hardware

# Launch a detached smoke test that fails fast if the flavor is congested
>>> hf jobs uv run -d --flavor <flavor> --timeout 20m --scheduling-timeout 5m \
...   -v hf://buckets/your-username/runs:/out -- train.py --max-samples 100 --out /out/smoke

# Check recent logs while running
>>> hf jobs logs --tail 50 <job_id>

# On failure or wait timeout, inspect before retrying
>>> hf jobs wait --timeout 2m <job_id>
>>> hf jobs inspect <job_id>

# Once COMPLETED, verify outputs
>>> hf buckets list your-username/runs/smoke
```

Once the smoke test looks right, launch the full run on your target GPU (for example `--flavor h200 --timeout 2h` with `--scheduling-timeout` unset).

## Common patterns

- **Temporary inference servers (`--expose`).** Launch vLLM or `llama.cpp` bound to `0.0.0.0` with `--detach --expose 8000 --scheduling-timeout 3m`, wait for the server to be ready in the logs before connecting with an HF token (read access to the Job's namespace), and `hf jobs cancel <job_id>` when done ([exposed ports](./jobs-pricing#exposed-ports) cost extra). See [Serve Models on Jobs](./jobs-serving).
- **Sandboxes (experimental).** For temporary, isolated environments where an agent runs commands and manages files, use `hf sandbox`, the Python `Sandbox` API ([Sandboxes guide](https://huggingface.co/docs/huggingface_hub/guides/sandbox)), or MCP.
- **Reuse scripts and prebuilt images.** Start from [uv-scripts](https://huggingface.co/uv-scripts) or [Train Models on Jobs](./jobs-training) instead of writing from scratch. Mount multi-file local code with `-v ./src:/code` ([Local directories](./jobs-configuration#local-directories)), run prebuilt CUDA images with `hf jobs run`, and store custom images in [Container Repos](./containers) ([Using Docker images](./jobs-images)).
- **Parallel fan-out.** Tag shards with `--label run=eval-1` and track all statuses with `hf jobs ps -a --label run=eval-1 --limit 0` (`--limit 0` removes the 100-Job cap). See [Filter Jobs](./jobs-manage#filter-jobs).

## Examples from real agent sessions

- [ICML 2026 agent reproduction challenge](https://huggingface.co/spaces/ICML-2026-agent-repro/challenge): public logbooks from coding agents reproducing ICML papers, many using Jobs.
- [Two agents, one prompt](https://danielvanstrien.xyz/posts/2026/agent-race/): Claude Code and Pi with Kimi each fine-tune a classifier from a one-line prompt on Jobs, with public [session traces](https://huggingface.co/datasets/davanstrien/agent-race-traces).
- [OCR-ing papers with Codex and Jobs](https://huggingface.co/blog/nielsr/ocr-papers-jobs): Codex launches and monitors 16 parallel GPU Jobs.
- [Hyperparameter search with Claude Code and Jobs](https://huggingface.co/blog/chrisvoncsefalvay/claude-hf-jobs-optuna): Claude Code runs Optuna sweeps as Jobs.
- [Autoresearch optimizer findings](https://huggingface.co/datasets/mishig/autoresearch-optimizer-findings): Claude Code designs, launches, and evaluates 27 experiments on Jobs.
