import datetime as dt
import unittest
import generar_web as w

class ArchiveUpdateTests(unittest.TestCase):
    def test_unordered_news(self):
        rows = [{"_fecha": dt.date(2026, 12, d)} for d in (1, 7, 3)]
        self.assertEqual(w.archive_update_date({"ultima_actualizacion": "2026-11-28"}, rows), "2026-12-07")
    def test_empty_news(self):
        self.assertEqual(w.archive_update_date({"ultima_actualizacion": "2026-11-28"}, []), "2026-11-28")
    def test_actual_catalog(self):
        from pathlib import Path
        root = Path(__file__).parent
        news = w.load_news(root / 'novedades.json')
        expected = max(row['_fecha'] for row in news).isoformat()
        self.assertEqual(w.archive_update_date(w.load_properties(root / 'propiedades.json'), news), expected)

if __name__ == '__main__':
    unittest.main()
