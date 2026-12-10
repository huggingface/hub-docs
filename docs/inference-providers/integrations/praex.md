# Praex

[Praex](https://praex.ai/) is an open-source (MIT) AI coding agent for the terminal that reads your codebase, edits files, runs commands, and keeps resumable sessions across Linux, macOS, and Windows.

## Overview

Praex natively supports Hugging Face Inference Providers, letting you run open models across multiple inference backends with your own Hugging Face token and no Praex account required.

## Prerequisites

- Praex installed ([installation guide](https://github.com/ailucius/praex-cli#install)):
  - Linux / macOS: `curl -fsSL https://praex.ai/install.sh | bash`
  - npm: `npm i -g @praex/cli`
  - Homebrew: `brew install downoff/tap/praex`
- A Hugging Face account with an [API token](https://huggingface.co/settings/tokens/new?ownUserPermissions=inference.serverless.write&tokenType=fineGrained) (needs "Make calls to Inference Providers" permission)

## Configuration

### Quick Setup

1. Export your Hugging Face token as an environment variable:

```bash
export HF_TOKEN="hf_..."
```

Or save it interactively with `praex auth login` and select **Hugging Face**.

2. List the available Hugging Face Inference Providers models:

```bash
praex models huggingface
```

3. Start an interactive session with `praex` (and pick a model with `/models`), or run a single headless task directly:

```bash
praex run -m huggingface/deepseek-ai/DeepSeek-V4.1-Flash-1017 "Summarize the test suite in this repo"
```

### Billing to an Organization

To bill inference usage to a Hugging Face organization instead of your personal account, add the `X-HF-Bill-To` header in `~/.config/praex/praex.json` (or `praex.json` in your project root):

```json
{
  "provider": {
    "huggingface": {
      "options": {
        "headers": {
          "X-HF-Bill-To": "your-org-name"
        }
      }
    }
  }
}
```

Replace `"your-org-name"` with the name of a Team or Enterprise organization you belong to. See [Organization Billing](../pricing#billing-for-team-and-enterprise-organizations) for more details.

## Resources

- [Praex Website](https://praex.ai/)
- [Praex CLI on GitHub](https://github.com/ailucius/praex-cli)
- [Praex Open Coding Models on Hugging Face](https://huggingface.co/collections/praex/praex-open-coding-models)
