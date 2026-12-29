"""Regresión de la guía técnica VirtualBox y sus registros de custodia."""
import json
import re
import unittest
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
import generar_web as web

ROOT = Path(__file__).parent
ID = 'tecnica-virtualbox-windows-95-98-xp'
ROUTE = 'documentacion/tecnica/windows-95-98-xp-virtualbox/'
BASE = 'https://www.pcgamearchive.org/'

class Guide(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.h1 = self.h2 = self.tables = 0
        self.images, self.hrefs, self.canonicals = [], [], []
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'h1': self.h1 += 1
        if tag == 'h2': self.h2 += 1
        if tag == 'table': self.tables += 1
        if tag == 'img' and 'doc-inline-image' in d.get('class', ''):
            self.images.append(d['src'])
        if tag == 'a': self.hrefs.append(d.get('href',''))
        if tag == 'link' and d.get('rel') == 'canonical': self.canonicals.append(d['href'])

class VirtualBoxGuide(unittest.TestCase):
    def test_metadata(self):
        docs = web.load_documentation(ROOT/'documentacion.json')
        d = next(d for d in docs if d['id'] == ID)
        self.assertEqual(d['url'], ROUTE)
        self.assertEqual(d['categoria'], 'tecnica')
        self.assertFalse(d['juegos'])
        self.assertTrue({'VirtualBox','Windows 95','Windows 98','Windows XP'} <= set(d['facetas']['tecnologias']))
        execution, _ = web.documentation_transversal_groups(docs)
        self.assertEqual(sum(x['id']==ID for rows in execution.values() for x in rows), 1)
    def test_page(self):
        p = ROOT/ROUTE/'index.html'
        g = Guide(p)
        self.assertEqual(g.h1, 1)
        self.assertGreaterEqual(g.h2, 13)
        self.assertGreaterEqual(g.tables, 5)
        self.assertEqual(g.canonicals, [BASE+ROUTE])
        self.assertEqual(len(g.images), 23)
        for src in g.images: self.assertTrue((p.parent/src).is_file(), src)
        # Los índices permanentes deben enlazar siempre la guía. La portada
        # documental muestra únicamente las cinco publicaciones más recientes.
        docs = web.load_documentation(ROOT/'documentacion.json')
        recent = sorted(docs, key=lambda d: (d['fecha'], d['titulo'].casefold(), d['id']), reverse=True)[:5]
        if any(d['id'] == ID for d in recent):
            self.assertTrue(any(ROUTE in h for h in Guide(ROOT/'documentacion/index.html').hrefs))
        for index in ['documentacion/tecnica/index.html','documentacion/ejecucion/index.html','novedades/index.html','index.html']:
            self.assertTrue(any(ROUTE in h for h in Guide(ROOT/index).hrefs), index)
    def test_news_and_sitemap(self):
        entries=json.loads((ROOT/'novedades.json').read_text(encoding='utf-8'))
        n=[e for e in entries if e.get('url')==ROUTE]
        self.assertEqual(len(n),1)
        self.assertLessEqual(len(n[0]['descripcion']),250)
        ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
        urls=[e.text for e in ET.parse(ROOT/'sitemap.xml').findall('s:url/s:loc',ns)]
        self.assertEqual(urls.count(BASE+ROUTE),1)
    def test_custody(self):
        cat=json.loads((ROOT/'entornos_base/catalogo.json').read_text(encoding='utf-8'))
        profiles=[e for e in cat['entornos'] if e['id'].startswith('PCGA-VBOX-')]
        self.assertEqual(len(profiles),4)
        for p in profiles:
            for ref in p['evidencias']: self.assertTrue((ROOT/ref).is_file())
            h=p.get('master',{}).get('sha256')
            if h: self.assertRegex(h,r'^[A-Fa-f0-9]{64}$')
        self.assertNotIn('sha256',next(e for e in profiles if e['id']=='PCGA-VBOX-WIN98SE-3D')['master'])
        self.assertNotIn('master',next(e for e in profiles if e['id']=='PCGA-VBOX-WINXP-SP3'))

if __name__ == '__main__': unittest.main()
