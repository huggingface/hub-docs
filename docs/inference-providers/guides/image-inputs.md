# Image Inputs

Vision-language models can look at images you send along with your text prompt. With Inference Providers you can describe images, read text in them, answer questions about charts and screenshots, or compare several images in one request.

> [!TIP]
> This guide assumes you have a Hugging Face account and access token. You can create a free account at [huggingface.co](https://huggingface.co) and get your token from your [settings page](https://huggingface.co/settings/tokens).

## Prerequisites

- A Hugging Face account with remaining Inference Providers credits (free tier available).
- A fine-grained [Hugging Face token](https://huggingface.co/settings/tokens) with "Make calls to Inference Providers" permission stored in `HF_TOKEN`.
- A vision-capable model. Browse the [image-text-to-text models](https://huggingface.co/models?inference=warm&pipeline_tag=image-text-to-text&sort=trending) that are served by Inference Providers.

## How image inputs work

An image is sent as a content part next to your text, inside a single `user` message. A request can contain:

- one text part with your question or instruction,
- one or more image parts, each pointing to an image either by **URL** or as a **base64-encoded data URL**.

The model reads the text and the images together and returns text. Each image is converted into tokens and counted toward the model's input budget, so large or many images make requests more expensive and slower.

## Send an image by URL

Use a URL when the image is publicly reachable over HTTPS. The provider downloads it, so nothing needs to be encoded on your side.

<hfoptions id="image-url">

<hfoption id="python">

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)

response = client.chat.completions.create(
    model="thinkingmachines/Inkling-2-Mini",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {"url": "https://example.com/path/to/image.jpg"},  # replace with a public image URL
                },
            ],
        }
    ],
    max_tokens=512,
)

print(response.choices[0].message.content)
```

</hfoption>

<hfoption id="typescript">

```ts
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://router.huggingface.co/v1",
  apiKey: process.env.HF_TOKEN,
});

const response = await client.chat.completions.create({
  model: "thinkingmachines/Inkling-2-Mini",
  messages: [
    {
      role: "user",
      content: [
        { type: "text", text: "What's in this image?" },
        {
          type: "image_url",
          image_url: { url: "https://example.com/path/to/image.jpg" }, // replace with a public image URL
        },
      ],
    },
  ],
  max_tokens: 512,
});

console.log(response.choices[0].message.content);
```

</hfoption>

<hfoption id="curl">

```bash
curl https://router.huggingface.co/v1/chat/completions \
  -H "Authorization: Bearer $HF_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "thinkingmachines/Inkling-2-Mini",
    "max_tokens": 512,
    "messages": [
      {
        "role": "user",
        "content": [
          {"type": "text", "text": "What'\''s in this image?"},
          {"type": "image_url", "image_url": {"url": "https://example.com/path/to/image.jpg"}}
        ]
      }
    ]
  }'
```

</hfoption>

</hfoptions>

## Send a local image as base64

For local files, or images that are not publicly accessible, embed the image in the request as a base64 data URL. The format is `data:<mime-type>;base64,<data>`, where the MIME type matches the file (for example `image/png` or `image/jpeg`).

<hfoptions id="image-base64">

<hfoption id="python">

```python
import base64
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)

with open("path/to/your/image.jpg", "rb") as f:
    encoded = base64.b64encode(f.read()).decode("utf-8")

response = client.chat.completions.create(
    model="thinkingmachines/Inkling-2-Mini",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Describe this image in one sentence."},
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/jpeg;base64,{encoded}"},
                },
            ],
        }
    ],
    max_tokens=512,
)

print(response.choices[0].message.content)
```

</hfoption>

<hfoption id="typescript">

```ts
import OpenAI from "openai";
import { readFile } from "node:fs/promises";

const client = new OpenAI({
  baseURL: "https://router.huggingface.co/v1",
  apiKey: process.env.HF_TOKEN,
});

const encoded = (await readFile("path/to/your/image.jpg")).toString("base64");

