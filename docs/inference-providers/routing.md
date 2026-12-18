# Routing and Providers

Every request goes through the Hugging Face router, which handles authentication and billing. For language models, speech and embeddings, OpenRouter picks a provider serving the model.

## Default routing

Without a suffix, chat requests use [OpenRouter's default routing](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/). For each request, it compares the cost of a good answer from each provider serving the model:

- **Effective price**: what the provider actually charges, with its real cache hit rate and the model's usual mix of input and output tokens, not just the list price.
- **Speed**: throughput and time to first token, so a faster provider can win the request even at a higher price.
- **Reliability**: how often the provider fails, returns malformed tool calls, or turns requests away because it's out of capacity.

The measures are updated in real time: when a provider slows down or fails, requests move away from it until it recovers.

## Pick a policy with a suffix

Append a suffix to the model id. It works in every client, including tools that only let you set a model name.

| Model id | Routes to |
| --- | --- |
| `deepseek-ai/DeepSeek-V4.1-Flash` | [Default routing](#default-routing): the best mix of price, speed and reliability |
| `deepseek-ai/DeepSeek-V4.1-Flash:fastest` | Highest throughput, in tokens per second |
| `deepseek-ai/DeepSeek-V4.1-Flash:cheapest` | Lowest price |
| `deepseek-ai/DeepSeek-V4.1-Flash:novita` | Only Novita, or an error if it doesn't serve the model. Each provider's suffix is listed in [Providers](./providers) |

## Speech and embeddings

Speech to text, text to speech and embeddings have OpenAI-compatible endpoints:

| Task | Endpoint |
| --- | --- |
| [Speech to text](./guides/speech-to-text) | `POST https://router.huggingface.co/v1/audio/transcriptions` |
| [Text to speech](./guides/text-to-speech) | `POST https://router.huggingface.co/v1/audio/speech` |
| [Embeddings](./guides/embeddings) | `POST https://router.huggingface.co/v1/embeddings` |

[Decision models](./guides/decision-models) use `POST https://router.huggingface.co/v1/systemone`, the System One API, or `POST https://router.huggingface.co/v1/decisions`, OpenRouter's [Decisions API](./guides/decision-models#decisions-api).

Pin a provider with its suffix, for example `openai/whisper-large-v3:together`. `:fastest` and `:cheapest` only work for language models.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

# Speech to text
with open("audio.wav", "rb") as audio:
    transcription = client.audio.transcriptions.create(model="openai/whisper-large-v3", file=audio)
print(transcription.text)

# Text to speech
speech = client.audio.speech.create(model="hexgrad/Kokoro-82M", input="Hello from Hugging Face!", voice="af_heart")
speech.write_to_file("speech.mp3")

# Embeddings
embedding = client.embeddings.create(model="Qwen/Qwen3-Embedding-8B", input="Hello from Hugging Face!")
print(embedding.data[0].embedding)
```

## Turn providers on and off

In your [Inference Providers settings](https://hf.co/settings/inference-providers), you can turn off the providers you don't want. The router never sends your requests to them, and pinning one with a suffix returns an error. OpenRouter can also route to providers the settings don't list, all with [Zero Data Retention](https://openrouter.ai/docs/guides/features/zdr): turn off **Other OpenRouter providers** to skip them too. Requests [billed to an organization](./pricing#billing-for-team-and-enterprise-organizations) follow the organization's settings instead of yours.

## Failover

If a provider fails on a chat request, OpenRouter retries it on another provider serving the model. A pinned provider (`:novita`) is never replaced.
