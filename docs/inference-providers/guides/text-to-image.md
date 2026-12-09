# Text to Image

Text-to-image models generate images from natural language prompts. With Inference Providers you can create illustrations, product visuals, or concept art from a single API call, without hosting a model yourself.

> [!TIP]
> This guide assumes you have a Hugging Face account and access token. You can create a free account at [huggingface.co](https://huggingface.co) and get your token from your [settings page](https://huggingface.co/settings/tokens).

## Prerequisites

- Inference Providers credits: included monthly with PRO, Team and Enterprise, or [purchased](../pricing).
- A fine-grained [Hugging Face token](https://huggingface.co/settings/tokens) with "Make calls to Inference Providers" permission stored in `HF_TOKEN`.
- The Hugging Face SDK for your language: `pip install huggingface_hub Pillow` (Python) or `npm install @huggingface/inference` (Node.js).

## Available models

Browse all currently supported models on the [Text-to-Image models page](https://huggingface.co/models?pipeline_tag=text-to-image&inference_provider=all&sort=trending), or list them from the terminal with `hf models ls --warm --pipeline-tag text-to-image --sort trending_score`.

Models trade off image quality, prompt adherence, and speed. For example, `black-forest-labs/FLUX.1-dev` (used below) produces high-detail images, while `black-forest-labs/FLUX.1-schnell` and `Tongyi-MAI/Z-Image-Turbo` generate images in fewer steps for faster, lower-cost requests. Compare the model cards to pick one for your use case.

## Generate an image

Send a text prompt and save the returned image locally.

<hfoptions id="text-to-image-example">

<hfoption id="python">

```python
import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="auto",
    api_key=os.environ["HF_TOKEN"],
)

# Output is a PIL.Image object
image = client.text_to_image(
    "Astronaut riding a horse",
    model="black-forest-labs/FLUX.1-dev",
)

image.save("astronaut.png")
```

</hfoption>

<hfoption id="typescript">

```ts
import { InferenceClient } from "@huggingface/inference";
import { writeFile } from "node:fs/promises";

const client = new InferenceClient(process.env.HF_TOKEN);

// Output is a Blob
const image = await client.textToImage({
  provider: "auto",
  model: "black-forest-labs/FLUX.1-dev",
  inputs: "Astronaut riding a horse",
});

await writeFile("astronaut.png", Buffer.from(await image.arrayBuffer()));
```

</hfoption>

</hfoptions>

## Control generation parameters

Most models accept optional parameters to control dimensions, quality, and reproducibility. Parameter support varies by model and provider, so check the model card for supported values.

<hfoptions id="text-to-image-params">

<hfoption id="python">

```python
image = client.text_to_image(
    "A watercolor painting of a cozy mountain cabin at sunrise",
    model="black-forest-labs/FLUX.1-dev",
    negative_prompt="blurry, low resolution",
    width=1024,
    height=768,
    num_inference_steps=28,
    guidance_scale=3.5,
    seed=42,
)

image.save("cabin.png")
```

</hfoption>

<hfoption id="typescript">

```ts
const image = await client.textToImage({
  provider: "auto",
  model: "black-forest-labs/FLUX.1-dev",
  inputs: "A watercolor painting of a cozy mountain cabin at sunrise",
  parameters: {
    negative_prompt: "blurry, low resolution",
    width: 1024,
    height: 768,
    num_inference_steps: 28,
    guidance_scale: 3.5,
    seed: 42,
  },
});

await writeFile("cabin.png", Buffer.from(await image.arrayBuffer()));
```

</hfoption>

</hfoptions>

## Select a provider

With `provider="auto"`, the client automatically picks an available provider for your chosen model (respecting your [Inference Providers settings](https://huggingface.co/settings/inference-providers)). To route to a specific provider such as `fal-ai`, `wavespeed`, or `replicate`, pass its id as `provider` (see [Providers](../providers#image-video-audio-embeddings-and-more)):

```python
client = InferenceClient(
    provider="fal-ai",
    api_key=os.environ["HF_TOKEN"],
)
```

## Tips and limitations

- **Be descriptive.** Specify the subject, style, lighting, and composition rather than relying on a few keywords.
- **Check aspect ratio and step limits.** Some models restrict `width` and `height` to multiples of 8 or 16, or work best with a fixed step count (for example, 4 steps for `FLUX.1-schnell`).
- **Use `extra_body` for provider-specific options.** In Python, pass provider-specific fields that are not standard arguments via `extra_body={...}`.
- **Check usage rights.** Confirm that the model's license permits your intended use, especially for commercial outputs.

## Using the API

For provider-specific HTTP/cURL snippets and the full request and response specification, see the [Text to Image task page](../tasks/text-to-image).
