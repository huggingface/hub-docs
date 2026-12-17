# GitHub Actions

You can use [GitHub Actions](https://docs.github.com/en/actions) to automatically sync your GitHub repository to the Hugging Face Hub. The official [`huggingface/hub-sync`](https://github.com/marketplace/actions/sync-github-to-hugging-face-hub) action supports syncing **Models**, **Datasets**, and **Spaces**.

> [!TIP]
> For keyless publishing — no `HF_TOKEN` secret to store or rotate — see [Trusted Publishing](#trusted-publishing) below.

## Setup

1. Create a Hugging Face [access token](https://huggingface.co/settings/tokens) with **write** permission to the target repo. For better security, use a [fine-grained token](https://huggingface.co/settings/tokens) scoped to only the repository you're syncing to.
2. Add the token as a [GitHub secret](https://docs.github.com/en/actions/security-guides/encrypted-secrets#creating-encrypted-secrets-for-an-environment) called `HF_TOKEN` in your repository settings.
3. Add a workflow file (e.g. `.github/workflows/sync-to-hub.yml`) to your repository.

## Basic usage

```yaml
name: Sync to Hugging Face Hub
on:
  push:
    branches: [main]

jobs:
  sync:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: huggingface/hub-sync@v0.4.0
        with:
          github_repo_id: ${{ github.repository }}
          huggingface_repo_id: username/repo-name
          hf_token: ${{ secrets.HF_TOKEN }}
```

By default, this syncs to a **Space**. To sync a model or dataset, set the `repo_type` parameter:

```yaml
      - uses: huggingface/hub-sync@v0.4.0
        with:
          github_repo_id: ${{ github.repository }}
          huggingface_repo_id: username/my-dataset
          hf_token: ${{ secrets.HF_TOKEN }}
          repo_type: dataset
```

## Trusted Publishing

To sync without storing an `HF_TOKEN` secret, add GitHub Actions as a [Trusted Publisher](./trusted-publishers) in the settings of your existing Space, model or dataset, restricted to your GitHub repository (and ideally branch and workflow file). Then grant the job `id-token: write` and set `trusted_publishing: true` instead of `hf_token`:

```yaml
jobs:
  sync:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    steps:
      - uses: actions/checkout@v6
      - uses: huggingface/hub-sync@v0.4.0
        with:
          github_repo_id: ${{ github.repository }}
          huggingface_repo_id: username/repo-name
          trusted_publishing: true
```

The `hf` CLI exchanges the job's OIDC token for a short-lived token scoped to `repo_type` and `huggingface_repo_id`. Trusted Publishers are configured on an existing repository, so the action does not create it: `private` and `space_sdk` are ignored.

## Parameters

| Parameter | Required | Default | Description |
|---|---|---|---|
| `github_repo_id` | Yes | — | GitHub repository (use `${{ github.repository }}`) |
| `huggingface_repo_id` | Yes | — | Target repo on the Hub (`username/repo-name`) |
| `hf_token` | Unless `trusted_publishing` | — | Hugging Face access token with write access |
| `trusted_publishing` | No | `false` | Use [Trusted Publishing](#trusted-publishing) instead of `hf_token` (requires `id-token: write`) |
| `repo_type` | No | `space` | `space`, `model`, or `dataset` |
| `space_sdk` | No | `gradio` | `gradio`, `streamlit`, `docker`, or `static` (only when the action creates a Space) |
| `private` | No | `false` | Whether to create the repo as private |
| `subdirectory` | No | `''` (root) | Sync a specific subdirectory (useful for monorepos) |
| `exclude` | No | `''` | Extra glob patterns to skip, one per line |
| `include` | No | `''` | Allowlist of glob patterns, one per line: if set, only matching files are uploaded |
| `delete_removed` | No | `true` | Delete Hub files outside the upload set. Set to `false` to only add or update files |
| `hf_version` | No | latest | Pin the `hf` CLI version |
| `python_version` | No | `>=3.10` | Python used to run the `hf` CLI. The runner's Python is reused when it matches, otherwise one is downloaded, so no `setup-python` step is needed |

The action mirrors your files to the Hub using the `hf` CLI — it is not a git-to-git sync. It always excludes root git metadata (`.git*`) and nested `.git/` and `.github/` directories, and mirrors deletions: files removed from GitHub, or filtered out by `include`/`exclude`, are removed from the Hub unless `delete_removed` is `false`.

For more complex workflows (e.g. build steps, custom upload logic), you can install and use the [`hf` CLI](https://huggingface.co/docs/huggingface_hub/en/guides/cli) directly in your workflow instead. It needs Python 3.10 or later: on runners without it (some self-hosted images), add an [`actions/setup-python`](https://github.com/actions/setup-python) step before installing `hf`.

For Spaces-specific guidance (file size limits, LFS handling), see [Managing Spaces with GitHub Actions](./spaces-github-actions).
