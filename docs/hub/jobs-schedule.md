# Schedule Jobs

Schedule and manage jobs that will run on HF infrastructure.

Use `hf jobs scheduled uv run` or `hf jobs scheduled run` with a schedule of `@annually`, `@yearly`, `@monthly`, `@weekly`, `@daily`, `@hourly`, or a CRON schedule expression (e.g., `"0 9 * * 1"` for 9 AM every Monday):

```bash
# Schedule a job that runs every hour
>>> hf jobs scheduled uv run @hourly python -c "print('This runs every hour!')"

# Use the CRON syntax
>>> hf jobs scheduled uv run "*/5 * * * *" python -c "print('This runs every five minutes!')"

# Schedule with GPU
>>> hf jobs scheduled uv run --flavor a10g-small --with torch @hourly python -c 'import torch; print(f"This code ran with the following GPU: {torch.cuda.get_device_name()}")'

# Schedule with a Docker image
>>> hf jobs scheduled run @hourly python:3.12 python -c "print('This runs every hour!')"

# Schedule a Python script with a label
>>> hf jobs scheduled uv run --label fine-tuning @hourly my_script.py

# Schedule a named job (names show up in the UI and do not have to be unique)
>>> hf jobs scheduled run --name hourly-task @hourly python:3.12 python -c "print('This runs every hour!')"
```

Use the same parameters as `hf jobs uv run` and `hf jobs run` to pass environment variables, secrets, timeout, labels, etc.

By default, a scheduled job does not start a new run while the previous run is still going. That run is skipped, not queued. Pass `--concurrency` to let runs overlap, for example when a run can take longer than the schedule interval:

```bash
>>> hf jobs scheduled uv run --concurrency @hourly my_script.py
```

Pass `--suspend` to create the scheduled job paused, and start it later with `hf jobs scheduled resume`.

Manage scheduled jobs using `hf jobs scheduled ps`, `hf jobs scheduled inspect`, `hf jobs scheduled labels`, `hf jobs scheduled suspend`, `hf jobs scheduled resume`, `hf jobs scheduled reschedule`, `hf jobs scheduled trigger`, and `hf jobs scheduled delete`:

```bash
# List your active scheduled jobs
>>> hf jobs scheduled ps

# List all your scheduled jobs (including suspended jobs)
>>> hf jobs scheduled ps -a

# Filter scheduled jobs by status, label, or name
>>> hf jobs scheduled ps --status suspended
>>> hf jobs scheduled ps --label env=prod --name hourly-task

# Inspect the status of a job
>>> hf jobs scheduled inspect <scheduled-job-id>

# Update labels on a scheduled job (replaces existing labels; pass --name alone to rename)
>>> hf jobs scheduled labels <scheduled-job-id> --label env=prod --label team=ml

# Suspend (pause) a scheduled job
>>> hf jobs scheduled suspend <scheduled-job-id>

# Resume a scheduled job
>>> hf jobs scheduled resume <scheduled-job-id>

# Change when a scheduled job runs (here, 9 AM every Monday)
>>> hf jobs scheduled reschedule <scheduled-job-id> "0 9 * * 1"

# Trigger a scheduled job to run right now (does not change the schedule)
>>> hf jobs scheduled trigger <scheduled-job-id>

# Delete a scheduled job
>>> hf jobs scheduled delete <scheduled-job-id>
```
