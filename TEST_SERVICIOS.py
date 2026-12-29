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
            self.assertIn(f'src="../{w.SERVICES_IMAGE}"', html)
            self.assertIn('width="941" height="1672"', html)
            self.assertIn(f'https://www.pcgamearchive.org/{w.SERVICES_IMAGE}', html)
            self.assertNotIn("Ediciones físicas incorporadas a PC Game Archive.", html)
    def test_request_form_and_cases(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            w.generate_services_page(out, w.DEFAULT_BASE_URL)
            html = (out / "servicios/index.html").read_text()
            self.assertIn('href="#contactar">Solicitar ayuda</a>', html)
            self.assertIn('data-services-form hidden', html)
            self.assertIn('data-services-draft hidden', html)
            self.assertIn('Preparar consulta por correo', html)
            self.assertIn('No se envían automáticamente', html)
            self.assertIn('data-services-copy', html)
            self.assertIn('No necesitas enviar soportes ni archivos', html)
            self.assertIn('maxlength="160" required', html)
            self.assertIn('maxlength="700" required', html)
            self.assertNotRegex(html, r'<form[^>]+(?:action|method)\s*=')
            for choice in ('copia', 'recuperacion', 'compatibilidad', 'portable'):
                self.assertIn(f'data-service-choice="{choice}"', html)
            for route in ('documentacion/preservacion/curse-of-enchantia-bigbox/',
                          'documentacion/guias/sam-max-hit-the-road-bigbox-dosbox-staging-portable/',
                          'documentacion/guias/blade-runner-jewelcase-scummvm-windows-10/'):
                self.assertIn('href="../' + route + '"', html)
                self.assertTrue((ROOT / route / 'index.html').is_file(), route)
            w.write_assets(out, GAMES)
            css = (out / "assets/css/styles.css").read_text()
            self.assertIn('.services-request-form[hidden],.services-draft[hidden]{display:none!important}', css)
            self.assertIn('.services-form-row{grid-template-columns:1fr}', css)
            self.assertIn('servicios_consulta_preparada', html)
            self.assertIn('servicios_consulta_copiada', html)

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
            tree=ET.parse(out/"sitemap.xml").getroot()
            service=next(node for node in tree.findall("{*}url") if node.find("{*}loc").text.endswith("/servicios/"))
            self.assertEqual(service.find("{*}image/{*}loc").text, f"https://www.pcgamearchive.org/{w.SERVICES_IMAGE}")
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
            self.assertIn(".services-hero-photo img{width:100%;height:auto;display:block", css)
            self.assertNotIn(".services-hero-photo img{max-height:300px", css)
            # La portada muestra una ventana móvil de las últimas novedades.
            # Comprobar la tarjeta de servicios con su entrada aislada evita que
            # la publicación de noticias posteriores rompa esta prueba.
            service_news = [n for n in w.load_news(ROOT / "novedades.json") if n.get("url") == "servicios/"]
            self.assertEqual(len(service_news), 1)
            w.generate_index(GAMES, w.load_properties(ROOT / "propiedades.json"), service_news, out, w.DEFAULT_BASE_URL)
            self.assertIn('data-news-url="servicios/"', (out / "index.html").read_text())

    def test_news_and_catalog_unchanged(self):
        self.assertGreaterEqual(len(GAMES), 1646)  # Base mínima del 18/12/2026; el catálogo sigue creciendo.
        self.assertIn("informacion_tecnica",GK3)
        news=json.loads((ROOT/"novedades.json").read_text())
        entry=next(n for n in news if n.get("url")=="servicios/")
        self.assertTrue(entry["destacado"])
        self.assertLessEqual(len(entry["descripcion"]),250)
        self.assertTrue((ROOT/"prompts/PROMPT_MAESTRO_RRSS_SERVICIOS_PCGA.md").is_file())

if __name__=="__main__":
    unittest.main()
