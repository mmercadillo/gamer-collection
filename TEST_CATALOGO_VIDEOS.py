"""Orden, paginación, enlaces y SEO del catálogo audiovisual."""
import json
import re
import tempfile
import shutil
from unittest.mock import patch
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET
import generar_web as w

ROOT = Path(__file__).parent
GAMES = json.loads((ROOT / "juegos.json").read_text(encoding="utf-8"))
SAMPLE = next(g for g in GAMES if g.get("video_intro") is True)

def game(n, title, slug, **extra):
    return dict(SAMPLE, num=n, titulo=title, url=f"juegos/{slug}/", video_intro=True, **extra)

def cards(page):
    return re.findall(r'<article class="intro-list-card">.*?data-game-slug="([^"]+)"', page, re.S)

class VideoCatalogTests(unittest.TestCase):
    def test_order_and_filter(self):
        items = [game("000000","Zeta","zeta"), game("000003","Tercero","tercero"),
                 game("000000","Águila","aguila"), game("000010","Décimo","decimo"),
                 game("000001","Primero","primero"), game("000000","Loom","loom"),
                 game("000000","Loom","loom-two"),
                 dict(game("000002","Ausente","ausente"),video_intro=False),
                 dict(game("000002","Inválido","invalid"),url="externo/"),
                 game("000003","Duplicado","tercero")]
        result=w.published_video_games(items)
        self.assertEqual([x["url"].split("/")[1] for x in result],
                         ["primero","tercero","decimo","aguila","loom","loom-two","zeta"])

    def test_real_catalog(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            w.generate_videos(GAMES,out,w.DEFAULT_BASE_URL)
            page=(out/"videos/index.html").read_text(encoding="utf-8")
            selected=w.published_video_games(GAMES)
            self.assertEqual(cards(page),[x["url"].split("/")[1] for x in selected[:w.VIDEO_PAGE_SIZE]])
            self.assertNotIn('Ordenadas por número de ficha',page)
            self.assertIn(f'<strong>{len(selected)}</strong> <span>introducciones disponibles</span>',page)
            self.assertIn('class="stats-card video-stats-card"',page)
            self.assertTrue(all((out/"videos"/x["url"].split("/")[1]/"index.html").is_file() for x in selected))
            self.assertIn('preload="none"',page)

    def test_paginated_catalog_and_sitemaps(self):
        items=[game(f"{n:06}",f"Título {n}","video-"+str(n)) for n in range(1,53)]
        items.extend([game("000000","Zeta","zeta"),game("000000","Águila","aguila")])
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            w.generate_videos(list(reversed(items)),out,w.DEFAULT_BASE_URL)
            page1=(out/"videos/index.html").read_text(encoding="utf-8")
            page2=(out/"videos/pagina/2/index.html").read_text(encoding="utf-8")
            self.assertEqual(len(cards(page1)),48)
            self.assertIn('<strong>54</strong> <span>introducciones disponibles</span>',page2)
            self.assertIn('Mostrando 49–54 de 54',page2)
            self.assertEqual(cards(page2),["video-49","video-50","video-51","video-52","aguila","zeta"])
            self.assertIn('href="/videos/pagina/2/"',page1)
            self.assertIn('href="/videos/"',page2)
            self.assertIn('href="../../../videos/video-49/"',page2)
            self.assertIn('src="../../../videos/video-49.mp4"',page2)
            self.assertIn('href="../../../juegos/video-49/"',page2)
            self.assertIn('https://www.pcgamearchive.org/videos/pagina/2/',page2)
            w.generate_sitemap(items,[],[],out,w.DEFAULT_BASE_URL)
            urls=[e.text for e in ET.parse(out/"sitemap.xml").getroot().findall("{*}url/{*}loc")]
            self.assertIn(w.DEFAULT_BASE_URL+"/videos/pagina/2/",urls)
            video_urls=[e.text for e in ET.parse(out/"sitemap-videos.xml").getroot().findall("{*}url/{*}loc")]
            self.assertNotIn(w.DEFAULT_BASE_URL+"/videos/pagina/2/",video_urls)
            self.assertEqual(len(video_urls),len(items))
            # Al reducir el catálogo no se borran otros recursos ni vídeos.
            marker=out/"videos/pagina/2/resto.txt"
            marker.write_text("test",encoding="utf-8")
            mp4=out/"videos/video-49.mp4"
            mp4.write_bytes(b"resource")
            w.generate_videos(items[:1],out,w.DEFAULT_BASE_URL)
            self.assertFalse((out/"videos/pagina/2/index.html").exists())
            self.assertEqual(marker.read_text(), "test")
            self.assertEqual(mp4.read_bytes(),b"resource")

    def test_video_posters_exact_slug_fallback_and_seo(self):
        items = [game("000001","Edición 1","test-bigbox",video_intro_fecha="2026-12-01"),
                 game("000002","Edición 2","test-jewelcase",video_intro_fecha="2026-12-01")]
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            out=root/"out"
            source=root/"miniaturas-youtube"/"test-bigbox.png"
            source.parent.mkdir()
            shutil.copy2(ROOT/"miniaturas-youtube/dreamweb-bigbox.png", source)
            original=source.read_bytes()
            gallery={g["url"]: ["/"+g["url"]+"img/001.jpg"] for g in items}
            posters=w.prepare_video_posters(items,root,out)
            self.assertEqual(list(posters),[items[0]["url"]])
            poster=posters[items[0]["url"]]
            self.assertTrue((out/poster.lstrip("/")).is_file())
            self.assertEqual(source.read_bytes(),original)
            self.assertEqual(w.prepare_video_posters(items,root,out),posters)
            w.generate_videos(items,out,w.DEFAULT_BASE_URL,gallery,posters)
            w.generate_game_pages(items,[],out,root,w.DEFAULT_BASE_URL,gallery,posters)
            w.generate_sitemap(items,[],[],out,w.DEFAULT_BASE_URL,gallery,posters)
            catalog=(out/"videos/index.html").read_text(encoding="utf-8")
            self.assertIn(f'poster="{poster}"',catalog)
            fallback=gallery[items[1]["url"]][0]
            self.assertIn(f'poster="{fallback}"',catalog)
            for item,expected in zip(items,[poster,fallback]):
                slug=item["url"].strip("/").split("/")[-1]
                for route in [item["url"],f"videos/{slug}/"]:
                    html=(out/route/"index.html").read_text(encoding="utf-8")
                    self.assertIn(f'poster="{expected}"',html)
                    self.assertRegex(html,r'"thumbnailUrl"\s*:\s*"'+re.escape(w.abs_url(w.DEFAULT_BASE_URL,expected))+'"')
                self.assertIn(w.abs_url(w.DEFAULT_BASE_URL,expected),(out/"sitemap-videos.xml").read_text())
            # Sin Pillow sigue funcionando, copiando el original sin tocarlo.
            with patch.dict("sys.modules", {"PIL": None}):
                fallback_out=root/"out-no-pillow"
                png=w.prepare_video_posters(items,root,fallback_out)[items[0]["url"]]
                self.assertTrue(png.endswith(".png"))
                self.assertEqual((fallback_out/png.lstrip("/")).read_bytes(),original)

    def test_empty(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            w.generate_videos([],out,w.DEFAULT_BASE_URL)
            page=(out/"videos/index.html").read_text(encoding="utf-8")
            self.assertIn("Actualmente no hay introducciones publicadas",page)
            self.assertEqual(cards(page),[])
            self.assertNotIn('aria-label="Paginación de vídeos"',page)

if __name__=="__main__":
    unittest.main()
