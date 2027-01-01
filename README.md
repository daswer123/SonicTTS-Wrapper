# Cartesia Sonic TTS Wrapper

**English** | [Русский](README.ru.md)

[![PyPI](https://img.shields.io/pypi/v/sonic-wrapper)](https://pypi.org/project/sonic-wrapper/)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![HF Demo](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Demo-orange)](https://huggingface.co/spaces/daswer123/sonic-tts-webui)
[![License](https://img.shields.io/badge/license-MIT-green)](#license)

Python library, CLI, and Gradio UI for [Cartesia Sonic TTS](https://www.cartesia.ai/sonic) — voice caching, custom voice cloning, speed & emotion controls, and folder-level batch synthesis in one lightweight package.

| | |
|---|---|
| **Python + CLI + Gradio UI** — use as a library, from terminal (`sonic-wrapper`), or via `python app.py` | **Emotion & speed controls** — tweak speed (`-1.0` to `1.0`) and 5 emotions (`anger`, `positivity`, `surprise`, `sadness`, `curiosity`) |
| **Voice cloning & mixing** — clone from an audio sample or blend multiple embeddings | **Single text, file, or whole folder** — `--text`, `--input-file`, or `--input-dir` |

> Requires a Cartesia API key from [play.cartesia.ai/keys](https://play.cartesia.ai/keys).

---

## Install

```bash
pip install sonic-wrapper
```

For the Gradio web UI:

```bash
pip install "gradio>=5.0.0"
```

---

## Quick Start

### Python API

```python
from sonic_wrapper import CartesiaVoiceManager

manager = CartesiaVoiceManager(api_key="your_api_key")
manager.set_voice("voice_id")
manager.speed = 0.2
manager.set_emotions([{"name": "positivity", "level": "high"}])

manager.speak("Hello, world!", output_file="hello.wav")

# Batch-synthesize a folder of .txt files
manager.speak_dir("texts/", output_dir="audio/")
```

### Command Line

```bash
# Save API key to .env
sonic-wrapper set-api-key YOUR_API_KEY

# List available voices
sonic-wrapper list-voices --language en --accessibility api

# Synthesize a phrase
sonic-wrapper generate-speech \
  --text "Hello, world!" \
  --voice "Voice Name or ID" \
  --speed 0.2 \
  --emotions "positivity:high" "curiosity:medium" \
  --output hello.wav

# Synthesize a folder of .txt files
sonic-wrapper generate-speech \
  --input-dir ./texts \
  --output-dir ./audio \
  --voice "Voice Name or ID"

# Create a custom cloned voice
sonic-wrapper create-voice --name "My Voice" --source sample.wav --language en
```

*(You can also run `python -m sonic_wrapper ...` instead of `sonic-wrapper ...`.)*

### Gradio Web UI

```bash
python app.py
```

---

## License

MIT License.
