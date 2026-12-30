# Pi

[Pi](https://github.com/earendil-works/pi) is a minimalist, extensible terminal-based coding assistant designed to adapt to your workflows rather than the other way around.

## Overview

Pi natively supports Hugging Face Inference Providers, giving you access to open models from dozens of providers through a single interface.

## Prerequisites

- Pi installed (`curl -fsSL https://pi.dev/install.sh | sh`)
- A Hugging Face account with [API token](https://huggingface.co/settings/tokens/new?ownUserPermissions=inference.serverless.write&tokenType=fineGrained) (needs "Make calls to Inference Providers" permission)

## Configuration

### Quick Setup

1. Create a Hugging Face token with Inference Providers permissions at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens/new?ownUserPermissions=inference.serverless.write&tokenType=fineGrained)

2. Set your token as an environment variable:

```bash
export HF_TOKEN=hf_...
```

Alternatively, store it in `~/.pi/agent/auth.json`:

```json
{
  "huggingface": {
    "type": "api_key",
    "key": "hf_..."
  }
}
```

3. Start Pi on a model:

```bash
pi --provider huggingface --model deepseek-ai/DeepSeek-V4.1-Flash
```

Replace `deepseek-ai/DeepSeek-V4.1-Flash` with any model available on [Inference Providers](https://huggingface.co/models?pipeline_tag=text-generation&inference_provider=all&sort=trending). You can append a provider suffix to pin a specific provider (e.g. `deepseek-ai/DeepSeek-V4.1-Flash:novita`), or a `:cheapest` or `:fastest` suffix to prefer cheaper or faster providers. Pi warns that it does not know such an id and sends it to the router as is.

4. Or alternatively, in Pi, run the `/model` command (or press **Ctrl+L**) to open the interactive model selector. You can also press **Ctrl+P** to cycle to the next model.

### Making Hugging Face the Default

To start on a Hugging Face model with a plain `pi`, set it as your default provider in `~/.pi/agent/settings.json`:

```json
{
  "defaultProvider": "huggingface",
  "defaultModel": "deepseek-ai/DeepSeek-V4.1-Flash"
}
```

### Billing to an Organization

To bill inference usage to a Hugging Face organization instead of your personal account, add the `X-HF-Bill-To` header in your provider configuration (`~/.pi/agent/models.json`):

```json
{
  "providers": {
    "huggingface": {
      "headers": {
        "X-HF-Bill-To": "your-org-name"
      }
    }
  }
}
```

Replace `"your-org-name"` with the name of the organization you want to bill to. The organization must be a Team or Enterprise organization you belong to. See [Organization Billing](../pricing#billing-for-team-and-enterprise-organizations) for more details.

## Resources

- [Pi Documentation](https://pi.dev/docs/latest)
- [Available models on Inference Providers](https://huggingface.co/models?pipeline_tag=text-generation&inference_provider=all&sort=trending)
