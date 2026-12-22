"""Regresión de publicación del artículo y guía de PCGA Game Launcher."""
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
import xml.etree.ElementTree as ET
import generar_web as web

ROOT = Path(__file__).resolve().parent
BASE = 'https://www.pcgamearchive.org/'
ARTICLE = 'novedades/pcga-game-launcher/'
GUIDE = 'documentacion/tecnica/pcga-game-launcher-virtualbox/'
GAMES = (
    'juegos/blade-runner-jewelcase/',
    'juegos/gabriel-knight-3-blood-of-the-sacred-blood-of-the-damned-bigbox/',
)
SHA = '9A644FDA6000DA40F1C7E9506E1C84C17186BE8816A9C22E347AE89487042313'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.images, self.canonicals, self.h1 = [], [], [], 0
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a' and 'href' in a:
            self.links.append(a['href'])
        if tag == 'img' and 'src' in a:
            self.images.append(a['src'])
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonicals.append(a['href'])
        if tag == 'h1':
            self.h1 += 1


class LauncherPublication(unittest.TestCase):
    def test_metadata(self):
        docs = web.load_documentation(ROOT / 'documentacion.json')
        guide = next(d for d in docs if d['url'] == GUIDE)
        self.assertEqual(guide['categoria'], 'tecnica')
        self.assertFalse(guide['juegos'])
        self.assertIn('tecnica-virtualbox-windows-95-98-xp', guide['referencias_documentales'])
        news = json.loads((ROOT / 'novedades.json').read_text(encoding='utf-8'))
        for route in [ARTICLE, GUIDE]:
            records = [n for n in news if n.get('url') == route]
            self.assertEqual(len(records), 1)
            self.assertLessEqual(len(records[0]['descripcion']), 250)
        article = next(n for n in news if n['url'] == ARTICLE)
        self.assertTrue(article['destacado'])
        self.assertFalse(article.get('imagen'))

    def test_links_and_canonical(self):
        for route in [ARTICLE, GUIDE]:
            page = Page(ROOT / route / 'index.html')
            self.assertEqual(page.h1, 1)
            self.assertEqual(page.canonicals, [BASE + route])
            links = {urljoin(BASE + route, link) for link in page.links}
            self.assertTrue({BASE + game for game in GAMES} <= links)
            self.assertIn(BASE + (GUIDE if route == ARTICLE else ARTICLE), links)
            for url in links:
                if not url.startswith(BASE):
                    continue
                path = urlsplit(url).path.lstrip('/')
                relative = ROOT / path
                if relative.is_dir():
                    relative /= 'index.html'
                self.assertTrue(relative.is_file(), url)
        for route in ('index.html', 'novedades/index.html'):
            page = Page(ROOT / route)
            self.assertTrue(any(ARTICLE in href for href in page.links))
            self.assertTrue(any(GUIDE in href for href in page.links))
        for route in ('documentacion/index.html', 'documentacion/tecnica/index.html',
                      'documentacion/ejecucion/index.html'):
            self.assertTrue(any(GUIDE in href for href in Page(ROOT / route).links), route)

    def test_gallery_and_hash(self):
        page = Page(ROOT / ARTICLE / 'index.html')
        screenshots = [src for src in page.images if 'contenido/novedades/pcga-game-launcher/img/' in src]
        self.assertFalse(screenshots)
        self.assertNotIn('Galería fotográfica', (ROOT / ARTICLE / 'index.html').read_text(encoding='utf-8'))
        guide = (ROOT / 'documentacion/fuentes/tecnica-pcga-game-launcher-virtualbox.md').read_text(encoding='utf-8')
        cfg = json.loads(re.search(r'```json\n(.*?)\n```', guide, re.S)[1])
        self.assertEqual(cfg['ovaSha256'], SHA)
        self.assertEqual(cfg['ovaBytes'], 1626071040)
        self.assertEqual(cfg['vmName'], 'blade-runner-jewelcase-vbox')
        self.assertEqual(len(cfg['discs']), 4)
        self.assertFalse(any((ROOT / 'contenido/novedades/pcga-game-launcher').rglob('*.ova')))

    def test_sitemap_and_search(self):
        ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        urls = [e.text for e in ET.parse(ROOT / 'sitemap.xml').findall('s:url/s:loc', ns)]
        for route in (ARTICLE, GUIDE):
            self.assertEqual(urls.count(BASE + route), 1)
        self.assertIn(GUIDE, (ROOT / 'assets/js/documentacion-global.js').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
