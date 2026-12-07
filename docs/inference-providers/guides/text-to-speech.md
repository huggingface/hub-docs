# Text to Speech

Text-to-speech (TTS) models turn text into spoken audio. With Inference Providers you can generate speech from a single request, without hosting a model yourself.

> [!TIP]
> This guide assumes you have a Hugging Face account and access token. You can create a free account at [huggingface.co](https://huggingface.co) and get your token from your [settings page](https://huggingface.co/settings/tokens).

## Prerequisites

- Inference Providers credits: included monthly with PRO, Team and Enterprise, or [purchased](../pricing).
- A fine-grained [Hugging Face token](https://huggingface.co/settings/tokens) with "Make calls to Inference Providers" permission stored in `HF_TOKEN`.

## Available models

Find the list of currently supported models [here](https://huggingface.co/models?pipeline_tag=text-to-speech&inference_provider=all&sort=trending).

## Generate speech

Send the text to generate, and save the returned audio. The examples below use the OpenAI-compatible speech endpoint on the router.

<hfoptions id="tts-example">

<hfoption id="python">

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)

response = client.audio.speech.create(
    model="hexgrad/Kokoro-82M",
    voice="af_heart",  # voice names depend on the model
    input="Hello from Hugging Face Inference Providers!",
)

response.write_to_file("speech.mp3")
```

</hfoption>

<hfoption id="typescript">

```ts
import OpenAI from "openai";
import { writeFile } from "node:fs/promises";

const client = new OpenAI({
  baseURL: "https://router.huggingface.co/v1",
  apiKey: process.env.HF_TOKEN,
});

const response = await client.audio.speech.create({
  model: "hexgrad/Kokoro-82M",
  voice: "af_heart", // voice names depend on the model
  input: "Hello from Hugging Face Inference Providers!",
});

await writeFile("speech.mp3", Buffer.from(await response.arrayBuffer()));
```

</hfoption>

<hfoption id="curl">

```bash
curl https://router.huggingface.co/v1/audio/speech \
  -H "Authorization: Bearer $HF_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hexgrad/Kokoro-82M",
    "voice": "af_heart",
    "input": "Hello from Hugging Face Inference Providers!"
  }' \
  --output speech.mp3
```

</hfoption>

</hfoptions>

## Choosing a model

Models differ in speed, voice quality, and features. For example, `hexgrad/Kokoro-82M` (used above) is a fast, lightweight option, while larger models like Chatterbox focus on expressive general-purpose speech (and variants like Chatterbox Turbo trade some quality for lower latency). Compare the model cards in the list above to pick one.

Voices, supported languages, and output formats depend on the model and provider. Check the model card for the options it supports.

## Tips and limitations

- **Keep input short.** Split long documents into paragraphs or sentences and generate audio for each part. Then join the files.
- **Pick the output format** from the request if the provider supports it. The default format depends on the provider.
- **Support varies by provider.** The same model can differ in voices, limits, and latency across providers.
- **Check usage rights.** Confirm that the model's license allows your use, especially for generated voices.

## Using the API

For the endpoint and how to pin a provider, see [Speech and embeddings](../routing#speech-and-embeddings).
