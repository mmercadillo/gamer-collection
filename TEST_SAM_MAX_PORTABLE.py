"""Regresión de la publicación de preservación y compatibilidad de Sam & Max."""
import json
import re
import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent
BASE = 'https://www.pcgamearchive.org/'
SLUG = 'sam-max-hit-the-road-bigbox'
GAME = f'juegos/{SLUG}/'
PRES = f'documentacion/preservacion/{SLUG}/'
GUIDE = f'documentacion/guias/{SLUG}-dosbox-staging-portable/'

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.canonical = None
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a' and 'href' in a:
            self.links.append(a['href'])
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical = a.get('href')

class SamMaxPublication(unittest.TestCase):
    def test_metadata_and_news(self):
        docs = json.loads((ROOT/'documentacion.json').read_text(encoding='utf-8'))
        game = next(g for g in json.loads((ROOT/'juegos.json').read_text(encoding='utf-8')) if g['url'] == GAME)
        self.assertIn('requisitos_sistema', game)
        self.assertIn('informacion_tecnica', game)
        self.assertFalse(game['video_intro'])
        self.assertNotIn('pendiente', game['preservacion']['resumen'])
        relevant = [d for d in docs if GAME in d.get('juegos', [])]
        self.assertEqual({d['url'] for d in relevant}, {PRES, GUIDE})
        news = next(n for n in json.loads((ROOT/'novedades.json').read_text(encoding='utf-8')) if n['url'] == GUIDE)
        self.assertLessEqual(len(news['descripcion']), 250)
        self.assertEqual(news['fecha'], '2026-12-28')

    def test_audio_edition_distinction(self):
        game = next(g for g in json.loads((ROOT/'juegos.json').read_text(encoding='utf-8')) if g['url'] == GAME)
        tech = game['informacion_tecnica']
        features = {c['nombre']: c for c in tech['caracteristicas']}
        sources = {f['id']: f for f in tech['fuentes']}
        observed = features['Voces y diálogos en la edición de disquetes']
        comparison = features['Diferencia respecto a la edición CD-ROM (Talkie)']
        self.assertEqual(sources[observed['fuente']]['tipo'], 'prueba_laboratorio')
        self.assertEqual(sources[comparison['fuente']]['tipo'], 'fuente_externa')
        self.assertIn('voces digitalizadas', observed['valor'])
        self.assertIn('no una incidencia', observed['valor'])
        self.assertIn('no una prueba del CD-ROM', comparison['valor'])
        detail = (ROOT/GAME/'index.html').read_text(encoding='utf-8')
        guide = (ROOT/GUIDE/'index.html').read_text(encoding='utf-8')
        self.assertIn('id="fuente-tecnica-'+observed['fuente']+'"', detail)
        self.assertIn('id="fuente-tecnica-'+comparison['fuente']+'"', detail)
        self.assertIn('Voces y diferencias entre la edición en disquetes y la edición CD-ROM', guide)
        self.assertIn('https://retroarchives.fr/sam-max-hit-the-road/', guide)
        self.assertIn('https://www.mobygames.com/game/745/sam-max-hit-the-road/user-review/2681528/', guide)

    def test_routes_and_sitemap(self):
        for route in (GAME, PRES, GUIDE):
            page = Page(ROOT/route/'index.html')
            self.assertEqual(page.canonical, BASE+route)
        game_links = {urljoin(BASE+GAME, x) for x in Page(ROOT/GAME/'index.html').links}
        self.assertTrue({BASE+PRES, BASE+GUIDE} <= game_links)
        for route, other in [(PRES, GUIDE), (GUIDE, PRES)]:
            links = {urljoin(BASE+route, x) for x in Page(ROOT/route/'index.html').links}
            self.assertTrue({BASE+GAME, BASE+other} <= links)
        for route in ('documentacion/videojuegos/', 'documentacion/guias/'):
            self.assertIn(BASE+GUIDE, {urljoin(BASE+route, x) for x in Page(ROOT/route/'index.html').links})
        urls = [e.text for e in ET.parse(ROOT/'sitemap.xml').getroot().findall('{*}url/{*}loc')]
        self.assertEqual(urls.count(BASE+GUIDE), 1)
        self.assertEqual(urls.count(BASE+PRES), 1)

    def test_validated_launcher_transcription(self):
        source = (ROOT/f'documentacion/fuentes/guia-{SLUG}-dosbox-staging-portable.md').read_text(encoding='utf-8')
        bat = (ROOT/f'recursos/compatibilidad/{SLUG}/Arrancar.bat').read_text(encoding='ascii').strip()
        self.assertIn(bat, re.findall(r'```bat\n(.*?)\n```', source, re.S))
        blocks = re.findall(r'```ini\n(.*?)\n```', source, re.S)
        self.assertEqual(len(blocks), 2)
        for block in blocks:
            self.assertEqual(re.findall(r'SAMNMAX_DISCO_(\d\d)\.IMA', block), [f'{n:02d}' for n in range(1,8)])
        self.assertTrue(blocks[1].endswith('SAMNMAX.EXE\nexit'))
        self.assertIn('899/899 verificados; 0 discrepancias', source)
        self.assertNotIn('C:\\Users\\', source)

if __name__ == '__main__':
    unittest.main()