const response = await client.chat.completions.create({
  model: "thinkingmachines/Inkling-2-Mini",
  messages: [
    {
      role: "user",
      content: [
        { type: "text", text: "Describe this image in one sentence." },
        {
          type: "image_url",
          image_url: { url: `data:image/jpeg;base64,${encoded}` },
        },
      ],
    },
  ],
  max_tokens: 512,
});

console.log(response.choices[0].message.content);
```

</hfoption>

<hfoption id="curl">

```bash
IMAGE_B64=$(base64 < path/to/your/image.jpg | tr -d '\n')

curl https://router.huggingface.co/v1/chat/completions \
  -H "Authorization: Bearer $HF_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"thinkingmachines/Inkling-2-Mini\",
    \"max_tokens\": 512,
    \"messages\": [
      {
        \"role\": \"user\",
        \"content\": [
          {\"type\": \"text\", \"text\": \"Describe this image in one sentence.\"},
          {\"type\": \"image_url\", \"image_url\": {\"url\": \"data:image/jpeg;base64,${IMAGE_B64}\"}}
        ]
      }
    ]
  }"
```

</hfoption>

</hfoptions>

> [!TIP]
> Base64 payloads are about a third larger than the original file. For large images, resize or compress them first, or host them at a public URL and send the URL instead.

## Send multiple images

Add one `image_url` part per image to the `content` array. Put your text instruction first, then the images:

```python
content = [
    {"type": "text", "text": "Which of these two charts shows higher revenue in Q3?"},
    {"type": "image_url", "image_url": {"url": "https://example.com/chart-a.png"}},
    {"type": "image_url", "image_url": {"url": "https://example.com/chart-b.png"}},
]
```

Every image adds tokens to the request, so keep the number of images small when latency or cost matters.

## Use the Responses API

The same inputs work with the [Responses API](https://huggingface.co/docs/inference-providers/guides/responses-api). Use an `input_text` part for the prompt and an `input_image` part for each image:

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)

response = client.responses.create(
    model="thinkingmachines/Inkling-2-Mini",
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {"type": "input_image", "image_url": "https://example.com/path/to/image.jpg"},
            ],
        }
    ],
)

print(response.output_text)
```

## Supported formats

Send images in one of these formats:

| Format | MIME type | Extension |
|--------|-----------|-----------|
| PNG | `image/png` | `.png` |
| JPEG | `image/jpeg` | `.jpeg`, `.jpg` |
| WebP | `image/webp` | `.webp` |
| GIF (non-animated) | `image/gif` | `.gif` |

## Tips and limitations

- **Pick a vision model.** Text-only models reject image parts. Check the model page or the [image-text-to-text models list](https://huggingface.co/models?inference=warm&pipeline_tag=image-text-to-text&sort=trending) before you send images.
- **Use readable images.** Small or low-resolution text may be misread. Crop to the relevant region, or enlarge small text before sending.
- **Expect approximate counts and descriptions.** Object counts, fine spatial positions, and captions can be inaccurate. Rotated or upside-down text may also be misread.
- **Metadata is not used.** File names and EXIF metadata are not part of the model input. Put any context you need into the text prompt.
- **Keep the text first.** Place your instruction before the images in the `content` array.
- **Limits depend on the provider and model.** Maximum image size, the number of images per request, and the total request size vary. If a request is rejected, reduce the image dimensions or number of images and retry. See the [pricing and limits](https://huggingface.co/docs/inference-providers/pricing) page for details.
- **Do not rely on the model for sensitive decisions.** Vision models are not suitable for medical interpretation or other high-stakes analysis.

## Using the API

For the full request and response specification of conversational vision models, see the [Chat Completion API documentation](https://huggingface.co/docs/inference-providers/tasks/chat-completion#api-specification). For the image-text-to-text task, see the [Image-Text to Text task page](https://huggingface.co/docs/inference-providers/tasks/image-text-to-text).
