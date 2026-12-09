# Text to Video

Text-to-video models generate short video clips from natural language prompts. With Inference Providers you can generate videos from a single API call without managing GPU infrastructure or async polling yourself.

> [!TIP]
> This guide assumes you have a Hugging Face account and access token. You can create a free account at [huggingface.co](https://huggingface.co) and get your token from your [settings page](https://huggingface.co/settings/tokens).

## Prerequisites

- Inference Providers credits: included monthly with PRO, Team and Enterprise, or [purchased](../pricing).
- A fine-grained [Hugging Face token](https://huggingface.co/settings/tokens) with "Make calls to Inference Providers" permission stored in `HF_TOKEN`.
- The Hugging Face SDK for your language: `pip install huggingface_hub` (Python) or `npm install @huggingface/inference` (Node.js).

## Available models

Browse all currently supported models on the [Text-to-Video models page](https://huggingface.co/models?pipeline_tag=text-to-video&inference_provider=all&sort=trending), or list them from the terminal with `hf models ls --warm --pipeline-tag text-to-video --sort trending_score`.

Models differ in visual quality, motion fidelity, clip length, and generation speed. For example, `Wan-AI/Wan2.2-TI2V-5B` (used below) is a fast, lightweight option, while larger models like `Wan-AI/Wan2.2-T2V-A14B` and `tencent/HunyuanVideo` trade higher latency and cost for richer detail and motion. Compare the model cards to pick one for your use case.

## Generate a video

Send a text prompt and save the returned video file locally. The Hugging Face SDKs handle provider routing and asynchronous queue polling automatically.

<hfoptions id="text-to-video-example">

<hfoption id="python">

```python
import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="auto",
    api_key=os.environ["HF_TOKEN"],
)

# Output is raw video bytes (MP4)
video = client.text_to_video(
    "A golden retriever running along a sunny beach at sunset",
    model="Wan-AI/Wan2.2-TI2V-5B",
)

with open("video.mp4", "wb") as f:
    f.write(video)
```

</hfoption>

<hfoption id="typescript">

```ts
import { InferenceClient } from "@huggingface/inference";
import { writeFile } from "node:fs/promises";

const client = new InferenceClient(process.env.HF_TOKEN);

// Output is a Blob
const video = await client.textToVideo({
  provider: "auto",
  model: "Wan-AI/Wan2.2-TI2V-5B",
  inputs: "A golden retriever running along a sunny beach at sunset",
});

await writeFile("video.mp4", Buffer.from(await video.arrayBuffer()));
```

</hfoption>

</hfoptions>

## Control generation parameters

Most models accept optional parameters to control frame count, denoising steps, guidance, and reproducibility. Supported parameters depend on the model and provider, so check the model card before relying on them.

<hfoptions id="text-to-video-params">

<hfoption id="python">

```python
video = client.text_to_video(
    "Slow cinematic drone shot gliding over snow-covered pine trees in morning fog",
    model="Wan-AI/Wan2.2-TI2V-5B",
    num_frames=81,
    num_inference_steps=30,
    guidance_scale=5.0,
    negative_prompt=["blurry", "distorted"],
    seed=42,
)

with open("forest.mp4", "wb") as f:
    f.write(video)
```

</hfoption>

<hfoption id="typescript">

```ts
const video = await client.textToVideo({
  provider: "auto",
  model: "Wan-AI/Wan2.2-TI2V-5B",
  inputs: "Slow cinematic drone shot gliding over snow-covered pine trees in morning fog",
  parameters: {
    num_frames: 81,
    num_inference_steps: 30,
    guidance_scale: 5.0,
    negative_prompt: ["blurry", "distorted"],
    seed: 42,
  },
});

await writeFile("forest.mp4", Buffer.from(await video.arrayBuffer()));
```

</hfoption>

</hfoptions>

## Select a provider

With `provider="auto"`, the client automatically picks an available provider for your chosen model (respecting your [Inference Providers settings](https://huggingface.co/settings/inference-providers)). To route to a specific provider such as `fal-ai` or `wavespeed`, pass its id as `provider` (see [Providers](../providers#image-video-audio-embeddings-and-more)):

```python
client = InferenceClient(
    provider="fal-ai",
    api_key=os.environ["HF_TOKEN"],
)
```

## Tips and limitations

- **Expect longer generation times.** Video generation takes significantly longer than image or text generation (often 30 seconds to several minutes). Avoid aggressive client timeouts.
- **Describe motion and camera movement.** Prompts that specify action, camera angle, and lighting (for example, "slow pan", "handheld tracking shot") produce more coherent clips than static descriptions.
- **Use `extra_body` for provider-specific options.** In Python, pass provider-specific fields such as aspect ratio or resolution via `extra_body={...}`.
- **Check usage rights.** Confirm that the model's license permits your intended use, especially for commercial outputs.

## Using the API

For provider-specific HTTP/cURL snippets and the full request and response specification, see the [Text to Video task page](../tasks/text-to-video).
