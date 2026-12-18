# Decision Models

Decision models answer questions about a text with probabilities instead of generated text. You send a text, called the state, and one or more questions: yes or no, pick one option, or rate on a scale. Each answer comes back with a probability for every option, in a single fast call. Use them to route support tickets, moderate content, tag documents, or make decisions inside agents and pipelines.

Decision models use the System One API, served by the router at `POST https://router.huggingface.co/v1/systemone`. The router also serves OpenRouter's [Decisions API](#decisions-api) at `POST https://router.huggingface.co/v1/decisions`.

> [!TIP]
> This guide assumes you have a Hugging Face account and access token. You can create a free account at [huggingface.co](https://huggingface.co) and get your token from your [settings page](https://huggingface.co/settings/tokens).

## Prerequisites

- Inference Providers credits: included monthly with PRO, Team and Enterprise, or [purchased](../pricing).
- A fine-grained [Hugging Face token](https://huggingface.co/settings/tokens) with "Make calls to Inference Providers" permission stored in `HF_TOKEN`.

## Available models

Decision models are served through OpenRouter. Explore all available decision models on the [Hugging Face Hub](https://huggingface.co/models?inference_provider=all&other=decision-model&sort=trending). Some examples: [`Cloudflare/clef-2`](https://huggingface.co/Cloudflare/clef-2), [`perplexity-ai/pplx-decider-v1.2`](https://huggingface.co/perplexity-ai/pplx-decider-v1.2) and [`baselabs/joey-1`](https://huggingface.co/baselabs/joey-1).

## Classify a text

Ask one `choice` question. `criteria` maps each option to a short description of when it applies.

<hfoptions id="decision-models-example">

<hfoption id="python">

```python
import os
import requests

response = requests.post(
    "https://router.huggingface.co/v1/systemone",
    headers={"Authorization": f"Bearer {os.environ['HF_TOKEN']}"},
    json={
        "model": "Cloudflare/clef-2",
        "state": "I was charged twice for my Pro subscription this morning.",
        "questions": {
            "team": {
                "type": "choice",
                "instructions": "Which team should handle this ticket?",
                "criteria": {
                    "billing": "Payments, invoices and refunds",
                    "technical": "Errors, outages and API issues",
                    "account": "Login and profile",
                },
            }
        },
    },
)
response.raise_for_status()
answer = response.json()["answers"]["team"]
print(answer["choice"], answer["probabilities"])
```

</hfoption>

<hfoption id="typescript">

```ts
const response = await fetch("https://router.huggingface.co/v1/systemone", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.HF_TOKEN}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model: "Cloudflare/clef-2",
    state: "I was charged twice for my Pro subscription this morning.",
    questions: {
      team: {
        type: "choice",
        instructions: "Which team should handle this ticket?",
        criteria: {
          billing: "Payments, invoices and refunds",
          technical: "Errors, outages and API issues",
          account: "Login and profile",
        },
      },
    },
  }),
});

const { answers } = await response.json();
console.log(answers.team.choice, answers.team.probabilities);
```

</hfoption>

<hfoption id="curl">

```bash
curl https://router.huggingface.co/v1/systemone \
  -H "Authorization: Bearer $HF_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Cloudflare/clef-2",
    "state": "I was charged twice for my Pro subscription this morning.",
    "questions": {
      "team": {
        "type": "choice",
        "instructions": "Which team should handle this ticket?",
        "criteria": {
          "billing": "Payments, invoices and refunds",
          "technical": "Errors, outages and API issues",
          "account": "Login and profile"
        }
      }
    }
  }'
```

</hfoption>

</hfoptions>

## Question types

| Type | Use it for | `criteria` | Answer |
| --- | --- | --- | --- |
| `noul` | A yes or no question | Not used | `noul`: the probability of yes, from 0 to 1 |
| `choice` | Picking one option | Object mapping each option to its description | `choice`, `probabilities` per option (they sum to 1), `confidence` |
| `score` | Rating on an ordered scale | Array of levels, from lowest to highest | `score` (expected level, from 0), `legend`, `probabilities` per level, `confidence` |

## Ask several questions at once

All questions in a request are answered from the same state, in one call. Name each question with a key, and read its answer under the same key.

```python
response = requests.post(
    "https://router.huggingface.co/v1/systemone",
    headers={"Authorization": f"Bearer {os.environ['HF_TOKEN']}"},
    json={
        "model": "Cloudflare/clef-2",
        "state": "Customer: I was charged twice for my Pro subscription this morning and I want a refund now.",
        "questions": {
            "is_refund_request": {
                "type": "noul",
                "instructions": "Is the customer asking for a refund?",
            },
            "team": {
                "type": "choice",
                "instructions": "Which team should handle this ticket?",
                "criteria": {
                    "billing": "Payments, invoices and refunds",
                    "technical": "Errors, outages and API issues",
                    "account": "Login and profile",
                },
            },
            "urgency": {
                "type": "score",
                "instructions": "How urgent is this ticket?",
                "criteria": ["Can wait", "Normal", "Urgent"],
            },
        },
    },
)
print(response.json())
```

The response has one answer per question, plus the token usage and its cost in USD:

```json
{
  "model": "cloudflare/clef-2-20261211",
  "answers": {
    "is_refund_request": { "type": "noul", "noul": 0.9943 },
    "team": {
      "type": "choice",
      "choice": "billing",
      "probabilities": { "billing": 0.9977, "technical": 0.0013, "account": 0.001 },
      "confidence": 0.9932
    },
    "urgency": {
      "type": "score",
      "score": 1.966,
      "legend": { "0": "Can wait", "1": "Normal", "2": "Urgent" },
      "probabilities": { "0": 0.002, "1": 0.0301, "2": 0.9679 },
      "confidence": 0.9067
    }
  },
  "usage": { "input_tokens": 346, "output_tokens": 0, "cost": 0.00008304 }
}
```

## Classify with the JavaScript client

For simple label classification, `zeroShotClassification` in [`@huggingface/inference`](https://huggingface.co/docs/huggingface.js/inference/README) 4.14.3 or later sends a System One request for you and returns one score per label:

```ts
import { InferenceClient } from "@huggingface/inference";

const client = new InferenceClient(process.env.HF_TOKEN);

const scores = await client.zeroShotClassification({
  model: "Cloudflare/clef-2",
  inputs: "I was charged twice for my Pro subscription this morning.",
  parameters: { candidate_labels: ["billing", "technical", "account"] },
});
console.log(scores); // [{ label: "billing", score: 0.98 }, ...]
```

Without `multi_label`, it asks one `choice` question and the scores sum to 1. With `multi_label: true`, it asks one `noul` question per label and scores each label independently. For `score` questions, option descriptions or several questions per call, use the API directly.

## Decisions API

`POST https://router.huggingface.co/v1/decisions` serves OpenRouter's [Decisions API](https://openrouter.ai/blog/announcements/decisions-api-v1/). It takes the same `model`, `state` and `questions` fields as `/v1/systemone`, and adds new question types:

- `predicate`: a statement instead of a question. The answer is the probability that it is true, in the same format as `noul`.
- Extraction questions such as `extract_number` and `extract_date`, which return a value read from the state. See [OpenRouter's announcement](https://openrouter.ai/blog/announcements/decisions-api-v1/) for the full list.

> [!WARNING]
> Decision models available on the Hub currently accept `noul`, `predicate`, `choice` and `score` questions only. A model that can't answer a question type returns a 400 error listing the types it accepts.

```python
response = requests.post(
    "https://router.huggingface.co/v1/decisions",
    headers={"Authorization": f"Bearer {os.environ['HF_TOKEN']}"},
    json={
        "model": "Cloudflare/clef-2",
        "state": "Customer: I was charged twice for my Pro subscription this morning and I want a refund now.",
        "questions": {
            "wants_refund": {
                "type": "predicate",
                "instructions": "The customer wants a refund.",
            },
            "team": {
                "type": "choice",
                "instructions": "Which team should handle this ticket?",
                "criteria": {
                    "billing": "Payments, invoices and refunds",
                    "technical": "Errors, outages and API issues",
                    "account": "Login and profile",
                },
            },
        },
    },
)
print(response.json())
```

```json
{
  "model": "cloudflare/clef-2-20261211",
  "answers": {
    "wants_refund": { "type": "noul", "noul": 0.9961 },
    "team": {
      "type": "choice",
      "choice": "billing",
      "probabilities": { "billing": 0.9984, "technical": 0.0009, "account": 0.0007 },
      "confidence": 0.9951
    }
  },
  "usage": { "input_tokens": 256, "output_tokens": 0, "cost": 0.00006144 }
}
```

`/v1/systemone` is unchanged.

## Pin a provider

Add the provider's suffix to the model ID, for example `Cloudflare/clef-2:cloudflare`. `:fastest` and `:cheapest` only work for language models.

## Tips and limitations

- **Write clear instructions and descriptions.** The model only sees the state, the instructions and the option descriptions. A short description per option often improves results.
- **Use thresholds on probabilities.** For automated decisions, act only above a probability or `confidence` you have tested, and send the rest to a person or a larger model.
- **Group related questions.** Several questions in one call cost less and take less time than one call per question.
- **Recheck thresholds when you switch models.** The same input can get different probabilities from different models.
- **`box` questions are not supported.** Current providers reject them with a 400 error.

## Using the API

Send `POST https://router.huggingface.co/v1/systemone` with your token in the `Authorization: Bearer` header.

| Field | Type | Description |
| --- | --- | --- |
| **model*** | _string_ | Hugging Face model ID, optionally with a provider suffix |
| **state*** | _string_ | The text the questions are about |
| **questions*** | _object_ | Questions keyed by a name you choose |
| **&nbsp;&nbsp;&nbsp;&nbsp;type*** | _string_ | `noul`, `choice` or `score` |
| **&nbsp;&nbsp;&nbsp;&nbsp;instructions** | _string_ | The question to answer. Optional, but recommended |
| **&nbsp;&nbsp;&nbsp;&nbsp;criteria** | _object or string[]_ | Options for `choice` (object), or levels for `score` (array) |

The response contains `model`, `answers` keyed by question name, and `usage` with `input_tokens`, `output_tokens` and `cost`.
