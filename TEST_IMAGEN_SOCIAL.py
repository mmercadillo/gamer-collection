"""Regresiones de la imagen social corporativa y las imágenes específicas."""
import struct
import tempfile
import unittest
from pathlib import Path

import generar_web as w

ROOT = Path(__file__).parent
BANNER_URL = w.DEFAULT_BASE_URL + "/" + w.OG_IMAGE


class SocialImageTests(unittest.TestCase):
    def assert_corporate_image(self, html, url=BANNER_URL):
        self.assertIn(f'<meta property="og:image" content="{url}" />', html)
        self.assertIn(f'<meta name="twitter:image" content="{url}" />', html)
        self.assertIn('<meta property="og:image:type" content="image/png" />', html)
        self.assertIn(f'<meta property="og:image:width" content="{w.OG_IMAGE_WIDTH}" />', html)
        self.assertIn(f'<meta property="og:image:height" content="{w.OG_IMAGE_HEIGHT}" />', html)
        self.assertIn(f'<meta property="og:image:alt" content="{w.OG_IMAGE_ALT}" />', html)
        self.assertIn(f'<meta name="twitter:image:alt" content="{w.OG_IMAGE_ALT}" />', html)
        self.assertNotIn('no_disponible.png', html.split('</head>', 1)[0])

    def test_home_generation(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            w.generate_index(
                w.load_json(ROOT / "juegos.json"),
                w.load_properties(ROOT / "propiedades.json"),
                w.load_news(ROOT / "novedades.json"),
                out,
                w.DEFAULT_BASE_URL,
            )
            self.assert_corporate_image((out / "index.html").read_text(encoding="utf-8").split("</head>", 1)[0])

    def test_nested_pages_and_alternative_base_url(self):
        for canonical, prefix, expected in (
            (w.DEFAULT_BASE_URL + "/anos/1995/", "../../", BANNER_URL),
            (w.DEFAULT_BASE_URL + "/contacto.html", "", BANNER_URL),
            ("https://example.test/archivo/proyecto/", "../", "https://example.test/archivo/" + w.OG_IMAGE),
        ):
            with self.subTest(canonical=canonical):
                self.assert_corporate_image(w.head("Página", "Descripción", canonical, prefix), expected)

    def test_explicit_social_images_preserved(self):
        for path in ("juegos/loom-bigbox/img/001.jpg", w.SERVICES_IMAGE, "anuncio_with_bgc.png"):
            with self.subTest(path=path):
                image = w.abs_url(w.DEFAULT_BASE_URL, path)
                html = w.head("Ficha", "Descripción", w.DEFAULT_BASE_URL + "/", image=image, image_alt="Imagen específica")
                self.assertIn(f'<meta property="og:image" content="{image}" />', html)
                self.assertIn(f'<meta name="twitter:image" content="{image}" />', html)
                self.assertIn('<meta property="og:image:alt" content="Imagen específica" />', html)
                self.assertNotIn(w.OG_IMAGE, html)
                self.assertNotIn("og:image:width", html)

    def test_corporate_asset_and_external_output(self):
        asset = ROOT / w.OG_IMAGE
        with asset.open("rb") as f:
            self.assertEqual(f.read(8), b"\x89PNG\r\n\x1a\n")
            self.assertEqual(f.read(8), b"\x00\x00\x00\rIHDR")
            self.assertEqual(struct.unpack(">II", f.read(8)), (w.OG_IMAGE_WIDTH, w.OG_IMAGE_HEIGHT))
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            w.copy_support_files(ROOT, out)
            self.assertEqual((out / w.OG_IMAGE).read_bytes(), asset.read_bytes())
            self.assertTrue((out / "no_disponible.png").is_file())


if __name__ == "__main__":
    unittest.main()
