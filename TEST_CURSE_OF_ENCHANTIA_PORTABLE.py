"""Regresión de preservación, guía y publicación de Curse of Enchantia."""
import json
from pathlib import Path
from html.parser import HTMLParser
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent
SLUG = 'curse-of-enchantia-bigbox'
GAME = f'juegos/{SLUG}/'
PRES = f'documentacion/preservacion/{SLUG}/'
GUIDE = f'documentacion/guias/{SLUG}-dosbox-staging-portable/'
SITE = 'https://www.pcgamearchive.org/'

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.images, self.canonicals = [], [], []
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'a': self.links.append(d.get('href', ''))
        if tag == 'img' and 'doc-inline-image' in d.get('class', ''): self.images.append(d['src'])
        if tag == 'link' and d.get('rel') == 'canonical': self.canonicals.append(d['href'])

class CurseOfEnchantiaPortable(unittest.TestCase):
    def test_metadata(self):
        docs = json.loads((ROOT/'documentacion.json').read_text(encoding='utf-8'))
        relevant = [d for d in docs if GAME in d.get('juegos', [])]
        self.assertEqual({d['url'] for d in relevant}, {PRES, GUIDE})
        self.assertEqual(len(relevant), 2)
        game = next(g for g in json.loads((ROOT/'juegos.json').read_text(encoding='utf-8')) if g['url'] == GAME)
        self.assertIn('referencia externa', game['preservacion']['resumen'])
        self.assertIn('disco 02 parcial', game['preservacion']['resumen'])
        self.assertIn('VGA/MCGA (256 colour)', game['requisitos_sistema'])
        self.assertNotIn('informacion_tecnica', game)
    def test_publication(self):
        p = Page(ROOT/GAME/'index.html')
        for route in [PRES, GUIDE]:
            self.assertTrue(any(route in link for link in p.links))
            path = ROOT/route/'index.html'
            page = Page(path)
            self.assertEqual(page.canonicals, [SITE+route])
            self.assertTrue(any(GAME in link for link in page.links))
            self.assertEqual(len(page.images), 2)
            for image in page.images:
                self.assertTrue((path.parent/image).is_file(), image)
            self.assertTrue(any(route in link for link in Page(ROOT/'documentacion/videojuegos/index.html').links))
        ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        urls = [e.text for e in ET.parse(ROOT/'sitemap.xml').findall('s:url/s:loc', ns)]
        for route in [GAME, PRES, GUIDE]: self.assertEqual(urls.count(SITE+route), 1)
    def test_news_and_launcher(self):
        news = json.loads((ROOT/'novedades.json').read_text(encoding='utf-8'))
        n = [e for e in news if e.get('url') == GUIDE]
        self.assertEqual(len(n), 1)
        self.assertLessEqual(len(n[0]['descripcion']), 250)
        self.assertTrue(any(GUIDE in link for link in Page(ROOT/'novedades/index.html').links))
        guide = (ROOT/f'documentacion/fuentes/guia-{SLUG}-dosbox-staging-portable.md').read_text(encoding='utf-8')
        launcher = (ROOT/f'recursos/compatibilidad/{SLUG}/Arrancar.bat').read_text(encoding='utf-8').strip()
        self.assertIn(f'```bat\n{launcher}\n```', guide)
        self.assertIn('Windows 10 Pro 22H2 x64, compilación 19045', guide)
        self.assertIn('90BB5B4EDF1385EB432D60AD7F9BBC59D79C8CCF74F3669EE592C06702ACBBFF', guide)

if __name__ == '__main__': unittest.main()
