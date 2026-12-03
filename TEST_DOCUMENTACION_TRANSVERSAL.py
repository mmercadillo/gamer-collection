"""Regresión de los índices editoriales F19.7.3."""
import tempfile, unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin
import xml.etree.ElementTree as ET
import generar_web as w
ROOT=Path(__file__).parent
BASE='https://www.pcgamearchive.org/'
class Page(HTMLParser):
    def __init__(self,path):
        super().__init__(); self.links=[]; self.canonical=None; self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a': self.links.append(a.get('href',''))
        if tag=='link' and a.get('rel')=='canonical': self.canonical=a.get('href')
class TestTransversal(unittest.TestCase):
    def setUp(self): self.docs=w.load_documentation(ROOT/'documentacion.json')
    def test_partition(self):
        a,b=w.documentation_transversal_groups(self.docs)
        self.assertEqual(len(a['Windows 3.1']),2); self.assertEqual(len(a['Windows 95']),1)
        self.assertEqual(len(b['Estándares']),2); self.assertEqual(len(b['Infraestructura']),2)
        ids=[d['id'] for groups in (a,b) for items in groups.values() for d in items]
        self.assertCountEqual(ids,[d['id'] for d in self.docs if not d.get('juegos')])
    def test_fallback_and_future_platform(self):
        sample=dict(self.docs[0],id='future',categoria='tecnica',juegos=[],facetas={'tecnologias':['Windows 98']})
        unknown=dict(sample,id='unknown',facetas={})
        a,_=w.documentation_transversal_groups(self.docs+[sample,unknown]); self.assertIn(sample,a['Windows 98']); self.assertIn(unknown,a['Otros entornos y herramientas'])
    def test_pages(self):
        a,b=w.documentation_transversal_groups(self.docs)
        for route,groups in [(w.DOCUMENTATION_EXECUTION_ROUTE,a),(w.DOCUMENTATION_METHOD_ROUTE,b)]:
            p=Page(ROOT/route/'index.html'); self.assertEqual(p.canonical,BASE+route)
            links={urljoin(BASE+route,l) for l in p.links}
            self.assertTrue({BASE+d['url'] for items in groups.values() for d in items}<=links)
            self.assertIn('../'+route,Page(ROOT/'documentacion/index.html').links)
            ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
            urls=[e.text for e in ET.parse(ROOT/'sitemap.xml').findall('s:url/s:loc',ns)]
            self.assertEqual(urls.count(BASE+route),1)
    def test_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            w.generate_documentation_transversal([],Path(tmp),BASE)
            for route in [w.DOCUMENTATION_EXECUTION_ROUTE,w.DOCUMENTATION_METHOD_ROUTE]:
                self.assertIn('No hay documentos publicados',(Path(tmp)/route/'index.html').read_text())
if __name__=='__main__': unittest.main()
