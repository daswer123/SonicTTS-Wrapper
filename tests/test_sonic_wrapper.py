import sys
import types
from unittest.mock import MagicMock


def _ensure_stub_modules():
    if "tqdm" not in sys.modules:
        tqdm_mod = types.ModuleType("tqdm")
        tqdm_mod.tqdm = lambda it, **kw: it
        sys.modules["tqdm"] = tqdm_mod
    if "loguru" not in sys.modules:
        loguru_mod = types.ModuleType("loguru")
        loguru_mod.logger = MagicMock()
        sys.modules["loguru"] = loguru_mod
    if "dotenv" not in sys.modules:
        dotenv_mod = types.ModuleType("dotenv")
        dotenv_mod.load_dotenv = lambda *a, **kw: False
        sys.modules["dotenv"] = dotenv_mod


_ensure_stub_modules()

from sonic_wrapper import CartesiaVoiceManager, VoiceAccessibility, improve_tts_text  # noqa: E402
from sonic_wrapper import sonic_wrapper as legacy_wrapper  # noqa: E402


def test_public_exports():
    assert CartesiaVoiceManager is not None
    assert VoiceAccessibility.ALL.value == "all"
    assert callable(improve_tts_text)


def test_emotions_accept_medium(tmp_path):
    mgr = CartesiaVoiceManager(base_dir=tmp_path / "voices")
    mgr.set_emotions([{"name": "positivity", "level": "medium"}, {"name": "curiosity", "level": "high"}])
    controls = mgr._get_voice_controls()
    assert "positivity:omit" in controls["emotion"]
    assert "curiosity:high" in controls["emotion"]


def test_improve_tts_text_in_both_modules():
    assert "году" in improve_tts_text("в 2026 г.", "ru")
    assert "году" in legacy_wrapper.improve_tts_text("в 2026 г.", "ru")
    assert "01/15/2026" in improve_tts_text("Date 2026-01-15", "en")


def test_speak_dir_processes_folder(tmp_path):
    mgr = CartesiaVoiceManager(base_dir=tmp_path / "voices")
    fake_client = MagicMock()
    fake_client.tts.bytes.return_value = b"RIFFfakewav"
    mgr.client = fake_client
    mgr.current_voice = {"id": "v1", "language": "en", "embedding": [0.1, 0.2]}
    mgr.set_language("en")

    in_dir = tmp_path / "texts"
    in_dir.mkdir()
    (in_dir / "01.txt").write_text("Hello one", encoding="utf-8")
    (in_dir / "02.txt").write_text("Hello two", encoding="utf-8")
    (in_dir / "empty.txt").write_text("   \n", encoding="utf-8")

    out_dir = tmp_path / "audio"
    outputs = mgr.speak_dir(in_dir, out_dir)

    assert len(outputs) == 2
    assert (out_dir / "01.wav").read_bytes() == b"RIFFfakewav"
    assert (out_dir / "02.wav").read_bytes() == b"RIFFfakewav"
