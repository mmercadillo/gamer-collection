"""Regresiones de la nueva ficha documental, con recursos de prueba aislados."""
import json
import re
import tempfile
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET
import generar_web as w

ROOT = Path(__file__).parent
GAMES = json.loads((ROOT / "juegos.json").read_text(encoding="utf-8"))
DOCS = w.load_documentation(ROOT / "documentacion.json")
BLADE = next(g for g in GAMES if g["url"] == "juegos/blade-runner-bigbox/")
GK3 = next(g for g in GAMES if g["url"] == "juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/")

class PieceDetailTests(unittest.TestCase):
    def generate(self, root, game, images, docs=DOCS):
        out = root / "out"
        gallery = {game["url"]: images}
        w.generate_game_pages([game], docs, out, root, w.DEFAULT_BASE_URL, gallery)
        return (out / game["url"] / "index.html").read_text(encoding="utf-8")

    def test_gallery_priority_and_static_fallback(self):
        with tempfile.TemporaryDirectory() as d:
            paths = ["/" + BLADE["url"] + f"img/{i:03}.jpg" for i in range(1,8)]
            page = self.generate(Path(d), BLADE, paths)
            self.assertEqual(page.count("<h1>"), 1)
            self.assertLess(page.index("<h1>"), page.index('id="galeria-documental"'))
            self.assertLess(page.index('id="galeria-documental"'), page.index('id="descripcion"'))
            self.assertLess(page.index('id="galeria-documental"'), page.index('id="piece-support-title"'))
            self.assertEqual(page.count('data-gallery-thumb="'), 7)
            for path in paths:
                self.assertIn(f'href="{path}" target="_blank" rel="noopener" data-gallery-thumb=', page)
            self.assertIn('loading="eager" fetchpriority="high"', page)
            self.assertIn('assets/js/galeria-ficha.js', page)
            self.assertIn('data-game-support="1"', page)
            self.assertIn('data-services-game="1"', page)

    def test_conditional_sections_and_anchors(self):
        with tempfile.TemporaryDirectory() as d:
            page = self.generate(Path(d), GK3, [])
            self.assertIn('Galería pendiente de documentación', page)
            self.assertNotIn('data-gallery-thumb=', page)
            self.assertIn('data-pcga-image-fallbacks=', page)
            for anchor in ('galeria-documental','descripcion','edicion-fisica','introduccion-original','requisitos-sistema','informacion-tecnica','preservacion-compatibilidad'):
                self.assertEqual(page.count(f'id="{anchor}"'), 1)
                self.assertIn(f'href="#{anchor}"', page)
            self.assertIn('preload="none"', page)
            self.assertIn('Información técnica documentada', page)
            self.assertIn('Preservación y compatibilidad', page)

    def test_header_and_video_placement(self):
        with tempfile.TemporaryDirectory() as d:
            page = self.generate(Path(d), GK3, [])
            heading = re.search(r'<header class="piece-heading">(.*?)</header>', page, re.S).group(1)
            self.assertNotIn('class="chips"', heading)
            self.assertIn('<h1>', heading)
            self.assertIn('<dt>Formato</dt>', page)
            self.assertIn('<dt>Plataforma</dt>', page)
            self.assertLess(page.index('id="galeria-documental"'), page.index('id="introduccion-original"'))
            self.assertLess(page.index('id="introduccion-original"'), page.index('id="descripcion"'))
            self.assertLess(page.index('href="#introduccion-original"'), page.index('href="#descripcion"'))
            self.assertIn('data-video-location="game_page"', page)
            self.assertIn('data-pcga-video="1"', page)
            self.assertIn('Abrir página de reproducción', page)
            self.assertIn('controls preload="none" playsinline', page)

    def test_no_empty_navigation(self):
        with tempfile.TemporaryDirectory() as d:
            game = dict(BLADE, video_intro=False, informacion_tecnica={}, requisitos_sistema="", preservacion={})
            docs = [doc for doc in DOCS if BLADE["url"] not in doc.get("juegos", [])]
            page = self.generate(Path(d), game, [], docs)
            for anchor in ('introduccion-original','requisitos-sistema','informacion-tecnica','preservacion-compatibilidad'):
                self.assertNotIn(f'href="#{anchor}"', page)
            self.assertNotIn('data-gallery-open', page)

    def test_sitemap_images_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            paths=["/"+BLADE["url"]+"img/001.jpg","/"+BLADE["url"]+"img/002.webp"]
            w.generate_sitemap([BLADE], [], [], out, w.DEFAULT_BASE_URL, {BLADE["url"]:paths})
            urls=ET.parse(out/"sitemap.xml").getroot()
            node=next(u for u in urls if u.find("{*}loc").text.endswith(BLADE["url"]))
            self.assertEqual([x.text for x in node.findall("{*}image/{*}loc")], [w.DEFAULT_BASE_URL+p for p in paths])

if __name__ == "__main__":
    unittest.main()
