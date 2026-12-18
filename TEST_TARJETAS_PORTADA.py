"""Regresiones de las tarjetas compactas de portada."""
import json
import re
import tempfile
import unittest
from pathlib import Path
import generar_web as w

ROOT = Path(__file__).parent
GAMES = json.loads((ROOT / "juegos.json").read_text(encoding="utf-8"))

class HomeCardsTests(unittest.TestCase):
    def test_compact_title_and_genre_without_tags(self):
        game = GAMES[0]
        compact = w.card(game, compact=True)
        self.assertIn('class="game-card game-card-compact"', compact)
        self.assertIn(f'<strong>{w.h(game["titulo"])}</strong>', compact)
        self.assertIn('data-game-link', compact)
        self.assertIn('data-pcga-image-fallbacks', compact)
        self.assertIn(f'<small>{w.h(w.text(game.get("genero")))}</small>', compact)
        self.assertIn('Fecha de incorporación', w.card(game, meta='Fecha de incorporación', compact=True))
        self.assertNotIn('class="tagrow"', compact)
        normal = w.card(game, meta="Fecha de incorporación")
        self.assertIn('class="game-card"', normal)
        self.assertIn('<small', normal)
        self.assertIn('class="tagrow"', normal)
        self.assertIn('Fecha de incorporación', normal)

    def test_home_and_search_data(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            w.generate_index(GAMES, w.load_properties(ROOT/"propiedades.json"), w.load_news(ROOT/"novedades.json"), out, w.DEFAULT_BASE_URL)
            w.write_assets(out,GAMES)
            home=(out/"index.html").read_text(encoding="utf-8")
            cards=re.findall(r'<a class="game-card[^"]*"[^>]*>.*?</a>',home,re.S)
            self.assertGreaterEqual(len(cards),24)
            for card in cards:
                self.assertIn('game-card-compact',card)
                self.assertIn('<small>',card)
                self.assertNotIn('class="tagrow"',card)
            self.assertIn('data-catalog-list data-compact-cards',home)
            self.assertIn('class="recent-grid" data-compact-cards',home)
            self.assertIn('class="game-card-meta">Incorporado',home)
            self.assertIn('name="formato"',home)
            self.assertIn('name="serie"',home)
            index=(out/"assets/js/search-index.js").read_text(encoding="utf-8")
            for field in ('formato','genero','plataforma','serie'):
                self.assertIn('"'+field+'"',index)
            js=(out/"assets/js/catalogo.js").read_text(encoding="utf-8")
            self.assertIn("grid.hasAttribute('data-compact-cards')",js)
            self.assertIn("compactCards?'':",js)
            self.assertIn("const details=`<small>",js)
            self.assertIn('grid.insertAdjacentHTML',js)

if __name__=="__main__":
    unittest.main()
