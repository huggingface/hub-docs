# Streaming

Streaming returns a model's output as it is generated, instead of waiting for the full response. Use it to show text as it arrives, to reduce perceived latency in chat apps, and to monitor long-running tool calls.

> [!TIP]
> This guide assumes you have a Hugging Face account and access token. You can create a free account at [huggingface.co](https://huggingface.co) and get your token from your [settings page](https://huggingface.co/settings/tokens).

## Prerequisites

- Inference Providers credits: included monthly with PRO, Team and Enterprise, or [purchased](../pricing).
- A fine-grained [Hugging Face token](https://huggingface.co/settings/tokens) with "Make calls to Inference Providers" permission stored in `HF_TOKEN`.

## Available models

Streaming works with most chat models served on Inference Providers. Browse available models on the [Inference Models page](https://huggingface.co/inference/models).

## Stream chat completions

Set `stream=True` (Python) or `stream: true` (TypeScript and curl) on a Chat Completions request. The response arrives as a sequence of chunks, each with a small piece of the answer in `delta`.

<hfoptions id="chat-stream">

<hfoption id="python">

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)

stream = client.chat.completions.create(
    model="zai-org/GLM-5.3",
    messages=[{"role": "user", "content": "Tell me a three-sentence bedtime story about a unicorn."}],
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
```

</hfoption>

<hfoption id="typescript">

```ts
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://router.huggingface.co/v1",
  apiKey: process.env.HF_TOKEN,
});

const stream = await client.chat.completions.create({
  model: "zai-org/GLM-5.3",
  messages: [{ role: "user", content: "Tell me a three-sentence bedtime story about a unicorn." }],
  stream: true,
});

for await (const chunk of stream) {
  const delta = chunk.choices[0]?.delta?.content;
  if (delta) process.stdout.write(delta);
}
```

</hfoption>

<hfoption id="curl">

```bash
curl -N https://router.huggingface.co/v1/chat/completions \
  -H "Authorization: Bearer $HF_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "zai-org/GLM-5.3",
    "stream": true,
    "messages": [
      {"role": "user", "content": "Tell me a three-sentence bedtime story about a unicorn."}
    ]
  }'
```

</hfoption>

</hfoptions>

The `-N` flag in curl turns off output buffering so chunks print as they arrive.

## Stream Responses API events

With the [Responses API](./responses-api), set `stream=True` to receive semantic events such as `response.created`, `response.output_text.delta`, and `response.completed`. Use the event type to decide what to render.

```python
stream = client.responses.create(
    model="zai-org/GLM-5.3",
    input="Tell me a three-sentence bedtime story about a unicorn.",
    stream=True,
)

for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()
```

## Stream tool calls

When a model calls a tool, the arguments arrive in pieces. Accumulate the `tool_calls` deltas by index, then parse the JSON once the stream ends. See [streaming in the Function Calling guide](./function-calling#streaming-responses).

## Collect the full response

If you need the whole answer as well as live output, collect each delta into a buffer as you print it:

```python
stream = client.chat.completions.create(
    model="zai-org/GLM-5.3",
    messages=[{"role": "user", "content": "Tell me a three-sentence bedtime story about a unicorn."}],
    stream=True,
)

chunks = []
for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        chunks.append(delta)
        print(delta, end="", flush=True)

print()
full_response = "".join(chunks)
```

## Tips and limitations

- **Handle partial output.** If the connection drops, the stream ends early. Keep what you received and retry if you need the full answer.
- **Use `flush=True` in Python** when printing, or output may be buffered.
- **Check provider support.** Streaming works with most chat models, but support can differ by provider and model. If a request fails with `stream=True`, try another provider or model.
- **Expect empty deltas.** Some chunks carry no text, such as the first role-only chunk. Skip them.

## Using the API

For the request and response specification, see the [Chat Completion task page](../tasks/chat-completion) and the [Responses API guide](./responses-api).
