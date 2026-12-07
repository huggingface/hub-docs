# Speech to Text

Speech-to-text (STT), also called automatic speech recognition (ASR), turns spoken audio into text. With Inference Providers you can transcribe audio files, podcasts, meetings, or voice notes without hosting a model yourself.

> [!TIP]
> This guide assumes you have a Hugging Face account and access token. You can create a free account at [huggingface.co](https://huggingface.co) and get your token from your [settings page](https://huggingface.co/settings/tokens).

## Prerequisites

- Inference Providers credits: included monthly with PRO, Team and Enterprise, or [purchased](../pricing).
- A fine-grained [Hugging Face token](https://huggingface.co/settings/tokens) with "Make calls to Inference Providers" permission stored in `HF_TOKEN`.
- An audio file, such as `.wav`, `.mp3`, or `.flac`.

## Available models

Find the list of currently supported models [here](https://huggingface.co/models?pipeline_tag=automatic-speech-recognition&inference_provider=all&sort=trending).

## Transcribe an audio file

Upload the audio file and receive the transcript as text.

<hfoptions id="stt-example">

<hfoption id="python">

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)

with open("meeting.mp3", "rb") as audio_file:
    transcript = client.audio.transcriptions.create(
        model="nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B",
        file=audio_file,
    )

print(transcript.text)
```

</hfoption>

<hfoption id="typescript">

```ts
import OpenAI from "openai";
import { createReadStream } from "node:fs";

const client = new OpenAI({
  baseURL: "https://router.huggingface.co/v1",
  apiKey: process.env.HF_TOKEN,
});

const transcript = await client.audio.transcriptions.create({
  model: "nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B",
  file: createReadStream("meeting.mp3"),
});

console.log(transcript.text);
```

</hfoption>

<hfoption id="curl">

```bash
curl https://router.huggingface.co/v1/audio/transcriptions \
  -H "Authorization: Bearer $HF_TOKEN" \
  -F model=nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B \
  -F file=@meeting.mp3
```

</hfoption>

</hfoptions>

## Get timestamps

Some models can return timestamps for each segment. Support depends on the model and provider, so check the model card before relying on this.

```python
with open("meeting.mp3", "rb") as audio_file:
    transcript = client.audio.transcriptions.create(
        model="nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B",
        file=audio_file,
        response_format="verbose_json",
        timestamp_granularities=["segment"],
    )

for segment in transcript.segments:
    print(f"{segment.start:.2f}s - {segment.end:.2f}s: {segment.text}")
```

## Choosing a model

Models trade off accuracy, speed, and language coverage. For example, Nemotron Transcribe 30B is a large model aimed at the highest accuracy on difficult audio, while smaller models are faster and cheaper for clear recordings. Compare the model cards in the list above to pick one for your audio.

## Tips and limitations

- **Set the language.** If you know the spoken language, pass it as `language="en"` (ISO 639-1) when the model supports it. This improves accuracy and speed.
- **Split long recordings.** Very long files may hit provider limits. Cut them into chunks of a few minutes and join the transcripts.
- **Improve input quality.** Clear, mono audio at 16 kHz or higher transcribes better than noisy or heavily compressed audio.
- **Expect errors on accents, crosstalk, and noise.** Check important transcripts before using them.
- **Check file limits.** Maximum file size and supported formats depend on the provider.

## Using the API

For the task-level request and response details, see the [Automatic Speech Recognition task page](../tasks/automatic-speech-recognition).
