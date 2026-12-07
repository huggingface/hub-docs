# Hub API

The Hub provides a few APIs to interact with Inference Providers. Here is a list of them:

## List models

To list models powered by a provider, use the `inference_provider` query parameter. It also matches the providers serving a model through OpenRouter:

```sh
# List all models served by Fireworks AI
~ curl -s https://huggingface.co/api/models?inference_provider=fireworks-ai | jq ".[].id"
"deepseek-ai/DeepSeek-V4.1-Flash-1017"
"deepseek-ai/DeepSeek-V4.1-Flash"
"moonshotai/Kimi-K3.1-Pro"
"thinkingmachines/Inkling-2-Small"
...
```

For chat models, this matches the models the provider serves through [OpenRouter](./providers), the same way as the provider filter on the [models page](https://huggingface.co/models?inference_provider=all). Note that the `inference_provider` filter uses the Hub provider identifier (e.g. `fireworks-ai`), whereas router model suffixes are listed on [Providers](./providers) (e.g. `:fireworks`).

It can be combined with other filters to e.g. select only `text-to-image` models:

```sh
# List text-to-image models served by Fal AI
~ curl -s https://huggingface.co/api/models?inference_provider=fal-ai&pipeline_tag=text-to-image | jq ".[].id"
"black-forest-labs/FLUX.1-dev"
"stabilityai/stable-diffusion-3.5-large"
"black-forest-labs/FLUX.1-schnell"
"stabilityai/stable-diffusion-3.5-large-turbo"
...
```

Pass a comma-separated list of providers to select multiple:

```sh
# List image-text-to-text models served by Together or Novita
~ curl -s https://huggingface.co/api/models?inference_provider=together,novita&pipeline_tag=image-text-to-text | jq ".[].id"
"meta-llama/Llama-3.2-11B-Vision-Instruct"
"meta-llama/Llama-3.2-90B-Vision-Instruct"
"Qwen/Qwen2-VL-72B-Instruct"
```

Finally, you can select all models served by at least one inference provider:

```sh
# List text-to-video models served by any provider
~ curl -s https://huggingface.co/api/models?inference_provider=all&pipeline_tag=text-to-video | jq ".[].id"
"Wan-AI/Wan2.1-T2V-14B"
"Lightricks/LTX-Video"
"tencent/HunyuanVideo"
"Wan-AI/Wan2.1-T2V-1.3B"
"THUDM/CogVideoX-5b"
"genmo/mochi-1-preview"
"BagOu22/Lora_HKLPAZ"
```

The same filters are available from the terminal with the [`hf` CLI](https://huggingface.co/docs/huggingface_hub/package_reference/cli#hf-models-list):

```bash
# List models served by at least one inference provider
hf models ls --warm

# Search served models for GLM-5.2
hf models ls --warm --search GLM-5.2

# List text-to-image models served by Fal AI
hf models ls --inference-provider fal-ai --pipeline-tag text-to-image

# List models served by Fireworks AI, most downloaded first
hf models ls --inference-provider fireworks-ai --sort downloads
```

Repeat `--inference-provider` to match models served by any of several providers. Add `--expand inferenceProviderMapping` to see which provider serves each model and the provider-specific model id, or `--json` for machine-readable output.

## Get model status

To find an inference provider for a specific model, request the `inference` attribute in the model info endpoint:

<inferencesnippet>

<curl>

```sh
# Get google/gemma-3-27b-it inference status (warm)
~ curl -s https://huggingface.co/api/models/google/gemma-3-27b-it?expand[]=inference
{
"_id": "67c35b9bb236f0d365bf29d3",
"id": "google/gemma-3-27b-it",
"inference": "warm"
}
```
</curl>

<python>

In the `huggingface_hub`, use `model_info` with the expand parameter:

```py
>>> from huggingface_hub import model_info

>>> info = model_info("google/gemma-3-27b-it", expand="inference")
>>> info.inference
'warm'
```

</python>

</inferencesnippet>

Inference status is either "warm" or undefined:

<inferencesnippet>

<curl>

```sh
# Get inference status (no inference)
~ curl -s https://huggingface.co/api/models/manycore-research/SpatialLM-Llama-1B?expand[]=inference
{
"_id": "67d3b141d8b6e20c6d009c8b",
"id": "manycore-research/SpatialLM-Llama-1B"
}
```

</curl>

<python>

In the `huggingface_hub`, use `model_info` with the expand parameter:

```py
>>> from huggingface_hub import model_info

>>> info = model_info("manycore-research/SpatialLM-Llama-1B", expand="inference")
>>> info.inference
None
```

</python>

</inferencesnippet>

## List OpenAI-compatible models

The router exposes an OpenAI-compatible endpoint to list chat-completion models served by Inference Providers, together with provider metadata used for routing and comparison:

```sh
~ curl -s https://router.huggingface.co/v1/models | jq '.data'
{
  "id": "deepseek-ai/DeepSeek-V4.1-Flash",
  "object": "model",
  "created": 1789006678,
  "owned_by": "deepseek-ai",
  "architecture": {
    "input_modalities": ["text"],
    "output_modalities": ["text"]
  },
  "reasoning": {
    "mandatory": false,
    "default_enabled": true,
    "supported_efforts": ["max", "high", "low", "none"],
    "default_effort": "high"
  },
  "providers": [
    {
      "provider": "together",
      "provider_name": "Together",
      "status": "live",
      "context_length": 1048576,
      "max_completion_tokens": 943718,
      "pricing": {
        "input": 0.3,
        "output": 1.2,
        "input_cache_read": 0.006
      },
      "is_free": false,
      "supports_tools": true,
      "supports_structured_output": true,
      "supported_parameters": ["max_tokens", "temperature", "tools", "reasoning_effort", ...],
      "first_token_latency_ms": 249,
      "throughput": 276,
      "uptime_last_day_percent": 100,
      "is_model_author": false
    },
    ...
  ]
}
...
```

To retrieve a single model, append its model id to the endpoint:

```sh
~ curl -s https://router.huggingface.co/v1/models/deepseek-ai/DeepSeek-V4-Pro | jq '.'
```

Each provider entry may include the following fields:

| Field | Type | Description |
|---|---|---|
| `provider` | string | Provider identifier |
| `provider_name` | string | Provider display name |
| `status` | string | `live` or `error` |
| `context_length` | number | Maximum context length supported by this provider for the model, when available |
| `pricing` | object | `input` and `output` prices in USD per million tokens, when available. May also include `input_cache_read` (price per million cached input tokens, only present when the provider caches prompts) and `input_cache_write` (price per million input tokens written to the cache, when the provider charges for it) |
| `is_free` | boolean | Whether the model is currently free of charge on this provider (temporary promo), when applicable. Prices are then `0`, and cache prices are still listed (as `0`) when the provider caches prompts |
| `supports_tools` | boolean | Whether the provider supports tool calling, when available |
| `supports_structured_output` | boolean | Whether the provider supports structured output, when available |
| `max_completion_tokens` | number | Maximum number of output tokens on this provider, when available. Output is also limited by the context left after the input |
| `supported_parameters` | array | Request parameters this provider supports, such as `"tools"` or `"logprobs"`, when available |
| `quantization` | string | Weight precision, e.g. `fp8`, when available |
| `first_token_latency_ms` | number | Time to first token in milliseconds from the latest validation probe, when available |
| `throughput` | number | Output throughput in tokens per second from the latest validation probe, when available |
| `uptime_last_day_percent` | number | Uptime over the last day, in percent, when available |
| `is_model_author` | boolean | Whether the model was published by this provider |

These metrics are the same provider performance signals shown in the [provider comparison table](https://huggingface.co/inference/models). They are optional because some providers or models may not have the latest probe data available.

For reasoning models, each model entry may also include a `reasoning` object describing the reasoning options the model accepts:

| Field | Type | Description |
|---|---|---|
| `mandatory` | boolean | When `true`, reasoning can't be disabled and the effort `"none"` is rejected |
| `default_enabled` | boolean | Whether reasoning is enabled when the request doesn't specify it |
| `supported_efforts` | array or null | Allowed reasoning efforts, highest first. `null` means every effort is accepted |
| `default_effort` | string or null | Effort used when reasoning is enabled without specifying one |
| `supports_max_tokens` | boolean | Whether the model accepts a `reasoning.max_tokens` budget |

## Get model providers

If you are interested in a specific model and want to check the list of providers serving it, you can request the `inferenceProviderMapping` attribute in the model info endpoint:

<inferencesnippet>

<curl>

```sh
# List google/gemma-3-27b-it providers
~ curl -s https://huggingface.co/api/models/google/gemma-3-27b-it?expand[]=inferenceProviderMapping
{
    "_id": "67c35b9bb236f0d365bf29d3",
    "id": "google/gemma-3-27b-it",
    "inferenceProviderMapping": {
        "deepinfra": {
            "status": "live",
            "providerId": "google/gemma-3-27b-it",
            "task": "conversational",
            "isModelAuthor": false
        },
        "nebius": {
            "status": "live",
            "providerId": "google/gemma-3-27b-it",
            "task": "conversational",
            "isModelAuthor": false
        },
        "parasail": {
            "status": "live",
            "providerId": "google/gemma-3-27b-it",
            "task": "conversational",
            "isModelAuthor": false
        }
    }
}
```
</curl>

<python>

In the `huggingface_hub`, use `model_info` with the expand parameter:

```py
>>> from huggingface_hub import model_info

>>> info = model_info("google/gemma-3-27b-it", expand="inferenceProviderMapping")
>>> info.inference_provider_mapping
[
    InferenceProviderMapping(provider='deepinfra', provider_id='google/gemma-3-27b-it', status='live', task='conversational', ...),
    InferenceProviderMapping(provider='nebius', provider_id='google/gemma-3-27b-it', status='live', task='conversational', ...),
    InferenceProviderMapping(provider='parasail', provider_id='google/gemma-3-27b-it', status='live', task='conversational', ...),
]
```

</python>

</inferencesnippet>


Each provider serving the model shows a status (`live`, `staging` or `error`), the related task (here, `conversational`) and the providerId. In practice, this information is relevant for the JS and Python clients. 

For chat models (routed through [OpenRouter](./providers)), the mapping lists each provider serving the model under its Hugging Face provider name (for example `together` or `baseten`), with status `live`, task `conversational` and the model id used by OpenRouter as `providerId`.
