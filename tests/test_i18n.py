import ast
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import i18n

ROOT = Path(__file__).resolve().parents[1]


class LocalizationTests(unittest.TestCase):
    def test_language_choices(self):
        self.assertEqual(set(i18n.LANGUAGES.values()), {"zh-CN", "en", "pt-BR"})

    def test_catalog_complete(self):
        for key, values in i18n.TRANSLATIONS.items():
            self.assertTrue(key)
            self.assertEqual(set(values), {"en", "pt-BR"})
            self.assertTrue(all(values.values()))
            self.assertEqual(i18n.translate(key, "zh-CN"), key)

    def test_language_roundtrip_and_fallback(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(i18n, "LANGUAGE_FILE", Path(tmp)/"language.json"):
            self.assertEqual(i18n.load_language(), "zh-CN")
            for code in i18n.LANGUAGES.values():
                i18n.save_language(code)
                self.assertEqual(i18n.load_language(), code)
            i18n.LANGUAGE_FILE.write_text("invalid", encoding="utf-8")
            self.assertEqual(i18n.load_language(), "zh-CN")
            with self.assertRaises(ValueError):
                i18n.save_language("invalid")

    def test_all_ui_translation_calls_resolve(self):
        tree = ast.parse((ROOT/"gui_config.py").read_text())
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "tr":
                self.assertIsInstance(n.args[0], ast.Constant)
                self.assertIn(n.args[0].value, i18n.TRANSLATIONS)

    def test_translated_choice_keys_stay_distinct(self):
        tree = ast.parse((ROOT/"gui_config.py").read_text())
        seen = 0
        for mapping in (n for n in ast.walk(tree) if isinstance(n, ast.Dict)):
            if not any(isinstance(k, ast.Call) and isinstance(k.func, ast.Name) and k.func.id == "tr" for k in mapping.keys):
                continue
            for language in i18n.LANGUAGES.values():
                labels = [i18n.translate(k.args[0].value, language) if isinstance(k, ast.Call) else k.value for k in mapping.keys]
                self.assertEqual(len(set(labels)), len(labels), (language, labels))
            seen += 1
        self.assertGreater(seen, 10)

    def test_unrecognized_game_text_unchanged(self):
        for language in i18n.LANGUAGES.values():
            self.assertEqual(i18n.translate("铲", language), "铲")

    def test_persistence_format_of_income_unchanged(self):
        src = (ROOT/"gui_config.py").read_text()
        self.assertIn('line.split("收益：")[1].split("银币")', src)
        self.assertIn('f.write(f"[{timestamp}] 收益：{amount} 银币\\n")', src)


if __name__ == "__main__":
    unittest.main()
