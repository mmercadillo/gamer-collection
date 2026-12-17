import copy
import json
import unittest
from pathlib import Path
import generar_web as w
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).parent
GAMES = json.loads((ROOT / "juegos.json").read_text(encoding="utf-8"))
GK3 = next(g for g in GAMES if g["url"] == "juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/")
SCHEMA = json.loads((ROOT / "json_schema.json").read_text(encoding="utf-8"))

class TechnicalTests(unittest.TestCase):
    def test_pilot_valid(self):
        Draft202012Validator(SCHEMA, format_checker=FormatChecker()).validate(GK3)
        self.assertEqual(w.validate_technical_sources(GK3), [])
        self.assertEqual(len(GK3["informacion_tecnica"]["requisitos"]), 2)
        self.assertEqual(len(GK3["informacion_tecnica"]["compatibilidad_hardware"]), 20)
        self.assertIn("4MB PCI Video Card", GK3["requisitos_sistema"])
    def test_previous_shape(self):
        old = copy.deepcopy(GK3)
        del old["informacion_tecnica"]
        Draft202012Validator(SCHEMA).validate(old)
        self.assertEqual(w.technical_information_html(old), "")
        self.assertEqual(w.technical_search_values(old), [])
    def test_invalid_source(self):
        bad = copy.deepcopy(GK3)
        bad["informacion_tecnica"]["requisitos"][0]["fuente"] = "missing"
        self.assertTrue(w.validate_technical_sources(bad))
    def test_search_terms(self):
        index = w.build_search_index([GK3])[0]["search_text"]
        for term in ("Pentium 166 MHz", "Pentium 233 MHz", "32 MB", "Direct3D", "6.1", "3dfx Voodoo 2", "1024x768", "Solo software", "Incompatible"):
            self.assertIn(term, index)
    def test_html(self):
        html = w.technical_information_html(GK3)
        for label in ("Requisitos documentados", "Tecnologías", "Compatibilidad de hardware", "Características técnicas", "Fuentes documentales",
                      "Readme.txt", "EULA.txt", "1999-10-13", "1024 × 768", "Incompatible", 'id="fuente-tecnica-readme-cd1"'):
            self.assertIn(label, html)
        self.assertIn("<details", html)
    def test_escape(self):
        bad = copy.deepcopy(GK3)
        bad["informacion_tecnica"]["caracteristicas"][0]["valor"] = "<script>alert(1)</script>"
        self.assertNotIn("<script>", w.technical_information_html(bad))
    def test_wrong_units(self):
        bad = copy.deepcopy(GK3)
        bad["informacion_tecnica"]["requisitos"][0]["ram_mb"] = "32 MB"
        self.assertTrue(list(Draft202012Validator(SCHEMA).iter_errors(bad)))

if __name__ == "__main__":
    unittest.main()
