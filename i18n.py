"""UI-only localization; game-facing OCR text and config values stay unchanged."""
import json
from pathlib import Path

from i18n_catalog import TRANSLATIONS

LANGUAGES = {"简体中文": "zh-CN", "English": "en", "Português (Brasil)": "pt-BR"}
LANGUAGE_FILE = Path("ui_language.json")
DEFAULT_LANGUAGE = "zh-CN"


def load_language():
    try:
        code = json.loads(LANGUAGE_FILE.read_text(encoding="utf-8"))["language"]
        if code in LANGUAGES.values():
            return code
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return DEFAULT_LANGUAGE


def save_language(code):
    if code not in LANGUAGES.values():
        raise ValueError("Unsupported UI language")
    temporary = LANGUAGE_FILE.with_suffix(".tmp")
    temporary.write_text(json.dumps({"language": code}), encoding="utf-8")
    temporary.replace(LANGUAGE_FILE)


def translate(text, language):
    if language == "zh-CN":
        return text
    return TRANSLATIONS.get(text, {}).get(language, text)


def language_name(code):
    return next(name for name, value in LANGUAGES.items() if value == code)
