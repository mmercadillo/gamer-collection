"""Regresiones de la nueva sección de asistencia de PC Game Archive."""
import json
import re
import tempfile
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET
import generar_web as w

ROOT = Path(__file__).parent
GAMES = json.loads((ROOT / "juegos.json").read_text(encoding="utf-8"))
GK3 = next(g for g in GAMES if g["url"] == "juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/")

class ServicesTests(unittest.TestCase):
    def test_nav(self):
        self.assertIn('href="../servicios/">Servicios', w.nav("servicios/", "../"))
        self.assertIn('class="active" href="../servicios/"', w.nav("servicios/", "../"))
    def test_page(self):
        with tempfile.TemporaryDirectory() as d:
            w.generate_services_page(Path(d), w.DEFAULT_BASE_URL)
            html = (Path(d) / "servicios/index.html").read_text()
            for item in ("Copias de seguridad", "Recuperación de soportes", "Compatibilidad y ejecución", "Entornos portables personalizados", "data-services-channel=\"email\"", "data-services-channel=\"instagram\"", "data-services-channel=\"threads\"", w.CONTACT_EMAIL, w.CONTACT_SOCIAL["threads"], "no ofrecemos descargas"):
                self.assertIn(item.lower(), html.lower())
            self.assertIn('rel="canonical" href="https://www.pcgamearchive.org/servicios/"', html)
            self.assertIn('no necesitas enviar soportes ni archivos', html.lower())
            self.assertNotIn("ko-fi.com", html)
            self.assertTrue((ROOT / w.SERVICES_IMAGE).is_file())
    def test_generated_context_and_seo(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            w.generate_game_pages([GK3], [], out, ROOT, w.DEFAULT_BASE_URL)
            html = (out / GK3["url"] / "index.html").read_text()
            slug=GK3["url"].strip("/").split("/")[-1]
            self.assertIn(f"../../servicios/?juego={slug}", html)
            self.assertIn('data-services-game="1"', html)
            self.assertIn("Información técnica documentada", html)
            w.generate_sitemap([GK3],[],[],out,w.DEFAULT_BASE_URL)
            urls=[e.text for e in ET.parse(out/"sitemap.xml").getroot().findall("{*}url/{*}loc")]
            self.assertEqual(urls.count("https://www.pcgamearchive.org/servicios/"),1)
    def test_home_announcements(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            w.generate_index(GAMES, w.load_properties(ROOT / "propiedades.json"), w.load_news(ROOT / "novedades.json"), out, w.DEFAULT_BASE_URL)
            html = (out / "index.html").read_text()
            group = re.search(r'<div class="wrap home-announcements">(.*?)</div>\s*<section class="hero-section home-overview">', html, re.S)
            self.assertIsNotNone(group)
            for title, route in (("acquisition-home-title", "vender-videojuegos-pc-antiguos/"), ("services-home-title", "servicios/")):
                self.assertIn(f'id="{title}"', group[1])
                self.assertIn(f'href="{route}"', group[1])
                self.assertEqual(html.count(f'id="{title}"'), 1)
            self.assertIn('<p class="eyebrow">Preservación y compatibilidad</p>', group[1])
            self.assertIn('¿Quieres volver a jugar a tus clásicos?', group[1])
            w.write_assets(out, GAMES)
            css = (out / "assets/css/styles.css").read_text()
            self.assertIn(".home-announcements{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))", css)
            self.assertIn("@media(max-width:800px){.home-announcements{grid-template-columns:minmax(0,1fr)", css)
            self.assertIn(".pcga-search-mode .home-announcements{display:none}", css)
            self.assertIn(".home-announcements>.home-acquisition{border:1px solid #111}", css)
            self.assertIn(".home-announcements>.home-services{border:1px solid var(--bd)}", css)
            self.assertIn(".home-announcements .eyebrow{margin:0 0 10px}", css)
            self.assertIn("width:min(100%,220px)", css)

    def test_news_and_catalog_unchanged(self):
        self.assertEqual(len(GAMES),1645)
        self.assertIn("informacion_tecnica",GK3)

if __name__=="__main__":
    unittest.main()
