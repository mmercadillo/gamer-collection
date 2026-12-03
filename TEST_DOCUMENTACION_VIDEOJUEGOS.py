"""Regresión del índice documental por edición física."""
import tempfile
import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin
import xml.etree.ElementTree as ET
import generar_web as w

ROOT = Path(__file__).resolve().parent
BASE = 'https://www.pcgamearchive.org/'
ROUTE = w.DOCUMENTATION_GAMES_ROUTE

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(); self.cards = {}; self.current = None; self.links = []; self.canonical = None
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'article' and 'doc-game-edition' in a.get('class', '').split():
            self.current = a['data-edition']; assert self.current not in self.cards
            self.cards[self.current] = {'links': [], 'images': []}
        if tag == 'a' and 'href' in a:
            self.links.append(a['href'])
            if self.current: self.cards[self.current]['links'].append(urljoin(BASE+ROUTE, a['href']))
        if tag == 'img' and self.current: self.cards[self.current]['images'].append(a['src'])
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical = a['href']
    def handle_endtag(self, tag):
        if tag == 'article': self.current = None

class TestIndex(unittest.TestCase):
    def setUp(self):
        self.docs = w.load_documentation(ROOT/'documentacion.json')
        self.games = w.load_json(ROOT/'juegos.json')
        self.index = w.build_documentation_game_index(self.docs)
    def verify(self, path, index):
        p = Page(path)
        self.assertEqual(p.canonical, BASE+ROUTE)
        self.assertEqual(set(p.cards), set(index))
        games = {g['url']: g for g in self.games}
        for url, card in p.cards.items():
            self.assertIn(BASE+url, card['links'])
            self.assertEqual({x for x in card['links'] if x.startswith(BASE+'documentacion/')}, {BASE+d['url'] for d in index[url]})
            self.assertEqual(len(card['images']), 1)
            self.assertIn(card['images'][0], w.image_candidates(games[url]))
    def test_published(self):
        self.verify(ROOT/ROUTE/'index.html', self.index)
        self.assertIn('../'+ROUTE, Page(ROOT/'documentacion/index.html').links)
        ns = {'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
        urls = [e.text for e in ET.parse(ROOT/'sitemap.xml').findall('s:url/s:loc', ns)]
        self.assertEqual(urls.count(BASE+ROUTE), 1)
    def test_multi_edition_and_same_title(self):
        with tempfile.TemporaryDirectory() as tmp:
            # Una referencia puede vincularse a dos ediciones del mismo título.
            urls = list(self.index)[:2]
            games = [dict(g, titulo='Mismo título') if g['url'] in urls else g for g in self.games]
            sample = dict(self.docs[0], id='test-multi', url='documentacion/tecnica/test-multi/', juegos=urls)
            docs = self.docs + [sample]
            w.generate_documentation_games(docs, games, Path(tmp), BASE)
            self.verify(Path(tmp)/ROUTE/'index.html', w.build_documentation_game_index(docs))
    def test_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            w.generate_documentation_games([], self.games, Path(tmp), BASE)
            self.assertFalse(Page(Path(tmp)/ROUTE/'index.html').cards)

if __name__ == '__main__': unittest.main(verbosity=2)
