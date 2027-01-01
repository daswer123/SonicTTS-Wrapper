# Cartesia Sonic TTS Wrapper

[English](README.md) | **Русский**

[![PyPI](https://img.shields.io/pypi/v/sonic-wrapper)](https://pypi.org/project/sonic-wrapper/)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![HF Demo](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Demo-orange)](https://huggingface.co/spaces/daswer123/sonic-tts-webui)
[![License](https://img.shields.io/badge/license-MIT-green)](#лицензия)

Python-библиотека, CLI и веб-интерфейс на Gradio для [Cartesia Sonic TTS](https://www.cartesia.ai/sonic) — локальный кэш голосов, клонирование, управление скоростью и эмоциями, а также пакетная озвучка папок с текстами.

| | |
|---|---|
| **Python + CLI + Gradio UI** — используй из кода, из терминала (`sonic-wrapper`) или через `python app.py` | **Скорость и эмоции** — регулировка скорости (`-1.0`…`1.0`) и 5 эмоций (`anger`, `positivity`, `surprise`, `sadness`, `curiosity`) |
| **Клонирование и смешивание голосов** — создание голоса из аудиосемпла или микс эмбеддингов | **Фраза, файл или целая папка** — `--text`, `--input-file` и `--input-dir` |

> Для работы нужен API-ключ Cartesia: [play.cartesia.ai/keys](https://play.cartesia.ai/keys).

---

## Установка

```bash
pip install sonic-wrapper
```

Для веб-интерфейса Gradio дополнительно поставь:

```bash
pip install "gradio>=5.0.0"
```

---

## Быстрый старт

### Из Python

```python
from sonic_wrapper import CartesiaVoiceManager

manager = CartesiaVoiceManager(api_key="your_api_key")
manager.set_voice("voice_id")
manager.speed = 0.2
manager.set_emotions([{"name": "positivity", "level": "high"}])

manager.speak("Привет, мир!", output_file="hello.wav")

# Пакетная озвучка папки с .txt файлами
manager.speak_dir("texts/", output_dir="audio/")
```

### Из терминала

```bash
# Сохранить API-ключ в .env
sonic-wrapper set-api-key YOUR_API_KEY

# Посмотреть доступные голоса
sonic-wrapper list-voices --language ru --accessibility api

# Озвучить фразу
sonic-wrapper generate-speech \
  --text "Привет, мир!" \
  --voice "Имя или ID голоса" \
  --speed 0.2 \
  --emotions "positivity:high" "curiosity:medium" \
  --output hello.wav

# Озвучить папку с .txt файлами
sonic-wrapper generate-speech \
  --input-dir ./texts \
  --output-dir ./audio \
  --voice "Имя или ID голоса"

# Создать кастомный голос из аудиосемпла
sonic-wrapper create-voice --name "Мой голос" --source sample.wav --language ru
```

*(Также можно запускать через `python -m sonic_wrapper ...`.)*

### Веб-интерфейс Gradio

```bash
python app.py
```

---

## Лицензия

MIT License.
