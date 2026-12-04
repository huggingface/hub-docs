# Reasoning Controls

Reasoning models spend extra tokens thinking before they answer. Reasoning controls let you choose how much of that effort to spend, trading answer depth for latency and cost. Use them to speed up simple requests, or to get more careful answers on hard problems.

> [!TIP]
> This guide assumes you have a Hugging Face account and access token. You can create a free account at [huggingface.co](https://huggingface.co) and get your token from your [settings page](https://huggingface.co/settings/tokens).

## Prerequisites

- A Hugging Face account with remaining Inference Providers credits (free tier available).
- A fine-grained [Hugging Face token](https://huggingface.co/settings/tokens) with "Make calls to Inference Providers" permission stored in `HF_TOKEN`.
- A reasoning-capable model. Find the list of currently supported models [here](https://huggingface.co/models?pipeline_tag=text-generation&inference_provider=all&sort=trending).

## Set the reasoning effort

The two main APIs expose reasoning effort differently.

| API | Parameter | Example values |
|-----|-----------|----------------|
| Chat Completions | `reasoning_effort` (string) | `none`, `minimal`, `low`, `medium`, `high`, `xhigh` |
| Responses API | `reasoning` (object) with `effort` | `low`, `medium`, `high` |

Support and defaults depend on the provider and model. A value that works for one model may be ignored or rejected by another.

### Chat Completions

<hfoptions id="reasoning-chat">

<hfoption id="python">

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)

response = client.chat.completions.create(
    model="zai-org/GLM-5.3",
    messages=[{"role": "user", "content": "Is 1001 a prime number? Explain briefly."}],
    reasoning_effort="low",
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
  model: "zai-org/GLM-5.3",
  messages: [{ role: "user", content: "Is 1001 a prime number? Explain briefly." }],
  reasoning_effort: "low",
} as any); // reasoning_effort is not yet in the SDK types

console.log(response.choices[0].message.content);
```

</hfoption>

<hfoption id="curl">

```bash
curl https://router.huggingface.co/v1/chat/completions \
  -H "Authorization: Bearer $HF_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "zai-org/GLM-5.3",
    "reasoning_effort": "low",
    "messages": [
      {"role": "user", "content": "Is 1001 a prime number? Explain briefly."}
    ]
  }'
```

</hfoption>

</hfoptions>

### Responses API

With the [Responses API](https://huggingface.co/docs/inference-providers/guides/responses-api), pass `reasoning` as an object:

```python
response = client.responses.create(
    model="zai-org/GLM-5.3",
    input="Is 1001 a prime number? Explain briefly.",
    reasoning={"effort": "low"},
)

print(response.output_text)
```

## Choosing an effort level

- **`none` or `minimal`**: fastest and cheapest. Use for simple lookups, formatting, and classification.
- **`low`**: a good default for everyday questions and short tasks.
- **`medium`**: balances depth and speed. Use for multi-step questions and light coding.
- **`high` or `xhigh`**: deepest reasoning. Use for hard math, complex code, and difficult planning. Expect higher latency and more tokens.

Start with `low` or `medium`, then raise the level only when answers are not good enough.

## Read the reasoning output

Some providers return the reasoning separately from the final answer. When available, it appears in the response alongside the message. Do not show it to end users by default, and do not count it as part of the answer when you check output length.

## Tips and limitations

- **Watch token use.** Higher effort increases the reasoning tokens you pay for, and can push a request close to the context limit on long prompts.
- **Expect different behavior by model.** The same effort name may mean different amounts of thinking on different models.
- **Support varies by provider.** If a value is ignored or rejected, try another provider, or remove the parameter to use the provider default.
- **Combine with streaming** to show progress while long reasoning runs. See the [Streaming guide](https://huggingface.co/docs/inference-providers/guides/streaming).

## Using the API

For the full parameter list, see the [Chat Completion task page](https://huggingface.co/docs/inference-providers/tasks/chat-completion) and the [Responses API guide](https://huggingface.co/docs/inference-providers/guides/responses-api).
