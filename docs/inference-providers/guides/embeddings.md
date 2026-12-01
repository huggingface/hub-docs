# Embeddings

Embedding models convert text into a list of numbers, called a vector. Texts with similar meaning get vectors that are close together. Use embeddings to search documents by meaning, to compare sentences, to group similar items, or as the retrieval step of a RAG app.

> [!TIP]
> This guide assumes you have a Hugging Face account and access token. You can create a free account at [huggingface.co](https://huggingface.co) and get your token from your [settings page](https://huggingface.co/settings/tokens).

## Prerequisites

- A Hugging Face account with remaining Inference Providers credits (free tier available).
- A fine-grained [Hugging Face token](https://huggingface.co/settings/tokens) with "Make calls to Inference Providers" permission stored in `HF_TOKEN`.

## Create an embedding

Send one or more texts and receive one vector per text.

<hfoptions id="embeddings-example">

<hfoption id="python">

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)

response = client.embeddings.create(
    model="Qwen/Qwen3-Embedding-8B",
    input=["How do I reset my password?", "Steps to recover account access"],
)

vectors = [item.embedding for item in response.data]
print(len(vectors), len(vectors[0]))
```

</hfoption>

<hfoption id="typescript">

```ts
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://router.huggingface.co/v1",
  apiKey: process.env.HF_TOKEN,
});

const response = await client.embeddings.create({
  model: "Qwen/Qwen3-Embedding-8B",
  input: ["How do I reset my password?", "Steps to recover account access"],
});

const vectors = response.data.map((item) => item.embedding);
console.log(vectors.length, vectors[0].length);
```

</hfoption>

<hfoption id="curl">

```bash
curl https://router.huggingface.co/v1/embeddings \
  -H "Authorization: Bearer $HF_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen3-Embedding-8B",
    "input": ["How do I reset my password?", "Steps to recover account access"]
  }'
```

</hfoption>

</hfoptions>

## Compare two texts

Embeddings are usually compared with cosine similarity. A score near 1 means the texts are close in meaning.

```python
import math

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)

score = cosine_similarity(vectors[0], vectors[1])
print(f"Similarity: {score:.3f}")
```

## Search documents

Embed your documents once and store the vectors. For each query, embed the query and rank the documents by similarity.

```python
documents = [
    "To change your password, open Settings and choose Security.",
    "Our office is closed on public holidays.",
    "If you forget your login, use the account recovery link.",
]

doc_vectors = [item.embedding for item in client.embeddings.create(
    model="Qwen/Qwen3-Embedding-8B", input=documents
).data]

query_vector = client.embeddings.create(
    model="Qwen/Qwen3-Embedding-8B", input=["I cannot log in"]
).data[0].embedding

ranked = sorted(
    zip(documents, doc_vectors),
    key=lambda pair: cosine_similarity(query_vector, pair[1]),
    reverse=True,
)
print(ranked[0][0])
```

For large collections, store the vectors in a vector database instead of comparing in memory.

## Choosing a model

Find the list of currently supported models [here](https://huggingface.co/models?pipeline_tag=sentence-similarity&inference_provider=all&sort=trending).

Models differ in size, language coverage, and input length. For example, a large multilingual model gives higher quality, while a small English model is faster and cheaper. Compare the model cards in the list above to pick one.

## Tips and limitations

- **Use the same model for indexing and querying.** Vectors from different models cannot be compared.
- **Keep the same model version.** Changing the model means re-embedding all stored documents.
- **Mind the input length.** Very long texts may be truncated. Split long documents into passages before embedding.
- **Batch your inputs.** Send several texts in one request to reduce overhead.
- **Check the model card for prompts.** Some models expect a query prefix or an instruction for queries and documents.

## Using the API

For the full request and response specification, see the [Feature Extraction task page](https://huggingface.co/docs/inference-providers/tasks/feature-extraction), which is being replaced by this guide.
