#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador estático SEO/SEM para PC Game Archive.

Lee juegos.json como fuente maestra, propiedades.json como configuración global, novedades.json como registro editorial y documentacion.json como índice documental, y genera una web estática indexable:
  - index.html
  - bigbox.html (compatibilidad/redirección)
  - series.html
  - contacto.html
  - vender-videojuegos-pc-antiguos/index.html
  - proyecto/index.html
  - documentacion/index.html
  - robots.txt
  - sitemap.xml
  - assets/css/styles.css
  - assets/js/catalogo.js
  - assets/js/search-index.js
  - índices y páginas de desarrolladores, distribuidores, géneros, plataformas y formatos
  - taxonomías editoriales por año, mercado, idioma, soporte y tipo de edición cuando existe cobertura suficiente
  - catálogo HTML paginado y rastreable en /catalogo/
  - selección de las incorporaciones más recientes en /incorporaciones/ cuando existen fechas documentadas
  - procedencia pública del ejemplar (tipo, nombre/alias autorizado y RRSS) en las fichas cuando está documentada
  - una página HTML por juego en la ruta definida por juego["url"]

Uso recomendado:
  python generar_web.py

Uso alternativo generando en otra carpeta:
  python generar_web.py --catalogo juegos.json --propiedades propiedades.json --novedades novedades.json --documentacion documentacion.json --out dist
  python generar_web.py --base-url https://www.pcgamearchive.org

Notas:
  - Por defecto genera in-place, en el directorio actual.
  - No modifica juegos.json.
  - No copia ni sobrescribe imágenes, carpetas img ni otros assets documentales de los juegos.
  - Solo sobrescribe ficheros generados: HTML, sitemap.xml, robots.txt, assets/css/styles.css, assets/js/catalogo.js, assets/js/search-index.js, directorios de taxonomías e informe_generacion_seo.md.
  - Buscador global por metadatos del catálogo, combinado con filtros de formato, serie, género y plataforma.
  - Los enlaces internos usan siempre URLs canónicas limpias, sin `index.html`.
  - El scroll infinito de la portada se complementa con paginación HTML estática para rastreo.
  - Las fotografías existentes en /juegos/<slug>/img/ se incorporan automáticamente al sitemap mediante la extensión de imágenes de Google.
  - Las fichas generan alt/captions descriptivos, ImageObject/primaryImageOfPage y prioridad alta para la imagen principal sin renombrar los originales.
  - Para probar localmente las URLs limpias se recomienda servir el directorio por HTTP (por ejemplo, `python -m http.server`).
  - En detalle de juego, la imagen principal se muestra completa sin recorte y los botones tienen separación respecto a las series/chips.
"""

from __future__ import annotations

import argparse
import shutil
import datetime as dt
import hashlib
import html
import json
import math
import os
import re
import shutil
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import quote, urljoin

SITE_NAME = "PC Game Archive"
CONTACT_EMAIL = "contacto@pcgamearchive.org"
CONTACT_SOCIAL = {
    "instagram": "https://www.instagram.com/pc_game_archive/",
    "threads": "https://www.threads.com/@pc_game_archive",
}
SERVICES_ROUTE = "servicios/"
SERVICES_IMAGE = "anuncio_servicios_pcga.webp"
SITE_MISSION = "Preservamos los videojuegos, sus entornos tecnológicos y el conocimiento necesario para volver a disfrutarlos."
DEFAULT_BASE_URL = "https://www.pcgamearchive.org"
GA_ID = "G-SQN0WTMVP3"
# Identidad social del archivo; independiente del placeholder visual de fichas.
OG_IMAGE = "banner_youtube_2560x1440.png"
OG_IMAGE_WIDTH = 2560
OG_IMAGE_HEIGHT = 1440
OG_IMAGE_ALT = "PC Game Archive · Preservando la historia física del videojuego de PC"
PENDING_NUM = "000000"
CATALOG_PAGE_SIZE = 24
VIDEO_PAGE_SIZE = 48
RECENT_INCORPORATIONS_LIMIT = 6
LATEST_INCORPORATIONS_LIMIT = 24
IMAGE_EXTENSIONS = ("jpg", "jpeg", "png", "webp", "JPG", "JPEG", "PNG", "WEBP")

SEO_LANDING_PAGES = [
    {"filename":"videojuegos-clasicos-pc.html","label":"PC clásico","title":"Videojuegos clásicos de PC · MS-DOS, Windows y Big Box","h1":"Videojuegos clásicos de PC","description":"Archivo documental de videojuegos clásicos de PC: MS-DOS, Windows 95/98, Big Box, CD-ROM, disquetes y ediciones físicas históricas.","lead":"PC Game Archive documenta videojuegos clásicos de PC en formato físico, con especial atención a cajas grandes, CD-ROM, disquetes, manuales, ediciones españolas y compatibilidad histórica con MS-DOS y Windows.","filter":{}},
    {"filename":"juegos-pc-big-box.html","label":"Big Box PC","title":"Juegos PC Big Box · Colección y archivo de cajas grandes","h1":"Juegos PC Big Box","description":"Catálogo de juegos de PC en formato Big Box: cajas grandes, manuales, disquetes, CD-ROM y ediciones físicas clásicas de los años 80, 90 y 2000.","lead":"Selección de ediciones Big Box de PC documentadas como piezas físicas: caja exterior, soporte original, manuales, material promocional y contexto histórico.","filter":{"formato":"Big Box"}},
    {"filename":"juegos-msdos.html","label":"MS-DOS","title":"Juegos MS-DOS de PC · Archivo físico y preservación","h1":"Juegos MS-DOS de PC","description":"Archivo de juegos MS-DOS en formato físico para PC: aventuras gráficas, estrategia, rol, simuladores, disquetes, CD-ROM y ediciones españolas.","lead":"Recorrido por juegos de PC para MS-DOS documentados desde su edición física original, incluyendo soporte, género, distribuidoras y contexto de preservación.","filter":{"plataforma":"MsDos"}},
    {"filename":"juegos-windows-95-98.html","label":"Windows 95/98","title":"Juegos Windows 95 y Windows 98 · PC clásico en CD-ROM","h1":"Juegos Windows 95 y Windows 98","description":"Catálogo de juegos clásicos de PC para Windows 95 y Windows 98: CD-ROM, Big Box, ediciones españolas, aventuras, estrategia, rol y simulación.","lead":"Documentación de juegos para Windows 95 y Windows 98, una etapa central del CD-ROM, la aceleración 3D, las localizaciones al castellano y el auge de las grandes cajas de PC.","filter":{"plataforma_any":["Win95","Win98"]}},
    {"filename":"ediciones-espanolas-pc.html","label":"Ediciones españolas","title":"Ediciones españolas de juegos de PC · Archivo documental","h1":"Ediciones españolas de juegos de PC","description":"Documentación de ediciones españolas y europeas de videojuegos clásicos de PC: cajas, manuales en castellano, distribuidoras, localizaciones y material físico.","lead":"PC Game Archive presta especial atención a las ediciones españolas y europeas: localización, distribuidoras, manuales en castellano, variantes físicas y materiales incluidos.","filter":{"text_terms":["españ","castellano","erbe","proein","dinamic","fx interactive","dro soft","virgin interactive españa","havas interactive españa"]}},
    {"filename":"aventuras-graficas-pc.html","label":"Aventuras gráficas","title":"Aventuras gráficas clásicas de PC · Point and click y MS-DOS","h1":"Aventuras gráficas clásicas de PC","description":"Catálogo de aventuras gráficas clásicas de PC: point and click, LucasArts, Sierra, MS-DOS, Windows, Big Box y ediciones físicas en castellano.","lead":"Selección de aventuras gráficas y point and click documentadas en formato físico, desde MS-DOS hasta Windows 95/98, con especial atención a ediciones Big Box y material impreso.","filter":{"genero_terms":["aventura gráfica","point and click"]}},

]

# Contenido editorial específico de las landings principales. Se mantiene separado de
# los filtros para poder evolucionar el texto sin alterar la lógica del catálogo.
LANDING_EDITORIAL = {
    "videojuegos-clasicos-pc.html": {
        "eyebrow": "Archivo de PC clásico",
        "intro_title": "Un archivo centrado en la edición física",
        "paragraphs": [
            "El videojuego clásico de PC no se conserva solo como software. Cada edición física documenta una forma concreta de publicar, distribuir y utilizar un juego: cajas, manuales, soportes ópticos o magnéticos, requisitos de sistema, material promocional y variantes de mercado.",
            "Esta selección reúne el núcleo histórico del archivo y permite recorrer distintas generaciones del PC, desde MS-DOS y Windows 3.x hasta Windows 95/98 y sistemas posteriores, manteniendo el foco en la pieza física y en la información asociada a cada edición."
        ],
        "secondary_title": "Cómo recorrer esta colección",
        "secondary_paragraphs": [
            "Puedes explorar el archivo por formato, plataforma, género, desarrollador o distribuidor. Las relaciones entre fichas permiten pasar de un juego concreto a otras ediciones que comparten contexto técnico o editorial.",
            "El catálogo se amplía de forma continua. Cuando se incorpora una nueva edición, esta página y sus relaciones se actualizan automáticamente a partir de los datos documentados en el archivo."
        ],
        "explore_taxonomies": ["formatos", "plataformas", "generos", "desarrolladores"]
    },
    "juegos-pc-big-box.html": {
        "eyebrow": "Formato físico · Big Box",
        "intro_title": "La gran caja como parte de la historia del PC",
        "paragraphs": [
            "Las ediciones Big Box fueron uno de los formatos más reconocibles del videojuego de PC. Su tamaño permitía reunir no solo el soporte del juego, sino también manuales extensos, mapas, referencias rápidas, catálogos, tarjetas de registro y otros materiales que hoy ayudan a reconstruir cómo se comercializaba y utilizaba el software.",
            "PC Game Archive documenta estas ediciones como conjuntos físicos. La caja, el contenido y las variantes de distribución forman parte de la ficha, porque dos publicaciones del mismo juego pueden ser documentalmente distintas aunque ejecuten el mismo software."
        ],
        "secondary_title": "Qué buscamos preservar en una Big Box",
        "secondary_paragraphs": [
            "La conservación no se limita al disco o al CD-ROM: también interesa identificar manuales, inserts, mapas, guías, referencias de distribuidor y cualquier elemento original que permita describir la edición con precisión.",
            "Desde esta página puedes comparar Big Box de distintas plataformas, géneros, desarrolladores y distribuidores y acceder a las fotografías y datos disponibles de cada ejemplar."
        ],
        "explore_taxonomies": ["plataformas", "generos", "desarrolladores", "distribuidores"]
    },
    "juegos-msdos.html": {
        "eyebrow": "Plataforma · MS-DOS",
        "intro_title": "El PC antes de la estandarización de Windows",
        "paragraphs": [
            "MS-DOS concentra una parte esencial de la historia del videojuego para compatibles IBM PC. En sus ediciones físicas conviven disquetes, CD-ROM, manuales técnicos, tablas de referencia y requisitos de hardware que reflejan una época en la que instalar y configurar un juego podía formar parte de la propia experiencia.",
            "El archivo reúne ediciones identificadas como compatibles con MS-DOS y las conecta con sus géneros, desarrolladores, distribuidores y formatos físicos. Esto permite estudiar no solo los títulos, sino también cómo fueron publicados y adaptados a diferentes mercados."
        ],
        "secondary_title": "Disquetes, CD-ROM y documentación técnica",
        "secondary_paragraphs": [
            "Las fichas pueden recoger el soporte original, el contenido de la caja y datos de compatibilidad cuando están documentados. Esa información resulta especialmente valiosa en software de MS-DOS, donde versiones, memoria disponible, tarjetas de sonido o métodos de instalación podían condicionar el funcionamiento.",
            "La colección incluye desde aventuras y juegos de rol hasta estrategia, simulación y acción, ofreciendo un recorrido transversal por varias etapas del PC clásico."
        ],
        "explore_taxonomies": ["generos", "desarrolladores", "distribuidores", "formatos"]
    },
    "juegos-windows-95-98.html": {
        "eyebrow": "Plataforma · Windows 95/98",
        "intro_title": "La consolidación del PC multimedia",
        "paragraphs": [
            "Windows 95 y Windows 98 marcaron una etapa de transición decisiva para el videojuego de PC. El CD-ROM se generalizó, crecieron las instalaciones en disco duro, la aceleración 3D ganó protagonismo y las ediciones físicas comenzaron a combinar grandes cajas con formatos más compactos.",
            "Esta página reúne las ediciones del archivo compatibles con Windows 95 o Windows 98 y permite relacionarlas con sus desarrolladores, distribuidores, géneros y formatos. Una misma obra puede aparecer en más de una plataforma o edición, y el catálogo conserva esas diferencias cuando están documentadas."
        ],
        "secondary_title": "Una época de cambios en la edición física",
        "secondary_paragraphs": [
            "Durante estos años convivieron Big Box, cajas de CD, manuales impresos de distinto tamaño y numerosas reediciones. Esa variedad hace especialmente útil documentar cada publicación como una edición concreta y no únicamente como un título de software.",
            "Las fichas del archivo permiten recorrer esa evolución desde el punto de vista físico y editorial, además de consultar los datos técnicos disponibles de cada juego."
        ],
        "explore_taxonomies": ["generos", "desarrolladores", "distribuidores", "formatos"]
    },
    "ediciones-espanolas-pc.html": {
        "eyebrow": "Mercado español · Archivo documental",
        "intro_title": "Documentar cómo llegaron los juegos de PC a España",
        "paragraphs": [
            "Las ediciones distribuidas en España son especialmente útiles para reconstruir la historia local del PC: traducciones y manuales en castellano, cambios de carátula, referencias comerciales, sellos de distribuidor, reediciones económicas y materiales creados específicamente para nuestro mercado.",
            "PC Game Archive intenta conservar esas diferencias editoriales porque una edición española puede aportar información que no aparece en la publicación internacional del mismo juego. La distribuidora, el idioma, el contenido físico y las referencias impresas forman parte de esa identidad documental."
        ],
        "secondary_title": "Una clasificación que seguirá ganando precisión",
        "secondary_paragraphs": [
            "La selección actual se construye a partir de los datos disponibles en las fichas —referencias a idioma, distribución y edición—. A medida que el catálogo incorpore campos más específicos de mercado e idioma, esta agrupación podrá afinarse todavía más.",
            "Mientras tanto, esta página funciona como punto de entrada a las ediciones con señales documentales vinculadas al mercado español y a los principales distribuidores representados en el archivo."
        ],
        "explore_taxonomies": ["distribuidores", "desarrolladores", "generos", "plataformas"]
    },
    "aventuras-graficas-pc.html": {
        "eyebrow": "Género · Aventura gráfica",
        "intro_title": "La aventura gráfica como patrimonio del PC",
        "paragraphs": [
            "La aventura gráfica está estrechamente ligada a varias generaciones del PC doméstico. Desde interfaces basadas en verbos hasta el point and click y las aventuras en 3D, el género dejó algunas de las ediciones físicas más reconocibles por sus ilustraciones, manuales, pistas, mapas y materiales narrativos.",
            "Esta selección reúne las fichas catalogadas como aventura gráfica o point and click y permite recorrerlas por plataforma, desarrollador, distribuidor y formato. El objetivo es conservar tanto el juego como el contexto editorial de cada publicación."
        ],
        "secondary_title": "Más allá del título del juego",
        "secondary_paragraphs": [
            "En este género, la edición física suele aportar elementos que amplían la experiencia: documentación de ambientación, manuales integrados en la ficción, guías de referencia o presentaciones especialmente cuidadas. Registrar esos componentes ayuda a diferenciar reediciones y variantes.",
            "El archivo conecta las aventuras de MS-DOS y Windows con las compañías y formatos presentes en la colección para facilitar una exploración histórica más amplia."
        ],
        "explore_taxonomies": ["desarrolladores", "distribuidores", "plataformas", "formatos"]
    }
}

TAXONOMIES = {
    "desarrolladores": {
        "field": "desarrollador",
        "singular": "desarrollador",
        "label": "Desarrolladores",
        "eyebrow": "Desarrollo",
        "min_count": 3,
        "min_documented": 0,
    },
    "distribuidores": {
        "field": "distribuidor",
        "singular": "distribuidor",
        "label": "Distribuidores",
        "eyebrow": "Distribución",
        "min_count": 3,
        "min_documented": 0,
    },
    "generos": {
        "field": "genero",
        "singular": "género",
        "label": "Géneros",
        "eyebrow": "Género",
        "min_count": 3,
        "min_documented": 0,
    },
    "plataformas": {
        "field": "plataforma",
        "singular": "plataforma",
        "label": "Plataformas",
        "eyebrow": "Plataforma",
        "min_count": 3,
        "min_documented": 0,
    },
    "formatos": {
        "field": "formato",
        "singular": "formato",
        "label": "Formatos",
        "eyebrow": "Formato físico",
        "min_count": 3,
        "min_documented": 0,
    },
    # Fase 10D: nuevas taxonomías editoriales. Además del mínimo por entidad,
    # exigen una masa crítica absoluta de fichas documentadas. Un umbral absoluto
    # evita que un hub ya publicado desaparezca al crecer el catálogo con campos vacíos.
    "anos": {
        "field": "anio",
        "singular": "año",
        "label": "Años",
        "eyebrow": "Año de la edición",
        "min_count": 3,
        "min_documented": 150,
    },
    "mercados": {
        "field": "mercado",
        "singular": "mercado",
        "label": "Mercados",
        "eyebrow": "Mercado editorial",
        "min_count": 3,
        "min_documented": 150,
    },
    "idiomas": {
        "field": "idioma",
        "singular": "idioma",
        "label": "Idiomas",
        "eyebrow": "Idioma de la edición",
        "min_count": 3,
        "min_documented": 150,
    },
    "soportes": {
        "field": "soporte",
        "singular": "soporte",
        "label": "Soportes",
        "eyebrow": "Soporte de distribución",
        "min_count": 3,
        "min_documented": 150,
    },
    "tipos-edicion": {
        "field": "tipo_edicion",
        "singular": "tipo de edición",
        "label": "Tipos de edición",
        "eyebrow": "Clasificación editorial",
        "min_count": 3,
        "min_documented": 150,
    },
}

# Reutiliza landings editoriales existentes cuando ya cubren claramente la misma intención.
# Así evitamos crear una segunda URL SEO para Big Box, MS-DOS, Windows 95/98 o aventura gráfica.
NAV_PUBLISHED_TAXONOMIES: set[str] = set()
HAS_INCORPORATIONS = False

TAXONOMY_ROUTE_OVERRIDES = {
    ("formatos", "big box"): "juegos-pc-big-box.html",
    ("plataformas", "msdos"): "juegos-msdos.html",
    ("plataformas", "win95"): "juegos-windows-95-98.html",
    ("plataformas", "win98"): "juegos-windows-95-98.html",
    ("generos", "aventura grafica"): "aventuras-graficas-pc.html",
    ("generos", "point and click"): "aventuras-graficas-pc.html",
    # Mercado España reutiliza la landing editorial histórica para evitar dos
    # URLs compitiendo por la misma intención de búsqueda.
    ("mercados", "espana"): "ediciones-espanolas-pc.html",
}

ROOT_PAGES = {
    "index.html",
    "bigbox.html",
    "series.html",
    "contacto.html",
    *(p["filename"] for p in SEO_LANDING_PAGES),
    "sitemap.xml",
    "robots.txt",
}


def load_json(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("juegos"), list):
        return data["juegos"]
    raise ValueError("El catálogo debe ser una lista JSON o un objeto con propiedad 'juegos'.")


def load_properties(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(f"No se encuentra el fichero de propiedades globales: {path}")
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("propiedades.json debe contener un objeto JSON.")
    if not str(data.get("ultima_actualizacion", "")).strip():
        raise ValueError("Falta la propiedad obligatoria 'ultima_actualizacion' en propiedades.json.")
    return data


def load_news(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        raise FileNotFoundError(f"No se encuentra el fichero de novedades: {path}")
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("novedades.json debe contener una lista JSON.")

    news: list[dict[str, Any]] = []
    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"La novedad #{index} debe ser un objeto JSON.")
        raw_date = str(item.get("fecha", "")).strip()
        title = str(item.get("titulo", "")).strip()
        if not raw_date:
            raise ValueError(f"Falta el campo obligatorio 'fecha' en la novedad #{index}.")
        if not title:
            raise ValueError(f"Falta el campo obligatorio 'titulo' en la novedad #{index}.")
        try:
            parsed = dt.date.fromisoformat(raw_date)
        except ValueError as exc:
            raise ValueError(
                f"El campo 'fecha' de la novedad #{index} debe usar el formato ISO YYYY-MM-DD "
                f"(valor recibido: {raw_date!r})."
            ) from exc

        featured = item.get("destacado", False)
        if not isinstance(featured, bool):
            raise ValueError(f"La novedad #{index}: 'destacado' debe ser booleano.")
        # F18: "contenido" admite un identificador de carpeta autocontenida.
        # También se toleran las rutas antiguas para preservar compatibilidad.
        content = item.get("contenido", "")
        if not isinstance(content, str):
            raise ValueError(f"La novedad #{index}: 'contenido' debe ser una cadena.")
        is_bundle = bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", content))
        is_legacy_content = bool(re.fullmatch(r"contenidos/novedades/[a-zA-Z0-9_./-]+\.md", content)) and ".." not in Path(content).parts
        if content and not (is_bundle or is_legacy_content):
            raise ValueError(f"La novedad #{index}: identificador 'contenido' no válido.")
        images = item.get("imagen", [])
        if not isinstance(images, list) or any(not isinstance(img, str) for img in images):
            raise ValueError(f"La novedad #{index}: 'imagen' debe ser un array de cadenas.")
        image_paths = []
        image_sources = []
        for img in images:
            if is_bundle:
                if not re.fullmatch(r"[a-zA-Z0-9_-]+\.(?:jpg|jpeg|png|webp)", img, flags=re.IGNORECASE):
                    raise ValueError(f"La novedad #{index}: imagen incorrecta: {img!r}.")
                image_sources.append(f"contenido/novedades/{content}/img/{img}")
                image_paths.append(f"contenido/novedades/{content}/img/{img}")
            else:
                if not re.fullmatch(r"img/novedades/[a-zA-Z0-9_./-]+\.(?:jpg|jpeg|png|webp)", img, flags=re.IGNORECASE) or ".." in Path(img).parts:
                    raise ValueError(f"La novedad #{index}: imagen incorrecta: {img!r}.")
                image_sources.append(img)
                image_paths.append(img)
        content_source = (f"contenido/novedades/{content}/contenido.md" if is_bundle else content)
        url = str(item.get("url", "") or "").strip()
        if is_bundle and not url:
            url = f"novedades/{content}/"
        if content and not re.fullmatch(r"novedades/[a-z0-9-]+/", url):
            raise ValueError(f"La novedad #{index}: los artículos Markdown requieren URL novedades/<slug>/.")
        news.append({
            "destacado": featured,
            "imagen": image_paths,
            "_imagen_fuente": image_sources,
            "contenido": content_source,
            "fecha": raw_date,
            "_fecha": parsed,
            "titulo": title,
            "descripcion": str(item.get("descripcion", "") or "").strip(),
            "url": url,
        })

    return sorted(news, key=lambda item: item["_fecha"], reverse=True)


DOCUMENTATION_CATEGORIES = {
    "preservacion": {
        "label": "Preservación digital",
        "description": "Protocolos, procedimientos reutilizables y registros verificables para conservar digitalmente los soportes físicos del archivo.",
    },
    "guias": {
        "label": "Guías de ejecución",
        "description": "Procedimientos paso a paso, reproducibles y verificados para ejecutar ediciones concretas del archivo en sistemas actuales.",
    },
    "tecnica": {
        "label": "Entornos y procedimientos técnicos",
        "description": "Guías transversales para preparar entornos de ejecución, configurar herramientas y reproducir procedimientos de laboratorio sin depender de un videojuego concreto.",
    },
    "formatos": {
        "label": "Formatos y soportes",
        "description": "Documentación técnica sobre CD-ROM, DVD-ROM, disquetes, cajas, soportes y otros elementos físicos relevantes para la preservación.",
    },
    "historia": {
        "label": "Historia y contexto",
        "description": "Contenido documental sobre ediciones, editoras, distribuidoras y contexto histórico del videojuego físico de PC.",
    },
    "laboratorio": {
        "label": "Entornos de referencia",
        "description": "Hardware, software y reglas operativas de los entornos con los que PC Game Archive preserva soportes y valida compatibilidad de forma reproducible.",
    },
}


DOCUMENTATION_PAGE_SIZE = 24
DOCUMENTATION_AREA_ROUTES = {key: f"documentacion/{'entornos' if key == 'laboratorio' else key}/" for key in DOCUMENTATION_CATEGORIES}
DOCUMENTATION_SEARCH_ROUTE = "documentacion/buscar/"
DOCUMENTATION_GAMES_ROUTE = "documentacion/videojuegos/"
DOCUMENTATION_EXECUTION_ROUTE = "documentacion/ejecucion/"
DOCUMENTATION_METHOD_ROUTE = "documentacion/metodologia/"
DOCUMENTATION_FACETS = {"tecnologias", "formatos_imagen", "herramientas", "estado", "temas"}


def load_documentation(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        raise FileNotFoundError(f"No se encuentra el índice documental: {path}")
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("documentacion.json debe contener una lista JSON.")

    documents: list[dict[str, Any]] = []
    ids: set[str] = set()
    urls: set[str] = set()
    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"El documento #{index} debe ser un objeto JSON.")
        doc_id = str(item.get("id", "")).strip()
        title = str(item.get("titulo", "")).strip()
        category = str(item.get("categoria", "")).strip()
        raw_date = str(item.get("fecha", "")).strip()
        url = str(item.get("url", "")).strip()
        for field, value in (("id", doc_id), ("titulo", title), ("categoria", category), ("fecha", raw_date), ("url", url)):
            if not value:
                raise ValueError(f"Falta el campo obligatorio '{field}' en el documento #{index}.")
        if doc_id in ids:
            raise ValueError(f"Identificador documental duplicado: {doc_id!r}.")
        if category not in DOCUMENTATION_CATEGORIES:
            raise ValueError(
                f"Categoría documental no admitida en {doc_id!r}: {category!r}. "
                f"Valores válidos: {', '.join(DOCUMENTATION_CATEGORIES)}."
            )
        try:
            parsed = dt.date.fromisoformat(raw_date)
        except ValueError as exc:
            raise ValueError(
                f"El campo 'fecha' del documento {doc_id!r} debe usar YYYY-MM-DD "
                f"(valor recibido: {raw_date!r})."
            ) from exc
        updated_raw = str(item.get("actualizado", "") or "").strip()
        updated = None
        if updated_raw:
            try:
                updated = dt.date.fromisoformat(updated_raw)
            except ValueError as exc:
                raise ValueError(
                    f"El campo 'actualizado' del documento {doc_id!r} debe usar YYYY-MM-DD "
                    f"(valor recibido: {updated_raw!r})."
                ) from exc
        if not re.match(r"^documentacion/[a-z0-9\-/]+/$", url):
            raise ValueError(
                f"La URL documental de {doc_id!r} debe ser canónica, relativa y terminar en '/': {url!r}."
            )
        if url in {"documentacion/", DOCUMENTATION_SEARCH_ROUTE, DOCUMENTATION_GAMES_ROUTE, DOCUMENTATION_EXECUTION_ROUTE, DOCUMENTATION_METHOD_ROUTE, *DOCUMENTATION_AREA_ROUTES.values()} or any(url.startswith(route + "pagina/") for route in DOCUMENTATION_AREA_ROUTES.values()) or url.startswith(DOCUMENTATION_SEARCH_ROUTE) or url in urls:
            raise ValueError(f"URL documental duplicada o reservada: {url!r}.")
        related_games = item.get("juegos", []) or []
        if not isinstance(related_games, list) or any(not isinstance(v, str) or not v.strip() for v in related_games):
            raise ValueError(f"El campo 'juegos' de {doc_id!r} debe ser una lista de URLs de piezas.")
        normalized_related_games = [v.strip() for v in related_games]
        if len(normalized_related_games) != len(set(normalized_related_games)):
            raise ValueError(f"El documento {doc_id!r} contiene piezas relacionadas duplicadas.")
        if category == "tecnica" and normalized_related_games:
            raise ValueError(f"El documento transversal {doc_id!r} no debe asociarse directamente a piezas; utiliza referencias_documentales desde las guías específicas.")
        if category == "tecnica" and not url.startswith("documentacion/tecnica/"):
            raise ValueError(f"La URL del documento técnico {doc_id!r} debe comenzar por documentacion/tecnica/.")
        if category != "tecnica" and url.startswith("documentacion/tecnica/"):
            raise ValueError(f"La ruta técnica está reservada a la categoría tecnica: {doc_id!r}.")
        references = item.get("referencias_documentales", [])
        if not isinstance(references, list) or any(not isinstance(v, str) or not v.strip() for v in references):
            raise ValueError(f"El campo referencias_documentales de {doc_id!r} debe ser una lista de identificadores documentales.")
        references = [v.strip() for v in references]
        if len(references) != len(set(references)) or doc_id in references:
            raise ValueError(f"Referencias documentales duplicadas o autorreferencia en {doc_id!r}.")
        facets = item.get("facetas", {})
        if not isinstance(facets, dict) or any(k not in DOCUMENTATION_FACETS or not isinstance(v, list) or any(not isinstance(x, str) or not x.strip() for x in v) for k, v in facets.items()):
            raise ValueError(f"Facetas documentales inválidas en {doc_id!r}.")
        documents.append({
            "facetas": {k: sorted(set(x.strip() for x in v)) for k, v in facets.items()},
            "id": doc_id,
            "titulo": title,
            "categoria": category,
            "fecha": raw_date,
            "_fecha": parsed,
            "actualizado": updated_raw,
            "_actualizado": updated,
            "descripcion": str(item.get("descripcion", "") or "").strip(),
            "url": url,
            "juegos": normalized_related_games,
            "referencias_documentales": references,
            "contenido": str(item.get("contenido", "") or "").strip(),
        })
        ids.add(doc_id)
        urls.add(url)
    for document in documents:
        for reference in document["referencias_documentales"]:
            if reference not in ids:
                raise ValueError(f"El documento {document['id']!r} referencia un documento inexistente: {reference!r}.")
    return sorted(documents, key=lambda d: (d["_actualizado"] or d["_fecha"], d["titulo"].lower()), reverse=True)


def validate_documentation_relations(documents: list[dict[str, Any]], games: list[dict[str, Any]]) -> None:
    game_urls = {str(g.get("url", "")).strip() for g in games if str(g.get("url", "")).strip()}
    for document in documents:
        for game_url in document["juegos"]:
            if game_url not in game_urls:
                raise ValueError(
                    f"El documento {document['id']!r} referencia una pieza inexistente en juegos.json: {game_url!r}."
                )




def build_documentation_game_index(documents: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    index: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for document in documents:
        for game_url in document.get("juegos", []):
            index[game_url].append(document)
    for related in index.values():
        related.sort(
            key=lambda d: (d.get("_actualizado") or d.get("_fecha"), d.get("titulo", "").lower()),
            reverse=True,
        )
    return index


def documentation_block_for_game(
    game_url: str,
    documents_by_game: dict[str, list[dict[str, Any]]],
    prefix: str,
) -> str:
    related = documents_by_game.get(game_url, [])
    if not related:
        return ""

    primary_categories = [
        ("preservacion", "Preservación digital"),
        ("guias", "Guías de ejecución"),
    ]
    sections: list[str] = []
    consumed: set[str] = set()

    for category, label in primary_categories:
        docs = [d for d in related if d.get("categoria") == category]
        if not docs:
            continue
        consumed.update(d["id"] for d in docs)
        items: list[str] = []
        for document in docs:
            description = document.get("descripcion", "")
            detail = f'<br><span class="count">{h(description)}</span>' if description else ""
            items.append(
                f'<li><a href="{prefix}{h(document["url"])}"><strong>{h(document["titulo"])}</strong></a>{detail}</li>'
            )
        sections.append(f'<h3>{h(label)}</h3><ul>{"".join(items)}</ul>')

    others = [d for d in related if d.get("id") not in consumed]
    if others:
        items: list[str] = []
        for document in others:
            cfg = DOCUMENTATION_CATEGORIES.get(document.get("categoria"), {})
            label = cfg.get("label", "Documentación")
            description = document.get("descripcion", "")
            detail_text = f"{label} · {description}" if description else label
            items.append(
                f'<li><a href="{prefix}{h(document["url"])}"><strong>{h(document["titulo"])}</strong></a>'
                f'<br><span class="count">{h(detail_text)}</span></li>'
            )
        sections.append(f'<h3>Documentación relacionada</h3><ul>{"".join(items)}</ul>')

    return f'''<section class="content-card">
  <p class="eyebrow">Documentación de la pieza</p>
  <h2>Preservación y compatibilidad</h2>
  <p>Documentación técnica publicada y vinculada específicamente con esta edición conservada por PC Game Archive.</p>
  {"".join(sections)}
</section>'''

def resolve_document_source(project_root: Path, document: dict[str, Any]) -> Path:
    raw = str(document.get("contenido", "") or "").strip()
    if not raw:
        raise ValueError(f"El documento {document['id']!r} no define un fichero de contenido.")
    rel = Path(raw)
    if rel.is_absolute() or rel.suffix.lower() != ".md":
        raise ValueError(
            f"El contenido de {document['id']!r} debe ser una ruta Markdown relativa al proyecto: {raw!r}."
        )
    source = (project_root / rel).resolve()
    try:
        source.relative_to(project_root.resolve())
    except ValueError as exc:
        raise ValueError(f"La ruta de contenido de {document['id']!r} sale del proyecto: {raw!r}.") from exc
    if not source.is_file():
        raise FileNotFoundError(f"No existe el contenido del documento {document['id']!r}: {source}")
    return source


def _markdown_inline(value: str) -> str:
    escaped = html.escape(value, quote=False)
    placeholders: list[str] = []

    def stash(fragment: str) -> str:
        placeholders.append(fragment)
        return f"@@PCGA{len(placeholders)-1}@@"

    escaped = re.sub(
        r"`([^`]+)`",
        lambda m: stash(f"<code>{m.group(1)}</code>"),
        escaped,
    )
    escaped = re.sub(
        r"!\[([^\]]*)\]\(((?:https?://|/|\.\.?/)[^\s)]+)\)",
        lambda m: stash(
            f'<img class="doc-inline-image" src="{html.escape(m.group(2), quote=True)}" alt="{html.escape(m.group(1), quote=True)}" loading="lazy">'
        ),
        escaped,
    )
    escaped = re.sub(
        r"\[([^\]]+)\]\(((?:https?://|/|\.\.?/)[^\s)]+)\)",
        lambda m: stash(
            f'<a href="{html.escape(m.group(2), quote=True)}" rel="noopener noreferrer">{m.group(1)}</a>'
        ),
        escaped,
    )
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    for index, fragment in enumerate(placeholders):
        escaped = escaped.replace(f"@@PCGA{index}@@", fragment)
    return escaped


def markdown_to_safe_html(source: str) -> str:
    """Renderiza el subconjunto Markdown documental admitido por PC Game Archive."""
    lines = source.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out: list[str] = []
    paragraph: list[str] = []
    in_code = False
    code_lines: list[str] = []
    list_kind = ""

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            out.append(f"<p>{_markdown_inline(' '.join(part.strip() for part in paragraph))}</p>")
            paragraph = []

    def close_list() -> None:
        nonlocal list_kind
        if list_kind:
            out.append(f"</{list_kind}>")
            list_kind = ""

    skip_table_lines = 0
    for index, line in enumerate(lines):
        if skip_table_lines:
            skip_table_lines -= 1
            continue
        stripped = line.strip()
        # Tablas Markdown GFM: el renderizador documental anterior las
        # convertía en un párrafo de texto con los separadores visibles.
        if not in_code and stripped.startswith("|") and index + 1 < len(lines):
            separator = lines[index + 1].strip()
            def split_cells(value: str) -> list[str]:
                return [part.strip() for part in value.strip().strip("|").split("|")]
            headers = split_cells(stripped)
            rules = split_cells(separator) if separator.startswith("|") else []
            if (len(headers) >= 2 and len(rules) == len(headers)
                    and all(re.fullmatch(r":?-{3,}:?", rule) for rule in rules)):
                flush_paragraph()
                close_list()
                cells = ["<th scope=\"col\">" + _markdown_inline(c) + "</th>" for c in headers]
                out.append('<div class="doc-table-scroll"><table class="doc-table"><thead><tr>' + ''.join(cells) + '</tr></thead><tbody>')
                end = index + 2
                while end < len(lines) and lines[end].strip().startswith("|"):
                    row_cells = split_cells(lines[end])
                    if len(row_cells) != len(headers):
                        break
                    out.append("<tr>" + ''.join("<td>" + _markdown_inline(c) + "</td>" for c in row_cells) + "</tr>")
                    end += 1
                out.append("</tbody></table></div>")
                skip_table_lines = end - index - 1
                continue
        if stripped.startswith("```"):
            flush_paragraph()
            close_list()
            if in_code:
                out.append("<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>")
                code_lines = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if not stripped:
            flush_paragraph()
            close_list()
            continue
        heading = re.match(r"^(#{2,4})\s+(.+)$", stripped)
        if heading:
            flush_paragraph()
            close_list()
            level = len(heading.group(1))
            out.append(f"<h{level}>{_markdown_inline(heading.group(2))}</h{level}>")
            continue
        if stripped == "---":
            flush_paragraph()
            close_list()
            out.append("<hr>")
            continue
        if stripped.startswith("> "):
            flush_paragraph()
            close_list()
            out.append(f"<blockquote><p>{_markdown_inline(stripped[2:])}</p></blockquote>")
            continue
        unordered = re.match(r"^-\s+(.+)$", stripped)
        ordered = re.match(r"^\d+\.\s+(.+)$", stripped)
        if unordered or ordered:
            flush_paragraph()
            desired = "ul" if unordered else "ol"
            if list_kind != desired:
                close_list()
                out.append(f"<{desired}>")
                list_kind = desired
            value = (unordered or ordered).group(1)
            if value.startswith("[ ] "):
                value = "☐ " + value[4:]
            elif value.startswith("[x] ") or value.startswith("[X] "):
                value = "☑ " + value[4:]
            out.append(f"<li>{_markdown_inline(value)}</li>")
            continue
        paragraph.append(stripped)

    if in_code:
        raise ValueError("Bloque de código Markdown sin cerrar en contenido documental.")
    flush_paragraph()
    close_list()
    return "\n".join(out)


def validate_documentation_sources(documents: list[dict[str, Any]], project_root: Path) -> None:
    for document in documents:
        source = resolve_document_source(project_root, document)
        markdown_to_safe_html(source.read_text(encoding="utf-8"))


def format_spanish_date(value: Any) -> str:
    raw = str(value or "").strip()
    try:
        parsed = dt.date.fromisoformat(raw)
    except ValueError as exc:
        raise ValueError(
            "La propiedad 'ultima_actualizacion' debe usar el formato ISO YYYY-MM-DD "
            f"(valor recibido: {raw!r})."
        ) from exc
    months = (
        "enero", "febrero", "marzo", "abril", "mayo", "junio",
        "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
    )
    return f"{parsed.day} de {months[parsed.month - 1]} de {parsed.year}"


def h(value: Any) -> str:
    return html.escape(str(value), quote=True)


def text(value: Any, fallback: str = "—") -> str:
    if value is None:
        return fallback
    if isinstance(value, str):
        return value.strip() or fallback
    if isinstance(value, list):
        return ", ".join(str(v) for v in value if str(v).strip()) or fallback
    return str(value)


def truncate(value: str, max_len: int = 155) -> str:
    value = re.sub(r"\s+", " ", value or "").strip()
    if len(value) <= max_len:
        return value
    return value[: max_len - 1].rsplit(" ", 1)[0].rstrip(".,;:") + "…"


def abs_url(base_url: str, path: str) -> str:
    base = base_url.rstrip("/")
    clean = (path or "").lstrip("/")
    return f"{base}/{clean}" if clean else f"{base}/"


def rel_prefix_for(path: str) -> str:
    # Para juegos/<slug>/index.html => ../../
    depth = len([p for p in Path(path).parts[:-1] if p])
    return "../" * depth


def site_path(path: str) -> str:
    """Convierte una ruta del catálogo en ruta absoluta desde la raíz del sitio."""
    raw = str(path or "").strip()
    if not raw:
        return "/"
    return "/" + raw.lstrip("/")


def image_candidates(game: dict[str, Any], stem: str = "001") -> list[str]:
    """Rutas candidatas de la imagen principal sin depender del sistema de ficheros.

    PC Game Archive usa por convención /juegos/<slug>/img/001.* para la portada.
    Se contemplan extensiones y mayúsculas habituales porque GitHub Pages distingue
    mayúsculas/minúsculas y las fotografías nuevas pueden llegar con cualquiera de ellas.
    """
    url = str(game.get("url", "")).strip().rstrip("/")
    if not url:
        return ["/no_disponible.png"]
    base = site_path(f"{url}/img/{stem}")
    return [f"{base}.{ext}" for ext in IMAGE_EXTENSIONS]


def resolved_primary_image(game: dict[str, Any]) -> str:
    """Imagen principal detectada físicamente o ruta convencional como fallback."""
    detected = str(game.get("_pcga_primary_image") or "").strip()
    if detected:
        return detected
    return image_candidates(game)[0]


def image_fallback_attributes(game: dict[str, Any], primary: str | None = None) -> str:
    """Atributos HTML para probar extensiones alternativas antes del placeholder."""
    first = primary or resolved_primary_image(game)
    candidates = [first] + [c for c in image_candidates(game) if c != first]
    remaining = candidates[1:]
    encoded = "|".join(remaining)
    return (
        f'data-pcga-image-fallbacks="{h(encoded)}" data-pcga-image-fallback-index="0" '
        'onerror="var q=(this.dataset.pcgaImageFallbacks||\'\').split(\'|\').filter(Boolean);'
        'var i=Number(this.dataset.pcgaImageFallbackIndex||0);'
        'if(i<q.length){this.dataset.pcgaImageFallbackIndex=String(i+1);this.src=q[i];}'
        'else{this.onerror=null;this.src=\'/no_disponible.png\';this.alt=\'Imagen no disponible\';this.classList.add(\'missing\');}"'
    )


def img_path(game: dict[str, Any], filename: str = "001.jpg") -> str:
    # Compatibilidad con llamadas históricas.
    return site_path(f"{game.get('url', '').rstrip('/')}/img/{filename}")


def game_href(game: dict[str, Any], prefix: str = "") -> str:
    """Devuelve siempre la URL canónica limpia de una ficha desde la raíz del sitio."""
    return site_path(str(game.get("url", "")))


def home_href(prefix: str = "") -> str:
    """Enlace a la raíz del sitio compatible con páginas en subdirectorios."""
    return prefix or "./"


def existing_gallery(project_root: Path, game: dict[str, Any]) -> list[str]:
    url = str(game.get("url", ""))
    img_dir = project_root / url / "img"
    if not img_dir.exists():
        return []
    files = sorted(
        f.name for f in img_dir.iterdir()
        if f.is_file() and f.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
    )
    return [site_path(f"{url.rstrip('/')}/img/{name}") for name in files]


def build_gallery_index(project_root: Path, games: list[dict[str, Any]]) -> dict[str, list[str]]:
    """Inventario único de imágenes documentales existentes por ficha.

    Solo se incluyen ficheros que existen físicamente en /juegos/<slug>/img/.
    El índice se reutiliza para las fichas y para el sitemap de imágenes.
    """
    index: dict[str, list[str]] = {}
    for game in games:
        url = str(game.get("url", "")).strip()
        if not url or not re.match(r"^juegos/[a-z0-9\-]+/$", url):
            continue
        index[url] = existing_gallery(project_root, game)
    return index


def image_platform_text(game: dict[str, Any]) -> str:
    labels = {
        "msdos": "MS-DOS",
        "win3x": "Windows 3.x",
        "win95": "Windows 95",
        "win98": "Windows 98",
        "winme": "Windows Me",
        "winnt": "Windows NT",
        "win2k": "Windows 2000",
        "winxp": "Windows XP",
        "winvista": "Windows Vista",
        "win7": "Windows 7",
        "win8": "Windows 8",
        "win10": "Windows 10",
        "win11": "Windows 11",
    }
    values = list_values(game.get("plataforma"))
    result: list[str] = []
    for value in values[:3]:
        key = entity_key(value).replace(" ", "").replace("-", "")
        result.append(labels.get(key, value))
    return ", ".join(result)


def edition_image_label(game: dict[str, Any], *, kind: str = "principal", position: int | None = None) -> str:
    """Alt descriptivo de una fotografía documental, sin keyword stuffing."""
    title = text(game.get("titulo"), "videojuego")
    fmt = text(game.get("formato"), "")
    platform = image_platform_text(game)
    if kind == "cover":
        lead = f"Portada de {title}"
    elif kind == "gallery" and position is not None:
        lead = f"Imagen documental {position} de {title}"
    else:
        lead = f"Edición física de {title}"
    details: list[str] = []
    if fmt:
        details.append(f"formato {fmt}")
    if platform:
        details.append(f"para {platform}")
    return lead + (", " + ", ".join(details) if details else "")


def edition_image_caption(game: dict[str, Any]) -> str:
    parts = [text(game.get("titulo"), "Videojuego")]
    fmt = text(game.get("formato"), "")
    platform = image_platform_text(game)
    if fmt:
        parts.append(fmt)
    if platform:
        parts.append(platform)
    return " · ".join(parts)


def image_object_jsonld(game: dict[str, Any], base_url: str, image_path: str) -> dict[str, Any]:
    image_url = abs_url(base_url, image_path)
    return {
        "@type": "ImageObject",
        "@id": image_url + "#image",
        "url": image_url,
        "contentUrl": image_url,
        "name": edition_image_label(game),
        "caption": edition_image_caption(game),
        "representativeOfPage": True,
    }


RELATED_GENERIC_SERIES = {"todos", "big box", "dvd case", "jewel case"}


def value_keys(game: dict[str, Any], field: str) -> set[str]:
    return {entity_key(v) for v in list_values(game.get(field)) if entity_key(v)}


def meaningful_series(game: dict[str, Any]) -> list[str]:
    """Series/colecciones útiles para relacionar fichas, excluyendo valores estructurales."""
    return [v for v in list_values(game.get("serie")) if entity_key(v) not in RELATED_GENERIC_SERIES]


def build_related_indexes(games: list[dict[str, Any]]) -> dict[str, Any]:
    """Índices invertidos y firmas normalizadas para construir relacionados con bajo coste."""
    by_url: dict[str, dict[str, Any]] = {}
    signatures: dict[str, dict[str, set[str]]] = {}
    indexes: dict[str, dict[str, list[str]]] = {
        name: defaultdict(list) for name in (
            "titulo", "serie", "desarrollador", "genero", "plataforma",
            "distribuidor", "tags", "formato"
        )
    }
    for game in games:
        url = str(game.get("url", "")).strip()
        if not url or url in by_url:
            continue
        by_url[url] = game
        title_key = entity_key(text(game.get("titulo"), ""))
        if title_key:
            indexes["titulo"][title_key].append(url)

        signature = {
            "serie": {entity_key(v) for v in meaningful_series(game) if entity_key(v)},
            "desarrollador": {entity_key(v) for v in list_values(game.get("desarrollador")) if entity_key(v)},
            "genero": {entity_key(v) for v in list_values(game.get("genero")) if entity_key(v)},
            "plataforma": {entity_key(v) for v in list_values(game.get("plataforma")) if entity_key(v)},
            "distribuidor": {entity_key(v) for v in list_values(game.get("distribuidor")) if entity_key(v)},
            "tags": {entity_key(v) for v in list_values(game.get("tags")) if entity_key(v)},
            "formato": {entity_key(text(game.get("formato"), ""))} if entity_key(text(game.get("formato"), "")) else set(),
        }
        signatures[url] = signature
        for field, keys in signature.items():
            for key in keys:
                indexes[field][key].append(url)
    return {"by_url": by_url, "indexes": indexes, "signatures": signatures}


def indexed_candidates(related_index: dict[str, Any], field: str, keys: set[str]) -> list[dict[str, Any]]:
    urls: set[str] = set()
    field_index = related_index["indexes"][field]
    for key in keys:
        urls.update(field_index.get(key, []))
    by_url = related_index["by_url"]
    return [by_url[url] for url in urls if url in by_url]


def unique_title_games(candidates: list[dict[str, Any]], limit: int) -> list[dict[str, Any]]:
    """Prioriza variedad de títulos dentro de un bloque relacionado."""
    result: list[dict[str, Any]] = []
    seen_titles: set[str] = set()
    for candidate in candidates:
        title_key = entity_key(text(candidate.get("titulo"), ""))
        if title_key in seen_titles:
            continue
        seen_titles.add(title_key)
        result.append(candidate)
        if len(result) >= limit:
            break
    return result


def build_related_game_groups(game: dict[str, Any], related_index: dict[str, Any], limit: int = 4) -> list[dict[str, Any]]:
    """Construye bloques deterministas de navegación contextual para una ficha."""
    current_url = str(game.get("url", ""))
    used_urls = {current_url}
    groups: list[dict[str, Any]] = []
    indexes = related_index["indexes"]
    by_url = related_index["by_url"]
    signatures = related_index["signatures"]
    current_sig = signatures.get(current_url, {})

    # 1) Otras ediciones del mismo título: aquí sí interesa conservar variantes físicas.
    current_title = entity_key(text(game.get("titulo"), ""))
    editions = [
        by_url[url] for url in indexes["titulo"].get(current_title, [])
        if url not in used_urls and url in by_url
    ]
    editions.sort(key=lambda g: (entity_key(text(g.get("formato"), "")), entity_key(text(g.get("plataforma"), "")), str(g.get("url", ""))))
    if editions:
        selected = editions[:limit]
        groups.append({"kind":"editions", "title":"Otras ediciones de este juego", "games":selected})
        used_urls.update(str(g.get("url", "")) for g in selected)

    # 2) Serie o colección significativa.
    series_values = meaningful_series(game)
    if series_values:
        series_keys = current_sig.get("serie", set())
        ranked: list[tuple[int, str, dict[str, Any]]] = []
        for other in indexed_candidates(related_index, "serie", series_keys):
            other_url = str(other.get("url", ""))
            if other_url in used_urls:
                continue
            shared = series_keys & signatures.get(other_url, {}).get("serie", set())
            if shared:
                ranked.append((len(shared), entity_key(text(other.get("titulo"), "")), other))
        ranked.sort(key=lambda row: (-row[0], row[1], str(row[2].get("url", ""))))
        selected = unique_title_games([row[2] for row in ranked], limit)
        if selected:
            label = series_values[0] if len(series_values) == 1 else "la misma serie o colección"
            title = f"Más de {label}" if len(series_values) == 1 else "Misma serie o colección"
            groups.append({"kind":"series", "title":title, "games":selected})
            used_urls.update(str(g.get("url", "")) for g in selected)

    # 3) Mismo desarrollador, priorizando además géneros compartidos.
    developer_values = list_values(game.get("desarrollador"))
    developer_keys = current_sig.get("desarrollador", set())
    if developer_keys:
        genre_keys = current_sig.get("genero", set())
        ranked_dev: list[tuple[int, int, str, dict[str, Any]]] = []
        for other in indexed_candidates(related_index, "desarrollador", developer_keys):
            other_url = str(other.get("url", ""))
            if other_url in used_urls:
                continue
            other_sig = signatures.get(other_url, {})
            shared_dev = developer_keys & other_sig.get("desarrollador", set())
            if not shared_dev:
                continue
            shared_genres = genre_keys & other_sig.get("genero", set())
            ranked_dev.append((len(shared_dev), len(shared_genres), entity_key(text(other.get("titulo"), "")), other))
        ranked_dev.sort(key=lambda row: (-row[0], -row[1], row[2], str(row[3].get("url", ""))))
        selected = unique_title_games([row[3] for row in ranked_dev], limit)
        if selected:
            if len(developer_values) == 1:
                title = f"Otros juegos de {developer_values[0]}"
            else:
                title = "Otros juegos de los mismos desarrolladores"
            groups.append({"kind":"developer", "title":title, "games":selected})
            used_urls.update(str(g.get("url", "")) for g in selected)

    # 4) Relación semántica básica basada exclusivamente en datos catalogados.
    genre_keys = current_sig.get("genero", set())
    platform_keys = current_sig.get("plataforma", set())
    distributor_keys = current_sig.get("distribuidor", set())
    tag_keys = current_sig.get("tags", set())
    format_keys = current_sig.get("formato", set())
    format_key = next(iter(format_keys), "")

    candidate_urls: set[str] = set()
    for field, keys in (
        ("genero", genre_keys),
        ("plataforma", platform_keys),
        ("distribuidor", distributor_keys),
        ("tags", tag_keys),
        ("formato", {format_key} if format_key else set()),
    ):
        for key in keys:
            candidate_urls.update(indexes[field].get(key, []))

    ranked_similar: list[tuple[int, int, str, dict[str, Any]]] = []
    for other_url in candidate_urls:
        if other_url in used_urls or other_url not in by_url:
            continue
        other = by_url[other_url]
        other_sig = signatures.get(other_url, {})
        shared_genres = genre_keys & other_sig.get("genero", set())
        shared_platforms = platform_keys & other_sig.get("plataforma", set())
        shared_distributors = distributor_keys & other_sig.get("distribuidor", set())
        shared_tags = tag_keys & other_sig.get("tags", set())
        same_format = bool(format_key) and format_key in other_sig.get("formato", set())
        score = (5 * len(shared_genres)) + (2 * len(shared_platforms)) + (2 if same_format else 0) + (2 * len(shared_distributors)) + min(3, len(shared_tags))
        if score >= 5:
            ranked_similar.append((score, len(shared_genres), entity_key(text(other.get("titulo"), "")), other))
    ranked_similar.sort(key=lambda row: (-row[0], -row[1], row[2], str(row[3].get("url", ""))))
    selected = unique_title_games([row[3] for row in ranked_similar], limit)
    if selected:
        groups.append({"kind":"similar", "title":"Juegos relacionados", "games":selected})

    return groups


def related_groups_html(game: dict[str, Any], related_index: dict[str, Any], prefix: str = "") -> str:
    sections: list[str] = []
    for group in build_related_game_groups(game, related_index):
        cards = "\n".join(card(item, prefix) for item in group["games"])
        sections.append(
            f'<section class="related-section" data-related-kind="{h(group["kind"])}">'
            f'<div class="section-head"><h2>{h(group["title"])}</h2></div>'
            f'<div class="related-grid">{cards}</div>'
            f'</section>'
        )
    if not sections:
        return ""
    return '<section class="related-area" aria-label="Explorar juegos relacionados">' + "\n".join(sections) + '</section>'


def nav(active: str, prefix: str = "") -> str:
    primary_items = [
        ("", "Inicio"),
        ("catalogo/", "Catálogo"),
        ("videos/", "Vídeos"),
        ("novedades/", "Novedades"),
        ("documentacion/", "Documentación"),
    ]
    utility_items = [
        ("proyecto/", "El proyecto"),
        ("vender-videojuegos-pc-antiguos/", "Ofrecer juegos"),
        ("apoyar/", "Apoyar"),
        (SERVICES_ROUTE, "Servicios"),
        ("contacto.html", "Contacto"),
    ]
    collection_items = []
    if HAS_INCORPORATIONS:
        collection_items.append(("incorporaciones/", "Últimas incorporaciones"))
    collection_items.extend([
        ("videojuegos-clasicos-pc.html", "PC clásico"),
        ("juegos-pc-big-box.html", "Big Box PC"),
        ("juegos-msdos.html", "MS-DOS"),
        ("juegos-windows-95-98.html", "Windows 95/98"),
        ("aventuras-graficas-pc.html", "Aventuras gráficas"),
        ("ediciones-espanolas-pc.html", "Ediciones españolas"),
        ("series.html", "Series"),
    ])

    def make_link(href: str, label: str, extra_class: str = "") -> str:
        is_active = (not href and active == "index.html") or href == active or (href == "documentacion/" and active.startswith(href))
        classes = [c for c in [extra_class, "active" if is_active else ""] if c]
        cls = f' class="{" ".join(classes)}"' if classes else ""
        target = home_href(prefix) if not href else prefix + href
        return f'<a{cls} href="{target}">{h(label)}</a>'

    links = [make_link(href, label) for href, label in primary_items]

    explore_active = active in {href for href, _ in collection_items} or active.rstrip("/") in NAV_PUBLISHED_TAXONOMIES
    explore_cls = ' class="nav-explore active"' if explore_active else ' class="nav-explore"'
    collection_links = "\n".join(make_link(href, label, "nav-dropdown-link") for href, label in collection_items)
    taxonomy_links = "\n".join(
        make_link(f"{taxonomy}/", TAXONOMIES[taxonomy]["label"], "nav-dropdown-link")
        for taxonomy in TAXONOMIES
        if taxonomy in NAV_PUBLISHED_TAXONOMIES
    )
    explore = f'''<details{explore_cls}>
  <summary>Explorar <span class="nav-caret" aria-hidden="true">▾</span></summary>
  <div class="nav-dropdown">
    <div class="nav-dropdown-group">
      <strong>Colecciones</strong>
      {collection_links}
    </div>
    <div class="nav-dropdown-group">
      <strong>Datos del archivo</strong>
      {taxonomy_links}
    </div>
  </div>
</details>'''
    links.append(explore)
    links.extend(make_link(href, label) for href, label in utility_items)
    return "\n".join(links)


def head(title: str, description: str, canonical: str, prefix: str = "", image: str | None = None, extra_jsonld: list[dict[str, Any]] | None = None, image_alt: str | None = None) -> str:
    uses_default_image = not image
    image_url = image or urljoin(canonical, prefix + OG_IMAGE)
    image_size_meta = ""
    if uses_default_image:
        image_alt = image_alt or OG_IMAGE_ALT
        image_size_meta = (f'\n<meta property="og:image:type" content="image/png" />'
                           f'\n<meta property="og:image:width" content="{OG_IMAGE_WIDTH}" />'
                           f'\n<meta property="og:image:height" content="{OG_IMAGE_HEIGHT}" />')
    canonical_js = json.dumps(canonical, ensure_ascii=False)
    jsonld = ""
    for obj in extra_jsonld or []:
        jsonld += f'\n<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False, separators=(",", ":"))}</script>'
    image_alt_meta = ""
    if image_alt:
        image_alt_meta = f'\n<meta property="og:image:alt" content="{h(image_alt)}" />\n<meta name="twitter:image:alt" content="{h(image_alt)}" />'
    return f'''<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{h(title)}</title>
<meta name="description" content="{h(description)}" />
<meta name="robots" content="index,follow,max-image-preview:large" />
<meta name="theme-color" content="#111111" />
<link rel="canonical" href="{h(canonical)}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="{SITE_NAME}" />
<meta property="og:title" content="{h(title)}" />
<meta property="og:description" content="{h(description)}" />
<meta property="og:url" content="{h(canonical)}" />
<meta property="og:image" content="{h(image_url)}" />{image_size_meta}{image_alt_meta}
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{h(title)}" />
<meta name="twitter:description" content="{h(description)}" />
<meta name="twitter:image" content="{h(image_url)}" />
<link rel="icon" href="{prefix}favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="48x48" href="{prefix}favicon-48x48.png" />
<link rel="icon" type="image/png" sizes="96x96" href="{prefix}favicon-96x96.png" />
<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png" />
<link rel="manifest" href="{prefix}site.webmanifest" />
<link rel="stylesheet" href="{prefix}assets/css/styles.css" />
<script>
(function(){{
  if(!/^https?:$/.test(location.protocol)) return;
  if(location.pathname.endsWith('/index.html')){{
    var cleanPath=location.pathname.slice(0,-'index.html'.length);
    location.replace(cleanPath+location.search+location.hash);
  }}
}})();
</script>
<script>
window.dataLayer=window.dataLayer||[];
function gtag(){{dataLayer.push(arguments);}}
window.PCGA_ANALYTICS_ENABLED=!['localhost','127.0.0.1','[::1]','::1'].includes(String(location.hostname||'').toLowerCase());
if(window.PCGA_ANALYTICS_ENABLED){{
  var gaScript=document.createElement('script');
  gaScript.async=true;
  gaScript.src='https://www.googletagmanager.com/gtag/js?id={GA_ID}';
  document.head.appendChild(gaScript);
}}
(function(){{
  var campaignKeys=['utm_source','utm_medium','utm_campaign','utm_term','utm_content','utm_id','gclid','gbraid','wbraid','dclid'];
  var current=new URLSearchParams(location.search);
  var tracking=new URLSearchParams();
  var attribution={{}};
  campaignKeys.forEach(function(key){{
    var value=current.get(key);
    if(value){{
      tracking.set(key,value);
      attribution[key]=value;
    }}
  }});
  try{{
    if(Object.keys(attribution).length){{
      sessionStorage.setItem('pcga_campaign_attribution',JSON.stringify(attribution));
    }}
    window.pcgaCampaignAttribution=function(){{
      try{{return JSON.parse(sessionStorage.getItem('pcga_campaign_attribution')||'{{}}');}}catch(e){{return {{}};}}
    }};
  }}catch(e){{
    window.pcgaCampaignAttribution=function(){{return attribution;}};
  }}
  var canonical={canonical_js};
  window.PCGA_TRACKING_LOCATION=canonical+(tracking.toString()?'?'+tracking.toString():'');
}})();
if(window.PCGA_ANALYTICS_ENABLED){{
  gtag('js',new Date());
  gtag('config','{GA_ID}',{{page_location:window.PCGA_TRACKING_LOCATION}});
}}
</script>{jsonld}'''


def layout(title: str, description: str, canonical: str, active: str, body: str, prefix: str = "", subtitle: str = "Archivo físico de videojuegos de PC · Big Box · MS-DOS · Windows", image: str | None = None, jsonld: list[dict[str, Any]] | None = None, image_alt: str | None = None) -> str:
    return f'''<!doctype html>
<html lang="es">
<head>
{head(title, description, canonical, prefix, image, jsonld, image_alt)}
</head>
<body>
<header id="top" class="site-header">
  <div class="site-identity">
    <div class="wrap brand-row">
      <a class="brand" href="{home_href(prefix)}" aria-label="PC Game Archive">
        <img class="logo" src="{prefix}logo.png" alt="PC Game Archive logo">
        <span><strong>PC Game Archive</strong><small>{h(subtitle)}</small></span>
      </a>
    </div>
  </div>
  <div class="site-navigation">
    <div class="wrap nav-row">
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="main-navigation" data-nav-toggle>
        <span class="nav-toggle-icon" aria-hidden="true">☰</span><span>Menú</span>
      </button>
      <nav class="nav" id="main-navigation" aria-label="Navegación principal">
        {nav(active, prefix)}
      </nav>
    </div>
  </div>
</header>
{body}
<footer>
  <div class="wrap footrow">
    <div class="footer-identity">
      <p class="footer-mission">{h(SITE_MISSION)}</p>
      <p>PC Game Archive · <a href="mailto:{h(CONTACT_EMAIL)}">{h(CONTACT_EMAIL)}</a> · <a href="{h(CONTACT_SOCIAL['instagram'])}" target="_blank" rel="noopener">Instagram</a> · <a href="{h(CONTACT_SOCIAL['threads'])}" target="_blank" rel="noopener">Threads</a> · <a href="https://www.youtube.com/@PC_Game_Archive" target="_blank" rel="noopener noreferrer">YouTube</a></p>
    </div>
    <button class="to-top" type="button" data-scroll-top>Subir</button>
  </div>
</footer>
<script>
(function(){{
  var toggle=document.querySelector('[data-nav-toggle]');
  var menu=document.getElementById('main-navigation');
  if(!toggle || !menu) return;
  toggle.addEventListener('click',function(){{
    var open=toggle.getAttribute('aria-expanded')==='true';
    toggle.setAttribute('aria-expanded',String(!open));
    menu.classList.toggle('is-open',!open);
  }});
  menu.addEventListener('click',function(e){{
    if(!e.target.closest('a')) return;
    menu.querySelectorAll('details[open]').forEach(function(item){{item.removeAttribute('open');}});
    if(window.matchMedia && window.matchMedia('(max-width:900px)').matches){{
      toggle.setAttribute('aria-expanded','false');
      menu.classList.remove('is-open');
    }}
  }});
  document.addEventListener('click',function(e){{
    menu.querySelectorAll('details.nav-explore[open]').forEach(function(item){{
      if(!item.contains(e.target)) item.removeAttribute('open');
    }});
  }});
}})();
document.addEventListener('click',function(e){{
  var btn=e.target.closest('[data-scroll-top]');
  if(btn){{
    e.preventDefault();
    window.scrollTo({{top:0,behavior:'smooth'}});
    if(history.replaceState){{history.replaceState(null,'',location.pathname+location.search);}}
    return;
  }}

  var link=e.target.closest('a');
  if(!link || typeof gtag!=='function') return;

  if(link.matches('[data-game-link]')){{
    gtag('event','select_content',{{
      content_type:'game',
      content_id:link.getAttribute('data-game-id')||'game_unknown'
    }});
  }}

  var href=link.getAttribute('href')||'';
  var serviceGame=link.getAttribute('data-services-game');
  if(serviceGame){{
    if(window.PCGA_ANALYTICS_ENABLED){{
      gtag('event','servicios_game_click',{{
        game_slug:link.getAttribute('data-game-slug')||'',
        game_title:link.getAttribute('data-game-title')||'',
        source_page:location.pathname
      }});
    }}
    return;
  }}
  var serviceChannel=link.getAttribute('data-services-channel');
  if(serviceChannel){{
    if(!window.PCGA_ANALYTICS_ENABLED) return;
    var serviceContext=document.querySelector('[data-services-context]');
    var serviceEvent={{
      channel:serviceChannel,
      source_page:location.pathname,
      game_slug:serviceContext && !serviceContext.hidden ? (serviceContext.getAttribute('data-game-slug')||'') : ''
    }};
    if(serviceChannel==='email'){{
      e.preventDefault();
      var serviceFollowed=false;
      var serviceFollow=function(){{
        if(serviceFollowed) return;
        serviceFollowed=true;
        location.href=href;
      }};
      serviceEvent.event_callback=serviceFollow;
      serviceEvent.event_timeout=700;
      gtag('event','servicios_email_click',serviceEvent);
      window.setTimeout(serviceFollow,800);
    }}else{{
      gtag('event','servicios_social_click',serviceEvent);
    }}
    return;
  }}

  var acquisition=link.getAttribute('data-acquisition-intent');
  if(acquisition){{
    var offerEvent={{
      intent:acquisition,
      channel:link.getAttribute('data-acquisition-channel')||'unknown',
      link_url:href,
      source_page:location.pathname
    }};

    // En enlaces mailto damos un margen breve al Google tag para procesar el
    // evento antes de abrir el cliente de correo. No duplicamos además el
    // evento como contact_click: offer_games_click es la acción de captación.
    if(href.indexOf('mailto:')===0){{
      e.preventDefault();
      var followed=false;
      var follow=function(){{
        if(followed) return;
        followed=true;
        location.href=href;
      }};
      offerEvent.event_callback=follow;
      offerEvent.event_timeout=900;
      gtag('event','offer_games_click',offerEvent);
      window.setTimeout(follow,1000);
      return;
    }}

    gtag('event','offer_games_click',offerEvent);
    return;
  }}

  var gameSupport=link.getAttribute('data-game-support');
  if(gameSupport){{
    gtag('event','game_support_click',{{
      game_title:link.getAttribute('data-game-title')||'',
      game_slug:link.getAttribute('data-game-slug')||'',
      game_num:link.getAttribute('data-game-num')||'',
      game_format:link.getAttribute('data-game-format')||'',
      source_page:location.pathname
    }});
    return;
  }}

  var supportProvider=link.getAttribute('data-support-provider');
  if(supportProvider){{
    var supportParams=new URLSearchParams(location.search);
    var supportSlug=(supportParams.get('juego')||'').trim();
    gtag('event','support_click',{{
      provider:supportProvider,
      link_url:href,
      source_page:location.pathname,
      support_context:supportSlug?'game':'general',
      game_slug:supportSlug
    }});
    return;
  }}

  if(href.indexOf('mailto:')===0){{
    gtag('event','contact_click',{{method:'email',link_url:href,source_page:location.pathname}});
  }} else if(href.indexOf('instagram.com/')!==-1){{
    gtag('event','outbound_social_click',{{platform:'instagram',link_url:href,source_page:location.pathname}});
  }} else if(href.indexOf('youtube.com/')!==-1 || href.indexOf('youtu.be/')!==-1){{
    gtag('event','outbound_social_click',{{platform:'youtube',link_url:href,source_page:location.pathname}});
  }}
}});
if(typeof gtag==='function' && (location.pathname==='/apoyar/' || location.pathname==='/apoyar')){{
  var supportViewParams=new URLSearchParams(location.search);
  var supportViewSlug=(supportViewParams.get('juego')||'').trim();
  gtag('event','support_page_view',{{
    support_provider:'ko-fi',
    source_page:location.pathname,
    support_context:supportViewSlug?'game':'general',
    game_slug:supportViewSlug
  }});
}}

(function(){{
  // Seguimiento de reproductores MP4 propios; GA4 Enhanced Measurement no los detecta como YouTube.
  document.querySelectorAll('video[data-pcga-video]').forEach(function(video){{
    var started=false, milestones={{}};
    var context={{game_num:video.dataset.gameNum||'',game_slug:video.dataset.gameSlug||'',video_title:video.dataset.videoTitle||'',video_location:video.dataset.videoLocation||'',video_url:video.querySelector('source')?.src||'',source_page:location.pathname}};
    function send(name,extra){{
      if(typeof gtag!=='function') return;
      gtag('event',name,Object.assign({{}},context,extra||{{}}));
    }}
    video.addEventListener('play',function(){{if(!started){{started=true;send('video_start',{{video_percent:0}});}}}});
    video.addEventListener('timeupdate',function(){{
      if(!isFinite(video.duration)||video.duration<=0)return;
      var pct=100*video.currentTime/video.duration;
      [25,50,75].forEach(function(n){{if(pct>=n&&!milestones[n]){{milestones[n]=true;send('video_progress',{{video_percent:n}});}}}});
    }});
    video.addEventListener('pause',function(){{if(!video.ended&&started)send('video_pause',{{video_percent:video.duration>0?Math.round(100*video.currentTime/video.duration):0}});}});
    video.addEventListener('ended',function(){{send('video_complete',{{video_percent:100}});}});
  }});
  document.addEventListener('click',function(e){{
    var link=e.target.closest('a[data-video-game-link]');
    if(link&&typeof gtag==='function')gtag('event','video_game_click',{{game_num:link.dataset.gameNum||'',game_slug:link.dataset.gameSlug||'',video_location:link.dataset.videoLocation||'',source_page:location.pathname,link_url:link.href}});
  }});
}})();
</script>
</body>
</html>
'''


def card(game: dict[str, Any], prefix: str = "", meta: str = "", *, compact: bool = False) -> str:
    url = game_href(game, prefix)
    img = resolved_primary_image(game)
    title = text(game.get("titulo"))
    game_id = str(game.get("url", "")).strip("/").split("/")[-1] or "game_unknown"
    tags = [game.get("formato", "")] + (game.get("plataforma") or [])[:2]
    tag_html = "".join(f'<span class="tag">{h(t)}</span>' for t in tags if t)
    meta_html = f'<small class="game-card-meta">{h(meta)}</small>' if meta else ""
    image_alt = edition_image_label(game, kind="cover")
    fallback_attrs = image_fallback_attributes(game, img)
    card_class = "game-card game-card-compact" if compact else "game-card"
    details = f'''<small>{h(text(game.get('genero')))}</small>
    {meta_html}'''
    if not compact:
        details += f'\n    <span class="tagrow">{tag_html}</span>'
    return f'''<a class="{card_class}" href="{h(url)}" data-game-link data-game-id="{h(game_id)}">
  <img src="{h(img)}" alt="{h(image_alt)}" loading="lazy" decoding="async" width="420" height="315" {fallback_attrs} />
  <span class="game-card-body">
    <strong>{h(title)}</strong>
    {details}
  </span>
</a>'''


SPANISH_MONTHS = ("", "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")

def parse_incorporation_date(game: dict[str, Any]) -> dt.date | None:
    raw = str(game.get("fecha_incorporacion") or "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
        return None
    try:
        return dt.date.fromisoformat(raw)
    except ValueError:
        return None

def incorporation_date_label(value: dt.date) -> str:
    return f"{value.day} de {SPANISH_MONTHS[value.month]} de {value.year}"

def dated_incorporations(games: list[dict[str, Any]]) -> list[tuple[dt.date, int, dict[str, Any]]]:
    """Devuelve incorporaciones publicables, ordenadas de más reciente a más antigua.

    Las fechas futuras se excluyen de las vistas de novedades: el validador ya las
    señala como WARN y no deben alterar la portada ni /incorporaciones/. Para
    varias altas en la misma fecha se conserva el orden original de juegos.json;
    ``list.sort`` es estable y por eso solo usamos la fecha como clave.
    """
    today = dt.date.today()
    dated: list[tuple[dt.date, int, dict[str, Any]]] = []
    for position, game in enumerate(games):
        value = parse_incorporation_date(game)
        if value is not None and value <= today:
            dated.append((value, position, game))
    dated.sort(key=lambda item: item[0], reverse=True)
    return dated

def incorporation_card(game: dict[str, Any], value: dt.date, prefix: str = "") -> str:
    return card(game, prefix, f"Incorporado · {incorporation_date_label(value)}")


def public_provenance(game: dict[str, Any]) -> dict[str, Any]:
    """Normaliza la procedencia pública sin exponer datos no previstos por el schema."""
    raw = game.get("procedencia")
    if not isinstance(raw, dict):
        return {"tipo": "", "nombre_publico": "", "redes": {"instagram": "", "facebook": "", "x": ""}}
    redes = raw.get("redes") if isinstance(raw.get("redes"), dict) else {}
    return {
        "tipo": str(raw.get("tipo") or "").strip(),
        "nombre_publico": str(raw.get("nombre_publico") or "").strip(),
        "redes": {
            "instagram": str(redes.get("instagram") or "").strip(),
            "facebook": str(redes.get("facebook") or "").strip(),
            "x": str(redes.get("x") or "").strip(),
        },
    }


def normalize_social_profile(network: str, value: str) -> tuple[str, str]:
    """Devuelve (URL navegable, identificador visible) para una red social.

    Instagram y X aceptan URL completa, ``@usuario`` o ``usuario``. Facebook
    acepta URL completa y, por comodidad, también alias simples; para esta red
    sigue siendo recomendable guardar la URL completa porque puede representar
    perfiles, páginas u otras rutas. Nunca se devuelve una URL relativa.
    """
    raw = str(value or "").strip()
    if not raw:
        return "", ""

    # Permite dominios escritos sin esquema, evitando que el navegador los trate
    # como rutas relativas a la ficha del juego.
    domain_prefixes = {
        "instagram": ("instagram.com/", "www.instagram.com/"),
        "facebook": ("facebook.com/", "www.facebook.com/"),
        "x": ("x.com/", "www.x.com/", "twitter.com/", "www.twitter.com/"),
    }
    lowered = raw.lower()
    if any(lowered.startswith(prefix) for prefix in domain_prefixes.get(network, ())):
        raw = "https://" + raw.lstrip("/")
        lowered = raw.lower()

    if lowered.startswith(("https://", "http://")):
        # Las RRSS se enlazan siempre por HTTPS. Conservamos la ruta proporcionada.
        href = re.sub(r"^http://", "https://", raw, flags=re.I)
        clean = href.split("?", 1)[0].split("#", 1)[0].rstrip("/")
        ident = clean.rsplit("/", 1)[-1]
        if ident and ident.lower() not in {"instagram.com", "facebook.com", "x.com", "twitter.com"}:
            if network in {"instagram", "x"} and not ident.startswith("@"):
                ident = "@" + ident
            return href, ident
        return href, ""

    # Shorthand amigable para catalogación: @usuario o usuario.
    ident = raw.lstrip("@").strip().strip("/")
    if not ident:
        return "", ""
    if network == "instagram":
        return f"https://www.instagram.com/{quote(ident, safe='._')}/", "@" + ident
    if network == "x":
        return f"https://x.com/{quote(ident, safe='_')}", "@" + ident
    if network == "facebook":
        return f"https://www.facebook.com/{quote(ident, safe='._-')}/", ident
    return "", ident


def social_identity_label(network: str, value: str) -> str:
    """Etiqueta compacta para RRSS, normalizando antes URL o usuario."""
    _, ident = normalize_social_profile(network, value)
    return ident or {"instagram": "Instagram", "facebook": "Facebook", "x": "X"}.get(network, network)


def provenance_html(game: dict[str, Any]) -> str:
    """Contenido de la fila Procedencia usando únicamente datos declarados públicos."""
    p = public_provenance(game)
    tipo = p["tipo"]
    nombre = p["nombre_publico"]
    redes = p["redes"]
    if not tipo and not nombre and not any(redes.values()):
        return ""
    parts: list[str] = []
    if tipo:
        parts.append(f'<span>{h(tipo)}</span>')
    if nombre:
        parts.append(f'<strong>{h(nombre)}</strong>')
    social_links: list[str] = []
    labels = {"instagram": "Instagram", "facebook": "Facebook", "x": "X"}
    for network in ("instagram", "facebook", "x"):
        raw_value = redes.get(network, "")
        if not raw_value:
            continue
        url, ident = normalize_social_profile(network, raw_value)
        if not url:
            continue
        label = f"{labels[network]} {ident}" if ident else labels[network]
        social_links.append(f'<a class="tag" href="{h(url)}" target="_blank" rel="noopener noreferrer">{h(label)}</a>')
    identity = " · ".join(parts)
    social = f'<span class="tagrow provenance-social">{"".join(social_links)}</span>' if social_links else ""
    if identity and social:
        return f'<span class="provenance-main">{identity}</span>{social}'
    return identity or social


def taxonomy_link(kind: str, value: str, prefix: str = "") -> str:
    return f'{home_href(prefix)}?{kind}={quote(value)}'


def list_values(value: Any) -> list[str]:
    """Normaliza campos que históricamente pueden aparecer como string o lista."""
    if value is None:
        return []
    if isinstance(value, (list, tuple, set)):
        return [str(v).strip() for v in value if str(v).strip()]
    raw = str(value).strip()
    return [raw] if raw else []


def entity_key(value: str) -> str:
    """Clave estable para agrupar diferencias solo tipográficas (acentos/caja)."""
    normalized = unicodedata.normalize("NFKD", str(value))
    normalized = "".join(ch for ch in normalized if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", normalized).strip().casefold()


def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", str(value))
    normalized = "".join(ch for ch in normalized if not unicodedata.combining(ch))
    normalized = normalized.casefold().replace("&", " y ")
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized).strip("-")
    return normalized or "sin-nombre"


def build_taxonomy_entities(games: list[dict[str, Any]], taxonomy: str) -> list[dict[str, Any]]:
    """Agrupa entidades del catálogo y fusiona variantes solo tipográficas."""
    cfg = TAXONOMIES[taxonomy]
    field = cfg["field"]
    grouped: dict[str, dict[str, Any]] = {}
    for game in games:
        # Evita contar dos veces una misma entidad dentro de una misma ficha.
        seen_in_game: set[str] = set()
        for value in list_values(game.get(field)):
            key = entity_key(value)
            if not key or key in seen_in_game:
                continue
            seen_in_game.add(key)
            entry = grouped.setdefault(key, {"variants": Counter(), "games": []})
            entry["variants"][value] += 1
            entry["games"].append(game)

    entities: list[dict[str, Any]] = []
    used_slugs: dict[str, str] = {}
    for key, data in grouped.items():
        # Preferimos la grafía más frecuente en el catálogo; empate: más descriptiva y estable.
        variants = data["variants"]
        name = sorted(variants, key=lambda v: (-variants[v], -len(v), v.casefold()))[0]
        route_slug = slugify(name)
        if route_slug in used_slugs and used_slugs[route_slug] != key:
            # Colisión real entre nombres distintos tras slugificar: sufijo determinista corto.
            suffix = hashlib.sha1(key.encode("utf-8")).hexdigest()[:6]
            route_slug = f"{route_slug}-{suffix}"
        used_slugs[route_slug] = key
        entities.append({
            "key": key,
            "name": name,
            "slug": route_slug,
            "count": len(data["games"]),
            "games": data["games"],
            "variants": sorted(variants),
        })
    return sorted(entities, key=lambda e: (-e["count"], e["name"].casefold()))


def taxonomy_coverage(games: list[dict[str, Any]], taxonomy: str) -> tuple[int, float]:
    """Devuelve fichas con dato y cobertura global del campo de una taxonomía."""
    if not games:
        return 0, 0.0
    field = TAXONOMIES[taxonomy]["field"]
    documented = sum(1 for game in games if list_values(game.get(field)))
    return documented, documented / len(games)


def taxonomy_is_publishable(games: list[dict[str, Any]], taxonomy: str, entities: list[dict[str, Any]] | None = None) -> bool:
    """Publica un hub solo cuando el campo tiene cobertura y alguna entidad útil."""
    cfg = TAXONOMIES[taxonomy]
    documented, _ = taxonomy_coverage(games, taxonomy)
    if documented < int(cfg.get("min_documented", 0)):
        return False
    entities = entities if entities is not None else build_taxonomy_entities(games, taxonomy)
    return any(entity["count"] >= cfg["min_count"] for entity in entities)


def build_taxonomy_lookup(games: list[dict[str, Any]]) -> dict[str, dict[str, dict[str, Any]]]:
    lookup: dict[str, dict[str, dict[str, Any]]] = {}
    for taxonomy, cfg in TAXONOMIES.items():
        entities = build_taxonomy_entities(games, taxonomy)
        if not taxonomy_is_publishable(games, taxonomy, entities):
            lookup[taxonomy] = {}
            continue
        lookup[taxonomy] = {
            e["key"]: e
            for e in entities
            if e["count"] >= cfg["min_count"]
        }
    return lookup


def entity_route(taxonomy: str, entity: dict[str, Any]) -> str:
    return TAXONOMY_ROUTE_OVERRIDES.get((taxonomy, entity["key"]), f'{taxonomy}/{entity["slug"]}/')


def entity_href(taxonomy: str, value: str, lookup: dict[str, dict[str, dict[str, Any]]], prefix: str = "") -> str | None:
    entity = lookup.get(taxonomy, {}).get(entity_key(value))
    if not entity:
        return None
    return prefix + entity_route(taxonomy, entity)


def entity_tag(taxonomy: str, value: str, lookup: dict[str, dict[str, dict[str, Any]]], prefix: str = "", css_class: str = "tag") -> str:
    href = entity_href(taxonomy, value, lookup, prefix)
    if href:
        return f'<a class="{h(css_class)}" href="{h(href)}">{h(value)}</a>'
    return f'<span class="{h(css_class)}">{h(value)}</span>'


def flatten_search_values(value: Any) -> list[str]:
    """Aplana valores JSON para construir el texto de búsqueda sin perder metadatos."""
    if value is None:
        return []
    if isinstance(value, dict):
        values: list[str] = []
        for item in value.values():
            values.extend(flatten_search_values(item))
        return values
    if isinstance(value, (list, tuple, set)):
        values: list[str] = []
        for item in value:
            values.extend(flatten_search_values(item))
        return values
    raw = str(value).strip()
    return [raw] if raw else []


TECHNICAL_GROUPS = ("requisitos", "tecnologias", "compatibilidad_hardware", "caracteristicas")
HARDWARE_STATUS = {
    "compatible": "Compatible",
    "compatible_con_limitaciones": "Compatible con limitaciones",
    "solo_software": "Solo software",
    "software_recomendado": "Software recomendado",
    "sin_aceleracion_3d": "Sin aceleración 3D",
    "incompatible": "Incompatible",
    "incidencias_documentadas": "Incidencias documentadas",
    "actualizacion_recomendada": "Actualizar controladores",
}
SOURCE_TYPES = {
    "documentacion_digital_original": "Documentación digital original",
    "documentacion_fisica": "Documentación física",
    "prueba_laboratorio": "Prueba del laboratorio",
    "fuente_externa": "Fuente externa",
}


def technical_requirement_pairs(profile: dict[str, Any]) -> list[tuple[str, str]]:
    """Presentación de valores normalizados con unidades; no rellena datos ausentes."""
    pairs = []
    cpu = profile.get("cpu", {})
    if cpu.get("modelo"):
        pairs.append(("Procesador", str(cpu["modelo"]) + (f" {cpu['frecuencia_mhz']} MHz" if cpu.get("frecuencia_mhz") else "")))
    for key, label, unit in (
        ("sistemas_operativos", "Sistema operativo", ""), ("ram_mb", "RAM", " MB"),
        ("almacenamiento_mb", "Almacenamiento", " MB"), ("graficos", "Gráficos", ""),
        ("memoria_grafica_mb", "Memoria gráfica", " MB"), ("color_bits", "Color", " bits"),
        ("unidad_optica", "Unidad óptica", ""), ("sonido", "Sonido", ""),
        ("perifericos", "Periféricos", ""), ("otros", "Otros", ""),
    ):
        if profile.get(key) is not None:
            value = text(profile[key], "")
            if value:
                pairs.append((label, value + unit))
    return pairs


def technical_characteristic_value(item: dict[str, Any]) -> str:
    resolutions = ", ".join(f"{r['ancho']} × {r['alto']}" for r in item.get("resoluciones", []))
    return " · ".join(v for v in (text(item.get("valor"), ""), resolutions) if v)


def technical_search_values(game: dict[str, Any]) -> list[str]:
    tech = game.get("informacion_tecnica") or {}
    values = flatten_search_values(tech)
    for profile in tech.get("requisitos", []):
        values.extend(value for _, value in technical_requirement_pairs(profile))
    for item in tech.get("compatibilidad_hardware", []):
        values.append(HARDWARE_STATUS.get(item.get("estado"), item.get("estado", "")))
    for item in tech.get("caracteristicas", []):
        values.append(technical_characteristic_value(item))
        values.extend(f"{r['ancho']}x{r['alto']}" for r in item.get("resoluciones", []))
    return values


def validate_technical_sources(game: dict[str, Any]) -> list[str]:
    """Comprueba referencias internas que JSON Schema no puede expresar."""
    if "informacion_tecnica" not in game:
        return []
    tech = game["informacion_tecnica"]
    if not isinstance(tech, dict):
        return ["informacion_tecnica debe ser un objeto"]
    sources = tech.get("fuentes", [])
    if not isinstance(sources, list):
        return ["fuentes debe ser una lista"]
    ids = [f.get("id") for f in sources if isinstance(f, dict) and isinstance(f.get("id"), str)]
    errors = []
    if len(ids) != len(sources):
        errors.append("fuente sin identificador válido")
    if len(ids) != len(set(ids)):
        errors.append("identificadores de fuente duplicados")
    for group in TECHNICAL_GROUPS:
        records = tech.get(group, [])
        if not isinstance(records, list):
            errors.append(f"{group}: debe ser una lista")
            continue
        for record in records:
            if not isinstance(record, dict) or record.get("fuente") not in ids:
                errors.append(f"{group}: fuente no definida")
    return errors


def technical_information_html(game: dict[str, Any]) -> str:
    tech = game.get("informacion_tecnica") or {}
    if not any(tech.get(k) for k in (*TECHNICAL_GROUPS, "fuentes")):
        return ""
    sources = {f["id"]: f for f in tech.get("fuentes", [])}
    def source_note(item):
        ref = item.get("fuente", "")
        source = sources.get(ref, {})
        label = " · ".join(str(v) for v in (source.get("nombre"), source.get("soporte"), item.get("seccion")) if v)
        return f'<small class="tech-source"><a href="#fuente-tecnica-{h(ref)}">{h(label or ref)}</a></small>' if ref else ""
    def wrap(title, inner, collapsed=False):
        if not inner:
            return ""
        if collapsed:
            return f'<details class="tech-group"><summary>{h(title)}</summary>{inner}</details>'
        return f'<section class="tech-group"><h3>{h(title)}</h3>{inner}</section>'
    groups = []
    profiles = []
    for item in tech.get("requisitos", []):
        nivel = {"minimo":"Mínimos", "recomendado":"Recomendados", "no_especificado":"No especificado"}.get(item.get("nivel"), "")
        heading = " · ".join(v for v in (nivel, item.get("modo")) if v)
        pairs = "".join(f'<dt>{h(label)}</dt><dd>{h(value)}</dd>' for label, value in technical_requirement_pairs(item))
        profiles.append(f'<section class="tech-profile"><h4>{h(heading)}</h4><dl>{pairs}</dl>{source_note(item)}</section>')
    groups.append(wrap("Requisitos documentados", '<div class="tech-profiles">' + "".join(profiles) + '</div>' if profiles else ""))
    rows = []
    for item in tech.get("tecnologias", []):
        name = " ".join(v for v in (item.get("nombre"), item.get("version")) if v)
        detail = f'<p>{h(item["detalle"])}</p>' if item.get("detalle") else ""
        rows.append(f'<li><strong>{h(name)}</strong> <span class="tech-muted">· {h(item.get("categoria", ""))}</span>{detail}{source_note(item)}</li>')
    groups.append(wrap("Tecnologías", '<ul class="tech-items">' + "".join(rows) + '</ul>' if rows else ""))
    rows = []
    for item in tech.get("compatibilidad_hardware", []):
        status = HARDWARE_STATUS.get(item.get("estado"), item.get("estado", ""))
        rows.append(f'<tr><td><strong>{h(item["modelo"])}</strong><small>{h(item["tipo"])}</small></td><td>{h(status)}</td><td>{h(item.get("detalle", ""))}{source_note(item)}</td></tr>')
    groups.append(wrap(f'Compatibilidad de hardware ({len(rows)})', '<div class="tech-table-wrap"><table class="tech-table"><thead><tr><th scope="col">Hardware</th><th scope="col">Estado documentado</th><th scope="col">Observaciones y fuente</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table></div>' if rows else "", True))
    rows = []
    for item in tech.get("caracteristicas", []):
        rows.append(f'<li><strong>{h(item["nombre"])}</strong><p>{h(technical_characteristic_value(item))}</p>{source_note(item)}</li>')
    groups.append(wrap("Características técnicas", '<ul class="tech-items">' + "".join(rows) + '</ul>' if rows else "", True))
    rows = []
    for ref, source in sources.items():
        fields = [SOURCE_TYPES.get(source.get("tipo"), source.get("tipo")), source.get("soporte"),
                  source.get("idioma"), ("Fecha del documento: " + source["fecha_documento"]) if source.get("fecha_documento") else None,
                  ("Versión documentada del juego: " + source["version_juego"]) if source.get("version_juego") else None, source.get("referencia")]
        rows.append(f'<li id="fuente-tecnica-{h(ref)}"><strong>{h(source["nombre"])}</strong><p>{h(" · ".join(str(v) for v in fields if v))}</p></li>')
    groups.append(wrap("Fuentes documentales", '<ul class="tech-items">' + "".join(rows) + '</ul>' if rows else ""))
    return ('<section class="content-card technical-information" id="informacion-tecnica"><h2>Información técnica documentada</h2>'
            '<p class="tech-intro">Datos de las fuentes indicadas de esta edición. La compatibilidad declarada en la documentación original no equivale a una prueba de PC Game Archive.</p>'
            + "".join(groups) + '</section>')


def build_search_index(games: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Genera el índice de búsqueda global en cliente."""
    index: list[dict[str, Any]] = []
    searchable_fields = (
        "num", "titulo", "plataforma", "formato", "genero", "desarrollador",
        "distribuidor", "ean", "descripcion", "requisitos_sistema", "incluye", "serie", "tags", "preservacion",
        # Fase 10B: nuevos metadatos. Mientras estén vacíos no alteran el índice
        # generado; cuando se documenten pasan a formar parte de la búsqueda global.
        "anio", "mercado", "idioma", "soporte", "tipo_edicion",
    )
    for g in games:
        search_values: list[str] = []
        for field in searchable_fields:
            search_values.extend(flatten_search_values(g.get(field)))
        search_values.extend(technical_search_values(g))
        item = {
            "titulo": g.get("titulo", ""),
            "url": site_path(str(g.get("url", ""))),
            "imagen": resolved_primary_image(g),
            "formato": g.get("formato", ""),
            "serie": list_values(g.get("serie")),
            "genero": list_values(g.get("genero")),
            "plataforma": list_values(g.get("plataforma")),
            "desarrollador": list_values(g.get("desarrollador")),
            "distribuidor": list_values(g.get("distribuidor")),
            "search_text": " ".join(search_values),
        }
        # Mantiene compatibilidad byte a byte cuando los nuevos campos están
        # vacíos, pero expone sus valores al filtro de taxonomía cuando existen.
        anio = str(g.get("anio") or "").strip()
        if anio:
            item["anio"] = anio
        for field in ("mercado", "idioma", "soporte", "tipo_edicion"):
            values = list_values(g.get(field))
            if values:
                item[field] = values
        index.append(item)
    return index


F18_CSS = """
.news-feature{display:block;overflow:hidden;background:#fff;border:1px solid var(--bd);border-radius:20px;margin:16px 0 22px}
.news-feature[hidden]{display:none!important}.news-feature-copy{padding:24px 26px}.news-feature-copy time{font-size:13px;color:#555}.news-feature-copy h3{font-size:clamp(23px,3vw,34px);line-height:1.17;margin:10px 0}.news-feature-copy p:not(.eyebrow){line-height:1.65}.pcga-news-card[hidden]{display:none!important}
.news-article-page{padding-bottom:48px}.news-article-content{line-height:1.75}.news-article-content p{margin:0 0 18px}.news-article-content h2,.news-article-content h3{margin:28px 0 12px}.news-article-content h2:first-child{margin-top:0}.news-article-gallery{margin-top:28px}.news-article-back{margin-top:28px}
@media(max-width:700px){.news-feature-copy{padding:20px}}
.pcga-search-mode .news-feature{display:none!important}
"""
F18_JS = r"""(()=>{'use strict';
const feature=document.getElementById('pcga-feature');if(!feature)return;
const start=feature.dataset.start;if(!/^\d{4}-\d{2}-\d{2}$/.test(start))return;
const today=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Madrid',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date());
const day=(s)=>Date.parse(s+'T00:00:00Z')/86400000;
const elapsed=day(today)-day(start);const active=elapsed>=0&&elapsed<14;
feature.hidden=!active;
const cards=[...document.querySelectorAll('.pcga-news-card')];
if(active){const duplicate=cards.find(c=>c.dataset.newsUrl===feature.dataset.newsUrl);if(duplicate)duplicate.hidden=true;}
let shown=0;for(const card of cards){if(card.hidden)continue;card.hidden=shown++>=4;}
})();
"""

def write_assets(out: Path, games: list[dict[str, Any]]) -> None:
    (out / "assets/css").mkdir(parents=True, exist_ok=True)
    (out / "assets/js").mkdir(parents=True, exist_ok=True)
    (out / "assets/css/styles.css").write_text(CSS + F18_CSS + """
/* Guías PCGA: las capturas no modifican nunca la anchura del documento. */
.landing-editorial { min-width:0; max-width:100%; overflow-wrap:anywhere; }
.landing-editorial p:has(> img.doc-inline-image) { max-width:100%; min-width:0; text-align:center; }
.landing-editorial img.doc-inline-image {
  display:block !important;
  box-sizing:border-box;
  width:auto !important;
  height:auto !important;
  max-width:100% !important;
  max-height:440px !important;
  object-fit:contain;
  margin:18px auto;
  border:1px solid var(--bd);
  border-radius:12px;
}
.landing-editorial pre { max-width:100%; overflow-x:auto; }
@media(max-width:700px) {
  .landing-editorial img.doc-inline-image { max-height:300px !important; }
}
/* Documentación: todos los bloques comparten el ancho interior completo. */
.documentation-article-page > .wrap {max-width:1120px;}
.documentation-article-page .page-head .lead {max-width:100%;}
.documentation-article.content-card {padding:clamp(18px,3.2vw,40px); line-height:1.75; font-size:16px;}
.documentation-article > * {min-width:0; max-width:100%;}
.documentation-article > :is(p,ul,ol,blockquote,h1,h2,h3,h4,h5,h6) {width:100%; max-width:100%; margin-inline:0;}
.documentation-article > p {margin-block:0 1.15em;}
.documentation-article > :is(ul,ol) {padding-inline-start:1.6em; margin-block:0 1.25em;}
.documentation-article li + li {margin-top:.35em;}
.documentation-article > :is(h2,h3,h4,h5,h6) {line-height:1.3; margin-block:1.65em .65em;}
.documentation-article > h2 {font-size:clamp(22px,2.4vw,27px); padding-bottom:.4em; border-bottom:1px solid var(--bd);}
.documentation-article > h3 {font-size:20px;}
.documentation-article > :first-child {margin-top:0;}
.documentation-article > p:has(> img.doc-inline-image) {max-width:100%; margin-block:24px;}
.documentation-article img.doc-inline-image {max-height:none !important; margin:0 auto;}
.documentation-article > pre {width:100%; padding:16px 18px; margin:22px 0; background:#f5f5f3; border:1px solid var(--bd); border-radius:10px; font-size:14px; line-height:1.6; overflow-x:auto; white-space:pre; overflow-wrap:normal;}
.documentation-article :not(pre) > code {background:#f0f0ee; border-radius:4px; padding:.12em .28em; overflow-wrap:anywhere;}
.documentation-article > blockquote {padding:12px 18px; border-left:3px solid #777; background:#f5f5f3; border-radius:0 8px 8px 0;}
.documentation-article blockquote p {margin:0; max-width:none;}
.documentation-article .doc-table-scroll {width:100%; overflow-x:auto; margin:22px 0; border:1px solid var(--bd); border-radius:10px;}
.documentation-article .doc-table {width:100%; border-collapse:collapse; text-align:left; font-size:15px; line-height:1.55;}
.documentation-article .doc-table :is(th,td) {padding:11px 14px; vertical-align:top; text-align:left; border-bottom:1px solid var(--bd); overflow-wrap:anywhere;}
.documentation-article .doc-table th {background:#efefed; font-weight:750;}
.documentation-article .doc-table tbody tr:nth-child(even) {background:#fafaf9;}
.documentation-article .doc-table tbody tr:last-child td {border-bottom:0;}
.documentation-article hr {border:0; border-top:1px solid var(--bd); margin:28px 0;}
@media(max-width:600px) {
  .documentation-article-page > .wrap {padding-inline:12px;}
  .documentation-article.content-card {padding:16px; font-size:15px; margin-top:14px;}
  .documentation-article-page .page-head h1 {font-size:clamp(26px,7vw,36px); overflow-wrap:anywhere;}
  .documentation-article .doc-table {min-width:420px; font-size:14px;}
  .documentation-article .doc-table :is(th,td) {padding:9px 11px;}
  .documentation-article > pre {padding:12px; font-size:13px;}
}

""", encoding="utf-8")
    (out / "assets/js/destacados.js").write_text(F18_JS, encoding="utf-8")
    search_index_js = "window.PCGA_SEARCH_INDEX=" + json.dumps(build_search_index(games), ensure_ascii=False, separators=(",", ":")) + ";\n"
    (out / "assets/js/search-index.js").write_text(search_index_js, encoding="utf-8")
    (out / "assets/js/catalogo.js").write_text(JS, encoding="utf-8")
    (out / "assets/js/galeria-ficha.js").write_text(PIECE_GALLERY_JS, encoding="utf-8")



def catalog_page_route(page_number: int) -> str:
    # URL canónica de una página del catálogo estático.
    return "catalogo/" if page_number <= 1 else f"catalogo/pagina/{page_number}/"


def pagination_numbers(current: int, total: int) -> list[int | None]:
    # Ventana compacta de páginas. None representa un separador visual.
    if total <= 9:
        return list(range(1, total + 1))
    keep = {1, 2, total - 1, total, current - 2, current - 1, current, current + 1, current + 2}
    values = sorted(n for n in keep if 1 <= n <= total)
    result: list[int | None] = []
    previous = 0
    for number in values:
        if previous and number - previous > 1:
            result.append(None)
        result.append(number)
        previous = number
    return result


def pagination_html(current: int, total: int, route_for_page=catalog_page_route, label: str = "Paginación del catálogo") -> str:
    # Navegación mediante enlaces HTML reales, independiente de JavaScript.
    if total <= 1:
        return ""
    parts: list[str] = []
    if current > 1:
        parts.append(f'<a class="pagination-prev" href="{h(site_path(route_for_page(current - 1)))}" rel="prev">← Anterior</a>')
    for number in pagination_numbers(current, total):
        if number is None:
            parts.append('<span class="pagination-gap" aria-hidden="true">…</span>')
        elif number == current:
            parts.append(f'<span class="pagination-current" aria-current="page">{number}</span>')
        else:
            parts.append(f'<a href="{h(site_path(route_for_page(number)))}" aria-label="Página {number}">{number}</a>')
    if current < total:
        parts.append(f'<a class="pagination-next" href="{h(site_path(route_for_page(current + 1)))}" rel="next">Siguiente →</a>')
    return f'<nav class="pagination" aria-label="{h(label)}">' + "".join(parts) + '</nav>'


def catalog_breadcrumb_jsonld(base_url: str, page_number: int) -> dict[str, Any]:
    items = [
        {"@type":"ListItem","position":1,"name":"Inicio","item":abs_url(base_url, "")},
        {"@type":"ListItem","position":2,"name":"Catálogo","item":abs_url(base_url, "catalogo/")},
    ]
    if page_number > 1:
        items.append({"@type":"ListItem","position":3,"name":f"Página {page_number}","item":abs_url(base_url, catalog_page_route(page_number))})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}


def generate_catalog_pages(games: list[dict[str, Any]], out: Path, base_url: str) -> None:
    # Genera una serie paginada rastreable que complementa el scroll infinito de la portada.
    root = out / "catalogo"
    if root.exists():
        shutil.rmtree(root)
    total_games = len(games)
    total_pages = max(1, math.ceil(total_games / CATALOG_PAGE_SIZE))
    for page_number in range(1, total_pages + 1):
        start = (page_number - 1) * CATALOG_PAGE_SIZE
        end = min(start + CATALOG_PAGE_SIZE, total_games)
        page_games = games[start:end]
        route = catalog_page_route(page_number)
        prefix = rel_prefix_for(route + "index.html")
        cards = "\n".join(card(game, prefix) for game in page_games)
        page_suffix = "" if page_number == 1 else f" · Página {page_number}"
        title = f"Catálogo de videojuegos de PC{page_suffix} · {SITE_NAME}"
        description = truncate(
            f"Catálogo físico de videojuegos de PC de {SITE_NAME}{page_suffix.lower()}: Big Box, CD/DVD, Jewel Case, MS-DOS y Windows clásicos.",
            155,
        )
        breadcrumb_tail = "" if page_number == 1 else f" / <span>Página {page_number}</span>"
        pagination = pagination_html(page_number, total_pages)
        body = f'''<main class="wrap">
  <nav class="breadcrumbs"><a href="{home_href(prefix)}">Inicio</a> / <a href="{h(site_path('catalogo/'))}">Catálogo</a>{breadcrumb_tail}</nav>
  <div class="page-head">
    <p class="eyebrow">Catálogo completo · Página {page_number} de {total_pages}</p>
    <h1>Catálogo de videojuegos de PC{h(page_suffix)}</h1>
    <p class="lead">Explora el archivo mediante páginas HTML rastreables. Cada edición enlaza directamente con su ficha documental y esta navegación complementa el scroll infinito de la portada.</p>
  </div>
  <section>
    <div class="section-head"><h2>Ediciones documentadas</h2><a href="{home_href(prefix)}">Buscar y filtrar</a></div>
    <p class="count">Mostrando {start + 1}–{end} de {total_games} juegos.</p>
    <div class="grid cards">{cards}</div>
    {pagination}
  </section>
</main>'''
        jsonld = [
            organization_jsonld(base_url),
            collection_jsonld(base_url, route, f"Catálogo de videojuegos de PC{page_suffix}", description, page_games),
            catalog_breadcrumb_jsonld(base_url, page_number),
        ]
        target = out / route / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            layout(title, description, abs_url(base_url, route), "catalogo/", body, prefix=prefix, subtitle="Catálogo físico de videojuegos de PC", jsonld=jsonld),
            encoding="utf-8",
        )


def news_href(url: str, prefix: str = "") -> str:
    if re.match(r"^(?:https?://|mailto:)", url, flags=re.IGNORECASE) or url.startswith("/"):
        return url
    return prefix + url


def news_entry_html(item: dict[str, Any], prefix: str = "", compact: bool = False) -> str:
    formatted = format_spanish_date(item["fecha"])
    title = h(item["titulo"])
    description = h(item.get("descripcion", ""))
    url = str(item.get("url", "") or "").strip()
    href = news_href(url, prefix) if url else ""
    title_html = f'<a href="{h(href)}">{title}</a>' if url else title
    description_html = f'<p>{description}</p>' if description else ""
    action_html = f'<a class="news-link" href="{h(href)}">Ver más →</a>' if url and not compact else ""
    cls = "news-item news-item-compact" if compact else "news-item"
    return (
        f'<article class="{cls}">'
        f'<time datetime="{h(item["fecha"])}">{h(formatted)}</time>'
        f'<h3>{title_html}</h3>'
        f'{description_html}'
        f'{action_html}'
        '</article>'
    )


def featured_news(news: list[dict[str, Any]]) -> dict[str, Any] | None:
    # Seleccionar la última marcada, NO rescatar noticias más antiguas al caducar.
    marked = [item for item in news if item.get("destacado")]
    return max(marked, key=lambda item: item["_fecha"]) if marked else None


def validate_news_assets(news: list[dict[str, Any]], project_root: Path) -> None:
    for item in news:
        for image in item["_imagen_fuente"]:
            if not (project_root / image).is_file():
                raise ValueError(f"Imagen de novedad no encontrada: {image}")
        if item["contenido"]:
            source = project_root / item["contenido"]
            if not source.is_file():
                raise ValueError(f"Contenido de novedad no encontrado: {source}")
            markdown_to_safe_html(source.read_text(encoding="utf-8"))


def generate_news_articles(news: list[dict[str, Any]], out: Path, project_root: Path, base_url: str) -> None:
    for item in news:
        if not item["contenido"]:
            continue
        route = item["url"]
        prefix = rel_prefix_for(route + "index.html")
        content = markdown_to_safe_html((project_root / item["contenido"]).read_text(encoding="utf-8"))
        images = item["imagen"]
        gallery = "".join(
            f'<figure class="gallery-item"><a class="gallery-link" href="{h(prefix + path)}" target="_blank" rel="noopener noreferrer" aria-label="Abrir fotografía {i} de {len(images)} a tamaño completo">'
            f'<img src="{h(prefix + path)}" alt="{h(item["titulo"])} — fotografía {i} de {len(images)}" loading="lazy" decoding="async" width="480" height="360"></a>'
            f'<figcaption>Fotografía {i} de {len(images)}</figcaption></figure>'
            for i, path in enumerate(images, 1)
        )
        gallery_html = f'<section class="content-card news-article-gallery" aria-label="Fotografías del acontecimiento"><h2>Galería fotográfica</h2><div class="gallery">{gallery}</div></section>' if gallery else ""
        body = f"""<main class="wrap game-detail news-article-page">
  <nav class="breadcrumbs" aria-label="Migas de pan"><a href="{home_href(prefix)}">Inicio</a> / <a href="{prefix}novedades/">Novedades</a> / <span>{h(item["titulo"])}</span></nav>
  <section class="content-card">
    <p class="eyebrow">Acontecimientos del archivo</p>
    <h1>{h(item["titulo"])}</h1>
    <p class="lead">{h(item["descripcion"])}</p>
    <p><time datetime="{h(item["fecha"])}">{h(format_spanish_date(item["fecha"]))}</time></p>
    <div class="news-article-content">{content}</div>
  </section>
  {gallery_html}
  <div class="news-article-back"><a class="button button-secondary" href="{prefix}novedades/">Volver a novedades</a></div>
</main>"""
        jsonld = [{"@context":"https://schema.org", "@type":"Article", "headline":item["titulo"], "description":item["descripcion"], "datePublished":item["fecha"], "mainEntityOfPage":abs_url(base_url, route)}]
        output = out / route / "index.html"
        output.parent.mkdir(parents=True,exist_ok=True)
        output.write_text(layout(item["titulo"] + " · PC Game Archive", item["descripcion"], abs_url(base_url, route), "novedades/", body, prefix=prefix, image=abs_url(base_url, images[0]) if images else None, jsonld=jsonld), encoding="utf-8")


def generate_news(news: list[dict[str, Any]], out: Path, base_url: str) -> None:
    route = "novedades/"
    prefix = rel_prefix_for(route + "index.html")
    entries = "\n".join(news_entry_html(item, prefix) for item in news)
    if not entries:
        entries = '<p class="news-empty">Todavía no hay novedades publicadas.</p>'
    desc = "Últimas novedades de PC Game Archive: nuevas incorporaciones, documentación, guías de compatibilidad, preservación y evolución del archivo."
    body = f'''<main>
  <section class="wrap page-head">
    <nav class="breadcrumbs" aria-label="Migas de pan"><a href="{home_href(prefix)}">Inicio</a> / Novedades</nav>
    <p class="eyebrow">Actividad del archivo</p>
    <h1>Novedades</h1>
    <p class="lead">Un registro cronológico de las incorporaciones, guías, trabajos de preservación y cambios relevantes de PC Game Archive.</p>
  </section>
  <section class="wrap news-page" aria-label="Histórico de novedades">
    <div class="news-list">{entries}</div>
  </section>
</main>'''
    target = out / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(layout("Novedades · PC Game Archive", desc, abs_url(base_url, route), route, body, prefix=prefix, subtitle="Actividad y evolución del archivo"), encoding="utf-8")


def documentation_breadcrumb_jsonld(base_url: str) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": abs_url(base_url, "")},
            {"@type": "ListItem", "position": 2, "name": "Documentación", "item": abs_url(base_url, "documentacion/")},
        ],
    }


def documentation_article_breadcrumb_jsonld(base_url: str, document: dict[str, Any]) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": abs_url(base_url, "")},
            {"@type": "ListItem", "position": 2, "name": "Documentación", "item": abs_url(base_url, "documentacion/")},
            {"@type": "ListItem", "position": 3, "name": DOCUMENTATION_CATEGORIES[document["categoria"]]["label"], "item": abs_url(base_url, DOCUMENTATION_AREA_ROUTES[document["categoria"]])},
            {"@type": "ListItem", "position": 4, "name": document["titulo"], "item": abs_url(base_url, document["url"])},
        ],
    }


def generate_documentation_pages(documents: list[dict[str, Any]], games: list[dict[str, Any]], out: Path, project_root: Path, base_url: str) -> None:
    game_lookup = {str(g.get("url", "")).strip(): g for g in games}
    document_lookup = {d["id"]: d for d in documents}
    incoming: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for d in documents:
        for reference in d["referencias_documentales"]:
            incoming[reference].append(d)
    for document in documents:
        route = document["url"]
        prefix = rel_prefix_for(route + "index.html")
        source = resolve_document_source(project_root, document)
        article_html = markdown_to_safe_html(source.read_text(encoding="utf-8"))
        cfg = DOCUMENTATION_CATEGORIES[document["categoria"]]
        updated = document.get("actualizado", "") or document["fecha"]
        description = document.get("descripcion", "") or f"{document['titulo']} · PC Game Archive"
        related = ""
        if document["juegos"]:
            links: list[str] = []
            for game_url in document["juegos"]:
                game = game_lookup[game_url]
                label = text(game.get("titulo"), game_url)
                num = str(game.get("num") or "000000")
                links.append(
                    f'<li><a href="{prefix}{h(game_url)}"><strong>{h(label)}</strong></a>'
                    f'<br><span class="count">Ficha #{h(num)}</span></li>'
                )
            related = (
                '<aside class="content-card text-section"><h2>Piezas relacionadas</h2>'
                '<p>Este documento está vinculado explícitamente a las siguientes ediciones del archivo.</p>'
                f'<ul>{"".join(links)}</ul></aside>'
            )
        def document_links(items: list[dict[str, Any]], heading: str) -> str:
            if not items:
                return ""
            links = "".join(
                f'<li><a href="{prefix}{h(d["url"])}"><strong>{h(d["titulo"])}</strong></a></li>'
                for d in items
            )
            return f'<aside class="content-card text-section"><h2>{h(heading)}</h2><ul>{links}</ul></aside>'
        references_html = document_links([document_lookup[r] for r in document["referencias_documentales"]], "Documentación de referencia")
        incoming_html = document_links(incoming.get(document["id"], []), "Documentos que utilizan o citan esta guía")
        technical_breadcrumb = f' / <a href="{prefix}{DOCUMENTATION_AREA_ROUTES[document["categoria"]]}">{h(cfg["label"])}</a>' 
        related_sections = "\n    ".join(section for section in (references_html, incoming_html, related) if section)
        body = f"""<main class="documentation-article-page">
  <section class="wrap page-head">
    <nav class="breadcrumbs" aria-label="Migas de pan"><a href="{home_href(prefix)}">Inicio</a> / <a href="{prefix}documentacion/">Documentación</a>{technical_breadcrumb} / <span>{h(document['titulo'])}</span></nav>
    <p class="eyebrow">{h(cfg['label'])}</p>
    <h1>{h(document['titulo'])}</h1>
    <p class="lead">{h(description)}</p>
    <p class="count">Publicado: {h(format_spanish_date(document['fecha']))} · Última revisión: {h(format_spanish_date(updated))}</p>
  </section>
  <section class="wrap">
    <article class="content-card landing-editorial documentation-article">{article_html}</article>
    {related_sections}
  </section>
</main>"""
        jsonld = [
            {
                "@context": "https://schema.org",
                "@type": "TechArticle",
                "headline": document["titulo"],
                "description": description,
                "datePublished": document["fecha"],
                "dateModified": updated,
                "url": abs_url(base_url, route),
                "publisher": {"@type": "Organization", "name": "PC Game Archive", "url": abs_url(base_url, "")},
            },
            documentation_article_breadcrumb_jsonld(base_url, document),
        ]
        # Conservar las imágenes locales referenciadas por la guía también cuando
        # el generador se ejecuta con --out en un directorio independiente.
        # La fuente de verdad de cada imagen es la carpeta img/ de la ruta
        # documental, no la carpeta donde reside el Markdown.
        for relative_image in set(re.findall(r'!\[[^\]]*\]\(\./(img/[A-Za-z0-9_.-]+\.(?:png|jpg|jpeg|webp))\)', source.read_text(encoding="utf-8"), flags=re.IGNORECASE)):
            source_image = project_root / route / relative_image
            target_image = out / route / relative_image
            if not source_image.is_file():
                raise FileNotFoundError(f"Imagen documental no encontrada: {source_image}")
            if source_image.resolve() != target_image.resolve():
                target_image.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source_image, target_image)
        target = out / route / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            layout(f"{document['titulo']} · PC Game Archive", description, abs_url(base_url, route), route, body, prefix=prefix, subtitle=cfg["label"], jsonld=jsonld),
            encoding="utf-8",
        )


def documentation_page_route(key: str, page: int = 1) -> str:
    route = DOCUMENTATION_AREA_ROUTES[key]
    return route if page == 1 else f"{route}pagina/{page}/"


def documentation_area_routes(documents: list[dict[str, Any]]) -> list[str]:
    counts = Counter(d["categoria"] for d in documents)
    return [documentation_page_route(key, page) for key in DOCUMENTATION_CATEGORIES
            for page in range(1, math.ceil(counts[key] / DOCUMENTATION_PAGE_SIZE) + 1)]


def documentation_records(documents: list[dict[str, Any]], games: list[dict[str, Any]]) -> list[dict[str, Any]]:
    lookup = {g["url"]: g for g in games if g.get("url")}
    records = []
    platform_labels = {"MsDos": "MS-DOS", "Win3.x": "Windows 3.x", "Win95": "Windows 95", "Win98": "Windows 98"}
    for d in documents:
        related = [lookup[u] for u in d.get("juegos", []) if u in lookup]
        facets = {k: list(v) for k, v in d.get("facetas", {}).items()}
        for key, field in (("plataforma", "plataforma"), ("soporte", "soporte"), ("anio", "anio")):
            values = set()
            for game in related:
                value = game.get(field) or []
                for item in (value if isinstance(value, list) else [value]):
                    if str(item).strip():
                        values.add(platform_labels.get(str(item), str(item)) if key == "plataforma" else str(item))
            facets[key] = sorted(values)
        facets["categoria"] = [d["categoria"]]
        records.append({"id": d["id"], "titulo": d["titulo"], "descripcion": d.get("descripcion", ""), "url": d["url"],
                        "categoria": d["categoria"], "label": DOCUMENTATION_CATEGORIES[d["categoria"]]["label"],
                        "fecha": d["fecha"], "actualizado": d.get("actualizado") or d["fecha"],
                        "fecha_texto": format_spanish_date(d["fecha"]), "juegos": [g.get("titulo", "") for g in related],
                        "facetas": facets})
    return sorted(records, key=lambda r: (r["fecha"], r["titulo"].casefold(), r["id"]), reverse=True)


def documentation_entry(d: dict[str, Any], prefix: str) -> str:
    return (f'<article class="documentation-entry"><p class="eyebrow">{h(DOCUMENTATION_CATEGORIES[d["categoria"]]["label"])} · {h(format_spanish_date(d["fecha"]))}</p>'
            f'<h3><a href="{prefix}{h(d["url"])}">{h(d["titulo"])}</a></h3><p>{h(d.get("descripcion", ""))}</p></article>')


def documentation_search_form(prefix: str) -> str:
    return f'''<form class="doc-global-search" action="{prefix}{DOCUMENTATION_SEARCH_ROUTE}" method="get" role="search">
<label for="doc-global-query">Buscar en toda la biblioteca</label><div class="doc-search-line"><input type="search" name="q" id="doc-global-query" placeholder="Título, videojuego, herramienta…"><button class="button" type="submit">Buscar</button></div></form>'''


def documentation_category_links(documents: list[dict[str, Any]], prefix: str, active: str = "") -> str:
    counts = Counter(d["categoria"] for d in documents)
    return '<nav class="doc-area-nav" aria-label="Áreas documentales">' + "".join(
        f'<a href="{prefix}{route}"' + (' aria-current="page"' if key == active else '') + f'>{h(DOCUMENTATION_CATEGORIES[key]["label"])} ({counts[key]})</a>'
        for key, route in DOCUMENTATION_AREA_ROUTES.items() if counts[key]) + '</nav>'


def generate_documentation_hub(documents: list[dict[str, Any]], out: Path, base_url: str) -> None:
    route = "documentacion/"
    prefix = rel_prefix_for(route + "index.html")
    # Las áreas de portada son una vista editorial; las categorías, rutas y
    # relaciones del índice siguen siendo la fuente de verdad.
    game_docs = [d for d in documents if d.get("juegos")]
    environment_docs = [d for d in documents if not d.get("juegos") and d["categoria"] == "tecnica"]
    method_docs = [d for d in documents if not d.get("juegos") and d["categoria"] != "tecnica"]
    areas = (
        ("videojuegos", "Videojuegos", "Preservación, instalación y ejecución de las ediciones físicas del archivo.", game_docs),
        ("ejecucion", "Entornos de ejecución", "Prepara sistemas clásicos, emuladores, controladores y componentes para volver a jugar.", environment_docs),
        ("metodologia", "Preservación y metodología", "Conoce los estándares, procedimientos de digitalización y el laboratorio de PC Game Archive.", method_docs),
    )
    counts = Counter(d["categoria"] for d in documents)
    used_anchors = set()
    cards = []
    for key, label, description, items in areas:
        if not items:
            continue
        links = []
        if key == "videojuegos":
            links.append(f'<li><a href="{prefix}{DOCUMENTATION_GAMES_ROUTE}">Consultar videojuegos documentados</a></li>')
        elif key == "ejecucion":
            links.append(f'<li><a href="{prefix}{DOCUMENTATION_EXECUTION_ROUTE}">Consultar entornos por plataforma</a></li>')
        elif key == "metodologia":
            links.append(f'<li><a href="{prefix}{DOCUMENTATION_METHOD_ROUTE}">Consultar estándares y procedimientos</a></li>')
        area_counts = Counter(d["categoria"] for d in items)
        for category, cfg in DOCUMENTATION_CATEGORIES.items():
            if not area_counts[category]:
                continue
            # En metodología, los documentos generales de categorías mixtas
            # enlazan directamente con su artículo, no con los casos de juego.
            if key == "metodologia" and area_counts[category] != counts[category]:
                for d in sorted((d for d in items if d["categoria"] == category), key=lambda d: d["titulo"].casefold()):
                    links.append(f'<li><a href="{prefix}{h(d["url"])}">{h(d["titulo"])}</a></li>')
            else:
                anchor = f' id="area-{category}"' if category not in used_anchors else ""
                used_anchors.add(category)
                links.append(f'<li{anchor}><a href="{prefix}{DOCUMENTATION_AREA_ROUTES[category]}">{h(cfg["label"])}</a></li>')
        cards.append(f'<article class="documentation-card" id="area-{key}"><p class="eyebrow">{len(items)} {"documento" if len(items) == 1 else "documentos"}</p>'
                     f'<h3>{h(label)}</h3><p>{h(description)}</p><ul class="doc-hub-links">{"".join(links)}</ul></article>')
    cards_html = "".join(cards)
    recent = sorted(documents, key=lambda d: (d["fecha"], d["titulo"].casefold(), d["id"]), reverse=True)[:5]
    desc = "Conservamos los videojuegos, sus entornos tecnológicos y el conocimiento necesario para volver a disfrutarlos."
    body = f'''<main><section class="wrap page-head"><nav class="breadcrumbs" aria-label="Migas de pan"><a href="{home_href(prefix)}">Inicio</a> / Documentación</nav>
    <p class="eyebrow">Conocimiento reproducible del archivo</p><h1>Biblioteca documental</h1><p class="lead">{h(desc)}</p><p class="count">{len(documents)} documentos publicados · {len(cards)} áreas documentales</p>{documentation_search_form(prefix)}</section>
    <section class="wrap documentation-section"><h2>Áreas documentales</h2><div class="documentation-grid doc-hub-grid">{cards_html}</div></section>
    <section class="wrap documentation-section"><h2>Últimas publicaciones</h2><div class="documentation-list doc-compact-list">{"".join(documentation_entry(d, prefix) for d in recent)}</div></section></main>'''
    target = out / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(layout("Biblioteca documental · PC Game Archive", desc, abs_url(base_url, route), route, body, prefix=prefix, subtitle="Preservación, compatibilidad y documentación técnica", jsonld=[{"@context":"https://schema.org", "@type":"CollectionPage", "name":"Biblioteca documental", "description":desc, "url":abs_url(base_url, route)}, documentation_breadcrumb_jsonld(base_url)]).replace("</head>", f'<link rel="stylesheet" href="{prefix}assets/css/documentacion.css" />\n</head>', 1), encoding="utf-8")


def generate_documentation_games(documents: list[dict[str, Any]], games: list[dict[str, Any]], out: Path, base_url: str) -> None:
    """Índice por edición física; las relaciones explícitas son la única fuente."""
    route = DOCUMENTATION_GAMES_ROUTE
    prefix = rel_prefix_for(route + "index.html")
    index = build_documentation_game_index(documents)
    lookup = {g["url"]: g for g in games if g.get("url")}
    related_games = sorted((lookup[u] for u in index if u in lookup), key=lambda g: (text(g.get("titulo")).casefold(), g["url"]))
    cards = []
    for game in related_games:
        url = game["url"]
        title = text(game.get("titulo"))
        img = resolved_primary_image(game)
        details = " · ".join(filter(None, (text(game.get("formato"), ""), text(game.get("mercado"), ""), text(game.get("idioma"), ""))))
        items = index[url]
        links = []
        for category, cfg in DOCUMENTATION_CATEGORIES.items():
            group = [d for d in items if d["categoria"] == category]
            if not group:
                continue
            docs = "".join(f'<li><a href="{prefix}{h(d["url"])}">{h(d["titulo"])}</a></li>' for d in group)
            links.append(f'<h3>{h(cfg["label"])}</h3><ul>{docs}</ul>')
        cards.append(f'''<article class="doc-game-edition" data-edition="{h(url)}">
<a class="doc-game-photo" href="{h(game_href(game, prefix))}"><img src="{h(img)}" alt="{h(edition_image_label(game, kind="cover"))}" width="420" height="315" loading="lazy" decoding="async" {image_fallback_attributes(game, img)}></a>
<div class="doc-game-content"><h2><a href="{h(game_href(game, prefix))}">{h(title)}</a></h2><p class="count">{h(details)} · Ficha #{h(str(game.get("num") or ""))}</p>{"".join(links)}<a class="text-link-strong" href="{h(game_href(game, prefix))}">Consultar ficha del videojuego →</a></div></article>''')
    desc = "Consulta la preservación digital y las guías de ejecución de cada edición física documentada en PC Game Archive."
    document_count = sum(bool(d.get("juegos")) for d in documents)
    body = f'''<main><section class="wrap page-head"><nav class="breadcrumbs" aria-label="Migas de pan"><a href="{home_href(prefix)}">Inicio</a> / <a href="{prefix}documentacion/">Documentación</a> / Videojuegos</nav><h1>Videojuegos documentados</h1><p class="lead">{h(desc)}</p><p class="count">{len(cards)} ediciones físicas · {document_count} documentos</p>{documentation_search_form(prefix)}</section>
<section class="wrap documentation-section"><div class="doc-game-list">{"".join(cards) or "<p>No hay ediciones documentadas.</p>"}</div></section></main>'''
    crumbs = documentation_breadcrumb_jsonld(base_url)
    crumbs["itemListElement"].append({"@type":"ListItem", "position":3, "name":"Videojuegos", "item":abs_url(base_url, route)})
    html = layout("Videojuegos documentados · PC Game Archive", desc, abs_url(base_url, route), "documentacion/", body, prefix=prefix, subtitle="Biblioteca documental", jsonld=[{"@context":"https://schema.org", "@type":"CollectionPage", "name":"Videojuegos documentados", "url":abs_url(base_url, route), "description":desc}, crumbs])
    target = out / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html.replace("</head>", f'<link rel="stylesheet" href="{prefix}assets/css/documentacion.css" />\n</head>', 1), encoding="utf-8")


def documentation_transversal_groups(documents: list[dict[str, Any]]) -> tuple[dict, dict]:
    """Agrupación editorial sin duplicar registros ni inferir soporte de un juego."""
    execution = {}
    method = {"Estándares": [], "Procedimientos y otros documentos": [], "Infraestructura": []}
    for d in documents:
        if d.get("juegos"):
            continue
        if d["categoria"] == "tecnica":
            technologies = d.get("facetas", {}).get("tecnologias", [])
            platforms = sorted({t for t in technologies if re.fullmatch(r"(?:MS-DOS|Windows [0-9][A-Za-z0-9. ]*|Windows XP|Windows Vista|ScummVM)", t, re.IGNORECASE)}, key=str.casefold)
            # Una guía multiplataforma aparece una sola vez en el grupo común.
            label = platforms[0] if len(platforms) == 1 else "Otros entornos y herramientas"
            execution.setdefault(label, []).append(d)
        else:
            group = "Infraestructura" if d["categoria"] == "laboratorio" else "Estándares" if d["id"].startswith("estandar-") else "Procedimientos y otros documentos"
            method[group].append(d)
    def platform_order(label):
        if label == "MS-DOS": return (0, 0, label)
        m = re.match(r"Windows (\d+)", label)
        if m: return (1, int(m.group(1)), label)
        return (2, 0, label)
    return dict(sorted(execution.items(), key=lambda item: platform_order(item[0]))), {k:v for k,v in method.items() if v}


def generate_documentation_transversal(documents: list[dict[str, Any]], out: Path, base_url: str) -> None:
    execution, method = documentation_transversal_groups(documents)
    for route, title, desc, groups in (
        (DOCUMENTATION_EXECUTION_ROUTE, "Entornos de ejecución", "Guías para preparar sistemas clásicos, emuladores y componentes. Consulta los procedimientos publicados por plataforma.", execution),
        (DOCUMENTATION_METHOD_ROUTE, "Preservación y metodología", "Estándares, procedimientos e infraestructura utilizados para conservar y documentar videojuegos físicos de PC.", method),
    ):
        prefix = rel_prefix_for(route + "index.html")
        sections = []
        for label, items in groups.items():
            entries = "".join(documentation_entry(d, prefix) for d in sorted(items, key=lambda d: (bool(d.get("referencias_documentales")), d["titulo"].casefold(), d["id"])))
            sections.append(f'<section class="wrap documentation-section doc-transversal-group"><h2>{h(label)}</h2><p class="count">{len(items)} {"documento" if len(items)==1 else "documentos"}</p><div class="documentation-list doc-compact-list">{entries}</div></section>')
        count = sum(map(len, groups.values()))
        body = f'''<main><section class="wrap page-head"><nav class="breadcrumbs" aria-label="Migas de pan"><a href="{home_href(prefix)}">Inicio</a> / <a href="{prefix}documentacion/">Documentación</a> / {h(title)}</nav><h1>{h(title)}</h1><p class="lead">{h(desc)}</p><p class="count">{count} documentos</p>{documentation_search_form(prefix)}</section>{"".join(sections) or '<section class="wrap documentation-section"><p>No hay documentos publicados en esta área.</p></section>'}</main>'''
        crumbs = documentation_breadcrumb_jsonld(base_url)
        crumbs["itemListElement"].append({"@type":"ListItem", "position":3, "name":title, "item":abs_url(base_url, route)})
        html = layout(f"{title} · PC Game Archive", desc, abs_url(base_url, route), "documentacion/", body, prefix=prefix, subtitle="Biblioteca documental", jsonld=[{"@context":"https://schema.org", "@type":"CollectionPage", "name":title, "url":abs_url(base_url, route), "description":desc}, crumbs])
        target = out / route / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html.replace("</head>", f'<link rel="stylesheet" href="{prefix}assets/css/documentacion.css" />\n</head>', 1), encoding="utf-8")


def documentation_static_pagination(key: str, page: int, total: int, prefix: str) -> str:
    if total <= 1: return ""
    visible = sorted({1, total, *range(max(1, page-2), min(total, page+2)+1)})
    def link(n: int, label: str) -> str:
        return f'<a href="{prefix}{documentation_page_route(key, n)}"' + (' aria-current="page"' if n == page else '') + f'>{label}</a>'
    parts = [link(page-1, "Anterior")] if page > 1 else []
    for i, n in enumerate(visible):
        if i and n > visible[i-1]+1: parts.append('<span aria-hidden="true">…</span>')
        parts.append(link(n, str(n)))
    if page < total: parts.append(link(page+1, "Siguiente"))
    return '<nav class="doc-pagination" aria-label="Páginas de documentos">' + "".join(parts) + '</nav>'


def generate_documentation_library(documents: list[dict[str, Any]], games: list[dict[str, Any]], out: Path, base_url: str) -> None:
    records = documentation_records(documents, games)
    by_id = {d["id"]:d for d in documents}
    asset_dir = out / "assets/js"
    asset_dir.mkdir(parents=True, exist_ok=True)
    source_dir = Path(__file__).resolve().parent / "biblioteca"
    shutil.copyfile(source_dir / "documentacion.js", asset_dir / "documentacion.js")
    css_dir = out / "assets/css"; css_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source_dir / "documentacion.css", css_dir / "documentacion.css")
    counts = Counter(r["categoria"] for r in records)
    # Limpiar exclusivamente páginas de índices generadas por este módulo que ya no corresponden al índice.
    wanted = set(documentation_area_routes(documents)) | {DOCUMENTATION_SEARCH_ROUTE}
    for area in DOCUMENTATION_AREA_ROUTES.values():
        for old in [out / area / "index.html", *(out / area / "pagina").glob("*/index.html")]:
            if old.is_file() and old.relative_to(out).parent.as_posix() + "/" not in wanted and '<!-- PCGA_DOCUMENTATION_INDEX -->' in old.read_text(encoding="utf-8"):
                old.unlink()
    for key in ["global", *DOCUMENTATION_CATEGORIES]:
        rows = records if key == "global" else [r for r in records if r["categoria"] == key]
        data_path = asset_dir / f"documentacion-{key}.js"
        if key != "global" and not rows:
            if data_path.exists(): data_path.unlink()
            continue
        payload = {"rows":rows, "categories":{k: {"label":c["label"],"route":DOCUMENTATION_AREA_ROUTES[k]} for k,c in DOCUMENTATION_CATEGORIES.items()}, "pageSize":DOCUMENTATION_PAGE_SIZE}
        data_path.write_text("window.PCGA_DOCUMENTATION=" + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
        total = max(1, math.ceil(len(rows)/DOCUMENTATION_PAGE_SIZE))
        for page in range(1, (1 if key == "global" else total)+1):
            route = DOCUMENTATION_SEARCH_ROUTE if key == "global" else documentation_page_route(key,page)
            base_route = DOCUMENTATION_SEARCH_ROUTE if key == "global" else DOCUMENTATION_AREA_ROUTES[key]
            prefix = rel_prefix_for(route + "index.html")
            cfg = {"label":"Buscar documentos", "description":"Busca por título, videojuego, descripción o herramienta en todas las áreas documentales."} if key == "global" else DOCUMENTATION_CATEGORIES[key]
            title = cfg["label"] + (f" · Página {page}" if page > 1 else "")
            entries = "".join(documentation_entry(by_id[r["id"]], prefix) for r in rows[(page-1)*DOCUMENTATION_PAGE_SIZE:page*DOCUMENTATION_PAGE_SIZE])
            pagination = "" if key == "global" else documentation_static_pagination(key,page,total,prefix)
            body = f'''<main><!-- PCGA_DOCUMENTATION_INDEX -->
<section class="wrap page-head"><nav class="breadcrumbs" aria-label="Migas de pan"><a href="{home_href(prefix)}">Inicio</a> / <a href="{prefix}documentacion/">Documentación</a> / <span>{h(title)}</span></nav><h1>{h(title)}</h1><p class="lead">{h(cfg["description"])}</p>{documentation_category_links(documents,prefix,key)}<p><a class="text-link-strong" href="{prefix}{DOCUMENTATION_SEARCH_ROUTE}">Buscar en toda la biblioteca</a></p></section>
<section class="wrap documentation-section" id="doc-browser" data-root="{prefix}" data-category="{key}" data-base-route="{base_route}" data-page="{page}">
<form id="doc-filter-form" class="doc-filter-panel" role="search" hidden><label for="doc-query">Buscar en {"toda la biblioteca" if key == "global" else "esta sección"}</label><div class="doc-search-line"><input type="search" id="doc-query" name="q" placeholder="Título, videojuego, herramienta…"><button type="submit" class="button">Buscar</button></div><div id="doc-facets" class="doc-facets"></div><div class="doc-filter-actions"><label for="doc-sort">Ordenar por <select id="doc-sort" name="orden"><option value="recientes">Publicación más reciente</option><option value="antiguos">Publicación más antigua</option><option value="az">Título A–Z</option><option value="anio">Año del juego (más reciente)</option></select></label><button type="button" id="doc-reset" class="doc-secondary-button">Limpiar filtros</button></div></form>
<noscript><p>Los filtros requieren JavaScript. Puedes explorar los índices de las áreas documentales y sus páginas sin activarlo.</p></noscript>
<p id="doc-count" class="count" role="status" aria-live="polite">{len(rows)} documentos · página {page}{f" de {total}" if key != "global" else ""}</p>
<div class="documentation-list doc-compact-list" id="doc-results">{entries or "<p>No hay documentos publicados.</p>"}</div><div id="doc-pages">{pagination}</div></section>
<script defer src="{prefix}assets/js/documentacion-{key}.js"></script><script defer src="{prefix}assets/js/documentacion.js"></script></main>'''
            crumbs = documentation_breadcrumb_jsonld(base_url)
            crumbs["itemListElement"].append({"@type":"ListItem", "position":3, "name":cfg["label"], "item":abs_url(base_url,base_route)})
            if page > 1: crumbs["itemListElement"].append({"@type":"ListItem", "position":4, "name":f"Página {page}", "item":abs_url(base_url,route)})
            result = layout(title+" · PC Game Archive", cfg["description"], abs_url(base_url,route), "documentacion/", body, prefix=prefix, subtitle="Biblioteca documental", jsonld=[{"@context":"https://schema.org","@type":"CollectionPage","name":title,"url":abs_url(base_url,route)},crumbs])
            result = result.replace('</head>',f'<link rel="stylesheet" href="{prefix}assets/css/documentacion.css" />\n</head>',1)
            if key == "global": result = result.replace('content="index,follow,max-image-preview:large"','content="noindex,follow"',1)
            target = out / route / "index.html"; target.parent.mkdir(parents=True,exist_ok=True); target.write_text(result,encoding="utf-8")


def intro_video_metadata(game: dict[str, Any], base_url: str, page_route: str, poster: str) -> dict[str, Any] | None:
    """Metadatos verificables, no inventar fechas o duración."""
    video_date = str(game.get("video_intro_fecha") or "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", video_date):
        return None
    slug = str(game["url"]).strip("/").split("/")[-1]
    title = text(game.get("titulo"))
    result = {
        "@context": "https://schema.org", "@type": "VideoObject",
        "@id": abs_url(base_url, page_route) + "#video",
        "name": "Introducción original de " + title,
        "description": "Introducción original de " + title + " conservada por PC Game Archive, vinculada a su edición física documentada.",
        "thumbnailUrl": abs_url(base_url, poster),
        "uploadDate": video_date,
        "contentUrl": abs_url(base_url, f"videos/{slug}.mp4"),
        "isPartOf": {"@id": abs_url(base_url, page_route) + "#webpage"},
    }
    duration = str(game.get("video_intro_duracion") or "").strip()
    if re.fullmatch(r"PT(?=\d+[HMS])(?:\d+H)?(?:\d+M)?(?:\d+S)?", duration):
        result["duration"] = duration
    return result


def video_tracking_attrs(game: dict[str, Any], location: str) -> str:
    slug = str(game.get("url") or "").strip("/").split("/")[-1]
    return (f'data-pcga-video="1" data-game-num="{h(game.get("num") or "")}" '
            f'data-game-slug="{h(slug)}" data-video-title="{h(text(game.get("titulo")))}" '
            f'data-video-location="{h(location)}"')


def video_sort_key(game: dict[str, Any]) -> tuple:
    """Primero fichas numeradas; después las pendientes por título, de forma estable."""
    raw = str(game.get("num") or PENDING_NUM).strip()
    number = int(raw) if re.fullmatch(r"[0-9]+", raw) else 0
    title_key = entity_key(text(game.get("titulo")))
    url = str(game.get("url") or "").rstrip("/")
    return (0, number, title_key, url) if number > 0 else (1, 0, title_key, url)


def published_video_games(games: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Una introducción por ruta válida, sin depender de que el MP4 esté en el ZIP."""
    candidates = {}
    for game in games:
        url = str(game.get("url") or "")
        if game.get("video_intro") is True and re.fullmatch(r"juegos/[a-z0-9\-]+/", url):
            candidates.setdefault(url, game)
    return sorted(candidates.values(), key=video_sort_key)


def prepare_video_posters(games: list[dict[str, Any]], project_root: Path, out: Path) -> dict[str, str]:
    """Publica miniaturas por slug exacto; conserva intactos los originales de YouTube."""
    source_dir = project_root / "miniaturas-youtube"
    if not source_dir.is_dir():
        return {}
    try:
        from PIL import Image, features
        webp = features.check("webp")
    except ImportError:
        webp = False
    result = {}
    for game in published_video_games(games):
        url = game["url"]
        slug = url.strip("/").split("/")[-1]
        source = next((source_dir / (slug + ext) for ext in (".png", ".jpg", ".jpeg", ".webp", ".PNG", ".JPG", ".JPEG", ".WEBP") if (source_dir / (slug + ext)).is_file()), None)
        if source is None:
            continue
        relpath = f"assets/video-posters/{slug}" + (".webp" if webp else source.suffix.lower())
        dest = out / relpath
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            if not dest.is_file() or dest.stat().st_mtime_ns != source.stat().st_mtime_ns:
                if webp:
                    with Image.open(source) as image:
                        image = image.convert("RGB")
                        image.thumbnail((1280, 720), Image.Resampling.LANCZOS)
                        image.save(dest, format="WEBP", quality=85, method=4)
                    os.utime(dest, ns=(source.stat().st_atime_ns, source.stat().st_mtime_ns))
                else:
                    shutil.copy2(source, dest)
            result[url] = site_path(relpath)
        except (OSError, ValueError) as exc:
            print(f"AVISO miniatura de vídeo {slug}: {exc}; se mantiene la fotografía documental.")
    return result


def video_poster(game: dict[str, Any], gallery: list[str], video_posters: dict[str, str] | None = None) -> str:
    """Misma portada en reproductores, datos estructurados y sitemap audiovisual."""
    return (video_posters or {}).get(str(game.get("url") or "")) or (gallery[0] if gallery else resolved_primary_image(game))


def videos_page_route(page_number: int) -> str:
    return "videos/" if page_number <= 1 else f"videos/pagina/{page_number}/"


def generate_videos(games: list[dict[str, Any]], out: Path, base_url: str, gallery_index: dict[str, list[str]] | None = None, video_posters: dict[str, str] | None = None) -> None:
    # Los ficheros audiovisuales se publican independientemente del ZIP de código.
    gallery_index = gallery_index or {}
    selected = published_video_games(games)
    total_pages = max(1, math.ceil(len(selected) / VIDEO_PAGE_SIZE))
    # Retirar únicamente índices paginados obsoletos; nunca MP4 ni páginas de reproducción.
    paginated = out / "videos" / "pagina"
    if paginated.is_dir():
        for directory in paginated.iterdir():
            if directory.is_dir() and directory.name.isascii() and directory.name.isdigit() and int(directory.name) > total_pages:
                index = directory / "index.html"
                if index.is_file() and 'class="wrap intro-list-grid"' in index.read_text(encoding="utf-8"):
                    index.unlink()
                    if not any(directory.iterdir()):
                        directory.rmdir()

    description = "Introducciones originales de los videojuegos de PC conservados y documentados en PC Game Archive."
    for page_number in range(1, total_pages + 1):
        route = videos_page_route(page_number)
        prefix = rel_prefix_for(route + "index.html")
        start = (page_number - 1) * VIDEO_PAGE_SIZE
        end = min(start + VIDEO_PAGE_SIZE, len(selected))
        entries = []
        for game in selected[start:end]:
            game_url = str(game["url"]).strip()
            slug = game_url.rstrip("/").split("/")[-1]
            title = text(game.get("titulo"))
            number = str(game.get("num") or PENDING_NUM)
            gallery = gallery_index.get(game_url, [])
            poster = video_poster(game, gallery, video_posters)
            tracking = video_tracking_attrs(game, "videos")
            entries.append(f'''<article class="intro-list-card">
  <div class="intro-list-heading">
    <p class="eyebrow">Ficha #{h(number)}</p>
    <h2><a href="{prefix}{h(game_url)}" data-video-game-link="1" data-game-num="{h(number)}" data-game-slug="{h(slug)}" data-video-location="videos">{h(title)}</a></h2>
  </div>
  <video controls preload="none" playsinline poster="{h(poster)}" {tracking} aria-label="Introducción original de {h(title)}">
    <source src="{prefix}videos/{h(slug)}.mp4" type="video/mp4">
    Tu navegador no permite reproducir este vídeo.
  </video>
  <p class="intro-watch-link"><a href="{prefix}videos/{h(slug)}/" aria-label="{h("Abrir introducción de " + title)}">Abrir introducción</a></p>
</article>''')
        listing = ''.join(entries) if entries else '<p>Actualmente no hay introducciones publicadas.</p>'
        page_suffix = "" if page_number == 1 else f" · Página {page_number}"
        page_description = description if page_number == 1 else f"{description} Página {page_number}."
        page_heading = f"Introducciones originales{page_suffix}"
        crumb = "Vídeos" if page_number == 1 else f'<a href="{prefix}videos/">Vídeos</a> / Página {page_number}'
        pagination = pagination_html(page_number, total_pages, videos_page_route, "Paginación de vídeos")
        page_info = (
            f'<p class="count">Mostrando {start + 1}–{end} de {len(selected)}</p>' if total_pages > 1 else ""
        )
        counter_label = "introducción disponible" if len(selected) == 1 else "introducciones disponibles"
        bottom_pagination = f'<div class="wrap video-list-pagination">{pagination}</div>' if pagination else ""
        body = f'''<main class="video-catalog-page">
  <section class="wrap page-head">
    <nav class="breadcrumbs" aria-label="Migas de pan"><a href="{home_href(prefix)}">Inicio</a> / {crumb}</nav>
    <div class="video-catalog-overview">
      <div class="video-catalog-copy">
        <p class="eyebrow">Archivo audiovisual</p>
        <h1>{h(page_heading)}</h1>
        <p class="lead">Revive las introducciones de los juegos conservados en PC Game Archive. Cada vídeo está vinculado a su edición física documentada.</p>
        <p>También puedes seguir nuestras publicaciones audiovisuales en <a href="https://www.youtube.com/@PC_Game_Archive" target="_blank" rel="noopener noreferrer"><strong>el canal de YouTube de PC Game Archive</strong></a>.</p>
      </div>
      <aside class="stats-card video-stats-card" aria-label="Introducciones del archivo">
        <strong>{len(selected)}</strong> <span>{counter_label}</span>
      </aside>
    </div>
    {page_info}
    {pagination}
  </section>
  <section class="wrap intro-list-grid" aria-label="Catálogo de introducciones">{listing}</section>
  {bottom_pagination}
</main>'''
        structured = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{page_heading} · PC Game Archive", "description": page_description, "url": abs_url(base_url, route)}]
        target = out / route / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(layout(f"Vídeos{page_suffix} · PC Game Archive", page_description, abs_url(base_url, route), "videos/", body,
                                 prefix=prefix, subtitle="Introducciones originales de videojuegos de PC", jsonld=structured), encoding="utf-8")
    # Página de reproducción individual: el vídeo es el contenido principal.
    for game in selected:
        game_url = str(game["url"]).strip()
        slug = game_url.strip("/").split("/")[-1]
        title = text(game.get("titulo"))
        number = str(game.get("num") or "000000")
        watch_route = f"videos/{slug}/"
        watch_prefix = rel_prefix_for(watch_route + "index.html")
        gallery = gallery_index.get(game_url, [])
        poster = video_poster(game, gallery, video_posters)
        tracking = video_tracking_attrs(game, "video_page")
        game_link = (f'<a class="button button-secondary" href="{watch_prefix}{h(game_url)}" '
                     f'data-video-game-link="1" data-game-num="{h(number)}" data-game-slug="{h(slug)}" '
                     f'data-video-location="video_page">Ver ficha de la edición física</a>')
        watch_body = f'''<main>
  <section class="wrap page-head">
    <nav class="breadcrumbs" aria-label="Migas de pan"><a href="{home_href(watch_prefix)}">Inicio</a> / <a href="{watch_prefix}videos/">Vídeos</a> / {h(title)}</nav>
    <p class="eyebrow">Introducción original · Ficha #{h(number)}</p>
    <h1>{h(title)}</h1>
    <p class="lead">Introducción original de la edición física conservada y documentada en PC Game Archive.</p>
  </section>
  <section class="wrap video-watch" aria-label="Reproducción de {h(title)}">
    <video controls preload="none" playsinline poster="{h(poster)}" {tracking} aria-label="Introducción original de {h(title)}">
      <source src="{watch_prefix}videos/{h(slug)}.mp4" type="video/mp4">
      Tu navegador no permite reproducir este vídeo.
    </video>
    <p>Este vídeo forma parte de la documentación audiovisual de una edición física del archivo.</p>
    <div class="actions">{game_link}<a class="button button-secondary" href="{watch_prefix}videos/">Todas las introducciones</a></div>
  </section>
</main>'''
        watch_description = f"Introducción original de {title}. Vídeo y ficha de la edición física conservada en PC Game Archive."
        structured_video = intro_video_metadata(game, base_url, watch_route, poster)
        structured_data = ([structured_video] if structured_video else [])
        watch_target = out / watch_route / "index.html"
        watch_target.parent.mkdir(parents=True, exist_ok=True)
        watch_target.write_text(layout(f"Introducción original de {title} · PC Game Archive", watch_description,
            abs_url(base_url, watch_route), "videos/", watch_body, prefix=watch_prefix,
            jsonld=structured_data), encoding="utf-8")



def archive_update_date(properties: dict[str, Any], news: list[dict[str, Any]]) -> str:
    """Fecha editorial más reciente; reserva histórica si no hay novedades."""
    if news:
        return max(item["_fecha"] for item in news).isoformat()
    return str(properties["ultima_actualizacion"])


def generate_index(games: list[dict[str, Any]], properties: dict[str, Any], news: list[dict[str, Any]], out: Path, base_url: str) -> None:
    bigbox = sum(1 for g in games if g.get("formato") == "Big Box")
    dvd_case = sum(1 for g in games if g.get("formato") == "DVD Case")
    jewel_case = sum(1 for g in games if g.get("formato") == "Jewel Case")
    initial_games = games[:24]
    cards = "\n".join(card(g, compact=True) for g in initial_games)
    chosen = featured_news(news)
    # Excluir de tarjetas solo mientras el destacado esté activo: JS restaura su
    # aparición normal al vencer, sin necesitar un despliegue adicional.
    home_news = news[:5] if chosen else news[:4]
    news_section = ""
    if home_news:
        news_cards = "\n".join(
            f'<div class="pcga-news-card" data-news-url="{h(item["url"])}">{news_entry_html(item, "", compact=True)}</div>'
            for item in home_news
        )
        featured_html = ""
        if chosen:
            url = chosen["url"]
            link = f'<a class="news-link" href="{h(news_href(url))}">Leer el artículo completo →</a>' if url else ""
            featured_html = f'''<article class="news-feature" id="pcga-feature" hidden data-start="{h(chosen["fecha"])}" data-duration="14" data-news-url="{h(url)}">
      <div class="news-feature-copy"><p class="eyebrow">Acontecimiento destacado</p><time datetime="{h(chosen["fecha"])}">{h(format_spanish_date(chosen["fecha"]))}</time>
        <h3>{h(chosen["titulo"])}</h3><p>{h(chosen["descripcion"])}</p>{link}</div>
    </article>'''
        news_section = f'''<section class="home-news" aria-labelledby="news-home-title">
  <div class="wrap">
    <p class="eyebrow">Actividad del archivo</p>
    <div class="section-head news-section-head"><h2 id="news-home-title">Novedades</h2><a href="novedades/">Ver todas las novedades</a></div>
    <p class="news-help">Incorporaciones, documentación, preservación y cambios relevantes en PC Game Archive.</p>
    {featured_html}
    <div class="home-news-grid">{news_cards}</div>
  </div>
</section>'''
        if chosen:
            news_section += '<script defer src="assets/js/destacados.js"></script>'

    recent = dated_incorporations(games)[:RECENT_INCORPORATIONS_LIMIT]
    recent_section = ""
    if recent:
        recent_cards = "\n".join(card(game, meta=f"Incorporado · {incorporation_date_label(value)}", compact=True) for value, _, game in recent)
        recent_section = f'''<section class="home-recent" aria-labelledby="recent-home-title">
  <div class="wrap">
    <p class="eyebrow">El archivo sigue creciendo</p>
    <div class="section-head recent-section-head"><h2 id="recent-home-title">Últimas incorporaciones al archivo</h2><a href="incorporaciones/">Ver últimas incorporaciones</a></div>
    <p class="recent-help">Ediciones físicas incorporadas recientemente y documentadas con fecha de entrada en PC Game Archive.</p>
    <div class="recent-grid" data-compact-cards>{recent_cards}</div>
  </div>
</section>'''
    series_values = sorted({str(s) for g in games for s in (g.get("serie") or []) if str(s).strip()}, key=str.lower)
    series_options = "\n          ".join(f'<option value="{h(s)}">{h(s)}</option>' for s in series_values)
    desc = "Archivo y colección de videojuegos clásicos de PC en formato Big Box, MS-DOS y Windows. Preservación, catálogo y documentación de ediciones físicas retro."
    last_update_iso = archive_update_date(properties, news)
    last_update = format_spanish_date(last_update_iso)
    body = f'''<main>
<script>
(function(){{
  var p=new URLSearchParams(location.search);
  var searchKeys=['q','titulo','formato','serie','genero','plataforma','desarrollador','distribuidor','mercado','idioma','soporte','tipo_edicion','anio'];
  if(searchKeys.some(function(key){{return p.has(key) && String(p.get(key)||'').trim();}})){{
    document.documentElement.classList.add('pcga-search-mode');
  }}
}})();
</script>
<div class="wrap home-announcements">
<section class="acquisition-strip home-acquisition" aria-labelledby="acquisition-home-title">
  <div>
    <p class="eyebrow">Ayuda a ampliar el archivo</p>
    <h2 id="acquisition-home-title">¿Tienes videojuegos físicos de PC?</h2>
    <p>Compramos colecciones, lotes y juegos individuales y también aceptamos donaciones de material con interés documental.</p>
  </div>
  <a class="button" href="vender-videojuegos-pc-antiguos/">Vender o donar juegos</a>
</section>
<section class="services-strip home-services" aria-labelledby="services-home-title">
  <div>
    <p class="eyebrow">Preservación y compatibilidad</p>
    <h2 id="services-home-title">¿Quieres volver a jugar a tus clásicos?</h2>
    <p>Te orientamos para conservar tus soportes originales y volver a disfrutar de tus videojuegos clásicos en equipos actuales.</p>
  </div>
  <a class="button" href="{SERVICES_ROUTE}">Consultar servicios</a>
</section>
</div>
<section class="hero-section home-overview">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Preservación · Coleccionismo · PC clásico</p>
      <h1>Archivo físico de videojuegos de PC</h1>
      <p class="home-mission">{h(SITE_MISSION)}</p>
      <p class="lead">Catálogo documental de ediciones físicas para PC, con especial atención a Big Box, MS-DOS, Windows clásicos, distribución española y preservación del soporte original.</p>
      <p class="last-update">Última actualización del archivo · <time datetime="{h(last_update_iso)}">{h(last_update)}</time></p>
    </div>
    <aside class="stats-card" aria-label="Resumen del catálogo por formato">
      <strong>{bigbox}</strong><span>ediciones Big Box</span>
      <strong>{dvd_case}</strong><span>formato CD/DVD</span>
      <strong>{jewel_case}</strong><span>formato Jewel Case</span>
    </aside>
  </div>
</section>
{news_section}
{recent_section}
<section class="search-section" id="buscar">
  <div class="wrap">
    <div class="search-panel">
      <p class="eyebrow">Consulta el catálogo</p>
      <div class="section-head search-section-head"><h2>Buscar en el archivo</h2><a href="catalogo/">Ver catálogo paginado</a></div>
      <p class="search-help">Busca por título, desarrollador, distribuidor, serie, género, plataforma, formato, EAN, mercado, idioma o soporte.</p>
      <form class="search-hero catalog-search catalog-search-advanced" action="./" method="get">
        <div class="search-query-row">
          <input name="q" placeholder="Título, desarrollador, distribuidor, EAN…" aria-label="Buscar en todo el archivo">
        </div>
        <div class="search-filter-row">
          <select name="formato" aria-label="Filtrar por formato">
            <option value="">Todos los formatos</option>
            <option value="Big Box">Big Box</option>
            <option value="DVD Case">CD/DVD</option>
            <option value="Jewel Case">Jewel Case</option>
          </select>
          <select name="serie" aria-label="Filtrar por serie">
            <option value="">Todas las series</option>
            {series_options}
          </select>
          <button>Buscar</button>
        </div>
      </form>
      <div class="search-results-meta">
        <strong>Resultados</strong>
        <span class="count">{len(games)} juegos encontrados.</span>
      </div>
      <div class="grid cards" data-catalog-list data-compact-cards>{cards}</div>
      <div class="load-sentinel" data-load-sentinel aria-hidden="true"></div>
    </div>
  </div>
</section>
<section class="wrap text-section home-documentary-note">
  <h2>PC Game Archive como archivo documental</h2>
  <p>El objetivo del proyecto es documentar ediciones físicas de videojuegos de PC con valor histórico, técnico y coleccionista: cajas, manuales, discos, disquetes, plataformas compatibles, distribuidoras, sistemas de protección y contexto editorial.</p>
  <p>Las colecciones temáticas y los índices por desarrollador, distribuidor, género, plataforma, formato, mercado, idioma y soporte están disponibles desde <strong>Explorar</strong> en la navegación principal.</p>
  <p><a class="text-link-strong" href="proyecto/">Conoce el propósito, el método de conservación y el roadmap de PC Game Archive →</a></p>
</section>
<script src="assets/js/search-index.js"></script>
<script src="assets/js/catalogo.js" defer></script>
</main>'''
    jsonld = [organization_jsonld(base_url), {"@context":"https://schema.org","@type":"WebSite","name":SITE_NAME,"url":base_url.rstrip("/") + "/","inLanguage":"es","description":desc,"potentialAction":{"@type":"SearchAction","target":base_url.rstrip("/") + "/?q={search_term_string}","query-input":"required name=search_term_string"}}, collection_jsonld(base_url, "", "Archivo de videojuegos clásicos de PC", desc, games)]
    (out / "index.html").write_text(layout("PC Game Archive · Videojuegos clásicos de PC · Big Box · MS-DOS · Windows", desc, abs_url(base_url, ""), "index.html", body, jsonld=jsonld), encoding="utf-8")


def generate_incorporations(games: list[dict[str, Any]], out: Path, base_url: str) -> None:
    """Genera una vista limitada de novedades, nunca un segundo catálogo histórico."""
    dated = dated_incorporations(games)
    target_dir = out / "incorporaciones"

    # La ruta se regenera completa para no conservar páginas antiguas de la
    # implementación paginada de la Fase 14 inicial.
    if target_dir.exists():
        shutil.rmtree(target_dir)
    if not dated:
        return

    latest = dated[:LATEST_INCORPORATIONS_LIMIT]
    route = "incorporaciones/"
    prefix = rel_prefix_for(route + "index.html")
    cards = "\n".join(incorporation_card(game, value, prefix) for value, _, game in latest)
    total_dated = len(dated)
    shown = len(latest)
    count_text = (
        f"Mostrando las {shown} incorporaciones más recientes."
        if total_dated > shown
        else f"Mostrando {shown} incorporación{'es' if shown != 1 else ''} documentada{'s' if shown != 1 else ''}."
    )
    description = "Últimas incorporaciones documentadas en PC Game Archive: una selección limitada de las ediciones físicas añadidas más recientemente al archivo."
    body = f'''<main class="wrap">
  <nav class="breadcrumbs"><a href="{home_href(prefix)}">Inicio</a> / <span>Últimas incorporaciones</span></nav>
  <div class="page-head">
    <p class="eyebrow">Novedades del archivo</p>
    <h1>Últimas incorporaciones al archivo</h1>
    <p class="lead">Una ventana a las ediciones físicas incorporadas más recientemente a PC Game Archive. Esta página muestra como máximo las {LATEST_INCORPORATIONS_LIMIT} últimas entradas y no funciona como un histórico ni como un segundo catálogo.</p>
  </div>
  <section>
    <div class="section-head"><h2>Ediciones incorporadas recientemente</h2><a href="{prefix}catalogo/">Ver catálogo completo</a></div>
    <p class="count">{h(count_text)}</p>
    <div class="grid cards">{cards}</div>
  </section>
</main>'''
    page_jsonld = collection_jsonld(base_url, route, "Últimas incorporaciones a PC Game Archive", description, [game for _, _, game in latest])
    target = out / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        layout(
            "Últimas incorporaciones · PC Game Archive",
            description,
            abs_url(base_url, route),
            "incorporaciones/",
            body,
            prefix=prefix,
            subtitle="Archivo físico de videojuegos de PC",
            jsonld=[organization_jsonld(base_url), page_jsonld],
        ),
        encoding="utf-8",
    )


def organization_jsonld(base_url: str) -> dict[str, Any]:
    return {"@context":"https://schema.org","@type":"Organization","name":SITE_NAME,"url":base_url.rstrip("/") + "/","logo":abs_url(base_url,"logo.png"),"sameAs":[*CONTACT_SOCIAL.values(),"https://www.youtube.com/@PC_Game_Archive"]}


def collection_jsonld(base_url: str, path: str, name: str, description: str, games: list[dict[str, Any]]) -> dict[str, Any]:
    return {"@context":"https://schema.org","@type":"CollectionPage","name":name,"url":abs_url(base_url,path),"description":description,"inLanguage":"es","isPartOf":{"@type":"WebSite","name":SITE_NAME,"url":base_url.rstrip("/") + "/"},"mainEntity":{"@type":"ItemList","numberOfItems":len(games),"itemListElement":[{"@type":"ListItem","position":i+1,"url":abs_url(base_url,g.get("url","")),"name":text(g.get("titulo"))} for i,g in enumerate(games[:50])]}}


def matches_landing(game: dict[str, Any], flt: dict[str, Any]) -> bool:
    if not flt:
        return True
    if flt.get("formato") and game.get("formato") != flt["formato"]:
        return False
    if flt.get("plataforma") and flt["plataforma"] not in (game.get("plataforma") or []):
        return False
    if flt.get("plataforma_any") and not any(p in (game.get("plataforma") or []) for p in flt["plataforma_any"]):
        return False
    if flt.get("genero_terms"):
        blob = " ".join(game.get("genero") or []).lower()
        if not any(t.lower() in blob for t in flt["genero_terms"]):
            return False
    if flt.get("text_terms"):
        blob = " ".join([text(game.get("titulo"),""), text(game.get("descripcion"),""), text(game.get("formato"),""), text(game.get("genero"),""), text(game.get("desarrollador"),""), text(game.get("distribuidor"),""), text(game.get("tags"),""), text(game.get("incluye"),"")]).lower()
        if not any(t.lower() in blob for t in flt["text_terms"]):
            return False
    return True


def default_filter_attr(flt: dict[str, Any]) -> str:
    if flt.get("formato"):
        return f' data-default-formato="{h(flt["formato"])}"'
    if flt.get("plataforma"):
        return f' data-default-plataforma="{h(flt["plataforma"])}"'
    if flt.get("plataforma_any"):
        return f' data-default-plataforma-any="{h("|".join(flt["plataforma_any"]))}"'
    if flt.get("genero_terms"):
        return f' data-default-genero-any="{h("|".join(flt["genero_terms"]))}"'
    if flt.get("text_terms"):
        return f' data-default-text-any="{h("|".join(flt["text_terms"]))}"'
    return ""


def landing_distinct_count(games: list[dict[str, Any]], field: str) -> int:
    keys: set[str] = set()
    for game in games:
        for value in list_values(game.get(field)):
            key = entity_key(value)
            if key:
                keys.add(key)
    return len(keys)


def landing_top_entity_links(selected: list[dict[str, Any]], taxonomy: str, lookup: dict[str, dict[str, dict[str, Any]]], limit: int = 3) -> list[tuple[str, int, str]]:
    cfg = TAXONOMIES[taxonomy]
    field = cfg["field"]
    counts: Counter[str] = Counter()
    for game in selected:
        seen: set[str] = set()
        for value in list_values(game.get(field)):
            key = entity_key(value)
            if not key or key in seen:
                continue
            seen.add(key)
            if key in lookup.get(taxonomy, {}):
                counts[key] += 1

    result: list[tuple[str, int, str]] = []
    for key, count in counts.most_common():
        entity = lookup[taxonomy][key]
        result.append((entity["name"], count, "/" + entity_route(taxonomy, entity).lstrip("/")))
        if len(result) >= limit:
            break
    return result


def landing_explore_html(selected: list[dict[str, Any]], editorial: dict[str, Any], lookup: dict[str, dict[str, dict[str, Any]]]) -> str:
    items: list[str] = []
    seen_hrefs: set[str] = set()
    for taxonomy in editorial.get("explore_taxonomies", []):
        cfg = TAXONOMIES[taxonomy]
        for name, count, href in landing_top_entity_links(selected, taxonomy, lookup):
            if href in seen_hrefs:
                continue
            seen_hrefs.add(href)
            items.append(
                f'<a class="taxonomy-item" href="{h(href)}"><strong>{h(name)}</strong>'
                f'<small>{h(cfg["label"])} · {count} ediciones</small></a>'
            )
    return "\n".join(items)


def landing_breadcrumb_jsonld(base_url: str, page: dict[str, Any]) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": abs_url(base_url, "")},
            {"@type": "ListItem", "position": 2, "name": page["h1"], "item": abs_url(base_url, page["filename"])},
        ],
    }


def generate_seo_landing_pages(games: list[dict[str, Any]], out: Path, base_url: str) -> None:
    taxonomy_lookup = build_taxonomy_lookup(games)
    for p in SEO_LANDING_PAGES:
        flt = p.get("filter", {})
        selected = [g for g in games if matches_landing(g, flt)]
        cards = "\n".join(card(g) for g in selected[:24])
        editorial = LANDING_EDITORIAL.get(p["filename"], {})
        related = "\n".join(
            f'<a class="taxonomy-item" href="/{h(x["filename"])}"><strong>{h(x["label"])}</strong><small>{h(x["h1"])}</small></a>'
            for x in SEO_LANDING_PAGES if x["filename"] != p["filename"]
        )
        explore = landing_explore_html(selected, editorial, taxonomy_lookup)
        data_attr = default_filter_attr(flt)

        paragraphs = "\n".join(f'<p>{h(paragraph)}</p>' for paragraph in editorial.get("paragraphs", []))
        secondary_paragraphs = "\n".join(f'<p>{h(paragraph)}</p>' for paragraph in editorial.get("secondary_paragraphs", []))
        intro_title = editorial.get("intro_title", "Archivo documental")
        secondary_title = editorial.get("secondary_title", "Explorar la colección")
        eyebrow = editorial.get("eyebrow", "Archivo documental")

        dev_count = landing_distinct_count(selected, "desarrollador")
        dist_count = landing_distinct_count(selected, "distribuidor")
        genre_count = landing_distinct_count(selected, "genero")

        body = f"""<main class="wrap">
  <nav class="breadcrumbs" aria-label="Migas de pan"><a href="/">Inicio</a> / <span>{h(p["h1"])}</span></nav>
  <div class="page-head">
    <p class="eyebrow">{h(eyebrow)}</p>
    <h1>{h(p["h1"])}</h1>
    <p class="lead">{h(p["lead"])}</p>
  </div>
  <section class="landing-stats" aria-label="Resumen del catálogo">
    <div class="landing-stat"><strong>{len(selected)}</strong><span>ediciones documentadas</span></div>
    <div class="landing-stat"><strong>{dev_count}</strong><span>desarrolladores</span></div>
    <div class="landing-stat"><strong>{dist_count}</strong><span>distribuidores</span></div>
    <div class="landing-stat"><strong>{genre_count}</strong><span>géneros y subgéneros</span></div>
  </section>
  <section class="content-card landing-editorial">
    <h2>{h(intro_title)}</h2>
    {paragraphs}
  </section>
  <section>
    <div class="section-head"><h2>Juegos documentados</h2><a href="/catalogo/">Ver catálogo completo</a></div>
    <form class="toolbar" action="/" method="get"><input name="q" placeholder="Buscar dentro del archivo…"><button>Buscar</button></form>
    <p class="count">{len(selected)} juegos encontrados.</p>
    <div class="grid cards" data-catalog-list{data_attr}>{cards}</div>
    <div class="load-sentinel" data-load-sentinel aria-hidden="true"></div>
  </section>
  <section class="content-card landing-editorial">
    <h2>{h(secondary_title)}</h2>
    {secondary_paragraphs}
  </section>
  <section class="text-section">
    <h2>Explorar esta colección</h2>
    <p>Algunas de las entidades con mayor presencia dentro de esta selección.</p>
    <div class="taxonomy-grid">{explore}</div>
  </section>
  <section class="text-section"><h2>Otras rutas del archivo</h2><div class="taxonomy-grid">{related}</div></section>
  <script src="assets/js/search-index.js"></script>
  <script src="assets/js/catalogo.js" defer></script>
</main>"""
        jsonld = [organization_jsonld(base_url), landing_breadcrumb_jsonld(base_url, p), collection_jsonld(base_url, p["filename"], p["h1"], p["description"], selected)]
        (out / p["filename"]).write_text(layout(p["title"], p["description"], abs_url(base_url, p["filename"]), p["filename"], body, jsonld=jsonld), encoding="utf-8")


def generate_listing(games: list[dict[str, Any]], out: Path, base_url: str, filename: str, title: str, description: str, predicate) -> None:
    selected = [g for g in games if predicate(g)]
    cards = "\n".join(card(g) for g in selected[:24])
    body = f'''<main class="wrap">
  <div class="page-head">
    <p class="eyebrow">Catálogo</p>
    <h1>{h(title)}</h1>
    <p>{h(description)}</p>
  </div>
  <form class="toolbar" action="./" method="get"><input name="q" placeholder="Filtrar catálogo…"><button>Buscar</button></form>
  <p class="count">{len(selected)} juegos encontrados.</p>
  <div class="grid cards" data-catalog-list data-default-formato="{h('Big Box') if filename == 'bigbox.html' else ''}">{cards}</div>
  <div class="load-sentinel" data-load-sentinel aria-hidden="true"></div>
  <script src="assets/js/search-index.js"></script>
  <script src="assets/js/catalogo.js" defer></script>
</main>'''
    jsonld = [organization_jsonld(base_url), collection_jsonld(base_url, filename, title, description, selected)]
    (out / filename).write_text(layout(title, description, abs_url(base_url, filename), filename, body, jsonld=jsonld), encoding="utf-8")


def taxonomy_breadcrumb_jsonld(base_url: str, taxonomy: str, entity: dict[str, Any] | None = None) -> dict[str, Any]:
    cfg = TAXONOMIES[taxonomy]
    items = [
        {"@type":"ListItem","position":1,"name":"Inicio","item":abs_url(base_url, "")},
        {"@type":"ListItem","position":2,"name":cfg["label"],"item":abs_url(base_url, f"{taxonomy}/")},
    ]
    if entity is not None:
        items.append({"@type":"ListItem","position":3,"name":entity["name"],"item":abs_url(base_url, entity_route(taxonomy, entity))})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}


def top_values(games: list[dict[str, Any]], field: str, limit: int = 4) -> list[str]:
    counter: Counter[str] = Counter()
    for game in games:
        seen: set[str] = set()
        for value in list_values(game.get(field)):
            key = entity_key(value)
            if key in seen:
                continue
            seen.add(key)
            counter[value] += 1
    return [name for name, _ in counter.most_common(limit)]


def readable_list(values: list[str]) -> str:
    if not values:
        return ""
    if len(values) == 1:
        return values[0]
    return ", ".join(values[:-1]) + " y " + values[-1]


def entity_context_text(entity: dict[str, Any]) -> str:
    games = entity["games"]
    formats = readable_list(top_values(games, "formato", 3))
    platforms = readable_list(top_values(games, "plataforma", 4))
    genres = readable_list(top_values(games, "genero", 4))
    parts = []
    if formats:
        parts.append(f"Los formatos físicos más representados en estas fichas son {formats}.")
    if platforms:
        parts.append(f"Entre las plataformas documentadas aparecen {platforms}.")
    if genres:
        parts.append(f"Entre los géneros con presencia en este conjunto figuran {genres}.")
    return " ".join(parts)


def taxonomy_entity_copy(taxonomy: str, entity: dict[str, Any]) -> tuple[str, str, str, str]:
    """Copy específico para que las nuevas taxonomías sean naturales y útiles."""
    name = entity["name"]
    count = entity["count"]
    cfg = TAXONOMIES[taxonomy]

    if taxonomy == "idiomas":
        if entity_key(name) == entity_key("Multilingüe"):
            h1 = "Juegos de PC multilingües"
        else:
            h1 = f"Juegos de PC en {name.casefold()}"
        title = f"{h1} · {SITE_NAME}"
        description = truncate(f"{count} ediciones físicas de juegos de PC con contenido documentado en {name}, catalogadas en {SITE_NAME}.", 155)
        lead = f"PC Game Archive reúne {count} ediciones físicas con {name} documentado como idioma de la edición."
        return title, h1, description, lead

    if taxonomy == "soportes":
        h1 = f"Juegos de PC en {name}"
        title = f"{h1} · {SITE_NAME}"
        description = truncate(f"{count} ediciones físicas de juegos de PC distribuidas en {name}, documentadas en {SITE_NAME}.", 155)
        lead = f"PC Game Archive reúne {count} ediciones físicas que incluyen {name} como soporte de distribución documentado."
        return title, h1, description, lead

    if taxonomy == "mercados":
        h1 = f"Ediciones de PC para {name}"
        title = f"{h1} · {SITE_NAME}"
        description = truncate(f"{count} ediciones físicas de videojuegos de PC destinadas al mercado de {name}, documentadas en {SITE_NAME}.", 155)
        lead = f"PC Game Archive reúne {count} ediciones físicas con {name} documentado como mercado o territorio comercial."
        return title, h1, description, lead

    if taxonomy == "anos":
        h1 = f"Juegos de PC de {name}"
        title = f"{h1} · {SITE_NAME}"
        description = truncate(f"{count} ediciones físicas de juegos de PC publicadas en {name}, documentadas en {SITE_NAME}.", 155)
        lead = f"PC Game Archive reúne {count} ediciones físicas cuyo año de publicación documentado es {name}."
        return title, h1, description, lead

    if taxonomy == "tipos-edicion":
        h1 = f"{name}: ediciones de juegos de PC"
        title = f"{h1} · {SITE_NAME}"
        description = truncate(f"{count} ediciones físicas de juegos de PC clasificadas como {name}, documentadas en {SITE_NAME}.", 155)
        lead = f"PC Game Archive reúne {count} ediciones físicas clasificadas como {name}."
        return title, h1, description, lead

    h1 = f"{name}: juegos de PC"
    title = f"{h1} · {SITE_NAME}"
    description = truncate(f"{count} ediciones físicas de videojuegos de PC relacionadas con {name}, documentadas en {SITE_NAME}.", 155)
    lead = f"PC Game Archive reúne {count} ediciones físicas del catálogo asociadas a {name} como {cfg['singular']}."
    return title, h1, description, lead


def taxonomy_hub_jsonld(base_url: str, taxonomy: str, entities: list[dict[str, Any]]) -> dict[str, Any]:
    cfg = TAXONOMIES[taxonomy]
    return {
        "@context":"https://schema.org",
        "@type":"CollectionPage",
        "name":f'{cfg["label"]} · {SITE_NAME}',
        "url":abs_url(base_url, f"{taxonomy}/"),
        "inLanguage":"es",
        "isPartOf":{"@type":"WebSite","name":SITE_NAME,"url":base_url.rstrip("/") + "/"},
        "mainEntity":{
            "@type":"ItemList",
            "numberOfItems":len(entities),
            "itemListElement":[
                {"@type":"ListItem","position":i+1,"name":entity["name"],"url":abs_url(base_url, entity_route(taxonomy, entity))}
                for i, entity in enumerate(entities)
            ],
        },
    }


def generate_taxonomy_pages(games: list[dict[str, Any]], out: Path, base_url: str) -> dict[str, list[dict[str, Any]]]:
    """Genera hubs y páginas SEO de entidades con suficiente representación en el catálogo."""
    generated: dict[str, list[dict[str, Any]]] = {}
    for taxonomy, cfg in TAXONOMIES.items():
        root = out / taxonomy
        if root.exists():
            shutil.rmtree(root)

        all_entities = build_taxonomy_entities(games, taxonomy)
        if not taxonomy_is_publishable(games, taxonomy, all_entities):
            generated[taxonomy] = []
            continue

        root.mkdir(parents=True, exist_ok=True)
        entities = [e for e in all_entities if e["count"] >= cfg["min_count"]]
        generated[taxonomy] = entities
        hub_prefix = "../"
        hub_items = "\n".join(
            f'<a class="taxonomy-item" href="{h(hub_prefix + entity_route(taxonomy, entity))}"><strong>{h(entity["name"])}</strong><small>{entity["count"]} juegos</small></a>'
            for entity in entities
        )
        hub_title = f'{cfg["label"]} de videojuegos de PC · {SITE_NAME}'
        hub_desc = truncate(f'Explora {cfg["label"].lower()} presentes en las ediciones físicas documentadas por {SITE_NAME}. Índice conectado con las fichas del archivo.', 155)
        hub_body = f'''<main class="wrap">
  <nav class="breadcrumbs"><a href="{hub_prefix}">Inicio</a> / <span>{h(cfg["label"])}</span></nav>
  <div class="page-head">
    <p class="eyebrow">Explorar el catálogo</p>
    <h1>{h(cfg["label"])}</h1>
    <p class="lead">Índice de {h(cfg["label"].lower())} presentes en PC Game Archive. Se muestran entidades con al menos {cfg["min_count"]} fichas documentadas y solo se publica el índice cuando el campo dispone de masa crítica suficiente.</p>
  </div>
  <p class="count">{len(entities)} entidades disponibles.</p>
  <div class="taxonomy-grid">{hub_items}</div>
</main>'''
        hub_page = layout(
            hub_title,
            hub_desc,
            abs_url(base_url, f"{taxonomy}/"),
            f"{taxonomy}/",
            hub_body,
            prefix=hub_prefix,
            subtitle=f'Índice de {cfg["label"].lower()}',
            jsonld=[organization_jsonld(base_url), taxonomy_hub_jsonld(base_url, taxonomy, entities), taxonomy_breadcrumb_jsonld(base_url, taxonomy)],
        )
        (root / "index.html").write_text(hub_page, encoding="utf-8")

        for entity in entities:
            # Las landings editoriales existentes son el destino canónico de estas entidades.
            if (taxonomy, entity["key"]) in TAXONOMY_ROUTE_OVERRIDES:
                continue
            selected = entity["games"]
            entity_prefix = "../../"
            cards = "\n".join(card(game, entity_prefix) for game in selected[:24])
            context = entity_context_text(entity)
            values_attr = "|".join(entity["variants"])
            title, entity_h1, description, lead = taxonomy_entity_copy(taxonomy, entity)
            related = [e for e in entities if e["key"] != entity["key"]][:8]
            related_html = "\n".join(
                f'<a class="taxonomy-item" href="{h(entity_prefix + entity_route(taxonomy, other))}"><strong>{h(other["name"])}</strong><small>{other["count"]} juegos</small></a>'
                for other in related
            )
            entity_body = f'''<main class="wrap">
  <nav class="breadcrumbs"><a href="{entity_prefix}">Inicio</a> / <a href="{entity_prefix}{taxonomy}/">{h(cfg["label"])}</a> / <span>{h(entity["name"])}</span></nav>
  <div class="page-head">
    <p class="eyebrow">{h(cfg["eyebrow"])}</p>
    <h1>{h(entity_h1)}</h1>
    <p class="lead">{h(lead)}</p>
  </div>
  <section class="content-card">
    <h2>Presencia en el archivo</h2>
    <p>{h(context or 'Esta página agrupa las ediciones físicas relacionadas con esta entidad dentro del catálogo documental.')}</p>
  </section>
  <section>
    <div class="section-head"><h2>Ediciones documentadas</h2><a href="{entity_prefix}{taxonomy}/">Ver {h(cfg["label"].lower())}</a></div>
    <form class="toolbar" action="./" method="get"><input name="q" placeholder="Filtrar dentro de {h(entity['name'])}…"><button>Buscar</button></form>
    <p class="count">{len(selected)} juegos encontrados.</p>
    <div class="grid cards" data-catalog-list data-default-taxonomy="{h(cfg['field'])}" data-default-taxonomy-values="{h(values_attr)}">{cards}</div>
    <div class="load-sentinel" data-load-sentinel aria-hidden="true"></div>
  </section>
  <section class="text-section"><h2>Explorar otros {h(cfg["label"].lower())}</h2><div class="taxonomy-grid">{related_html}</div></section>
  <script src="{entity_prefix}assets/js/search-index.js"></script>
  <script src="{entity_prefix}assets/js/catalogo.js" defer></script>
</main>'''
            page = layout(
                title,
                description,
                abs_url(base_url, entity_route(taxonomy, entity)),
                f"{taxonomy}/",
                entity_body,
                prefix=entity_prefix,
                subtitle=f'{cfg["label"]} · Archivo documental',
                jsonld=[organization_jsonld(base_url), collection_jsonld(base_url, entity_route(taxonomy, entity), f'{entity["name"]}: juegos de PC', description, selected), taxonomy_breadcrumb_jsonld(base_url, taxonomy, entity)],
            )
            target = root / entity["slug"] / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(page, encoding="utf-8")
    return generated


def generate_series(games: list[dict[str, Any]], out: Path, base_url: str) -> None:
    counter = Counter()
    for g in games:
        for s in g.get("serie") or []:
            counter[s] += 1
    items = "\n".join(
        f'<a class="taxonomy-item" href="./?serie={quote(name)}"><strong>{h(name)}</strong><small>{count} juegos</small></a>'
        for name, count in sorted(counter.items(), key=lambda x: (-x[1], x[0].lower()))
    )
    title = "Series y colecciones · PC Game Archive"
    desc = "Explora las series, formatos y colecciones documentadas en PC Game Archive."
    body = f'''<main class="wrap">
  <div class="page-head"><p class="eyebrow">Exploración temática</p><h1>Series y colecciones</h1><p>{h(desc)}</p></div>
  <div class="taxonomy-grid">{items}</div>
</main>'''
    (out / "series.html").write_text(layout(title, desc, abs_url(base_url, "series.html"), "series.html", body), encoding="utf-8")


def acquisition_breadcrumb_jsonld(base_url: str) -> dict[str, Any]:
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Inicio","item":abs_url(base_url, "")},
        {"@type":"ListItem","position":2,"name":"Vender o donar videojuegos de PC","item":abs_url(base_url, "vender-videojuegos-pc-antiguos/")},
    ]}


def generate_acquisition_landing(out: Path, base_url: str) -> None:
    route = "vender-videojuegos-pc-antiguos/"
    title = "Vender o donar videojuegos antiguos de PC · PC Game Archive"
    desc = "Compra y donación de videojuegos antiguos de PC: Big Box, CD-ROM, DVD, Jewel Case, disquetes, manuales y colecciones. Contacta con PC Game Archive."
    prefix = "../"
    sell_mail = f"mailto:{CONTACT_EMAIL}?subject=Quiero%20vender%20videojuegos%20de%20PC"
    donate_mail = f"mailto:{CONTACT_EMAIL}?subject=Quiero%20donar%20videojuegos%20de%20PC"
    general_mail = f"mailto:{CONTACT_EMAIL}?subject=Consulta%20sobre%20videojuegos%20para%20PC%20Game%20Archive"
    body = f'''<main>
<section class="acquisition-hero">
  <div class="wrap acquisition-hero-grid">
    <div>
      <nav class="breadcrumbs" aria-label="Migas de pan"><a href="../">Inicio</a> / <span>Ofrecer juegos</span></nav>
      <p class="eyebrow">Compramos · Recibimos donaciones · Preservamos</p>
      <h1>¿Tienes videojuegos antiguos de PC?</h1>
      <p class="lead">PC Game Archive busca ediciones físicas para ampliar y documentar el archivo. Compramos colecciones, lotes y juegos individuales y también aceptamos donaciones.</p>
      <div class="actions acquisition-actions">
        <a class="button" href="{sell_mail}" data-acquisition-intent="sell" data-acquisition-channel="email">Quiero vender juegos</a>
        <a class="button button-secondary" href="{donate_mail}" data-acquisition-intent="donate" data-acquisition-channel="email">Quiero donar material</a>
      </div>
    </div>
    <figure class="acquisition-visual">
      <img src="/anuncio_with_bgc.png" alt="PC Game Archive busca videojuegos clásicos de PC para preservar y documentar" width="1080" height="1080" loading="eager" fetchpriority="high">
    </figure>
  </div>
</section>
<section class="wrap acquisition-section">
  <div class="section-head"><h2>Qué material buscamos</h2></div>
  <div class="acquisition-grid">
    <article class="content-card"><h3>Ediciones físicas</h3><p>Big Box, CD-ROM, DVD, Jewel Case y juegos distribuidos en disquete.</p></article>
    <article class="content-card"><h3>Documentación</h3><p>Manuales, mapas, guías, referencias rápidas, catálogos y otros elementos originales de la edición.</p></article>
    <article class="content-card"><h3>Material promocional</h3><p>Folletos, press kits, material de distribuidor y otros documentos relacionados con la publicación del juego.</p></article>
    <article class="content-card"><h3>Ediciones españolas y europeas</h3><p>Nos interesan especialmente las variantes distribuidas en España y Europa, aunque puedes consultarnos por cualquier edición física de PC.</p></article>
  </div>
  <p class="acquisition-note"><strong>No tiene que estar todo completo.</strong> Una caja, un manual, un disco o un lote parcial también puede tener interés documental para el archivo.</p>
</section>
<section class="acquisition-soft">
  <div class="wrap acquisition-section">
    <div class="section-head"><h2>Cómo funciona</h2></div>
    <ol class="acquisition-steps">
      <li><strong>Cuéntanos qué tienes.</strong><span>Puede ser una colección completa, un lote o unos pocos juegos.</span></li>
      <li><strong>Envíanos fotos o una lista.</strong><span>Con unas imágenes generales y los títulos podemos hacer una primera revisión.</span></li>
      <li><strong>Revisamos el material.</strong><span>Valoramos su interés para el archivo y te indicamos si podemos adquirirlo o incorporarlo como donación.</span></li>
      <li><strong>Acordamos los siguientes pasos.</strong><span>Si seguimos adelante, concretamos contigo la forma de entrega o envío.</span></li>
    </ol>
  </div>
</section>
<section class="wrap acquisition-section donation-transparency" aria-labelledby="donation-treatment-title">
  <div class="project-split">
    <div>
      <p class="eyebrow">Donaciones y conservación</p>
      <h2 id="donation-treatment-title">¿Qué ocurre con el material que se dona?</h2>
      <p class="lead-small">Una donación no se incorpora simplemente a un almacén. Cada pieza pasa por un proceso de documentación y conservación pensado para preservar tanto el objeto físico como su contexto.</p>
      <a class="button button-secondary" href="../proyecto/#conservacion">Ver cómo conservamos el material</a>
    </div>
    <div class="donation-treatment-grid">
      <article><strong>Procedencia</strong><span>Registramos el origen de la pieza cuando el donante desea que quede documentado.</span></article>
      <article><strong>Catalogación</strong><span>Identificamos edición, formato, soporte, idioma, mercado y elementos incluidos.</span></article>
      <article><strong>Conservación física</strong><span>Limpiamos, protegemos y almacenamos caja, manuales y soportes para reducir su deterioro.</span></article>
      <article><strong>Preservación digital</strong><span>Cuando procede, realizamos y verificamos copias de preservación de los soportes para evitar depender del original en comprobaciones internas.</span></article>
    </div>
  </div>
  <p class="acquisition-note"><strong>Situación actual:</strong> el catálogo y la documentación son públicos en la web, pero la colección física todavía no dispone de una exposición permanente. El roadmap del proyecto contempla colaborar con entidades y espacios que permitan exponerla con garantías.</p>
</section>
<section class="wrap acquisition-section">
  <div class="acquisition-contact-card">
    <div>
      <p class="eyebrow">Contacto directo</p>
      <h2>¿Quieres ofrecernos una colección o un juego?</h2>
      <p>Escríbenos indicando, si puedes, qué títulos tienes y adjunta algunas fotografías. No hace falta preparar un inventario perfecto antes de contactar.</p>
    </div>
    <div class="actions acquisition-actions">
      <a class="button" href="{general_mail}" data-acquisition-intent="general" data-acquisition-channel="email">contacto@pcgamearchive.org</a>
      <a class="button button-secondary" href="{h(CONTACT_SOCIAL['instagram'])}" target="_blank" rel="noopener" data-acquisition-intent="general" data-acquisition-channel="instagram">@pc_game_archive</a>
    </div>
  </div>
</section>
<section class="wrap acquisition-section acquisition-faq" aria-labelledby="faq-title">
  <div class="section-head"><h2 id="faq-title">Preguntas habituales</h2></div>
  <details><summary>¿Solo os interesan colecciones grandes?</summary><p>No. Puedes contactar aunque tengas un único juego o unos pocos títulos.</p></details>
  <details><summary>¿Aceptáis material incompleto?</summary><p>Sí. Cajas, manuales, discos, disquetes y otros elementos sueltos pueden tener valor documental aunque la edición no esté completa.</p></details>
  <details><summary>¿Compráis y también aceptáis donaciones?</summary><p>Sí. Estudiamos ambas opciones en función del material y de lo que prefiera la persona que contacta.</p></details>
  <details><summary>¿Qué tratamiento recibe una donación?</summary><p>La documentamos, catalogamos, protegemos físicamente y, cuando procede, realizamos copias de preservación de los soportes. Puedes consultar el proceso completo en <a href="../proyecto/#conservacion">El proyecto</a>.</p></details>
  <details><summary>¿La colección está expuesta al público?</summary><p>Actualmente la documentación del archivo es pública en la web, mientras que la colección física se conserva de forma privada y protegida. El objetivo es habilitar en el futuro exposiciones o colaboraciones con entidades que puedan ofrecer condiciones adecuadas de seguridad y conservación.</p></details>
  <details><summary>¿Puedo contactar aunque no sepa exactamente qué edición tengo?</summary><p>Sí. Unas fotografías de la portada, trasera y contenido suelen ser suficientes para comenzar a identificarla.</p></details>
</section>
</main>'''
    jsonld = [
        organization_jsonld(base_url),
        acquisition_breadcrumb_jsonld(base_url),
        {"@context":"https://schema.org","@type":"WebPage","name":"Vender o donar videojuegos antiguos de PC","url":abs_url(base_url, route),"description":desc,"inLanguage":"es","about":{"@type":"Thing","name":"Videojuegos físicos de PC"}},
    ]
    target = out / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        layout(title, desc, abs_url(base_url, route), route, body, prefix=prefix, subtitle="Preservación de videojuegos físicos de PC", image=abs_url(base_url, "anuncio_with_bgc.png"), jsonld=jsonld, image_alt="PC Game Archive busca videojuegos clásicos de PC para preservar y documentar"),
        encoding="utf-8",
    )



def project_breadcrumb_jsonld(base_url: str) -> dict[str, Any]:
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Inicio","item":abs_url(base_url, "")},
        {"@type":"ListItem","position":2,"name":"El proyecto","item":abs_url(base_url, "proyecto/")},
    ]}


def generate_project_page(out: Path, base_url: str) -> None:
    route = "proyecto/"
    title = "El proyecto · Propósito, conservación y roadmap · PC Game Archive"
    desc = "Conoce el propósito de PC Game Archive, cómo conservamos videojuegos físicos de PC, nuestros principios y el roadmap del proyecto."
    prefix = "../"
    body = '''<main class="project-page">
<section class="project-hero">
  <div class="wrap project-hero-grid">
    <div>
      <nav class="breadcrumbs" aria-label="Migas de pan"><a href="../">Inicio</a> / <span>El proyecto</span></nav>
      <p class="eyebrow">Preservar · Documentar · Divulgar</p>
      <h1>Preservar el videojuego de PC como patrimonio documental</h1>
      <p class="lead">PC Game Archive es un proyecto independiente dedicado a conservar ediciones físicas de videojuegos de PC, documentarlas con rigor y mantener accesible la información que las rodea.</p>
      <div class="actions project-actions">
        <a class="button" href="#proposito">Conocer el propósito</a>
        <a class="button button-secondary" href="#roadmap">Ver roadmap</a>
      </div>
    </div>
    <aside class="project-status-card" aria-label="Estado actual de PC Game Archive">
      <p class="eyebrow">Estado actual</p>
      <strong>Proyecto independiente en desarrollo</strong>
      <p>Dos personas impulsan actualmente el archivo, su conservación física, la infraestructura técnica y la documentación pública.</p>
      <a href="../catalogo/">Explorar el catálogo →</a>
    </aside>
  </div>
</section>
<nav class="project-subnav" aria-label="Secciones de El proyecto">
  <div class="wrap">
    <a href="#proposito">Propósito</a>
    <a href="#que-hacemos">Qué hacemos</a>
    <a href="#principios">Principios</a>
    <a href="#conservacion">Conservación</a>
    <a href="#roadmap">Roadmap</a>
    <a href="#quienes-somos">Quiénes somos</a>
  </div>
</nav>
<section class="wrap project-section" id="proposito">
  <div class="project-section-intro">
    <p class="eyebrow">Propósito del proyecto</p>
    <h2>Conservar algo más que el software</h2>
    <p class="project-mission">__PCGA_MISSION__</p>
    <p>Además de conservar los soportes originales, reconstruimos los entornos tecnológicos históricos y documentamos los procedimientos necesarios para volver a ejecutar los videojuegos con fidelidad y de forma reproducible.</p>
    <p>Una edición física cuenta una parte de la historia que no está contenida únicamente en el ejecutable: caja, manuales, mapas, soportes, requisitos técnicos, distribuidor, idioma, mercado, sistemas de protección y materiales promocionales.</p>
    <p>El propósito de PC Game Archive es preservar ese conjunto y documentarlo de forma estructurada para que siga teniendo valor histórico, técnico y cultural con el paso del tiempo.</p>
  </div>
  <div class="project-purpose-grid">
    <article><span aria-hidden="true">01</span><h3>Preservar</h3><p>Proteger las ediciones físicas y reducir el deterioro de cajas, documentación y soportes originales.</p></article>
    <article><span aria-hidden="true">02</span><h3>Documentar</h3><p>Registrar cada edición, sus particularidades y su contexto mediante datos estructurados y fotografía.</p></article>
    <article><span aria-hidden="true">03</span><h3>Investigar</h3><p>Relacionar desarrolladores, distribuidores, plataformas, mercados, formatos y variantes de publicación.</p></article>
    <article><span aria-hidden="true">04</span><h3>Divulgar</h3><p>Hacer accesible el conocimiento generado y acercar la historia del videojuego de PC a aficionados e investigadores.</p></article>
  </div>
</section>
<section class="project-soft" id="que-hacemos">
  <div class="wrap project-section">
    <div class="project-section-intro">
      <p class="eyebrow">Qué hacemos</p>
      <h2>Un archivo físico apoyado por una capa documental digital</h2>
    </div>
    <div class="project-work-grid">
      <article><h3>Archivo físico</h3><p>Conservamos los ejemplares originales y los elementos que forman parte de cada edición.</p></article>
      <article><h3>Catálogo documental</h3><p>Creamos fichas públicas con fotografías, datos editoriales, técnicos y de conservación de cada pieza.</p></article>
      <article><h3>Preservación de soportes</h3><p>Realizamos copias de preservación de CD, DVD y disquetes cuando procede y verificamos su integridad para reducir el uso del soporte original.</p></article>
      <article><h3>Contexto histórico</h3><p>Conectamos las piezas por formato, plataforma, desarrollador, distribuidor, mercado, idioma, soporte y otros atributos documentales.</p></article>
    </div>
  </div>
</section>
<section class="wrap project-section" id="principios">
  <div class="project-section-intro">
    <p class="eyebrow">Principios</p>
    <h2>Cómo entendemos el archivo</h2>
  </div>
  <div class="principles-list">
    <article><strong>Preservación antes que especulación.</strong><p>Las piezas incorporadas al archivo tienen una finalidad documental y de conservación, no forman un inventario comercial.</p></article>
    <article><strong>La edición importa.</strong><p>Dos copias del mismo juego pueden documentar mercados, idiomas, contenidos o distribuidores diferentes.</p></article>
    <article><strong>La procedencia también es patrimonio.</strong><p>Cuando es posible y la persona que aporta el material lo desea, conservamos la información sobre su origen y donación.</p></article>
    <article><strong>Transparencia sobre el estado del proyecto.</strong><p>Diferenciamos lo que PC Game Archive ofrece hoy de los objetivos que todavía forman parte del roadmap.</p></article>
    <article><strong>Respeto por la propiedad intelectual.</strong><p>La preservación técnica del software no implica su distribución pública. Cualquier futura modalidad de acceso se planteará dentro del marco jurídico aplicable.</p></article>
  </div>
</section>
<section class="project-conservation" id="conservacion">
  <div class="wrap project-section">
    <div class="project-section-intro">
      <p class="eyebrow">Conservación</p>
      <h2>Qué ocurre cuando una pieza entra en PC Game Archive</h2>
      <p>El proceso se adapta al estado y características de cada edición, pero sigue una secuencia común orientada a conservar el objeto y generar documentación útil.</p>
    </div>
    <ol class="conservation-steps">
      <li><span>01</span><div><strong>Recepción y procedencia</strong><p>Identificamos el material recibido, su estado y, cuando corresponde, la persona o colección de procedencia.</p></div></li>
      <li><span>02</span><div><strong>Inspección y limpieza</strong><p>Revisamos caja, manuales, discos, disquetes y otros elementos y realizamos una limpieza no invasiva cuando es necesaria.</p></div></li>
      <li><span>03</span><div><strong>Catalogación</strong><p>Documentamos edición, año, mercado, idioma, formato, soportes, plataforma, desarrollador, distribuidor y contenido.</p></div></li>
      <li><span>04</span><div><strong>Documentación fotográfica</strong><p>Fotografiamos la pieza y sus elementos para dejar constancia visual de la edición conservada.</p></div></li>
      <li><span>05</span><div><strong>Preservación digital</strong><p>Cuando procede, generamos copias de preservación de los soportes y comprobamos su integridad y capacidad de ejecución para uso interno del archivo.</p></div></li>
      <li><span>06</span><div><strong>Protección y almacenamiento</strong><p>Protegemos el material —incluidas cajas de tereftalato de polietileno (PET) cuando son adecuadas— y lo almacenamos evitando exposición directa al sol, polvo y humedad.</p></div></li>
    </ol>
    <div class="project-current-note">
      <strong>¿Está expuesta actualmente la colección?</strong>
      <p>La documentación es pública a través de pcgamearchive.org. La colección física todavía se conserva en un espacio privado y protegido; la exposición pública forma parte de una fase posterior del proyecto.</p>
    </div>
  </div>
</section>
<section class="wrap project-section" id="roadmap">
  <div class="project-section-intro">
    <p class="eyebrow">Roadmap</p>
    <h2>De archivo independiente a proyecto de preservación estable</h2>
    <p>El roadmap expresa dirección, no fechas cerradas. PC Game Archive crece de forma gradual con recursos propios y cada hito debe consolidarse antes de abordar el siguiente.</p>
  </div>
  <div class="roadmap-list">
    <article class="roadmap-item is-done"><div class="roadmap-state">En funcionamiento</div><div><h3>Archivo físico y catálogo documental</h3><p>Conservación de ejemplares, catalogación estructurada, fotografía y publicación de fichas en la web.</p></div></article>
    <article class="roadmap-item is-done"><div class="roadmap-state">En funcionamiento</div><div><h3>Preservación de soportes</h3><p>Copias de seguridad y verificación técnica de soportes originales para reducir su manipulación.</p></div></article>
    <article class="roadmap-item is-progress"><div class="roadmap-state">En desarrollo</div><div><h3>Forma jurídica del proyecto</h3><p>Estudio de la figura adecuada para dotar al archivo de una estructura estable, sin ánimo especulativo y compatible con sus objetivos culturales.</p></div></article>
    <article class="roadmap-item is-progress"><div class="roadmap-state">En desarrollo</div><div><h3>Protocolo formal de donaciones</h3><p>Definición de trazabilidad, documentación de procedencia, recepción y condiciones de conservación del material donado.</p></div></article>
    <article class="roadmap-item is-future"><div class="roadmap-state">Objetivo futuro</div><div><h3>Colaboración y exposición</h3><p>Buscar acuerdos con ayuntamientos, asociaciones, instituciones culturales u otros espacios que permitan exposiciones temporales o permanentes con garantías adecuadas.</p></div></article>
    <article class="roadmap-item is-future"><div class="roadmap-state">Objetivo futuro</div><div><h3>Reconocimiento y protección cultural</h3><p>Estudiar las vías de registro, reconocimiento o colaboración cultural que resulten aplicables a la colección una vez consolidada su estructura jurídica.</p></div></article>
    <article class="roadmap-item is-future"><div class="roadmap-state">Objetivo futuro</div><div><h3>Acceso técnico al software preservado</h3><p>Investigar un entorno controlado de consulta o ejecución del software histórico, condicionado a la viabilidad técnica y al marco de propiedad intelectual.</p></div></article>
  </div>
</section>
<section class="project-soft" id="quienes-somos">
  <div class="wrap project-section project-about-grid">
    <div>
      <p class="eyebrow">Quiénes somos</p>
      <h2>Dos personas y una colección que quiere convertirse en archivo</h2>
      <p>PC Game Archive está impulsado actualmente por dos aficionados a la historia del videojuego de PC. El proyecto nace de una colección particular y de la convicción de que este patrimonio merece ser documentado y conservado antes de que cajas, manuales y soportes desaparezcan o pierdan su contexto.</p>
      <p>La infraestructura, el espacio, la catalogación y la conservación se mantienen hoy con recursos propios. Por eso preferimos explicar con claridad qué hacemos ya y qué queremos construir progresivamente.</p>
    </div>
    <aside class="project-cta-card">
      <p class="eyebrow">Ayuda a preservar</p>
      <h3>¿Tienes material que pueda formar parte del archivo?</h3>
      <p>Si conservas videojuegos físicos, manuales, soportes o documentación de PC, puedes proponernos una venta o una donación. Si prefieres contribuir a la sostenibilidad del proyecto, también puedes apoyarlo económicamente.</p>
      <div class="actions project-actions">
        <a class="button" href="../vender-videojuegos-pc-antiguos/">Ofrecer juegos o material</a>
        <a class="button button-secondary" href="../apoyar/">Apoyar el proyecto</a>
      </div>
    </aside>
  </div>
</section>
</main>'''.replace('__PCGA_MISSION__', h(SITE_MISSION))
    jsonld = [
        organization_jsonld(base_url),
        project_breadcrumb_jsonld(base_url),
        {"@context":"https://schema.org","@type":"AboutPage","name":"El proyecto · PC Game Archive","url":abs_url(base_url, route),"description":desc,"inLanguage":"es","about":{"@type":"Thing","name":"Preservación y documentación de videojuegos físicos de PC"}},
    ]
    target = out / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        layout(title, desc, abs_url(base_url, route), route, body, prefix=prefix, subtitle="Preservación y documentación de videojuegos físicos de PC", jsonld=jsonld),
        encoding="utf-8",
    )

def support_breadcrumb_jsonld(base_url: str) -> dict[str, Any]:
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Inicio","item":abs_url(base_url, "")},
        {"@type":"ListItem","position":2,"name":"Apoya PC Game Archive","item":abs_url(base_url, "apoyar/")},
    ]}


def generate_support_page(out: Path, base_url: str) -> None:
    route = "apoyar/"
    title = "Apoya PC Game Archive · Preservación de videojuegos de PC"
    desc = "Apoya la conservación, documentación y crecimiento de PC Game Archive, un archivo independiente de ediciones físicas de videojuegos de PC."
    prefix = "../"
    body = '''<main class="support-page">
<section class="support-hero">
  <div class="wrap support-hero-grid">
    <div>
      <nav class="breadcrumbs" aria-label="Migas de pan"><a href="../">Inicio</a> / <span>Apoyar</span></nav>
      <p class="eyebrow">Sostenibilidad del archivo</p>
      <h1>Ayúdanos a preservar la historia del videojuego de PC</h1>
      <div class="support-piece-context" data-support-piece-context hidden>
        <h2>Estás apoyando la conservación de <span data-support-piece-title></span></h2>
        <p>Has llegado desde la documentación de esta pieza. Tu aportación contribuye a conservarla y documentarla dentro del conjunto de PC Game Archive.</p>
        <div class="actions support-piece-actions">
          <a class="button" href="https://ko-fi.com/pcgamearchive" target="_blank" rel="noopener noreferrer" data-support-provider="ko-fi" data-support-piece-kofi-button>Apoyar la conservación de esta pieza en Ko-fi</a>
        </div>
      </div>
      <p class="lead">PC Game Archive es un proyecto independiente dedicado a preservar, catalogar y documentar ediciones físicas de videojuegos de PC.</p>
      <p>El archivo se mantiene con recursos propios. Cada nueva incorporación implica no solo conservar un juego, sino también catalogarlo, fotografiarlo, documentarlo, almacenarlo adecuadamente y mantener disponible públicamente toda esa información.</p>
      <p>Si consideras valioso este trabajo y quieres contribuir a que continúe creciendo, puedes apoyar económicamente el proyecto mediante una aportación voluntaria.</p>
      <div class="actions support-actions" data-support-general-actions>
        <a class="button" href="https://ko-fi.com/pcgamearchive" target="_blank" rel="noopener noreferrer" data-support-provider="ko-fi" data-support-kofi-button>Apoyar PC Game Archive en Ko-fi</a>
      </div>
      <p class="support-payment-note" data-support-general-note>Las aportaciones se realizan externamente mediante Ko-fi. Actualmente el pago está disponible a través de PayPal.</p>
    </div>
    <aside class="support-principle-card">
      <p class="eyebrow">Nuestro compromiso</p>
      <strong>El archivo seguirá siendo público</strong>
      <p>El apoyo económico contribuye a sostener el proyecto, pero no condiciona el acceso a sus fichas, fotografías, herramientas de búsqueda ni contenidos documentales.</p>
    </aside>
  </div>
</section>
<section class="wrap support-section" id="destino">
  <div class="support-section-intro">
    <p class="eyebrow">Destino de las aportaciones</p>
    <h2>¿A qué ayuda tu apoyo?</h2>
    <p>Las aportaciones ayudan a cubrir recursos directamente relacionados con la conservación, documentación, infraestructura y crecimiento del archivo.</p>
  </div>
  <div class="support-grid">
    <article><span aria-hidden="true">01</span><h3>Conservación física</h3><p>Materiales de protección y almacenamiento adecuados para conservar cajas, manuales, discos y demás componentes de las ediciones físicas.</p></article>
    <article><span aria-hidden="true">02</span><h3>Preservación digital</h3><p>Almacenamiento y equipamiento necesario para realizar y conservar copias de preservación del material cuando sea posible.</p></article>
    <article><span aria-hidden="true">03</span><h3>Infraestructura</h3><p>Dominio, almacenamiento, servicios y herramientas necesarios para mantener PC Game Archive disponible y continuar desarrollándolo.</p></article>
    <article><span aria-hidden="true">04</span><h3>Nuevas incorporaciones</h3><p>Adquisición de videojuegos y ediciones relevantes que permitan ampliar la representación del videojuego físico de PC dentro del archivo.</p></article>
    <article><span aria-hidden="true">05</span><h3>Documentación</h3><p>Catalogación, fotografía, investigación y contextualización de las ediciones incorporadas.</p></article>
  </div>
</section>
<section class="support-soft">
  <div class="wrap support-section support-open-grid">
    <div>
      <p class="eyebrow">Un archivo abierto</p>
      <h2>PC Game Archive seguirá siendo público</h2>
      <p>El apoyo económico no da acceso a contenido exclusivo porque nuestro objetivo es precisamente el contrario: que la documentación que generamos permanezca accesible públicamente.</p>
      <p>Las fichas, fotografías, herramientas de búsqueda y contenidos documentales del archivo continuarán estando disponibles para todos.</p>
      <p>Apoyar PC Game Archive significa contribuir a que podamos seguir preservando, documentando y haciendo accesible este patrimonio.</p>
    </div>
    <div>
      <p class="eyebrow">Transparencia e independencia</p>
      <h2>Un proyecto independiente</h2>
      <p>PC Game Archive es un proyecto independiente mantenido actualmente por sus responsables con recursos propios.</p>
      <p>Las aportaciones recibidas se destinan al mantenimiento, conservación y crecimiento del archivo. La existencia de apoyo económico, colaboraciones o futuras formas de financiación no condicionará qué videojuegos se documentan ni el contenido de sus fichas.</p>
      <p>Nuestra prioridad seguirá siendo la preservación y documentación rigurosa de las ediciones físicas de videojuegos de PC.</p>
    </div>
  </div>
</section>
<section class="wrap support-section">
  <div class="support-material-card">
    <div>
      <p class="eyebrow">Otra forma de colaborar</p>
      <h2>¿Prefieres aportar videojuegos al archivo?</h2>
      <p>Si tienes videojuegos físicos de PC, colecciones, lotes o material relacionado que quieras vender o ceder, disponemos de una vía específica para ello.</p>
      <p>Las incorporaciones pueden conservar información sobre su procedencia cuando la persona que aporta el material así lo desea.</p>
    </div>
    <a class="button" href="../vender-videojuegos-pc-antiguos/">Ofrecer juegos a PC Game Archive</a>
  </div>
</section>
<script src="../assets/js/search-index.js"></script>
<script>
(function(){
  var params=new URLSearchParams(location.search);
  var slug=(params.get('juego')||'').trim();
  if(!slug) return;
  var context=document.querySelector('[data-support-piece-context]');
  var titleNode=document.querySelector('[data-support-piece-title]');
  var generalActions=document.querySelector('[data-support-general-actions]');
  var generalNote=document.querySelector('[data-support-general-note]');
  if(!context || !titleNode) return;
  var games=Array.isArray(window.PCGA_SEARCH_INDEX)?window.PCGA_SEARCH_INDEX:[];
  var expected='/juegos/'+slug+'/';
  var game=games.find(function(item){return item && item.url===expected;});
  if(!game || !game.titulo) return;
  titleNode.textContent=game.titulo;
  if(generalActions) generalActions.hidden=true;
  if(generalNote) generalNote.hidden=true;
  context.hidden=false;
})();
</script>
</main>'''
    jsonld = [
        organization_jsonld(base_url),
        support_breadcrumb_jsonld(base_url),
        {"@context":"https://schema.org","@type":"WebPage","name":"Apoya PC Game Archive","url":abs_url(base_url, route),"description":desc,"inLanguage":"es","isPartOf":{"@type":"WebSite","name":SITE_NAME,"url":abs_url(base_url, "")}},
    ]
    target = out / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        layout(title, desc, abs_url(base_url, route), route, body, prefix=prefix, subtitle="Preservación y documentación de videojuegos físicos de PC", jsonld=jsonld),
        encoding="utf-8",
    )


def generate_services_page(out: Path, base_url: str) -> None:
    route = SERVICES_ROUTE
    title = "Servicios de preservación y compatibilidad de videojuegos de PC · PC Game Archive"
    desc = "¿Tu videojuego clásico de PC ya no funciona? Consulta sobre copias de seguridad, recuperación de disquetes y CD-ROM, compatibilidad y entornos portables."
    prefix = "../"
    subject = "Consulta sobre preservación y compatibilidad"
    mailto = "mailto:" + CONTACT_EMAIL + "?subject=" + quote(subject)
    social_links = "".join(
        f'<a class="button button-secondary" href="{h(url)}" target="_blank" rel="noopener noreferrer" data-services-channel="{h(channel)}">{h(channel.capitalize())}</a>'
        for channel, url in CONTACT_SOCIAL.items()
    )
    body = f'''<main class="services-page">
<section class="services-hero">
  <div class="wrap services-hero-grid">
    <div class="services-hero-copy">
      <nav class="breadcrumbs" aria-label="Migas de pan"><a href="../">Inicio</a> / <span>Servicios</span></nav>
      <h1>¿Tus videojuegos originales ya no funcionan?</h1>
      <p class="lead">Te ayudamos a conservar tus juegos clásicos de PC y a volver a ejecutarlos en equipos actuales.</p>
      <p>Un disquete que no se lee, un CD-ROM que falla o un juego de MS-DOS o Windows que ya no arranca: cuéntanos qué conservas y estudiaremos tu caso.</p>
      <p class="services-context" data-services-context hidden>Consultas sobre <strong data-services-game-title></strong>.</p>
      <div class="actions services-hero-actions"><a class="button" href="#contactar">Solicitar ayuda</a><a href="#experiencia" class="button button-secondary">Ver casos reales</a></div>
      <p class="services-note">No necesitas enviar soportes ni archivos para hacer una primera consulta.</p>
    </div>
    <figure class="services-hero-photo">
      <img src="../{h(SERVICES_IMAGE)}" alt="Cartel de los servicios de preservación y compatibilidad de PC Game Archive con un ordenador clásico, disquetes y CD-ROM" width="941" height="1672" loading="eager" fetchpriority="high">
    </figure>
  </div>
</section>
<section class="wrap services-section" aria-labelledby="services-overview-title">
  <h2 id="services-overview-title">¿En qué podemos ayudarte?</h2>
  <div class="services-grid">
    <article class="services-offer"><h3>Copias de seguridad</h3><p>Conserva una copia de tus soportes originales antes de que se deterioren. Te orientamos sobre las herramientas y los procedimientos cuando resulte legalmente procedente.</p><a class="services-choice" href="#contactar" data-service-choice="copia">Consultar sobre copias de seguridad <span aria-hidden="true">→</span></a></article>
    <article class="services-offer"><h3>Recuperación de soportes</h3><p>¿Tienes disquetes, CD-ROM o DVD con problemas de lectura? Evaluamos qué opciones de recuperación existen según su tipo y estado.</p><a class="services-choice" href="#contactar" data-service-choice="recuperacion">Consultar sobre recuperación <span aria-hidden="true">→</span></a></article>
    <article class="services-offer"><h3>Compatibilidad y ejecución</h3><p>Identificamos entornos y configuraciones para intentar ejecutar tus juegos originales de MS-DOS y Windows clásicos en un equipo actual.</p><a class="services-choice" href="#contactar" data-service-choice="compatibilidad">Consultar sobre compatibilidad <span aria-hidden="true">→</span></a></article>
    <article class="services-offer"><h3>Entornos portables personalizados</h3><p>Orientación y configuración adaptada a tu juego y a tu ordenador, con componentes autorizados y tus propios archivos legítimos.</p><a class="services-choice" href="#contactar" data-service-choice="portable">Consultar sobre entornos portables <span aria-hidden="true">→</span></a></article>
  </div>
</section>
<section class="services-soft" id="contactar" aria-labelledby="services-contact-title">
  <div class="wrap services-section">
    <div class="services-contact">
      <div class="services-contact-main">
        <h2 id="services-contact-title">Cuéntanos tu caso</h2>
        <p>Indícanos qué juego conservas y qué problema encuentras. Prepararemos una consulta por correo que podrás revisar y enviar tú mismo.</p>
        <form class="services-request-form" data-services-form hidden>
          <div class="services-form-field"><label for="services-type">¿Qué necesitas?</label><select id="services-type" data-services-form-type><option value="general">No estoy seguro / consulta general</option><option value="copia">Copias de seguridad</option><option value="recuperacion">Recuperación de soportes</option><option value="compatibilidad">Compatibilidad y ejecución</option><option value="portable">Entornos portables personalizados</option></select></div>
          <div class="services-form-field"><label for="services-game">Videojuego y edición</label><input id="services-game" data-services-form-title type="text" placeholder="Ej. Sam &amp; Max Hit the Road, Big Box" maxlength="160" required aria-required="true"></div>
          <div class="services-form-row">
            <div class="services-form-field"><label for="services-media">Soporte original <span>(opcional)</span></label><select id="services-media" data-services-form-media><option value="">Seleccionar</option><option>Disquetes</option><option>CD-ROM</option><option>DVD-ROM</option><option>Otro / no lo sé</option></select></div>
            <div class="services-form-field"><label for="services-os">Sistema actual <span>(opcional)</span></label><select id="services-os" data-services-form-os><option value="">Seleccionar</option><option>Windows 11</option><option>Windows 10</option><option>Otro Windows</option><option>macOS</option><option>Linux</option><option>Otro / no lo sé</option></select></div>
          </div>
          <div class="services-form-field"><label for="services-problem">Describe el problema</label><textarea id="services-problem" data-services-form-problem rows="4" maxlength="700" required aria-required="true" placeholder="Ej. La instalación falla al leer el segundo disco..."></textarea></div>
          <p class="services-note">Los datos se preparan en tu navegador. No se envían automáticamente. No incluyas contraseñas, claves ni archivos del juego.</p>
          <button type="submit" class="button">Preparar consulta por correo</button>
          <div class="services-draft" data-services-draft hidden>
            <h3>Tu consulta está preparada</h3><p>Revisa el texto, abre tu aplicación de correo o cópialo para enviarlo a {h(CONTACT_EMAIL)}.</p>
            <label class="services-draft-label" for="services-preview">Texto de la consulta</label><textarea data-services-preview id="services-preview" rows="8" readonly></textarea>
            <div class="actions"><a class="button" href="{h(mailto)}" data-services-channel="email" data-services-draft-email>Abrir correo</a><button type="button" class="button button-secondary" data-services-copy>Copiar consulta</button></div>
            <p class="services-note" data-services-copy-status role="status" aria-live="polite"></p>
          </div>
        </form>
        <noscript><p>Usa el enlace de correo electrónico o las redes sociales para enviar tu consulta.</p></noscript>
      </div>
      <aside class="services-channels" aria-label="Otras formas de contactar">
        <div><h3>¿Prefieres escribirnos directamente?</h3><p>También puedes enviarnos tu consulta por correo o por mensaje directo.</p><a class="button button-secondary" href="{h(mailto)}" data-services-channel="email" data-services-email>Escribir por correo</a><p class="services-note">{h(CONTACT_EMAIL)}</p></div>
        <div><h3>Redes sociales</h3><div class="actions">{social_links}</div></div>
        <div class="services-boundary"><h3>Qué puedes esperar</h3><p>Estudiaremos tu caso para valorar qué ayuda técnica podemos ofrecer. La consulta no implica un compromiso de contratación ni garantiza que se pueda recuperar o ejecutar el juego.</p></div>
      </aside>
    </div>
  </div>
</section>
<section class="wrap services-section" id="experiencia" aria-labelledby="services-experience-title">
  <h2 id="services-experience-title">Experiencia documentada en el archivo</h2>
  <p class="services-section-intro">Ejemplos reales de nuestro trabajo de preservación y compatibilidad, con procedimientos y resultados públicos.</p>
  <div class="services-proof-grid">
    <article class="services-proof"><h3>Curse of Enchantia</h3><p>Preservación de cuatro disquetes, recuperación parcial y contraste con una imagen de referencia.</p><a href="../documentacion/preservacion/curse-of-enchantia-bigbox/">Leer el informe de preservación <span aria-hidden="true">→</span></a></article>
    <article class="services-proof"><h3>Sam &amp; Max Hit the Road</h3><p>Instalación desde siete disquetes y entorno portable con DOSBox Staging, probado y documentado.</p><a href="../documentacion/guias/sam-max-hit-the-road-bigbox-dosbox-staging-portable/">Consultar la guía de ejecución <span aria-hidden="true">→</span></a></article>
    <article class="services-proof"><h3>Blade Runner</h3><p>Ejecución en Windows 10 de la edición española Jewel Case mediante ScummVM.</p><a href="../documentacion/guias/blade-runner-jewelcase-scummvm-windows-10/">Consultar la guía de compatibilidad <span aria-hidden="true">→</span></a></article>
  </div>
  <p class="services-all-docs"><a href="../documentacion/">Consultar toda la documentación técnica del archivo</a></p>
  <div class="services-boundary services-commitment"><h3>Nuestro compromiso</h3><p>La asistencia está dirigida a usuarios legítimos de videojuegos. No ofrecemos descargas de juegos, imágenes maestras del archivo ni componentes sujetos a licencias que no permitan su redistribución. Cada caso se evalúa respetando los derechos de propiedad intelectual.</p></div>
  <div class="services-bottom-cta"><a class="button" href="#contactar">Solicitar ayuda para mi juego</a></div>
</section>
<script src="../assets/js/search-index.js"></script>
<script>
(function(){{
  var slug=(new URLSearchParams(location.search).get('juego')||'').trim();
  if(!/^[a-z0-9-]+$/.test(slug)) return;
  var games=Array.isArray(window.PCGA_SEARCH_INDEX)?window.PCGA_SEARCH_INDEX:[];
  var game=games.find(function(item){{return item && item.url==='/juegos/'+slug+'/';}});
  if(!game || !game.titulo) return;
  var context=document.querySelector('[data-services-context]');
  var gameTitle=document.querySelector('[data-services-game-title]');
  var mail=document.querySelector('[data-services-email]');
  if(!context || !gameTitle || !mail) return;
  gameTitle.textContent=game.titulo;
  context.setAttribute('data-game-slug',slug);
  context.hidden=false;
  mail.href='mailto:{h(CONTACT_EMAIL)}?subject='+encodeURIComponent('Consulta sobre '+game.titulo);
  var formTitle=document.querySelector('[data-services-form-title]');
  if(formTitle) formTitle.value=game.titulo.slice(0,160);
}})();
</script>
<script>
(function(){{
  var form=document.querySelector('[data-services-form]');
  if(!form) return;
  var type=document.querySelector('[data-services-form-type]');
  var title=document.querySelector('[data-services-form-title]');
  var media=document.querySelector('[data-services-form-media]');
  var os=document.querySelector('[data-services-form-os]');
  var problem=document.querySelector('[data-services-form-problem]');
  var draft=document.querySelector('[data-services-draft]');
  var preview=document.querySelector('[data-services-preview]');
  var email=document.querySelector('[data-services-draft-email]');
  var copy=document.querySelector('[data-services-copy]');
  var status=document.querySelector('[data-services-copy-status]');
  var context=document.querySelector('[data-services-context]');
  if(!type || !title || !media || !os || !problem || !draft || !preview || !email || !copy || !status) return;
  var types={{general:'Consulta general',copia:'Copias de seguridad',recuperacion:'Recuperación de soportes',compatibilidad:'Compatibilidad y ejecución',portable:'Entornos portables personalizados'}};
  var emailSubject='';
  function record(event){{
    if(window.PCGA_ANALYTICS_ENABLED && typeof gtag==='function'){{
      gtag('event',event,{{service_type:Object.prototype.hasOwnProperty.call(types,type.value)?type.value:'general',source_page:location.pathname,game_slug:context && !context.hidden ? (context.getAttribute('data-game-slug')||'') : ''}});
    }}
  }}
  function invalidate(){{
    draft.hidden=true;
    preview.value='';
    emailSubject='';
    email.href='mailto:{h(CONTACT_EMAIL)}';
    status.textContent='';
  }}
  form.addEventListener('input',function(e){{
    if(e.target===title || e.target===problem) e.target.setCustomValidity('');
    invalidate();
  }});
  form.addEventListener('change',function(e){{if(e.target!==preview) invalidate();}});
  document.querySelectorAll('[data-service-choice]').forEach(function(link){{
    link.addEventListener('click',function(){{
      var choice=link.getAttribute('data-service-choice');
      if(Object.prototype.hasOwnProperty.call(types,choice)){{type.value=choice;invalidate();}}
    }});
  }});
  form.addEventListener('submit',function(e){{
    e.preventDefault();
    title.setCustomValidity(title.value.trim()?'':'Indica el videojuego y su edición si la conoces.');
    problem.setCustomValidity(problem.value.trim()?'':'Describe brevemente el problema.');
    if(!form.reportValidity()) return;
    var service=Object.prototype.hasOwnProperty.call(types,type.value)?types[type.value]:types.general;
    var safeTitle=title.value.trim().slice(0,160);
    emailSubject='Consulta PCGA: '+safeTitle.replace(/[\\r\\n]+/g,' ');
    var body=['Hola, PC Game Archive:', '', 'Quisiera consultar sobre: '+service,'Videojuego y edición: '+safeTitle,'Soporte original: '+(media.value||'No indicado'),'Sistema actual: '+(os.value||'No indicado'),'','Problema:',problem.value.trim().slice(0,700),'','Gracias.'].join('\\r\\n');
    preview.value=body;
    email.href='mailto:{h(CONTACT_EMAIL)}?subject='+encodeURIComponent(emailSubject)+'&body='+encodeURIComponent(body);
    status.textContent='';
    draft.hidden=false;
    record('servicios_consulta_preparada');
    preview.focus({{preventScroll:true}});
    draft.scrollIntoView({{block:'nearest'}});
  }});
  copy.addEventListener('click',function(){{
    var content='Asunto: '+emailSubject+'\\r\\n\\r\\n'+preview.value;
    if(navigator.clipboard && navigator.clipboard.writeText){{
      navigator.clipboard.writeText(content).then(function(){{status.textContent='Consulta copiada. Pégala en tu correo.';record('servicios_consulta_copiada');}},function(){{preview.focus();preview.select();status.textContent='Selecciona y copia el texto manualmente.';}});
    }}else{{preview.focus();preview.select();status.textContent='Selecciona y copia el texto manualmente.';}}
  }});
  form.hidden=false;
}})();
</script>
</main>'''
    jsonld = [
        organization_jsonld(base_url),
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"Inicio","item":abs_url(base_url,"")},
            {"@type":"ListItem","position":2,"name":"Servicios","item":abs_url(base_url,route)}]},
        {"@context":"https://schema.org","@type":"WebPage","name":"Servicios de preservación y compatibilidad",
         "url":abs_url(base_url,route),"description":desc,"inLanguage":"es","isPartOf":{"@type":"WebSite","name":SITE_NAME,"url":abs_url(base_url,"")}},
    ]
    target = out / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(layout(title, desc, abs_url(base_url, route), route, body, prefix=prefix,
        subtitle="Preservación y documentación de videojuegos físicos de PC", image=abs_url(base_url,SERVICES_IMAGE), jsonld=jsonld,
        image_alt="Cartel de los servicios de preservación y compatibilidad de PC Game Archive"), encoding="utf-8")


def generate_contact(out: Path, base_url: str) -> None:
    title = "Contacto · PC Game Archive"
    desc = "Contacto de PC Game Archive para correcciones, aportaciones documentales y propuestas sobre videojuegos físicos de PC."
    body = f'''<main class="wrap">
  <article class="content-card">
    <h1>Contacto</h1>
    <p><strong>PC Game Archive</strong> es un proyecto dedicado a la preservación y documentación de videojuegos de PC en formato físico, con especial atención a ediciones clásicas de MS-DOS y Windows, Big Box, manuales, discos, disquetes y distribución española.</p>
    <p>Si quieres conocer nuestra finalidad, el proceso de conservación y los siguientes hitos, consulta <a href="proyecto/"><strong>El proyecto</strong></a>.</p>
    <p>Para proponer correcciones del catálogo, aportar información adicional sobre una edición concreta o compartir documentación relacionada con algún título, puedes usar estos canales.</p>
    <p>Si quieres <strong>vender o donar videojuegos físicos de PC</strong>, consulta primero nuestra página de <a href="vender-videojuegos-pc-antiguos/">ofrecimiento de juegos y colecciones</a>.</p>
    <p>Si necesitas ayuda para conservar tus soportes originales o volver a ejecutar tus videojuegos, consulta <a href="{SERVICES_ROUTE}">Servicios de preservación y compatibilidad</a>.</p>
    <dl class="kv"><dt>Email</dt><dd><a href="mailto:{h(CONTACT_EMAIL)}">{h(CONTACT_EMAIL)}</a></dd><dt>Instagram</dt><dd><a href="{h(CONTACT_SOCIAL['instagram'])}" target="_blank" rel="noopener">@pc_game_archive</a></dd><dt>Threads</dt><dd><a href="{h(CONTACT_SOCIAL['threads'])}" target="_blank" rel="noopener">@pc_game_archive</a></dd><dt>YouTube</dt><dd><a href="https://www.youtube.com/@PC_Game_Archive" target="_blank" rel="noopener noreferrer">@PC_Game_Archive</a></dd></dl>
  </article>
</main>'''
    (out / "contacto.html").write_text(layout(title, desc, abs_url(base_url, "contacto.html"), "contacto.html", body), encoding="utf-8")


def game_jsonld(game: dict[str, Any], base_url: str, image_path: str | None = None) -> dict[str, Any]:
    url = abs_url(base_url, game.get("url", ""))
    obj = {
        "@context": "https://schema.org",
        "@type": "VideoGame",
        "@id": url + "#videogame",
        "name": text(game.get("titulo")),
        "url": url,
        "mainEntityOfPage": url,
        "description": truncate(text(game.get("descripcion"), ""), 500),
        "gamePlatform": list_values(game.get("plataforma")),
        "genre": list_values(game.get("genero")),
        "author": [{"@type":"Organization","name": v} for v in list_values(game.get("desarrollador"))],
        "publisher": [{"@type":"Organization","name": v} for v in list_values(game.get("distribuidor"))],
    }
    if image_path:
        obj["image"] = image_object_jsonld(game, base_url, image_path)
    if game.get("ean"):
        obj["gtin"] = game.get("ean")

    # Fase 10B: los nuevos campos del modelo solo enriquecen el JSON-LD cuando
    # están documentados. Con valores vacíos la salida permanece idéntica.
    anio = str(game.get("anio") or "").strip()
    idiomas = list_values(game.get("idioma"))
    if anio:
        obj["datePublished"] = anio
    if idiomas:
        obj["inLanguage"] = idiomas
    return obj


def game_page_jsonld(game: dict[str, Any], base_url: str, image_path: str | None = None) -> dict[str, Any]:
    url = abs_url(base_url, game.get("url", ""))
    obj: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": url + "#webpage",
        "url": url,
        "name": text(game.get("titulo")),
        "inLanguage": "es",
        "mainEntity": {"@id": url + "#videogame"},
    }
    if image_path:
        obj["primaryImageOfPage"] = image_object_jsonld(game, base_url, image_path)
    return obj

def breadcrumb_jsonld(game: dict[str, Any], base_url: str, taxonomy_lookup: dict[str, dict[str, dict[str, Any]]]) -> dict[str, Any]:
    format_value = text(game.get("formato"), "Catálogo")
    format_entity = taxonomy_lookup.get("formatos", {}).get(entity_key(format_value))
    format_path = entity_route("formatos", format_entity) if format_entity else ""
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Inicio","item":abs_url(base_url,"")},
        {"@type":"ListItem","position":2,"name":format_value,"item":abs_url(base_url,format_path)},
        {"@type":"ListItem","position":3,"name":text(game.get("titulo")),"item":abs_url(base_url,game.get("url",""))},
    ]}


def generate_game_pages(games: list[dict[str, Any]], documents: list[dict[str, Any]], out: Path, project_root: Path, base_url: str, gallery_index: dict[str, list[str]] | None = None, video_posters: dict[str, str] | None = None) -> None:
    url_counts = Counter(g.get("url") for g in games)
    taxonomy_lookup = build_taxonomy_lookup(games)
    related_index = build_related_indexes(games)
    documents_by_game = build_documentation_game_index(documents)
    gallery_index = gallery_index or build_gallery_index(project_root, games)
    for idx, game in enumerate(games, start=1):
        url = str(game.get("url", "")).strip()
        if not url or not re.match(r"^juegos/[a-z0-9\-]+/$", url):
            continue
        if url_counts[url] > 1:
            # Aun así generamos la primera aparición y saltamos duplicadas posteriores para no sobrescribir.
            if any(g is not game and g.get("url") == url for g in games[:idx-1]):
                continue
        prefix = rel_prefix_for(url + "index.html")
        title = text(game.get("titulo"))
        page_title = f"{title} · {text(game.get('formato'))} · PC Game Archive"
        desc = truncate(text(game.get("descripcion")), 155)
        gallery = gallery_index.get(url, [])
        primary_image_path = gallery[0] if gallery else None
        # La imagen visual principal no depende de que juegos/ estuviera disponible
        # al generar el ZIP. Si no se pudo inspeccionar, el navegador intenta /img/001.*.
        hero_path = primary_image_path or resolved_primary_image(game)
        hero = hero_path
        hero_alt = edition_image_label(game)
        hero_caption = edition_image_caption(game) if primary_image_path else f"{title} · imagen documental"
        hero_fallback_attrs = image_fallback_attributes(game, hero_path)
        # Formato, plataforma y series ya figuran en Datos de la edición.
        gallery_items: list[str] = []
        total_gallery = len(gallery)
        for image_number, src in enumerate(gallery, start=1):
            alt = edition_image_label(game, kind="gallery", position=image_number)
            caption = f"Imagen documental {image_number} de {total_gallery}"
            current = ' aria-current="true"' if image_number == 1 else ''
            gallery_items.append(
                f'<figure class="gallery-item"><a class="gallery-link" href="{h(src)}" target="_blank" rel="noopener" data-gallery-thumb="{image_number}"{current} aria-label="{h(caption)}: {h(title)}">'
                f'<img src="{h(src)}" alt="{h(alt)}" loading="lazy" decoding="async" width="160" height="120"></a>'
                f'<figcaption>{image_number} / {total_gallery}</figcaption></figure>'
            )
        gallery_html = "\n".join(gallery_items)
        hero_image = f'<img class="hero-img" src="{h(hero)}" alt="{h(hero_alt)}" width="760" height="570" loading="eager" fetchpriority="high" {hero_fallback_attrs}>'
        if gallery_html:
            hero_media = f'<a class="piece-image-open" href="{h(hero)}" target="_blank" rel="noopener" data-gallery-open aria-label="Ampliar fotografía de {h(title)}">{hero_image}<span class="piece-expand">Ampliar fotografía</span></a>'
            gallery_controls = f'<div class="piece-gallery-thumbs" aria-label="Fotografías de la edición">{gallery_html}</div>'
        else:
            hero_media = hero_image
            gallery_controls = '<p class="piece-gallery-pending">Galería pendiente de documentación.</p>'
        format_link = entity_tag("formatos", text(game.get("formato"), ""), taxonomy_lookup, prefix) if text(game.get("formato"), "") else "—"
        platform_links = " ".join(entity_tag("plataformas", p, taxonomy_lookup, prefix) for p in list_values(game.get("plataforma")))
        genre_links = " ".join(entity_tag("generos", g, taxonomy_lookup, prefix) for g in list_values(game.get("genero")))
        serie_links = " ".join(f'<a class="tag" href="{h(taxonomy_link("serie", s, prefix))}">{h(s)}</a>' for s in list_values(game.get("serie")))
        developer_links = " ".join(entity_tag("desarrolladores", d, taxonomy_lookup, prefix) for d in list_values(game.get("desarrollador"))) or "—"
        distributor_links = " ".join(entity_tag("distribuidores", d, taxonomy_lookup, prefix) for d in list_values(game.get("distribuidor"))) or "—"
        format_value = text(game.get("formato"), "Catálogo")
        format_href = entity_href("formatos", format_value, taxonomy_lookup, prefix) or home_href(prefix)
        ig = game.get("ig") or ""
        ig_btn = f'<a class="button" href="{h(ig)}" target="_blank" rel="noopener">Ver publicación en Instagram</a>' if ig else ""
        preservacion = game.get("preservacion") if isinstance(game.get("preservacion"), dict) else {}
        preservacion_resumen = str(preservacion.get("resumen", "") or "").strip()

        # Fase 10B: metadatos editoriales nuevos. Todos son obligatorios en el
        # schema, pero se admiten vacíos. Por eso las filas solo aparecen cuando
        # hay información real y no cambian visualmente las fichas actuales.
        extra_metadata_rows: list[str] = []
        anio = str(game.get("anio") or "").strip()
        mercado_values = list_values(game.get("mercado"))
        idioma_values = list_values(game.get("idioma"))
        soporte_values = list_values(game.get("soporte"))
        tipo_edicion_values = list_values(game.get("tipo_edicion"))
        fecha_incorporacion = parse_incorporation_date(game)
        if fecha_incorporacion:
            extra_metadata_rows.append(f'<dt>Incorporado al archivo</dt><dd><time datetime="{fecha_incorporacion.isoformat()}">{h(incorporation_date_label(fecha_incorporacion))}</time></dd>')
        procedencia_publica = provenance_html(game)
        if procedencia_publica:
            extra_metadata_rows.append(f'<dt>Procedencia</dt><dd class="provenance">{procedencia_publica}</dd>')
        if anio:
            extra_metadata_rows.append(f'<dt>Año</dt><dd class="tagrow">{entity_tag("anos", anio, taxonomy_lookup, prefix)}</dd>')
        if mercado_values:
            extra_metadata_rows.append('<dt>Mercado</dt><dd class="tagrow">' + ''.join(entity_tag("mercados", v, taxonomy_lookup, prefix) for v in mercado_values) + '</dd>')
        if idioma_values:
            extra_metadata_rows.append('<dt>Idioma</dt><dd class="tagrow">' + ''.join(entity_tag("idiomas", v, taxonomy_lookup, prefix) for v in idioma_values) + '</dd>')
        if soporte_values:
            extra_metadata_rows.append('<dt>Soporte</dt><dd class="tagrow">' + ''.join(entity_tag("soportes", v, taxonomy_lookup, prefix) for v in soporte_values) + '</dd>')
        if tipo_edicion_values:
            extra_metadata_rows.append('<dt>Tipo de edición</dt><dd class="tagrow">' + ''.join(entity_tag("tipos-edicion", v, taxonomy_lookup, prefix) for v in tipo_edicion_values) + '</dd>')
        extra_metadata_html = ''.join(extra_metadata_rows)

        related_html = related_groups_html(game, related_index, prefix)
        documentation_html = documentation_block_for_game(url, documents_by_game, prefix)
        game_slug = url.strip('/').split('/')[-1]
        services_href = f"{prefix}{SERVICES_ROUTE}?juego={quote(game_slug)}"
        services_block = f'''<section class="piece-services-card" aria-labelledby="piece-services-title">
  <h2 id="piece-services-title">¿Tienes el original y necesitas ayuda?</h2>
  <p>Consúltanos sobre la conservación de tus soportes y la ejecución de este juego en tu equipo.</p>
  <a class="button button-secondary" href="{h(services_href)}" data-services-game="1" data-game-slug="{h(game_slug)}" data-game-title="{h(title)}">Consultar servicios</a>
</section>'''
        support_href = f"{prefix}apoyar/?juego={quote(game_slug)}"
        support_block = f'''<section class="piece-support-card" aria-labelledby="piece-support-title">
  <div>
    <p class="eyebrow">Conservación del archivo</p>
    <h2 id="piece-support-title">Ayuda a conservar esta pieza</h2>
    <p>Esta edición de <strong>{h(title)}</strong> forma parte del fondo documental de PC Game Archive. Tu aportación ayuda a su conservación física, documentación, preservación digital y a la infraestructura necesaria para mantener el archivo accesible.</p>
    <p class="piece-support-note">Las aportaciones contribuyen al mantenimiento general de PC Game Archive y no quedan asignadas exclusivamente a una pieza concreta.</p>
  </div>
  <a class="button" href="{h(support_href)}" data-game-support="1" data-game-title="{h(title)}" data-game-slug="{h(game_slug)}" data-game-num="{h(game.get('num') or '000000')}" data-game-format="{h(text(game.get('formato')))}">Apoyar la conservación de esta pieza</a>
</section>'''
        # Los recursos multimedia se despliegan por separado del ZIP de código.
        # video_intro es la declaración editorial de que el vídeo está publicado.
        # No se comprueba su presencia física durante la generación.
        video_block = ""
        video_jsonld = None
        if game.get("video_intro") is True:
            video_relpath = f"videos/{game_slug}.mp4"
            poster_relpath = video_poster(game, gallery, video_posters)
            video_src = f"{prefix}{video_relpath}"
            video_date = str(game.get("video_intro_fecha") or "").strip()
            video_duration = str(game.get("video_intro_duracion") or "").strip()
            tracking = video_tracking_attrs(game, "game_page")
            video_block = f'''<section class="game-intro-card" id="introduccion-original" aria-labelledby="piece-intro-title">
  <div class="piece-intro-info">
    <h2 id="piece-intro-title">Introducción original</h2>
    <p>Vídeo capturado a partir de la copia original del juego conservada en la colección de PC Game Archive.</p>
    <a class="piece-video-link" href="{prefix}videos/{h(game_slug)}/">Abrir página de reproducción</a>
  </div>
  <video controls preload="none" playsinline poster="{h(poster_relpath)}" {tracking} aria-label="Introducción original de {h(title)}">
    <source src="{h(video_src)}" type="video/mp4">
    Tu navegador no permite reproducir este vídeo.
  </video>
</section>'''
            # El marcado se deriva de metadatos declarados. El póster es una
            # obligación del despliegue, nunca una condición del entorno fuente.
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", video_date):
                video_jsonld = {
                    "@context": "https://schema.org",
                    "@type": "VideoObject",
                    "@id": abs_url(base_url, url) + "#intro",
                    "name": "Introducción original de " + title,
                    "description": "Vídeo capturado a partir de la copia original del juego conservada en la colección de PC Game Archive.",
                    "thumbnailUrl": abs_url(base_url, poster_relpath),
                    "uploadDate": video_date,
                    "contentUrl": abs_url(base_url, video_relpath),
                    "isPartOf": {"@id": abs_url(base_url, url) + "#webpage"},
                }
                if re.fullmatch(r"PT(?=\d+[HMS])(?:\d+H)?(?:\d+M)?(?:\d+S)?", video_duration):
                    video_jsonld["duration"] = video_duration
            else:
                print(f"AVISO SEO vídeo {game_slug}: falta fecha real de publicación; VideoObject omitido.")
        requisitos_sistema = text(game.get("requisitos_sistema"), "")
        requisitos_html = (
            f'<h2>Requisitos del sistema</h2><p>{h(requisitos_sistema)}</p>' + ('<p class="tech-muted">Transcripción de la etiqueta física. <a href="#informacion-tecnica">Consultar datos técnicos documentados</a>.</p>' if game.get("informacion_tecnica") else "")
            if requisitos_sistema else ""
        )
        technical_html = technical_information_html(game)
        section_links = [("galeria-documental", "Galería")]
        if video_block:
            section_links.append(("introduccion-original", "Introducción"))
        section_links.extend([
            ("descripcion", "Descripción"),
            ("edicion-fisica", "Edición física"),
        ])
        if requisitos_html:
            section_links.append(("requisitos-sistema", "Requisitos"))
        if technical_html:
            section_links.append(("informacion-tecnica", "Información técnica"))
        if documentation_html or preservacion_resumen:
            section_links.append(("preservacion-compatibilidad", "Preservación y compatibilidad"))
        nav_html = "".join(f'<a href="#{anchor}">{label}</a>' for anchor, label in section_links)
        preservation_html = (
            f'<section class="content-card" id="preservacion-compatibilidad"><h2>Preservación</h2><p>{h(preservacion_resumen)}</p></section>'
            if preservacion_resumen else ""
        )
        if documentation_html and not preservation_html:
            documentation_html = documentation_html.replace('<section class="content-card">', '<section class="content-card" id="preservacion-compatibilidad">', 1)
        body = f'''<main class="wrap game-detail piece-detail">
  <nav class="breadcrumbs"><a href="{home_href(prefix)}">Inicio</a> / <a href="{h(format_href)}">{h(format_value)}</a> / <span>{h(title)}</span></nav>
  <header class="piece-heading">
    <p class="eyebrow">Ficha #{h(game.get('num') or '000000')}</p>
    <h1>{h(title)}</h1>
  </header>
  <nav class="piece-section-nav" aria-label="Secciones de la ficha">{nav_html}</nav>
  <article class="piece-overview">
    <section class="media-card piece-gallery" id="galeria-documental" aria-labelledby="gallery-title">
      <div class="piece-gallery-heading"><h2 id="gallery-title">Galería documental</h2>{f'<span class="count">{total_gallery} fotografías</span>' if total_gallery else ''}</div>
      <figure class="hero-figure">
        {hero_media}
        <figcaption data-gallery-caption aria-live="polite">{h(hero_caption)}</figcaption>
      </figure>
      {gallery_controls}
    </section>
    <section class="content-card piece-facts" aria-labelledby="facts-title">
      <h2 id="facts-title">Datos de la edición</h2>
      <dl class="kv">
        <dt>Formato</dt><dd class="tagrow">{format_link}</dd>
        <dt>Plataforma</dt><dd class="tagrow">{platform_links}</dd>
        <dt>Género</dt><dd class="tagrow">{genre_links}</dd>
        <dt>Serie</dt><dd class="tagrow">{serie_links}</dd>
        <dt>Desarrollador</dt><dd class="tagrow">{developer_links}</dd>
        <dt>Distribuidor</dt><dd class="tagrow">{distributor_links}</dd>
        <dt>EAN</dt><dd>{h(text(game.get('ean')))}</dd>{extra_metadata_html}
      </dl>
    </section>
  </article>
  {video_block}
  <section class="content-card piece-description" id="descripcion">
    <h2>Sobre el videojuego</h2>
    <p class="lead">{h(text(game.get('descripcion')))}</p>
  </section>
  <section class="content-card" id="edicion-fisica">
    <h2>Contenido de la edición</h2>
    <ul>{''.join(f'<li>{h(x)}</li>' for x in (game.get('incluye') or [])) or '<li>Pendiente de documentación.</li>'}</ul>
  </section>
  {f'<section class="content-card" id="requisitos-sistema">{requisitos_html}</section>' if requisitos_html else ''}
  {technical_html}
  {preservation_html}
  {documentation_html}
  <div class="piece-secondary-actions">
    {support_block}
    {services_block}
  </div>
  <div class="actions piece-footer-actions"><a class="button button-secondary" href="{home_href(prefix)}">Volver al catálogo</a>{ig_btn}</div>
  {related_html}
</main>
<script src="{prefix}assets/js/galeria-ficha.js" defer></script>'''
        page = layout(
            page_title, desc, abs_url(base_url, url), "", body, prefix=prefix, subtitle="Ficha documental",
            image=abs_url(base_url, hero_path),
            jsonld=[game_page_jsonld(game, base_url, primary_image_path), game_jsonld(game, base_url, primary_image_path), breadcrumb_jsonld(game, base_url, taxonomy_lookup)] + ([video_jsonld] if video_jsonld else []),
            image_alt=hero_alt,
        )
        target = out / url / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")


def generate_sitemap(games: list[dict[str, Any]], documents: list[dict[str, Any]], news: list[dict[str, Any]], out: Path, base_url: str, gallery_index: dict[str, list[str]] | None = None, video_posters: dict[str, str] | None = None) -> None:
    urls = ["", "series.html", "contacto.html", "proyecto/", "vender-videojuegos-pc-antiguos/", "apoyar/", SERVICES_ROUTE, "novedades/", "documentacion/", "videos/"] + [p["filename"] for p in SEO_LANDING_PAGES]
    urls.extend(documentation_area_routes(documents))
    if any(d.get("juegos") for d in documents):
        urls.append(DOCUMENTATION_GAMES_ROUTE)
    execution, method = documentation_transversal_groups(documents)
    if execution:
        urls.append(DOCUMENTATION_EXECUTION_ROUTE)
    if method:
        urls.append(DOCUMENTATION_METHOD_ROUTE)
    urls.extend(document["url"] for document in documents)
    urls.extend(item["url"] for item in news if item["contenido"])
    incorporation_count = len(dated_incorporations(games))
    if incorporation_count:
        urls.append("incorporaciones/")
    seen = set(urls)
    total_catalog_pages = max(1, math.ceil(len(games) / CATALOG_PAGE_SIZE))
    for page_number in range(1, total_catalog_pages + 1):
        route = catalog_page_route(page_number)
        if route not in seen:
            urls.append(route)
            seen.add(route)
    for taxonomy, cfg in TAXONOMIES.items():
        entities = build_taxonomy_entities(games, taxonomy)
        if not taxonomy_is_publishable(games, taxonomy, entities):
            continue
        hub = f"{taxonomy}/"
        if hub not in seen:
            urls.append(hub)
            seen.add(hub)
        for entity in entities:
            if entity["count"] < cfg["min_count"]:
                continue
            route = entity_route(taxonomy, entity)
            if route not in seen:
                urls.append(route)
                seen.add(route)
    for g in games:
        url = g.get("url")
        if isinstance(url, str) and re.match(r"^juegos/[a-z0-9\-]+/$", url) and url not in seen:
            urls.append(url)
            seen.add(url)
    video_games = published_video_games(games)
    total_video_pages = max(1, math.ceil(len(video_games) / VIDEO_PAGE_SIZE))
    for page_number in range(2, total_video_pages + 1):
        route = videos_page_route(page_number)
        if route not in seen:
            urls.append(route)
            seen.add(route)
    # Conservar el orden preexistente de las URLs audiovisuales dentro del sitemap.
    published_urls = {g["url"] for g in video_games}
    for g in games:
        u = str(g.get("url") or "")
        if g.get("video_intro") is True and u in published_urls:
            route = "videos/" + u.strip("/").split("/")[-1] + "/"
            if route not in seen:
                urls.append(route)
                seen.add(route)
    gallery_index = gallery_index or {}
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
    ]
    for u in urls:
        loc = abs_url(base_url, u)
        images = [SERVICES_IMAGE] if u == SERVICES_ROUTE else (gallery_index.get(u, []) if isinstance(u, str) and u.startswith("juegos/") else [])
        if images:
            lines.append("  <url>")
            lines.append(f"    <loc>{h(loc)}</loc>")
            for image_path in images[:1000]:
                lines.append("    <image:image>")
                lines.append(f"      <image:loc>{h(abs_url(base_url, image_path))}</image:loc>")
                lines.append("    </image:image>")
            lines.append("  </url>")
        else:
            lines.append(f"  <url><loc>{h(loc)}</loc></url>")
    lines.append("</urlset>")
    (out / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    # Sitemap audiovisual adicional con páginas de reproducción y miniatura consistente.
    video_lines = ['<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">']
    seen_videos = set()
    for game in games:
        url = str(game.get("url") or "")
        if game.get("video_intro") is not True or url not in published_urls or url in seen_videos:
            continue
        seen_videos.add(url)
        slug = url.strip("/").split("/")[-1]
        gallery = gallery_index.get(url, [])
        poster = video_poster(game, gallery, video_posters)
        title = text(game.get("titulo"))
        video_lines.extend([
            '  <url>', f'    <loc>{h(abs_url(base_url, f"videos/{slug}/"))}</loc>',
            '    <video:video>', f'      <video:thumbnail_loc>{h(abs_url(base_url, poster))}</video:thumbnail_loc>',
            f'      <video:title>{h("Introducción original de " + title)}</video:title>',
            f'      <video:description>{h("Introducción original de " + title + " conservada por PC Game Archive.")}</video:description>',
            f'      <video:content_loc>{h(abs_url(base_url, f"videos/{slug}.mp4"))}</video:content_loc>',
            '    </video:video>', '  </url>'])
    video_lines.append('</urlset>')
    (out / "sitemap-videos.xml").write_text("\n".join(video_lines) + "\n", encoding="utf-8")


def generate_robots(out: Path, base_url: str) -> None:
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base_url.rstrip('/')}/sitemap.xml\nSitemap: {base_url.rstrip('/')}/sitemap-videos.xml\n", encoding="utf-8")


def generate_static_redirect(out: Path, base_url: str, filename: str, target: str, title: str) -> None:
    """Genera una redirección permanente compatible con hosting estático."""
    target_url = abs_url(base_url, target)
    page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{h(title)}</title>
<meta name="robots" content="noindex,follow" />
<link rel="canonical" href="{h(target_url)}" />
<meta http-equiv="refresh" content="0; url={h(target_url)}" />
</head>
<body>
<p>Esta página se ha trasladado a <a href="{h(target_url)}">{h(target_url)}</a>.</p>
</body>
</html>
'''
    (out / filename).write_text(page, encoding="utf-8")


def generate_legacy_detail(out: Path, base_url: str) -> None:
    """Compatibilidad para antiguas URLs detalle.html?juego=<slug>."""
    home_url = abs_url(base_url, "")
    page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>Ficha trasladada · PC Game Archive</title>
<meta name="robots" content="noindex,follow" />
<script>
(function(){{
  var params=new URLSearchParams(location.search);
  var slug=(params.get('juego')||'').trim().toLowerCase();
  var target={json.dumps(home_url)};
  if(/^[a-z0-9-]+$/.test(slug)){{
    target={json.dumps(base_url.rstrip('/') + '/juegos/')}+slug+'/';
  }}
  location.replace(target);
}})();
</script>
</head>
<body>
<p>La ficha se ha trasladado. <a href="{h(home_url)}">Ir a PC Game Archive</a>.</p>
</body>
</html>
'''
    (out / "detalle.html").write_text(page, encoding="utf-8")



def generate_favicons(project_root: Path, out: Path) -> None:
    logo = project_root / "logo.png"
    if not logo.exists():
        return
    try:
        from PIL import Image
        img = Image.open(logo).convert("RGBA")
        side = max(img.size)
        canvas = Image.new("RGBA", (side, side), (255, 255, 255, 0))
        canvas.paste(img, ((side - img.size[0]) // 2, (side - img.size[1]) // 2), img)
        for name, size in {"favicon-48x48.png":(48,48), "favicon-96x96.png":(96,96), "apple-touch-icon.png":(180,180)}.items():
            canvas.resize(size, Image.LANCZOS).save(out / name, "PNG", optimize=True)
        canvas.save(out / "favicon.ico", sizes=[(16,16), (32,32), (48,48)])
        manifest = {"name":SITE_NAME,"short_name":"PCGA","icons":[{"src":"/favicon-48x48.png","sizes":"48x48","type":"image/png"},{"src":"/favicon-96x96.png","sizes":"96x96","type":"image/png"},{"src":"/apple-touch-icon.png","sizes":"180x180","type":"image/png"}],"theme_color":"#111111","background_color":"#ffffff","display":"standalone","start_url":"/"}
        (out / "site.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except Exception:
        return

def copy_support_files(project_root: Path, out: Path) -> None:
    """
    Copia únicamente ficheros de soporte pequeños cuando se genera en una carpeta
    distinta al proyecto. No copia nunca juegos/, img/ ni contenido documental.

    En modo por defecto, out == project_root, por lo que no hace nada: el script
    trabaja directamente sobre el repositorio y solo sobrescribe los ficheros
    generados por sus propias funciones.
    """
    if out.resolve() == project_root.resolve():
        return

    for name in ["CNAME", "juegos.json", "json_schema.json", "propiedades.json", "novedades.json", "documentacion.json", "logo.png", "no_disponible.png", OG_IMAGE, "anuncio_with_bgc.png", SERVICES_IMAGE, "favicon.ico", "favicon.svg", "apple-touch-icon.png", "site.webmanifest"]:
        src = project_root / name
        dst = out / name
        if src.exists() and src.is_file():
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(src.read_bytes())


def build_report(games: list[dict[str, Any]], out: Path, gallery_index: dict[str, list[str]] | None = None) -> None:
    urls = [g.get("url") for g in games if g.get("url")]
    dup = [u for u,c in Counter(urls).items() if c > 1]
    invalid = [g for g in games if not isinstance(g.get("url"), str) or not re.match(r"^juegos/[a-z0-9\-]+/$", g.get("url", ""))]
    gallery_index = gallery_index or {}
    image_count = sum(len(images) for images in gallery_index.values())
    games_with_images = sum(1 for images in gallery_index.values() if images)
    lines = [
        "# Informe de generación SEO",
        "",
        f"- Fecha: {dt.datetime.now().isoformat(timespec='seconds')}",
        f"- Juegos en catálogo: {len(games)}",
        f"- Incorporaciones con fecha documentada: {len(dated_incorporations(games))}",
        f"- URLs duplicadas detectadas: {len(dup)}",
        f"- URLs inválidas omitidas: {len(invalid)}",
        f"- Desarrolladores con página/landing indexable: {sum(1 for e in build_taxonomy_entities(games, 'desarrolladores') if e['count'] >= TAXONOMIES['desarrolladores']['min_count'])}",
        f"- Distribuidores con página/landing indexable: {sum(1 for e in build_taxonomy_entities(games, 'distribuidores') if e['count'] >= TAXONOMIES['distribuidores']['min_count'])}",
        f"- Géneros con página/landing indexable: {sum(1 for e in build_taxonomy_entities(games, 'generos') if e['count'] >= TAXONOMIES['generos']['min_count'])}",
        f"- Plataformas con página/landing indexable: {sum(1 for e in build_taxonomy_entities(games, 'plataformas') if e['count'] >= TAXONOMIES['plataformas']['min_count'])}",
        f"- Formatos con página/landing indexable: {sum(1 for e in build_taxonomy_entities(games, 'formatos') if e['count'] >= TAXONOMIES['formatos']['min_count'])}",
        f"- Años documentados: {taxonomy_coverage(games, 'anos')[0]} fichas ({taxonomy_coverage(games, 'anos')[1]:.1%}); entidades indexables: {sum(1 for e in build_taxonomy_entities(games, 'anos') if taxonomy_is_publishable(games, 'anos') and e['count'] >= TAXONOMIES['anos']['min_count'])}",
        f"- Mercados documentados: {taxonomy_coverage(games, 'mercados')[0]} fichas ({taxonomy_coverage(games, 'mercados')[1]:.1%}); entidades indexables: {sum(1 for e in build_taxonomy_entities(games, 'mercados') if taxonomy_is_publishable(games, 'mercados') and e['count'] >= TAXONOMIES['mercados']['min_count'])}",
        f"- Idiomas documentados: {taxonomy_coverage(games, 'idiomas')[0]} fichas ({taxonomy_coverage(games, 'idiomas')[1]:.1%}); entidades indexables: {sum(1 for e in build_taxonomy_entities(games, 'idiomas') if taxonomy_is_publishable(games, 'idiomas') and e['count'] >= TAXONOMIES['idiomas']['min_count'])}",
        f"- Soportes documentados: {taxonomy_coverage(games, 'soportes')[0]} fichas ({taxonomy_coverage(games, 'soportes')[1]:.1%}); entidades indexables: {sum(1 for e in build_taxonomy_entities(games, 'soportes') if taxonomy_is_publishable(games, 'soportes') and e['count'] >= TAXONOMIES['soportes']['min_count'])}",
        f"- Tipos de edición documentados: {taxonomy_coverage(games, 'tipos-edicion')[0]} fichas ({taxonomy_coverage(games, 'tipos-edicion')[1]:.1%}); entidades indexables: {sum(1 for e in build_taxonomy_entities(games, 'tipos-edicion') if taxonomy_is_publishable(games, 'tipos-edicion') and e['count'] >= TAXONOMIES['tipos-edicion']['min_count'])}",
        f"- Páginas estáticas del catálogo: {max(1, math.ceil(len(games) / CATALOG_PAGE_SIZE))}",
        f"- Fichas con imágenes documentales detectadas: {games_with_images}",
        f"- Imágenes documentales incluidas en el sitemap: {image_count}",
        "",
        "## Observaciones",
        "",
        "- Las páginas de juego se generan físicamente como `juegos/<slug>/index.html`, pero todos los enlaces y canonical usan `/juegos/<slug>/`.",
        "- El sitemap contiene exclusivamente URLs canónicas y no publica fechas `lastmod` artificiales.",
        "- El sitemap usa la extensión oficial de imágenes y asocia a cada ficha únicamente las imágenes que existen físicamente en `/juegos/<slug>/img/`.",
        "- Las fichas añaden `primaryImageOfPage`/`ImageObject` solo cuando existe fotografía real; `no_disponible.png` se mantiene como fallback visual de las fichas, sin presentarlo como imagen documental en datos estructurados ni en el sitemap de imágenes. Las páginas sin imagen social específica usan el banner corporativo de PC Game Archive en Open Graph y Twitter Cards.",
        "- Las imágenes documentales tienen alt descriptivo, captions visibles y la imagen principal usa `fetchpriority=high`; el resto mantiene carga diferida nativa.",
        "- Se permite `max-image-preview:large` para que Google pueda usar previsualizaciones grandes cuando corresponda.",
        "- Se conservan los nombres documentales originales (`001.jpg`, etc.); no se renombran ficheros ni se rompen rutas históricas del archivo.",
        "- `bigbox.html` se conserva únicamente como redirección a `juegos-pc-big-box.html`.",
        "- `detalle.html?juego=<slug>` se conserva únicamente como compatibilidad con URLs antiguas.",
        "- Google Analytics normaliza la ruta a la canonical, conserva parámetros de campaña (`utm_*`, `gclid`, `gbraid`, `wbraid`, `dclid`) para no perder atribución SEM y no se inicializa en localhost/127.0.0.1/::1.",
        "- Los duplicados no se sobrescriben: se conserva la primera aparición en el catálogo.",
        "- Se generan landing pages SEO en español para búsquedas genéricas.",
        "- Se generan automáticamente hubs y páginas SEO por desarrollador, distribuidor, género, plataforma y formato cuando una entidad aparece en 3 o más fichas.",
        "- Fase 10D añade año, mercado, idioma, soporte y tipo de edición como taxonomías potenciales; además del mínimo por entidad, cada campo nuevo exige al menos 150 fichas documentadas antes de publicar su hub para evitar páginas prematuras y despublicaciones por crecimiento del catálogo.",
        "- Variantes puramente tipográficas de una entidad (mayúsculas/acentos) se agrupan en una única página.",
        "- Big Box, MS-DOS, Windows 95/98 y aventura gráfica reutilizan sus landings editoriales existentes para evitar canibalización.",
        "- Las landings principales incorporan contenido editorial específico, métricas dinámicas, breadcrumbs y enlaces internos a entidades relevantes.",
        "- Se genera `/vender-videojuegos-pc-antiguos/` como landing de captación para compra/donación, con CTA medidos mediante `offer_games_click`; los mailto esperan brevemente al callback del Google tag antes de abrir el correo.",
        "- Fase 13 genera `/proyecto/` como página institucional del archivo con propósito, actividad, principios, conservación, roadmap y estado actual; la landing de aportación enlaza el tratamiento de las donaciones con esta página.",
        "- Fase 16 genera `/apoyar/` como vía diferenciada de sostenibilidad económica, enlaza Ko-fi y mide `support_page_view` y `support_click` en GA4.",
        "- Fase 16.3 añade apoyo contextual desde cada pieza mediante `/apoyar/?juego=<slug>`, resuelve el título desde el índice de búsqueda y mide `game_support_click` junto al contexto de los eventos de apoyo existentes.",
        "- Fase 14 añade `fecha_incorporacion` como dato documental independiente del número de ficha y de RRSS; cuando existen fechas reales, genera la sección de portada y una vista limitada a las 24 incorporaciones más recientes en `/incorporaciones/`.",
        "- Fase 15 añade `procedencia` para documentar el origen público del ejemplar: tipo, nombre/alias autorizado y enlaces opcionales a Instagram, Facebook y X. El JSON público no debe contener identidades privadas ocultas solo por presentación.",
        "- Las fichas enlazan directamente a las páginas de entidad cuando existe una landing indexable.",
        "- Las fichas incorporan bloques automáticos de otras ediciones, serie/colección, desarrollador y juegos relacionados, deduplicados entre sí para reforzar la navegación contextual.",
        "- Se generan favicon PNG/ICO y manifest desde logo.png para favorecer el icono en resultados de Google.",
        "- El scroll infinito de la portada se complementa con `/catalogo/` y una serie paginada de enlaces HTML rastreables, con canonical propio por página.",
    ]
    if dup:
        lines += ["", "## URLs duplicadas", ""] + [f"- `{u}`" for u in dup[:100]]
    if invalid:
        lines += ["", "## URLs inválidas omitidas", ""] + [f"- {g.get('num')} · {g.get('titulo')} · `{g.get('url')}`" for g in invalid[:100]]
    (out / "informe_generacion_seo.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalogo", default="juegos.json")
    parser.add_argument("--propiedades", default="propiedades.json", help="Configuración global del sitio.")
    parser.add_argument("--novedades", default="novedades.json", help="Registro editorial de novedades del archivo.")
    parser.add_argument("--documentacion", default="documentacion.json", help="Índice de metadatos del área documental.")
    parser.add_argument("--out", default=".", help="Directorio de salida. Por defecto: directorio actual, sin copiar imágenes.")
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL)
    args = parser.parse_args()

    project_root = Path.cwd()
    catalog_path = (project_root / args.catalogo).resolve()
    properties_path = (project_root / args.propiedades).resolve()
    news_path = (project_root / args.novedades).resolve()
    documentation_path = (project_root / args.documentacion).resolve()
    out = (project_root / args.out).resolve()
    games = load_json(catalog_path)
    for game in games:
        errors = validate_technical_sources(game)
        if errors:
            raise ValueError(f"{game.get('titulo')}: " + "; ".join(errors))
    properties = load_properties(properties_path)
    news = load_news(news_path)
    documents = load_documentation(documentation_path)
    validate_documentation_relations(documents, games)
    validate_documentation_sources(documents, project_root)
    validate_news_assets(news, project_root)
    gallery_index = build_gallery_index(project_root, games)
    # Metadato transitorio para que todas las tarjetas usen la misma imagen real
    # detectada. No se persiste en juegos.json.
    for game in games:
        game_url = str(game.get("url", "")).strip()
        detected = gallery_index.get(game_url, [])
        game["_pcga_primary_image"] = detected[0] if detected else ""

    global NAV_PUBLISHED_TAXONOMIES, HAS_INCORPORATIONS
    NAV_PUBLISHED_TAXONOMIES = {taxonomy for taxonomy in TAXONOMIES if taxonomy_is_publishable(games, taxonomy)}
    HAS_INCORPORATIONS = bool(dated_incorporations(games))

    out.mkdir(parents=True, exist_ok=True)
    write_assets(out, games)
    copy_support_files(project_root, out)
    for item in news:
        for image_path, source_path in zip(item["imagen"], item["_imagen_fuente"]):
            destination = out / image_path
            source = project_root / source_path
            if destination.resolve() != source.resolve():
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, destination)
    generate_favicons(project_root, out)
    generate_index(games, properties, news, out, args.base_url)
    generate_news(news, out, args.base_url)
    generate_news_articles(news, out, project_root, args.base_url)
    generate_documentation_hub(documents, out, args.base_url)
    generate_documentation_library(documents, games, out, args.base_url)
    generate_documentation_games(documents, games, out, args.base_url)
    generate_documentation_transversal(documents, out, args.base_url)
    video_posters = prepare_video_posters(games, project_root, out)
    generate_videos(games, out, args.base_url, gallery_index, video_posters)
    generate_documentation_pages(documents, games, out, project_root, args.base_url)
    generate_incorporations(games, out, args.base_url)
    generate_catalog_pages(games, out, args.base_url)
    generate_seo_landing_pages(games, out, args.base_url)
    generate_taxonomy_pages(games, out, args.base_url)
    generate_series(games, out, args.base_url)
    generate_acquisition_landing(out, args.base_url)
    generate_project_page(out, args.base_url)
    generate_support_page(out, args.base_url)
    generate_services_page(out, args.base_url)
    generate_contact(out, args.base_url)
    generate_game_pages(games, documents, out, project_root, args.base_url, gallery_index, video_posters)
    generate_static_redirect(out, args.base_url, "bigbox.html", "juegos-pc-big-box.html", "Big Box · PC Game Archive")
    generate_legacy_detail(out, args.base_url)
    generate_sitemap(games, documents, news, out, args.base_url, gallery_index, video_posters)
    generate_robots(out, args.base_url)
    build_report(games, out, gallery_index)
    print("Versión generador: biblioteca-documental-2026-11-28")
    print("Modelo de preservación: resumen verificado por pieza")
    print(f"Novedades procesadas: {len(news)}")
    print(f"Documentos indexados: {len(documents)}")
    print(f"Generación completada: {out}")
    print(f"Juegos procesados: {len(games)}")
    print("Modo de assets: no se copian imágenes ni carpetas img; solo se sobrescriben ficheros generados.")
    return 0


CSS = r'''
:root{--b:#111;--g:#666;--bd:#e6e6e6;--bg:#f7f7f5;--w:#fff;--soft:#f0eee9;--accent:#111;--max:1200px}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--b);background:var(--bg);line-height:1.55}a{color:inherit}.wrap{max-width:var(--max);margin:0 auto;padding:0 18px}.site-header{background:rgba(255,255,255,.95);border-bottom:1px solid var(--bd);position:sticky;top:0;z-index:10;backdrop-filter:blur(10px)}.header-row{display:flex;align-items:center;justify-content:space-between;gap:18px;padding:14px 18px}.brand{display:flex;align-items:center;gap:12px;text-decoration:none}.brand strong{display:block;font-size:18px;letter-spacing:.2px}.brand small{display:block;color:var(--g);font-size:12px}.logo{width:64px;height:64px;object-fit:contain;display:block}.nav{display:flex;flex-wrap:wrap;gap:6px;justify-content:flex-end}.nav a{text-decoration:none;font-weight:800;font-size:14px;padding:8px 10px;border-radius:999px;border:1px solid transparent}.nav a:hover,.nav a.active{background:#f7f7f7;border-color:var(--bd)}main{padding-bottom:42px}.hero-section{background:linear-gradient(180deg,#fff,var(--soft));border-bottom:1px solid var(--bd)}.hero-grid{display:grid;grid-template-columns:1fr 280px;gap:28px;align-items:center;padding-top:48px;padding-bottom:48px}.eyebrow{text-transform:uppercase;letter-spacing:.14em;font-size:12px;color:var(--g);font-weight:900;margin:0 0 10px}h1{font-size:clamp(32px,5vw,58px);line-height:1.02;margin:0 0 18px;letter-spacing:-.04em}h2{font-size:26px;line-height:1.15;margin:0 0 14px}.lead{font-size:18px;color:#333;max-width:760px}.search-hero,.toolbar{display:flex;gap:10px;margin-top:20px}.search-hero input,.toolbar input,.search-hero select,.toolbar select{flex:1;min-width:0;padding:14px 16px;border:1px solid var(--bd);border-radius:14px;background:#fff;font-size:16px}.search-hero select,.toolbar select{min-width:180px}.catalog-search{align-items:stretch}.search-hero button,.toolbar button,.button{border:1px solid var(--accent);background:var(--accent);color:#fff;text-decoration:none;border-radius:14px;padding:12px 16px;font-weight:900;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}.stats-card{background:#111;color:#fff;border-radius:24px;padding:22px;display:grid;grid-template-columns:auto 1fr;gap:8px 14px}.stats-card strong{font-size:34px;line-height:1}.stats-card span{align-self:center;color:#ddd}.section-head,.meta{display:flex;align-items:end;justify-content:space-between;gap:14px;margin:30px 0 14px}.section-head a{font-weight:900}.grid.cards{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}.game-card{display:flex;flex-direction:column;background:#fff;border:1px solid var(--bd);border-radius:18px;overflow:hidden;text-decoration:none;min-height:245px;transition:transform .15s ease,box-shadow .15s ease}.game-card:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(0,0,0,.08)}.game-card img{width:100%;aspect-ratio:4/3;object-fit:contain;background:#eee;padding:6px}.game-card img.missing,.hero-img.missing{background:repeating-linear-gradient(45deg,#eee,#eee 10px,#f8f8f8 10px,#f8f8f8 20px)}.game-card-body{display:flex;flex-direction:column;gap:6px;padding:12px}.game-card strong{font-size:14px;line-height:1.2}.game-card small,.count{color:var(--g);font-size:12px}.tagrow,.chips,.actions{display:flex;flex-wrap:wrap;gap:8px}.media-card .chips{margin-top:14px;margin-bottom:18px}.media-card .actions{margin-top:8px;padding-top:16px;border-top:1px solid var(--bd)}.tag,.chip{font-size:12px;padding:5px 9px;border:1px solid var(--bd);border-radius:999px;background:#fff;text-decoration:none}.page-head{padding:34px 0 20px}.page-head h1{font-size:42px}.taxonomy-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.taxonomy-item,.content-card,.media-card{background:#fff;border:1px solid var(--bd);border-radius:20px;padding:18px}.taxonomy-item{text-decoration:none;display:flex;justify-content:space-between;gap:16px}.taxonomy-item small{color:var(--g)}.text-section,.content-card{margin-top:28px}.landing-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:4px 0 28px}.landing-stat{background:#111;color:#fff;border-radius:18px;padding:18px;display:flex;flex-direction:column;gap:4px}.landing-stat strong{font-size:30px;line-height:1}.landing-stat span{color:#ddd;font-size:13px}.landing-editorial p{max-width:900px}.landing-editorial p:last-child{margin-bottom:0}.breadcrumbs{font-size:13px;color:var(--g);padding:18px 0}.detail-grid{display:grid;grid-template-columns:minmax(300px,420px) 1fr;gap:20px;align-items:start}.hero-figure{margin:0}.hero-figure figcaption{margin-top:9px;color:var(--g);font-size:12px;line-height:1.4}.hero-img{width:100%;height:auto;max-height:620px;object-fit:contain;border:1px solid var(--bd);border-radius:16px;background:#f3f3f1;display:block}.kv{display:grid;grid-template-columns:160px 1fr;gap:10px 14px;border-top:1px solid var(--bd);padding-top:14px;margin-top:18px}.kv dt{color:var(--g);font-weight:700}.kv dd{margin:0}.provenance{display:flex;flex-direction:column;align-items:flex-start;gap:8px}.provenance-main{display:block}.provenance-social{gap:6px}.kv.compact{grid-template-columns:180px 1fr}.gallery{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.gallery-item{margin:0;min-width:0}.gallery-link{display:block;text-decoration:none}.gallery img{display:block;width:100%;aspect-ratio:4/3;object-fit:contain;border-radius:14px;border:1px solid var(--bd);background:#eee}.gallery-item figcaption{margin-top:6px;color:var(--g);font-size:12px;line-height:1.35}.gallery-missing img{object-fit:contain}.related-area{margin-top:34px}.related-section{margin-top:30px}.related-section:first-child{margin-top:0}.related-section .section-head{margin-bottom:14px}.related-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.related-grid .game-card{min-height:230px}.pagination{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px;margin:28px 0 10px}.pagination a,.pagination-current,.pagination-gap{min-width:38px;height:38px;padding:0 10px;border:1px solid var(--bd);border-radius:10px;background:#fff;display:inline-flex;align-items:center;justify-content:center;text-decoration:none;font-weight:800;font-size:13px}.pagination a:hover{background:#f2f2f0}.pagination-current{background:#111;color:#fff;border-color:#111}.pagination-gap{border-color:transparent;background:transparent;color:var(--g)}.pagination-prev,.pagination-next{min-width:auto!important}.button-secondary{background:#fff;color:#111;border-color:#111}.button-secondary:hover{background:#f2f2f0}.acquisition-strip{margin-top:32px;margin-bottom:12px;background:#111;color:#fff;border-radius:24px;padding:24px;display:flex;align-items:center;justify-content:space-between;gap:24px}.acquisition-strip h2{margin-bottom:8px}.acquisition-strip p:not(.eyebrow){margin:0;color:#ddd;max-width:760px}.acquisition-strip .eyebrow{color:#bbb}.acquisition-strip .button{background:#fff;color:#111;border-color:#fff;white-space:nowrap}.acquisition-hero{background:linear-gradient(180deg,#fff,var(--soft));border-bottom:1px solid var(--bd)}.acquisition-hero-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(280px,430px);gap:42px;align-items:center;padding-bottom:48px}.acquisition-hero .breadcrumbs{padding-top:22px}.acquisition-visual{margin:28px 0 0}.acquisition-visual img{display:block;width:100%;height:auto;border-radius:24px;border:1px solid var(--bd);box-shadow:0 16px 45px rgba(0,0,0,.08)}.acquisition-section{padding-top:36px;padding-bottom:36px}.acquisition-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.acquisition-grid .content-card{margin-top:0}.acquisition-grid h3{margin-top:0;margin-bottom:8px}.acquisition-grid p{margin:0;color:#444}.acquisition-note{margin:20px 0 0;padding:16px 18px;border-left:4px solid #111;background:#fff;border-radius:0 14px 14px 0}.acquisition-soft{background:var(--soft);border-top:1px solid var(--bd);border-bottom:1px solid var(--bd)}.acquisition-steps{list-style:none;counter-reset:acq;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.acquisition-steps li{counter-increment:acq;background:#fff;border:1px solid var(--bd);border-radius:20px;padding:18px;display:flex;flex-direction:column;gap:7px}.acquisition-steps li:before{content:counter(acq);width:34px;height:34px;border-radius:50%;background:#111;color:#fff;display:inline-flex;align-items:center;justify-content:center;font-weight:900;margin-bottom:5px}.acquisition-steps span{color:#555;font-size:14px}.acquisition-contact-card{background:#111;color:#fff;border-radius:24px;padding:26px;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:30px}.acquisition-contact-card h2{margin-bottom:8px}.acquisition-contact-card p:not(.eyebrow){color:#ddd;max-width:760px;margin-bottom:0}.acquisition-contact-card .eyebrow{color:#bbb}.acquisition-contact-card .button{background:#fff;color:#111;border-color:#fff}.acquisition-contact-card .button-secondary{background:transparent;color:#fff;border-color:#fff}.acquisition-actions{margin-top:20px}.acquisition-faq details{background:#fff;border:1px solid var(--bd);border-radius:14px;margin:10px 0;padding:0 16px}.acquisition-faq summary{cursor:pointer;font-weight:800;padding:15px 0}.acquisition-faq details p{margin:0 0 16px;color:#444}footer{background:#fff;border-top:1px solid var(--bd);padding:22px 0}.footrow{display:flex;justify-content:space-between;gap:16px;align-items:center;color:var(--g);font-size:13px}.to-top{padding:8px 10px;border:1px solid var(--bd);border-radius:12px;text-decoration:none;font-weight:800;color:#111;background:#fff;cursor:pointer;font:inherit}.to-top:hover{background:#f7f7f7}@media(max-width:1100px){.grid.cards{grid-template-columns:repeat(4,1fr)}.related-grid{grid-template-columns:repeat(4,1fr)}.taxonomy-grid{grid-template-columns:repeat(3,1fr)}.acquisition-grid,.acquisition-steps{grid-template-columns:repeat(2,1fr)}}@media(max-width:800px){.landing-stats{grid-template-columns:repeat(2,1fr)}header{position:static}.header-row,.hero-grid,.detail-grid,.acquisition-hero-grid,.acquisition-contact-card{grid-template-columns:1fr;display:grid}.nav{justify-content:flex-start}.grid.cards{grid-template-columns:repeat(2,1fr)}.related-grid{grid-template-columns:repeat(2,1fr)}.taxonomy-grid,.gallery{grid-template-columns:repeat(2,1fr)}.search-hero,.toolbar{flex-direction:column}.kv{grid-template-columns:1fr}.page-head h1{font-size:34px}.acquisition-strip{align-items:flex-start;flex-direction:column}.acquisition-contact-card .actions{justify-content:flex-start}}@media(max-width:480px){.landing-stats{grid-template-columns:1fr}.grid.cards,.related-grid,.taxonomy-grid,.gallery,.acquisition-grid,.acquisition-steps{grid-template-columns:1fr}.hero-grid{padding-top:30px;padding-bottom:30px}.acquisition-actions{flex-direction:column}.acquisition-actions .button{width:100%}}
'''

CSS += r'''
.support-hero{background:linear-gradient(180deg,#fff,var(--soft));border-bottom:1px solid var(--bd)}.support-hero-grid{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(280px,.6fr);gap:42px;align-items:center;padding-bottom:48px}.support-hero .breadcrumbs{padding-top:22px}.support-hero h1{max-width:850px}.support-hero p:not(.eyebrow){max-width:850px}.support-actions{margin-top:24px}.support-payment-note{font-size:12px;color:var(--g);margin-top:10px}.support-principle-card{background:#111;color:#fff;border-radius:24px;padding:26px}.support-principle-card .eyebrow{color:#bbb}.support-principle-card strong{display:block;font-size:24px;line-height:1.15;margin:8px 0 12px}.support-principle-card p:not(.eyebrow){color:#ddd;margin-bottom:0}.support-section{padding-top:42px;padding-bottom:42px}.support-section-intro{max-width:820px;margin-bottom:22px}.support-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}.support-grid article{border:1px solid var(--bd);border-radius:20px;padding:20px;background:#fff}.support-grid article>span{display:inline-flex;width:34px;height:34px;border-radius:50%;align-items:center;justify-content:center;background:#111;color:#fff;font-weight:900;margin-bottom:14px}.support-grid h3{margin:0 0 8px}.support-grid p{margin:0;color:#444}.support-soft{background:var(--soft);border-top:1px solid var(--bd);border-bottom:1px solid var(--bd)}.support-open-grid{display:grid;grid-template-columns:1fr 1fr;gap:50px}.support-material-card{background:#111;color:#fff;border-radius:24px;padding:28px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:30px;align-items:center}.support-material-card .eyebrow{color:#bbb}.support-material-card p:not(.eyebrow){color:#ddd;max-width:800px}.support-material-card .button{background:#fff;color:#111;border-color:#fff;white-space:nowrap}@media(max-width:1100px){.support-grid{grid-template-columns:repeat(3,1fr)}}@media(max-width:800px){.support-hero-grid,.support-open-grid,.support-material-card{grid-template-columns:1fr}.support-grid{grid-template-columns:repeat(2,1fr)}.support-material-card .button{justify-self:start}}@media(max-width:480px){.support-grid{grid-template-columns:1fr}.support-actions .button{width:100%}}
'''

CSS += r'''
.detail-media-column{display:flex;flex-direction:column;gap:20px;min-width:0}.detail-media-column .media-card{margin:0}.detail-media-column .piece-support-card{margin:0}.piece-support-card{background:#111;color:#fff;border-radius:20px;padding:20px;display:flex;flex-direction:column;gap:14px;align-items:stretch}.piece-support-card .eyebrow{color:#bbb;margin-bottom:4px}.piece-support-card h2{font-size:22px;line-height:1.2;margin:0 0 8px}.piece-support-card p:not(.eyebrow){color:#ddd;margin-top:0}.piece-support-card .piece-support-note{font-size:12px;color:#bbb;margin-bottom:0}.piece-support-card .button{background:#fff;color:#111;border-color:#fff;white-space:normal;width:100%;text-align:center;justify-content:center}.support-piece-context{margin:0 0 24px;padding:20px 22px;border:1px solid #d8d4ca;border-radius:18px;background:#fff}.support-piece-context h2{font-size:24px;margin-bottom:8px}.support-piece-context p{margin-bottom:0}.support-piece-actions{margin-top:18px}.support-piece-actions .button{white-space:normal}.support-piece-context[hidden]{display:none}@media(max-width:800px){.detail-media-column{gap:16px}}
'''

CSS += r'''
.catalog-search-advanced{display:grid;grid-template-columns:1fr;gap:10px;margin-top:20px;align-items:stretch}.catalog-search-advanced .search-query-row{min-width:0}.catalog-search-advanced .search-filter-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr) auto;gap:10px;align-items:stretch}.catalog-search-advanced .search-query-row>input,.catalog-search-advanced .search-autocomplete{width:100%}.catalog-search-advanced .search-query-row input{font-size:18px;padding:16px 18px}.catalog-search-advanced .search-filter-row select{width:100%;min-width:0}.catalog-search-advanced .search-filter-row>button{min-width:126px}.search-autocomplete{position:relative;flex:1;min-width:0}.search-autocomplete>input{width:100%}.search-suggestions{position:absolute;left:0;right:0;top:calc(100% + 7px);z-index:40;background:#fff;border:1px solid var(--bd);border-radius:16px;box-shadow:0 16px 42px rgba(0,0,0,.14);padding:8px;max-height:430px;overflow:auto}.search-suggestions[hidden]{display:none}.search-hero button.search-suggestion{width:100%;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:16px;text-align:left;border:1px solid transparent;background:#fff;color:#111;padding:13px 14px;border-radius:12px;cursor:pointer}.search-hero button.search-suggestion:hover,.search-hero button.search-suggestion.is-active{background:#f7f7f5;color:#111;border-color:var(--bd)}.search-suggestion-main{min-width:0;display:flex;flex-direction:column;gap:3px}.search-suggestion-main strong{white-space:normal;overflow:visible;text-overflow:clip;font-size:15px;line-height:1.28}.search-suggestion-main small,.search-suggestion-count{color:var(--g);font-size:12px;line-height:1.3}.search-suggestion-count{white-space:nowrap;font-weight:700}.search-facets{margin:16px 0 8px;padding:14px;background:#fff;border:1px solid var(--bd);border-radius:18px}.search-facets-head{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:10px}.search-facets-head strong{font-size:14px}.search-facets-head a{font-size:12px;color:var(--g);font-weight:800}.search-facet-groups{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.search-facet-group{min-width:0}.search-facet-group>strong{display:block;font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--g);margin-bottom:7px}.search-facet-values{display:flex;flex-wrap:wrap;gap:6px}.facet-chip{display:inline-flex;gap:5px;align-items:center;padding:5px 8px;border:1px solid var(--bd);border-radius:999px;background:#fff;text-decoration:none;font-size:11px;line-height:1.2}.facet-chip:hover,.facet-chip.active{background:#111;color:#fff;border-color:#111}.facet-chip span{opacity:.7}.search-empty{grid-column:1/-1}.search-empty h3{margin-top:0}.search-empty-suggestions{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.search-empty-suggestions a{font-size:12px;padding:7px 10px;border:1px solid var(--bd);border-radius:999px;text-decoration:none;background:#fff}.search-empty-suggestions a:hover{background:var(--soft)}
@media(max-width:900px){.search-facet-groups{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:700px){.catalog-search-advanced .search-filter-row{grid-template-columns:1fr}.catalog-search-advanced .search-filter-row>button{width:100%}}@media(max-width:520px){.search-facet-groups{grid-template-columns:1fr}.search-suggestions{max-height:320px}.search-hero button.search-suggestion{padding:12px;gap:10px}.search-suggestion-main strong{font-size:14px}}
'''
CSS += r'''
/* Fase 12.2: cabecera en dos niveles */
.site-header{background:rgba(255,255,255,.96)}.site-identity{background:#fff}.brand-row{display:flex;align-items:center;padding-top:16px;padding-bottom:16px}.brand{min-width:0}.brand strong{font-size:20px;line-height:1.2}.brand small{font-size:13px;line-height:1.45;margin-top:3px}.logo{width:58px;height:58px}.site-navigation{border-top:1px solid var(--bd);background:rgba(255,255,255,.96)}.nav-row{display:flex;align-items:center;justify-content:center;min-height:54px;padding-top:6px;padding-bottom:6px}.nav{width:100%;justify-content:center;align-items:center;flex-wrap:nowrap;gap:4px}.nav a{white-space:nowrap;font-size:13.5px;padding:8px 10px}.nav-toggle{display:none;border:1px solid var(--bd);background:#fff;color:#111;border-radius:12px;padding:9px 12px;font-weight:850;font-size:14px;cursor:pointer;align-items:center;gap:8px}.nav-toggle:hover{background:#f7f7f5}.nav-toggle-icon{font-size:17px;line-height:1}
@media(max-width:900px){header.site-header{position:sticky}.brand-row{padding-top:12px;padding-bottom:12px}.brand strong{font-size:18px}.brand small{font-size:12px}.logo{width:52px;height:52px}.nav-row{display:grid;grid-template-columns:1fr;min-height:50px;padding-top:6px;padding-bottom:6px}.nav-toggle{display:inline-flex;justify-self:end}.nav{display:none;width:100%;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;padding:7px 0 5px}.nav.is-open{display:grid}.nav a{text-align:center;border:1px solid var(--bd);border-radius:12px;padding:10px 9px;background:#fff}.nav a:hover,.nav a.active{background:#f3f3f1}.nav a.active{border-color:#cfcfca}}
@media(max-width:520px){.brand small{max-width:260px}.nav{grid-template-columns:1fr}.nav a{text-align:left;padding-left:12px}}
'''

CSS += r'''
/* Fase 12.3: jerarquía de portada y navegación Explorar */
.nav-explore{position:relative}.nav-explore summary{list-style:none;cursor:pointer;text-decoration:none;font-weight:800;font-size:13.5px;padding:8px 10px;border-radius:999px;border:1px solid transparent;white-space:nowrap;user-select:none}.nav-explore summary::-webkit-details-marker{display:none}.nav-explore summary:hover,.nav-explore[open] summary,.nav-explore.active summary{background:#f7f7f7;border-color:var(--bd)}.nav-caret{display:inline-block;margin-left:3px;font-size:11px;transition:transform .15s ease}.nav-explore[open] .nav-caret{transform:rotate(180deg)}.nav-dropdown{position:absolute;top:calc(100% + 10px);left:50%;transform:translateX(-50%);z-index:80;width:min(620px,calc(100vw - 36px));display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:18px;background:#fff;border:1px solid var(--bd);border-radius:18px;box-shadow:0 18px 50px rgba(0,0,0,.16)}.nav-dropdown-group{display:flex;flex-direction:column;gap:4px;min-width:0}.nav-dropdown-group>strong{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--g);padding:3px 8px 7px}.nav .nav-dropdown a.nav-dropdown-link{display:block;text-align:left;white-space:normal;font-size:13px;font-weight:750;padding:8px;border:0;border-radius:10px;background:transparent}.nav .nav-dropdown a.nav-dropdown-link:hover,.nav .nav-dropdown a.nav-dropdown-link.active{background:var(--soft);border:0}.home-acquisition{margin-top:24px;margin-bottom:24px}.home-overview .hero-grid{padding-top:30px;padding-bottom:30px}.home-overview h1{font-size:clamp(32px,4.2vw,50px);margin-bottom:12px}.home-overview .lead{margin-bottom:0}.home-mission{font-size:clamp(18px,2vw,24px);font-weight:750;line-height:1.4;margin:0 0 12px;color:var(--b)}.project-mission{font-size:clamp(18px,2vw,24px);font-weight:750;line-height:1.4;color:var(--b)}.footer-identity{min-width:0}.footer-identity p{margin:0}.footer-identity .footer-mission{font-weight:650;color:var(--b);margin-bottom:7px}.footrow .to-top{flex-shrink:0}.last-update{margin:12px 0 0;color:var(--g);font-size:13px;font-weight:700}.search-section{padding:30px 0 34px}.search-panel{background:#fff;border:1px solid var(--bd);border-radius:24px;padding:24px;box-shadow:0 8px 30px rgba(0,0,0,.04)}.search-section-head{margin:0 0 6px;align-items:center}.search-section-head h2{margin:0}.search-help{margin:0;color:#555;max-width:850px}.search-panel .catalog-search-advanced{margin-top:16px}.search-results-meta{display:flex;align-items:center;justify-content:space-between;gap:14px;margin:22px 0 14px;padding-top:18px;border-top:1px solid var(--bd)}.search-results-meta>strong{font-size:18px}.search-results-meta .count{font-size:13px}.search-panel .search-facets{margin-top:0}.home-documentary-note{margin-top:34px}.pcga-search-mode .home-acquisition,.pcga-search-mode .home-overview{display:none}.pcga-search-mode .search-section{padding-top:24px}.pcga-search-mode .search-panel{box-shadow:none}
@media(max-width:900px){.nav-explore{grid-column:1/-1}.nav-explore summary{display:block;text-align:center;border:1px solid var(--bd);border-radius:12px;padding:10px 9px;background:#fff}.nav-explore summary:hover,.nav-explore[open] summary,.nav-explore.active summary{background:#f3f3f1;border-color:#cfcfca}.nav-dropdown{position:static;transform:none;width:100%;margin-top:6px;grid-template-columns:repeat(2,minmax(0,1fr));padding:12px;box-shadow:none;border-radius:14px}.nav .nav-dropdown a.nav-dropdown-link{text-align:left;border:0;background:transparent;padding:8px}.home-acquisition{margin-top:18px}.search-panel{padding:20px}}
@media(max-width:600px){.nav-dropdown{grid-template-columns:1fr}.search-results-meta{align-items:flex-start;flex-direction:column;gap:2px}.home-overview .stats-card{margin-top:4px}.search-panel{border-radius:18px;padding:16px}}
'''


CSS += r'''
/* Fase 13: identidad del proyecto, conservación, donaciones y roadmap */
.text-link-strong{font-weight:900;text-decoration-thickness:1.5px;text-underline-offset:3px}.project-page{background:#fff}.project-hero{background:linear-gradient(180deg,#fff,var(--soft));border-bottom:1px solid var(--bd)}.project-hero-grid{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(280px,.55fr);gap:42px;align-items:center;padding-bottom:54px}.project-hero h1{max-width:900px}.project-actions{margin-top:22px}.project-status-card{background:#111;color:#fff;border-radius:24px;padding:26px}.project-status-card .eyebrow{color:#bbb}.project-status-card>strong{display:block;font-size:24px;line-height:1.15;margin-bottom:12px}.project-status-card p:not(.eyebrow){color:#ddd}.project-status-card a{font-weight:900}.project-subnav{background:#fff;border-bottom:1px solid var(--bd);position:sticky;top:123px;z-index:8}.project-subnav .wrap{display:flex;gap:6px;overflow-x:auto;padding-top:10px;padding-bottom:10px;scrollbar-width:thin}.project-subnav a{white-space:nowrap;text-decoration:none;font-size:13px;font-weight:850;padding:7px 10px;border-radius:999px}.project-subnav a:hover{background:var(--soft)}.project-section{padding-top:54px;padding-bottom:54px;scroll-margin-top:190px}.project-section-intro{max-width:860px;margin-bottom:26px}.project-section-intro>p:not(.eyebrow){font-size:17px;color:#3e3e3e}.project-purpose-grid,.project-work-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.project-purpose-grid article,.project-work-grid article{border:1px solid var(--bd);border-radius:20px;padding:20px;background:#fff}.project-purpose-grid article>span{display:inline-block;font-size:12px;font-weight:900;color:var(--g);letter-spacing:.08em;margin-bottom:24px}.project-purpose-grid h3,.project-work-grid h3{margin:0 0 8px;font-size:19px}.project-purpose-grid p,.project-work-grid p{margin:0;color:#4a4a4a}.project-soft{background:var(--soft);border-top:1px solid var(--bd);border-bottom:1px solid var(--bd);scroll-margin-top:190px}.principles-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.principles-list article{background:#fff;border:1px solid var(--bd);border-radius:18px;padding:20px}.principles-list article:last-child{grid-column:1/-1}.principles-list strong{font-size:17px}.principles-list p{margin:7px 0 0;color:#444}.project-conservation{background:#111;color:#fff;scroll-margin-top:190px}.project-conservation .eyebrow{color:#bbb}.project-conservation .project-section-intro>p:not(.eyebrow){color:#d9d9d9}.conservation-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.conservation-steps li{border:1px solid #3a3a3a;border-radius:20px;padding:20px;display:grid;grid-template-columns:46px 1fr;gap:14px;background:#171717}.conservation-steps li>span{width:42px;height:42px;border-radius:50%;background:#fff;color:#111;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:950}.conservation-steps strong{font-size:17px}.conservation-steps p{color:#ccc;margin:6px 0 0}.project-current-note{margin-top:18px;border:1px solid #444;border-radius:18px;padding:20px;background:#171717}.project-current-note p{margin:7px 0 0;color:#ccc}.roadmap-list{display:grid;gap:12px}.roadmap-item{display:grid;grid-template-columns:160px minmax(0,1fr);gap:24px;align-items:start;border:1px solid var(--bd);border-radius:18px;padding:20px;background:#fff}.roadmap-state{font-size:12px;font-weight:900;text-transform:uppercase;letter-spacing:.06em;padding:6px 9px;border-radius:999px;text-align:center;border:1px solid var(--bd)}.roadmap-item.is-done .roadmap-state{background:#111;color:#fff;border-color:#111}.roadmap-item.is-progress .roadmap-state{background:var(--soft)}.roadmap-item.is-future .roadmap-state{color:var(--g)}.roadmap-item h3{margin:1px 0 6px;font-size:19px}.roadmap-item p{margin:0;color:#444}.project-about-grid{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(280px,.6fr);gap:30px;align-items:start}.project-about-grid h2{max-width:780px}.project-cta-card{background:#111;color:#fff;border-radius:22px;padding:24px}.project-cta-card .eyebrow{color:#bbb}.project-cta-card h3{font-size:22px;line-height:1.2;margin:0 0 10px}.project-cta-card p:not(.eyebrow){color:#ddd}.project-cta-card .button{background:#fff;color:#111;border-color:#fff}.lead-small{font-size:17px;color:#444;max-width:760px}.project-split{display:grid;grid-template-columns:minmax(280px,.8fr) minmax(0,1.2fr);gap:30px;align-items:start}.donation-treatment-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.donation-treatment-grid article{border:1px solid var(--bd);border-radius:16px;padding:16px;background:#fff;display:flex;flex-direction:column;gap:5px}.donation-treatment-grid strong{font-size:15px}.donation-treatment-grid span{font-size:13px;color:#555}.donation-transparency .button{margin-top:12px}.donation-transparency .acquisition-note{margin-top:24px}
@media(max-width:1000px){.project-purpose-grid,.project-work-grid{grid-template-columns:repeat(2,1fr)}.project-hero-grid,.project-about-grid,.project-split{grid-template-columns:1fr}.project-status-card{max-width:680px}.project-subnav{top:112px}}
@media(max-width:800px){.project-subnav{position:static}.project-section,.project-soft,.project-conservation{scroll-margin-top:20px}.conservation-steps,.principles-list{grid-template-columns:1fr}.principles-list article:last-child{grid-column:auto}.roadmap-item{grid-template-columns:1fr;gap:12px}.roadmap-state{justify-self:start}.donation-treatment-grid{grid-template-columns:1fr}}
@media(max-width:520px){.project-purpose-grid,.project-work-grid{grid-template-columns:1fr}.project-section{padding-top:40px;padding-bottom:40px}.project-hero-grid{padding-bottom:40px}.project-actions{flex-direction:column}.project-actions .button{width:100%}.conservation-steps li{grid-template-columns:38px 1fr;padding:16px}.conservation-steps li>span{width:36px;height:36px}.project-subnav .wrap{padding-left:12px;padding-right:12px}}
'''

JS = r'''(function(){
  const PAGE_SIZE = 24;
  const params = new URLSearchParams(location.search);
  const grid = document.querySelector('[data-catalog-list], .grid.cards');
  const forms = document.querySelectorAll('form.catalog-search, form.search-hero, form.toolbar');
  const sentinel = document.querySelector('[data-load-sentinel]');
  const compactCards = !!grid && grid.hasAttribute('data-compact-cards');
  const games = Array.isArray(window.PCGA_SEARCH_INDEX) ? window.PCGA_SEARCH_INDEX : [];
  const FILTER_FIELDS = ['formato','serie','genero','plataforma','desarrollador','distribuidor','mercado','idioma','soporte','tipo_edicion','anio'];
  const FACET_FIELDS = [
    ['formato','Formato'],['plataforma','Plataforma'],['genero','Género'],['desarrollador','Desarrollador']
  ];

  restoreFormValues();
  prepareCleanSubmissions();
  setupAutocomplete();
  if(!grid || !games.length) return;

  const rawSearchTerm = String(params.get('titulo') || params.get('q') || '').trim();
  const searchTerms = tokenize(rawSearchTerm);
  const defaultFormato = normalize(grid.dataset.defaultFormato || '');
  const defaultPlataforma = normalize(grid.dataset.defaultPlataforma || '');
  const defaultPlataformaAny = splitTerms(grid.dataset.defaultPlataformaAny || '');
  const defaultGenero = normalize(grid.dataset.defaultGenero || '');
  const defaultGeneroAny = splitTerms(grid.dataset.defaultGeneroAny || '');
  const defaultTextAny = splitTerms(grid.dataset.defaultTextAny || '');
  const defaultTaxonomy = String(grid.dataset.defaultTaxonomy || '').trim();
  const defaultTaxonomyValues = splitTerms(grid.dataset.defaultTaxonomyValues || '');

  const filters = {};
  FILTER_FIELDS.forEach(name => filters[name] = normalize(params.get(name) || ''));
  if(!filters.formato) filters.formato = defaultFormato;
  if(!filters.genero) filters.genero = defaultGenero;
  if(!filters.plataforma) filters.plataforma = defaultPlataforma;

  const ranked = [];
  games.forEach((g, order) => {
    const searchScore = scoreSearch(g, searchTerms);
    if(searchTerms.length && searchScore < 0) return;
    if(!matchesDefaults(g)) return;
    if(!matchesFilters(g)) return;
    ranked.push({g, score: searchScore, order});
  });
  if(searchTerms.length){
    ranked.sort((a,b) => b.score - a.score || normalize(a.g.titulo).localeCompare(normalize(b.g.titulo)) || a.order-b.order);
  }
  const selected = ranked.map(x => x.g);

  if(rawSearchTerm && typeof gtag === 'function'){
    gtag('event','search',{search_term: rawSearchTerm,results_count: selected.length});
    if(!selected.length) gtag('event','search_no_results',{search_term: rawSearchTerm});
  }
  if(typeof gtag === 'function'){
    FILTER_FIELDS.forEach(name => {
      const value = params.get(name);
      if(value) gtag('event','filter_used',{filter_name:name,filter_value:value});
    });
  }

  renderFacets();
  let rendered = 0;
  grid.innerHTML = '';
  renderNextPage();

  const count = (grid.closest('section') || document).querySelector('.count');
  if(count) count.textContent = selected.length + ' juegos encontrados.';

  if(!selected.length){
    renderEmptyState();
    if(sentinel) sentinel.remove();
    return;
  }

  if(sentinel && 'IntersectionObserver' in window){
    const observer = new IntersectionObserver(entries => {
      if(entries.some(entry => entry.isIntersecting)) renderNextPage();
      if(rendered >= selected.length) observer.disconnect();
    }, {rootMargin: '700px 0px'});
    observer.observe(sentinel);
  } else {
    window.addEventListener('scroll', () => {
      if(rendered >= selected.length) return;
      if(window.innerHeight + window.scrollY >= document.body.offsetHeight - 900) renderNextPage();
    }, {passive:true});
  }

  function renderNextPage(){
    const next = selected.slice(rendered, rendered + PAGE_SIZE);
    if(!next.length) return;
    grid.insertAdjacentHTML('beforeend', next.map(g => card(g)).join(''));
    rendered += next.length;
    if(sentinel) sentinel.hidden = rendered >= selected.length;
  }

  function matchesDefaults(g){
    const genreValues = valueList(g,'genero');
    const platformValues = valueList(g,'plataforma');
    const searchBlob = normalizedSearchBlob(g);
    if(defaultGeneroAny.length && !defaultGeneroAny.some(t => genreValues.includes(t))) return false;
    if(defaultPlataformaAny.length && !defaultPlataformaAny.some(t => platformValues.includes(t))) return false;
    if(defaultTextAny.length && !defaultTextAny.some(t => searchBlob.includes(t))) return false;
    if(defaultTaxonomy && defaultTaxonomyValues.length){
      const entityValues = valueList(g, defaultTaxonomy);
      if(!defaultTaxonomyValues.some(t => entityValues.includes(t))) return false;
    }
    return true;
  }

  function matchesFilters(g, ignoreField){
    for(const name of FILTER_FIELDS){
      if(name === ignoreField) continue;
      const wanted = filters[name];
      if(!wanted) continue;
      if(name === 'genero'){
        if(!valueList(g,name).some(v => v.includes(wanted))) return false;
      } else if(!valueList(g,name).includes(wanted)) return false;
    }
    return true;
  }

  function scoreSearch(g, terms){
    if(!terms.length) return 0;
    const title = normalize(g.titulo || '');
    const blob = normalizedSearchBlob(g);
    const words = uniqueWords(blob);
    let score = 0;
    for(const term of terms){
      if(title === term){ score += 130; continue; }
      if(title.startsWith(term)){ score += 95; continue; }
      if(title.includes(term)){ score += 72; continue; }
      if(blob.includes(term)){ score += 48; continue; }
      const fuzzy = bestFuzzy(term, words);
      if(fuzzy < 0) return -1;
      score += fuzzy;
    }
    if(terms.length > 1 && title.includes(terms.join(' '))) score += 70;
    return score;
  }

  function bestFuzzy(term, words){
    if(term.length < 4) return -1;
    const maxDistance = term.length >= 8 ? 2 : 1;
    let best = 99;
    for(const word of words){
      if(Math.abs(word.length-term.length) > maxDistance) continue;
      const d = levenshteinLimited(term, word, maxDistance);
      if(d < best) best = d;
      if(best === 1) break;
    }
    return best <= maxDistance ? (term.length >= 8 ? 28-best*5 : 24-best*5) : -1;
  }

  function levenshteinLimited(a,b,limit){
    if(a === b) return 0;
    if(Math.abs(a.length-b.length) > limit) return limit+1;
    let prev = Array.from({length:b.length+1},(_,i)=>i);
    for(let i=1;i<=a.length;i++){
      const cur=[i]; let rowMin=i;
      for(let j=1;j<=b.length;j++){
        const value=Math.min(cur[j-1]+1,prev[j]+1,prev[j-1]+(a[i-1]===b[j-1]?0:1));
        cur[j]=value; if(value<rowMin) rowMin=value;
      }
      if(rowMin>limit) return limit+1;
      prev=cur;
    }
    return prev[b.length];
  }

  function renderFacets(){
    const hasQueryOrFilter = rawSearchTerm || FILTER_FIELDS.some(name => params.get(name));
    if(!hasQueryOrFilter) return;
    const section = grid.closest('section') || grid.parentElement;
    if(!section || section.querySelector('.search-facets')) return;
    const groups=[];
    FACET_FIELDS.forEach(([field,label]) => {
      const counts=new Map();
      games.forEach(g => {
        if(searchTerms.length && scoreSearch(g,searchTerms)<0) return;
        if(!matchesDefaults(g) || !matchesFilters(g,field)) return;
        rawValues(g,field).forEach(raw => {
          if(!raw || (field==='serie' && normalize(raw)==='todos')) return;
          counts.set(raw,(counts.get(raw)||0)+1);
        });
      });
      const current=normalize(params.get(field)||'');
      const values=[...counts.entries()].sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0],'es')).slice(0,6);
      if(!values.length) return;
      const chips=values.map(([value,n]) => {
        const u=new URL(location.href); u.searchParams.set(field,value); u.searchParams.delete('titulo');
        if(rawSearchTerm && !u.searchParams.get('q')) u.searchParams.set('q',rawSearchTerm);
        const active=current===normalize(value)?' active':'';
        return `<a class="facet-chip${active}" href="${esc(u.pathname+u.search)}">${esc(value)} <span>${n}</span></a>`;
      }).join('');
      groups.push(`<div class="search-facet-group"><strong>${esc(label)}</strong><div class="search-facet-values">${chips}</div></div>`);
    });
    if(!groups.length) return;
    const clearUrl=new URL(location.href); FILTER_FIELDS.forEach(f=>clearUrl.searchParams.delete(f)); clearUrl.searchParams.delete('titulo'); if(rawSearchTerm) clearUrl.searchParams.set('q',rawSearchTerm);
    const box=document.createElement('div'); box.className='search-facets';
    box.innerHTML=`<div class="search-facets-head"><strong>Refinar resultados</strong><a href="${esc(clearUrl.pathname+clearUrl.search)}">Limpiar filtros</a></div><div class="search-facet-groups">${groups.join('')}</div>`;
    const countEl=section.querySelector('.count');
    const resultsMeta=countEl ? countEl.closest('.search-results-meta') : null;
    if(resultsMeta) resultsMeta.insertAdjacentElement('afterend',box);
    else if(countEl) countEl.insertAdjacentElement('afterend',box);
    else grid.insertAdjacentElement('beforebegin',box);
  }

  function renderEmptyState(){
    const suggestions = nearestSuggestions(rawSearchTerm,5);
    const suggestionHtml=suggestions.length?`<div class="search-empty-suggestions">${suggestions.map(s=>`<a href="${esc(s.href)}" data-search-suggestion="empty">${esc(s.label)}</a>`).join('')}</div>`:'';
    const clear=new URL(location.href); clear.search='';
    grid.innerHTML=`<div class="content-card search-empty"><h3>No hemos encontrado coincidencias</h3><p>Prueba con menos palabras, una variante del nombre o elimina alguno de los filtros.</p>${suggestionHtml}<p><a class="button button-secondary" href="${esc(clear.pathname)}">Ver todo el catálogo</a></p></div>`;
  }

  function setupAutocomplete(){
    if(!games.length) return;
    const suggestionsIndex=buildSuggestionsIndex();
    forms.forEach(form => {
      const input=form.querySelector('input[name="q"],input[name="titulo"]');
      if(!input || input.dataset.autocompleteReady) return;
      input.dataset.autocompleteReady='1'; input.setAttribute('autocomplete','off'); input.setAttribute('aria-autocomplete','list');
      const wrap=document.createElement('div'); wrap.className='search-autocomplete';
      input.parentNode.insertBefore(wrap,input); wrap.appendChild(input);
      const panel=document.createElement('div'); panel.className='search-suggestions'; panel.hidden=true; panel.setAttribute('role','listbox'); wrap.appendChild(panel);
      let active=-1, current=[];
      const update=()=>{
        const q=input.value.trim(); active=-1;
        if(q.length<2){panel.hidden=true; panel.innerHTML=''; return;}
        current=findSuggestions(q,suggestionsIndex,8);
        panel.innerHTML=current.map((s,i)=>`<button type="button" class="search-suggestion" role="option" data-i="${i}"><span class="search-suggestion-main"><strong>${esc(s.label)}</strong><small>${esc(s.type)}</small></span><span class="search-suggestion-count">${s.count>1?esc(s.count+' fichas'):''}</span></button>`).join('');
        panel.hidden=!current.length;
      };
      input.addEventListener('input',update);
      input.addEventListener('focus',update);
      input.addEventListener('keydown',e=>{
        if(panel.hidden || !current.length) return;
        if(e.key==='ArrowDown'){e.preventDefault();active=(active+1)%current.length;paintActive();}
        else if(e.key==='ArrowUp'){e.preventDefault();active=(active-1+current.length)%current.length;paintActive();}
        else if(e.key==='Escape'){panel.hidden=true;active=-1;}
        else if(e.key==='Enter' && active>=0){e.preventDefault();choose(current[active]);}
      });
      panel.addEventListener('mousedown',e=>{
        const btn=e.target.closest('[data-i]'); if(!btn) return; e.preventDefault(); choose(current[Number(btn.dataset.i)]);
      });
      document.addEventListener('click',e=>{if(!wrap.contains(e.target)) panel.hidden=true;});
      function paintActive(){panel.querySelectorAll('.search-suggestion').forEach((el,i)=>el.classList.toggle('is-active',i===active));}
      function choose(s){
        if(typeof gtag==='function') gtag('event','search_suggestion_click',{suggestion_type:s.type,suggestion_value:s.label});
        if(s.url){location.href=s.url;return;}
        if(s.field){const u=new URL('/',location.origin);u.searchParams.set(s.field,s.label);location.href=u.pathname+u.search;return;}
        input.value=s.label; panel.hidden=true; form.requestSubmit?form.requestSubmit():form.submit();
      }
    });
  }

  function buildSuggestionsIndex(){
    const map=new Map();
    const fields=[['desarrollador','Desarrollador'],['distribuidor','Distribuidor'],['serie','Serie'],['genero','Género'],['plataforma','Plataforma'],['formato','Formato'],['mercado','Mercado'],['idioma','Idioma'],['soporte','Soporte']];
    games.forEach(g=>{
      const title=String(g.titulo||'').trim();
      if(title){const key='j:'+normalize(title);const cur=map.get(key)||{label:title,type:'Juego',count:0,url:g.url};cur.count++;if(cur.count>1)cur.url=null;map.set(key,cur);}
      fields.forEach(([field,type])=>rawValues(g,field).forEach(value=>{if(!value||normalize(value)==='todos')return;const key=field+':'+normalize(value);const cur=map.get(key)||{label:value,type,count:0,url:null,field};cur.count++;map.set(key,cur);}));
    });
    return [...map.values()].map(s=>({...s,norm:normalize(s.label),words:uniqueWords(normalize(s.label))}));
  }

  function findSuggestions(query,index,limit){
    const q=normalize(query); const qTerms=tokenize(q); const ranked=[];
    index.forEach(s=>{
      let score=0;
      if(s.norm===q)score=150; else if(s.norm.startsWith(q))score=115; else if(s.norm.includes(q))score=85; else {
        let ok=true;
        for(const t of qTerms){const f=bestFuzzy(t,s.words);if(f<0){ok=false;break;}score+=f;}
        if(!ok)return;
      }
      if(s.type==='Juego')score+=12;
      score+=Math.min(s.count,20)/10;
      ranked.push({s,score});
    });
    return ranked.sort((a,b)=>b.score-a.score||a.s.label.localeCompare(b.s.label,'es')).slice(0,limit).map(x=>x.s);
  }

  function nearestSuggestions(query,limit){
    if(!query) return [];
    const idx=buildSuggestionsIndex();
    return findSuggestions(query,idx,limit).map(s=>({label:s.label,href:s.url||(s.field?buildFacetHref(s.field,s.label):buildQueryHref(s.label))}));
  }

  function buildQueryHref(q){const u=new URL(location.href);u.search='';u.searchParams.set('q',q);return u.pathname+u.search;}
  function buildFacetHref(field,value){const u=new URL('/',location.origin);u.searchParams.set(field,value);return u.pathname+u.search;}
  function rawValues(g,field){const v=g[field];return (Array.isArray(v)?v:[v]).map(x=>String(x||'').trim()).filter(Boolean);}
  function valueList(g,field){return rawValues(g,field).map(normalize);}
  function normalizedSearchBlob(g){return normalize(g.search_text||[g.titulo,g.formato,(g.serie||[]).join(' '),(g.genero||[]).join(' '),(g.plataforma||[]).join(' ')].join(' '));}
  function uniqueWords(value){return [...new Set(String(value||'').split(/[^a-z0-9]+/).filter(Boolean))];}
  function splitTerms(value){return String(value||'').split('|').map(normalize).filter(Boolean);}
  function tokenize(value){return normalize(value).split(/\s+/).filter(Boolean);}
  function normalize(value){return String(value||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim();}
  function esc(s){return String(s||'').replace(/[&<>'"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[c]));}

  function restoreFormValues(){
    forms.forEach(form=>{
      FILTER_FIELDS.concat(['titulo','q']).forEach(name=>{const el=form.querySelector(`[name="${name}"]`);if(el&&params.has(name))el.value=params.get(name)||'';});
      const q=form.querySelector('[name="q"]');if(q&&!params.has('q')&&params.has('titulo'))q.value=params.get('titulo')||'';
    });
  }
  function prepareCleanSubmissions(){forms.forEach(form=>form.addEventListener('submit',()=>form.querySelectorAll('input[name],select[name]').forEach(el=>{if(!String(el.value||'').trim())el.disabled=true;})));}

  function card(g){
    const tags=[g.formato].concat(g.plataforma||[]).filter(Boolean).slice(0,3).map(t=>`<span class="tag">${esc(t)}</span>`).join('');
    const rawUrl=String(g.url||'#');const siteUrl=rawUrl==='#'?'#':'/'+rawUrl.replace(/^\/+/, '');const url=esc(siteUrl);
    const imageBase=siteUrl==='#'?'':siteUrl.replace(/\/$/,'')+'/img/001';
    const defaults=imageBase?[imageBase+'.jpg',imageBase+'.jpeg',imageBase+'.png',imageBase+'.webp',imageBase+'.JPG',imageBase+'.JPEG',imageBase+'.PNG',imageBase+'.WEBP']:[];
    const preferred=String(g.imagen||'').trim();
    const candidates=[preferred].concat(defaults).filter((v,i,a)=>v&&a.indexOf(v)===i);
    const img=esc(candidates.shift()||'/no_disponible.png');
    const fallbackData=esc(candidates.join('|'));
    const gameId=esc(rawUrl.replace(/^\/+|\/+$/g,'').split('/').pop()||'game_unknown');
    const platforms=(g.plataforma||[]).filter(Boolean).slice(0,3).join(', ');let imageAlt='Portada de '+(g.titulo||'videojuego');if(g.formato)imageAlt+=', formato '+g.formato;if(platforms)imageAlt+=', para '+platforms;
    const onerror=`var q=(this.dataset.pcgaImageFallbacks||'').split('|').filter(Boolean);var i=Number(this.dataset.pcgaImageFallbackIndex||0);if(i<q.length){this.dataset.pcgaImageFallbackIndex=String(i+1);this.src=q[i];}else{this.onerror=null;this.src='/no_disponible.png';this.alt='Imagen no disponible';this.classList.add('missing');}`;
    const details=`<small>${esc((g.genero||[]).join(', '))}</small>`+(compactCards?'':`<span class="tagrow">${tags}</span>`);
    return `<a class="game-card${compactCards?' game-card-compact':''}" href="${url}" data-game-link data-game-id="${gameId}"><img src="${img}" alt="${esc(imageAlt)}" loading="lazy" decoding="async" width="420" height="315" data-pcga-image-fallbacks="${fallbackData}" data-pcga-image-fallback-index="0" onerror="${onerror}"><span class="game-card-body"><strong>${esc(g.titulo)}</strong>${details}</span></a>`;
  }})();
'''

CSS += r'''
/* Tarjetas visuales de la portada: títulos completos y alturas uniformes. */
[data-compact-cards]{grid-auto-rows:1fr}
[data-compact-cards] .game-card.game-card-compact{min-height:0;min-width:0}
.game-card-compact .game-card-body{flex:1;min-width:0;min-height:58px;padding:10px 12px;justify-content:flex-start}
.game-card-compact .game-card-body strong,.game-card-compact .game-card-body small{overflow-wrap:anywhere}
/* Fase 14: últimas incorporaciones */
.home-recent{padding:34px 0 38px;background:#fff;border-bottom:1px solid var(--bd)}.recent-section-head{margin:0 0 6px;align-items:center}.recent-section-head h2{margin:0}.recent-help{margin:0 0 18px;color:#555;max-width:850px}.recent-grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:14px}.recent-grid .game-card{min-height:245px}.game-card-meta{font-weight:750;color:#444!important}.pcga-search-mode .home-recent{display:none}
@media(max-width:1100px){.recent-grid{grid-template-columns:repeat(3,1fr)}}@media(max-width:700px){.recent-grid{grid-template-columns:repeat(2,1fr)}}@media(max-width:480px){.recent-grid{grid-template-columns:1fr}}
'''

CSS += r'''
.home-news{padding:34px 0 38px;background:var(--soft);border-bottom:1px solid var(--bd)}.news-section-head{margin:0 0 6px;align-items:center}.news-section-head h2{margin:0}.news-help{margin:0 0 18px;color:#555;max-width:850px}.home-news-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.news-item{background:#fff;border:1px solid var(--bd);border-radius:18px;padding:20px}.news-item time{display:block;color:var(--g);font-size:12px;font-weight:800;margin-bottom:8px}.news-item h3{font-size:20px;line-height:1.25;margin:0 0 9px}.news-item h3 a{text-decoration:none}.news-item h3 a:hover{text-decoration:underline}.news-item p{margin:0;color:#444}.news-link{display:inline-block;margin-top:14px;font-weight:900}.news-item-compact{min-height:180px}.news-item-compact h3{font-size:17px}.news-page{padding-bottom:30px}.news-list{display:grid;gap:14px;max-width:900px}.news-list .news-item{padding:24px}.news-list .news-item h3{font-size:22px}.news-empty{color:var(--g)}.pcga-search-mode .home-news{display:none}@media(max-width:900px){.home-news-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:480px){.home-news-grid{grid-template-columns:1fr}.news-item-compact{min-height:0}}
'''

CSS += r'''
.documentation-section{padding-top:18px;padding-bottom:34px}.documentation-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}.documentation-card{background:#fff;border:1px solid var(--bd);border-radius:20px;padding:22px}.documentation-card h2{margin:0 0 8px}.documentation-card p:last-child{margin-bottom:0;color:#444}.documentation-principle{margin:20px 0 0;padding:18px 20px;background:var(--soft);border-left:4px solid #111;border-radius:0 14px 14px 0;max-width:980px}.documentation-list{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}.documentation-entry{background:#fff;border:1px solid var(--bd);border-radius:18px;padding:18px}.documentation-entry h3{margin:0 0 8px}.documentation-entry h3 a{text-decoration:none}.documentation-entry h3 a:hover{text-decoration:underline}.documentation-entry p:last-child{margin-bottom:0;color:#444}@media(max-width:800px){.documentation-grid,.documentation-list{grid-template-columns:1fr}}
'''

CSS += r'''
/* Vídeos introductorios opcionales en la ficha de juego */
.game-intro-card{background:#fff;border:1px solid var(--bd);border-radius:20px;padding:20px;min-width:0}
.media-card .game-intro-card{margin-top:16px;padding:16px 0 0;border:0;border-top:1px solid var(--bd);border-radius:0;background:transparent}
.game-intro-card h2{font-size:22px;line-height:1.2;margin:0 0 10px}
.game-intro-card p{color:#444;font-size:14px;margin:0 0 14px}
.game-intro-card video{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#111;border-radius:12px;object-fit:contain}
'''

CSS += r'''
.video-catalog-page .page-head{padding:20px 18px 12px}
.video-catalog-page .page-head h1{margin-bottom:10px}
.video-catalog-page .page-head p{margin-block:8px}
.video-catalog-overview{display:grid;grid-template-columns:minmax(0,1fr) max-content;gap:24px;align-items:stretch}
.video-catalog-copy{min-width:0}
.video-catalog-page .video-stats-card{width:fit-content;max-width:100%;margin:0;grid-template-columns:1fr;gap:8px;align-content:center;align-items:center;text-align:center;min-width:min(280px,100%)}
.video-stats-card strong{font-size:clamp(38px,4vw,48px)}
.video-stats-card span{min-width:0}
@media(max-width:800px){.video-catalog-overview{grid-template-columns:minmax(0,1fr);gap:12px}}
.intro-list-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;padding-bottom:24px}
.intro-list-card{min-width:0;background:#fff;border:1px solid var(--bd);border-radius:16px;padding:12px;display:flex;flex-direction:column}
.intro-list-heading{min-width:0;display:grid;gap:4px;align-content:start;margin-bottom:12px;flex:1}
.intro-list-heading .eyebrow{margin:0;white-space:nowrap;font-size:12px}
.intro-list-heading h2{font-size:16px;line-height:1.3;margin:0;text-align:left;min-width:0;overflow-wrap:anywhere}
.intro-list-heading h2 a{color:inherit;text-underline-offset:2px}
.intro-list-card video{display:block;width:100%;height:auto;max-width:100%;min-width:0;aspect-ratio:16/9;background:#111;border-radius:10px;object-fit:contain}
.intro-watch-link{font-size:13px;font-weight:600;text-align:left;margin:10px 0 0}
.video-list-pagination{padding-bottom:32px}
@media(max-width:1100px){.intro-list-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:800px){.intro-list-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.intro-list-grid{grid-template-columns:minmax(0,1fr);gap:12px}}
'''


CSS += r'''
.video-watch{max-width:1000px;margin-bottom:48px}.video-watch video{display:block;width:100%;max-height:75vh;aspect-ratio:16/9;object-fit:contain;background:#111;border-radius:16px}.video-watch .actions{margin-top:18px}
/* Mantener el margen lateral del catálogo audiovisual también en móviles.
   La anchura explícita evita que el grid desborde por el tamaño intrínseco del vídeo. */
@media(max-width:800px){
  .intro-list-grid{width:calc(100% - 36px);max-width:calc(var(--max) - 36px);padding-left:0;padding-right:0;margin-left:auto;margin-right:auto}
  .intro-list-card{min-width:0;max-width:100%}
  .intro-list-card video{max-width:100%}
  .video-watch{width:calc(100% - 36px);max-width:calc(1000px - 36px);padding-left:0;padding-right:0;margin-left:auto;margin-right:auto}
  .video-watch video{max-width:100%}
}
@media(max-width:480px){
  .intro-list-card{padding:12px}
}
'''


CSS += r"""
/* Información técnica documentada por edición */
.technical-information{padding:22px;min-width:0}.tech-intro,.tech-muted,.tech-source{color:#555}.tech-muted{font-size:.9em}.tech-group{margin-top:20px;border-top:1px solid var(--bd);padding-top:16px}.tech-group h3,.tech-group h4{margin:0 0 12px}.tech-group summary{font-size:1.15rem;font-weight:800;cursor:pointer;padding:3px 0}/* Dos perfiles como máximo por fila; los perfiles estrechos conservan toda la información. */
.tech-profiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.tech-profile{border:1px solid var(--bd);border-radius:14px;padding:16px;min-width:0;container-type:inline-size}
.tech-profile:only-child{grid-column:1/-1}
.tech-profile h4{overflow-wrap:anywhere}
.tech-profile dl{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:7px 16px;margin:0 0 12px;align-items:start}
.tech-profile dt,.tech-profile dd{min-width:0;overflow-wrap:anywhere;white-space:normal}
.tech-profile dt{font-weight:700;color:#555}
.tech-profile dd{margin:0}
@media(max-width:850px){.tech-profiles{grid-template-columns:minmax(0,1fr)}}
@media(max-width:480px){.tech-profile dl{grid-template-columns:minmax(0,1fr);gap:0}.tech-profile dd{margin:0 0 10px}}
@container (max-width:320px){.tech-profile dl{grid-template-columns:minmax(0,1fr);gap:0}.tech-profile dd{margin:0 0 10px}}
.tech-items{margin:10px 0 0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:12px}.tech-items li{border:1px solid var(--bd);border-radius:12px;padding:12px;min-width:0;overflow-wrap:anywhere}.tech-items p{margin:6px 0}.tech-source{display:block;font-size:.78rem;margin-top:8px;overflow-wrap:anywhere}.tech-source a{text-decoration:underline}.tech-table-wrap{overflow-x:auto;margin-top:12px}.tech-table{width:100%;border-collapse:collapse;min-width:560px;font-size:.92em}.tech-table th,.tech-table td{padding:10px;vertical-align:top;text-align:left;border-bottom:1px solid var(--bd)}.tech-table th{background:var(--soft)}.tech-table td:first-child small{display:block;color:#555}.technical-information [id]{scroll-margin-top:100px}
@media(max-width:600px){.technical-information{padding:16px}.tech-profile{padding:12px}.tech-table{min-width:500px}}
"""


CSS += r"""
/* Servicios de preservación y compatibilidad */
@media(min-width:901px){.nav{flex-wrap:wrap}}
.home-services{margin-top:22px;margin-bottom:22px}.services-strip{display:flex;align-items:center;justify-content:space-between;gap:22px;border:1px solid var(--bd);border-left:4px solid #111;border-radius:16px;background:#fff;padding:19px 22px}.services-strip h2{font-size:clamp(20px,2.4vw,25px);margin:0 0 7px}.services-strip p{margin:0;color:#444}.services-strip .button{flex-shrink:0}.pcga-search-mode .home-services{display:none!important}
/* Portada: dos anuncios con igual anchura y botones alineados. */
.home-announcements{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:24px;margin-bottom:24px;align-items:stretch}
.home-announcements>.home-acquisition,.home-announcements>.home-services{margin:0;min-width:0;display:flex;flex-direction:column;align-items:flex-start;justify-content:space-between;gap:14px;padding:24px;border-radius:24px}
.home-announcements>.home-acquisition{border:1px solid #111}
.home-announcements>.home-services{border:1px solid var(--bd)}
.home-announcements .eyebrow{margin:0 0 10px}
.home-announcements .home-services .eyebrow{color:var(--g)}
.home-announcements h2{font-size:clamp(20px,2.1vw,25px);line-height:1.15;margin:0 0 8px;overflow-wrap:anywhere}
.home-announcements .button{margin-top:auto;width:min(100%,220px);max-width:100%;white-space:normal;text-align:center}
.pcga-search-mode .home-announcements{display:none}
@media(max-width:800px){.home-announcements{grid-template-columns:minmax(0,1fr);margin-top:18px;margin-bottom:18px;gap:12px}.home-announcements>.home-acquisition,.home-announcements>.home-services{padding:18px}.home-announcements .button{width:100%}}

.services-hero{background:linear-gradient(180deg,#fff,var(--soft));border-bottom:1px solid var(--bd)}.services-hero-grid{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,.65fr);align-items:center;gap:48px;padding-top:22px;padding-bottom:38px}.services-hero-copy{min-width:0}.services-hero h1{max-width:760px;line-height:1.04}.services-hero .breadcrumbs{padding-top:0}.services-hero .lead{max-width:670px}.services-hero-actions{margin-top:23px}.services-hero-photo{margin:0;min-width:0;width:100%;max-width:380px;justify-self:center}.services-hero-photo img{width:100%;height:auto;display:block;border-radius:18px;border:1px solid var(--bd);object-fit:contain}.services-context{padding:10px 13px;border-left:3px solid #111;background:#fff;border-radius:0 9px 9px 0}.services-context[hidden]{display:none}
.services-section{padding-top:34px;padding-bottom:34px}.services-section h2{margin-bottom:17px}.services-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.services-offer{border:1px solid var(--bd);border-radius:16px;background:#fff;padding:22px}.services-offer h3{margin:0 0 10px;font-size:20px}.services-offer p{margin:0;color:#444}.services-soft{background:var(--soft);border-block:1px solid var(--bd)}.services-process{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}.services-process p{margin-top:0}.services-boundary{border:1px solid var(--bd);border-radius:16px;background:#fff;padding:20px}.services-boundary h3{margin:0 0 10px}.services-boundary p:last-child{margin-bottom:0}.services-contact{border:1px solid var(--bd);border-radius:20px;background:#fff;padding:24px;display:grid;grid-template-columns:1fr 1fr;gap:30px}.services-contact p{color:#444}.services-channels{display:grid;gap:14px;min-width:0}.services-channels>div+div{border-top:1px solid var(--bd);padding-top:12px}.services-channels h3{margin:0 0 10px;font-size:17px}.services-note{font-size:13px;overflow-wrap:anywhere;margin:7px 0 0}.services-page #contactar{scroll-margin-top:145px}.piece-services-card{border:1px solid var(--bd);background:#fff;border-radius:18px;padding:18px}.piece-services-card h2{font-size:20px;margin:0 0 8px}.piece-services-card p{color:#444;margin:0 0 15px}.piece-services-card .button{width:100%;text-align:center;justify-content:center;white-space:normal}
@media(max-width:850px){.services-hero-grid{grid-template-columns:1fr;gap:22px}.services-hero-photo{max-width:360px}.services-process,.services-contact{grid-template-columns:1fr;gap:18px}.services-hero-grid{padding-bottom:26px}}
@media(max-width:600px){.services-strip{align-items:flex-start;flex-direction:column;gap:13px;padding:16px}.services-strip .button{width:100%}.services-grid{grid-template-columns:1fr}.services-section{padding-top:25px;padding-bottom:25px}.services-offer,.services-contact{padding:17px}.services-hero-actions .button{width:100%;text-align:center;justify-content:center}.services-channels .button{max-width:100%;white-space:normal}}
"""

CSS += r"""
/* Captación de consultas en servicios: jerarquía, formulario local y pruebas documentales. */
.services-page{background:#fff}
.services-page .services-hero-grid{grid-template-columns:minmax(0,1.5fr) minmax(0,.5fr);gap:44px;padding-top:22px;padding-bottom:30px}
.services-page .services-hero-photo{max-width:205px}
.services-page .services-hero h1{font-size:clamp(34px,4.4vw,51px);line-height:1.08;margin:10px 0 14px}
.services-page .services-hero-copy>p:not(.lead):not(.services-note):not(.services-context){max-width:650px;color:#444}
.services-page .services-hero-copy>.services-note{margin-top:12px;color:#555}
.services-page .services-hero-actions{margin-top:20px}
.services-page .services-grid{gap:14px}
.services-page .services-offer{display:flex;flex-direction:column;align-items:flex-start;gap:12px;background:#fff}
.services-page .services-offer h3{margin:0}
.services-page .services-offer p{margin:0;flex:1}
.services-choice,.services-proof a,.services-all-docs a{font-size:14px;font-weight:800;text-underline-offset:3px;overflow-wrap:anywhere}
.services-choice span,.services-proof a span{display:inline-block;margin-left:4px}
.services-page #contactar,.services-page #experiencia{scroll-margin-top:135px}
.services-page .services-contact{grid-template-columns:minmax(0,1.45fr) minmax(0,.65fr);padding:clamp(18px,3vw,34px);gap:clamp(20px,4vw,42px);align-items:start}
.services-contact-main{min-width:0}
.services-contact-main>p{margin:0 0 18px;max-width:650px}
.services-contact .services-channels{align-content:start;padding-left:23px;border-left:1px solid var(--bd)}
.services-contact .services-channels h3{font-size:17px}
.services-contact .services-channels p{margin:6px 0 12px}
.services-contact .services-channels .services-boundary{background:var(--soft);border:0;padding:16px;border-radius:12px}
.services-contact .services-channels .services-boundary p{font-size:14px;margin:0}
.services-request-form{display:grid;gap:15px;min-width:0}
.services-request-form[hidden],.services-draft[hidden]{display:none!important}
.services-form-field{display:flex;flex-direction:column;gap:5px;min-width:0}
.services-form-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}
.services-form-field label,.services-draft-label{font-size:14px;font-weight:750}
.services-form-field label span{font-size:12px;font-weight:400;color:#666}
.services-request-form :is(input,select,textarea){width:100%;min-width:0;min-height:44px;font:inherit;font-size:15px;border:1px solid #c9c9c9;border-radius:9px;padding:10px 12px;color:#111;background:#fff}
.services-request-form textarea{resize:vertical;min-height:110px}
.services-request-form :is(input,select,textarea):focus-visible,.services-page :is(a,button):focus-visible{outline:2px solid #111;outline-offset:3px}
.services-request-form .services-note{margin:0;font-size:13px;color:#555}
.services-request-form>button{justify-self:start;white-space:normal;text-align:center;min-height:44px}
.services-page button.button{font:inherit;font-weight:800;cursor:pointer}
.services-draft{padding:16px;border:1px solid var(--bd);background:#f8f7f4;border-radius:12px;min-width:0;scroll-margin-top:135px}
.services-draft h3{margin:0 0 8px}
.services-draft p:not(.services-note){margin:0 0 12px;font-size:14px}
.services-draft textarea{margin:5px 0 10px;display:block;font-size:14px}
.services-draft .services-note:not(:empty){margin-top:9px}
.services-section-intro{max-width:760px;margin:-6px 0 16px;color:#444}
.services-proof-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.services-proof{border:1px solid var(--bd);border-radius:14px;padding:19px;display:flex;flex-direction:column;align-items:flex-start;gap:10px;min-width:0}
.services-proof h3{font-size:19px;margin:0;overflow-wrap:anywhere}
.services-proof p{color:#444;margin:0;flex:1}
.services-all-docs{margin:16px 0 24px}
.services-commitment{background:var(--soft);padding:18px 20px}
.services-commitment p{font-size:14px;margin:0;color:#444}
.services-bottom-cta{margin-top:20px}
@media(max-width:850px){.services-page .services-hero-grid{grid-template-columns:minmax(0,1fr) 145px;gap:20px}.services-page .services-contact{grid-template-columns:1fr;gap:22px}.services-contact .services-channels{border-left:0;border-top:1px solid var(--bd);padding:20px 0 0}.services-proof-grid{grid-template-columns:1fr}}
@media(max-width:600px){.services-page .services-hero-grid{grid-template-columns:1fr;gap:16px;padding-bottom:20px}.services-page .services-hero-photo{max-width:105px;justify-self:start}.services-page .services-hero h1{font-size:clamp(30px,8vw,42px)}.services-page .services-hero-actions .button{width:100%}.services-form-row{grid-template-columns:1fr}.services-request-form>button,.services-draft .button,.services-bottom-cta .button{width:100%;text-align:center;justify-content:center;white-space:normal}.services-page #contactar,.services-page #experiencia,.services-draft{scroll-margin-top:110px}.services-page .services-contact{padding:17px}.services-page .services-proof{padding:16px}}
"""

CSS += r"""
/* Fichas documentales: estilos exclusivos de .piece-detail. */
.piece-detail .piece-heading{position:static;padding:0 0 16px;min-width:0}
.piece-heading h1{font-size:clamp(28px,4vw,48px);line-height:1.09;margin:0;overflow-wrap:anywhere}
.piece-heading .eyebrow{margin-bottom:6px}
.piece-detail .piece-section-nav{display:flex;gap:4px 16px;align-items:center;flex-wrap:wrap;padding:10px 0;margin:0 0 18px;border-block:1px solid var(--bd);font-size:14px}
.piece-section-nav a{text-decoration:none;font-weight:700;color:#444;padding:3px 0}
.piece-section-nav a:hover,.piece-section-nav a:focus-visible{text-decoration:underline;color:#111}
.piece-detail [id]{scroll-margin-top:155px}
.piece-detail .piece-overview{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);align-items:stretch;gap:20px}
.piece-detail .piece-overview>.content-card,.piece-detail .piece-overview>.media-card{margin:0;min-width:0}
.piece-detail .piece-gallery{padding:16px}
.piece-gallery-heading{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin-bottom:12px}
.piece-gallery-heading h2{margin:0;font-size:21px}
.piece-gallery-heading .count{white-space:nowrap}
.piece-detail .hero-img{width:100%;height:auto;aspect-ratio:4/3;max-height:520px;object-fit:contain;background:#f3f3f1;border-radius:12px}
.piece-image-open{display:block;position:relative;text-decoration:none;touch-action:pan-y pinch-zoom}
.piece-expand{position:absolute;bottom:10px;right:10px;font-size:12px;font-weight:700;background:rgba(255,255,255,.96);color:#111;border:1px solid var(--bd);border-radius:8px;padding:7px 10px}
.piece-gallery-thumbs{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(85px,calc((100% - 24px)/3));gap:12px;overflow-x:auto;padding:12px 3px 8px;scroll-snap-type:x proximity}
.piece-gallery-thumbs .gallery-item{scroll-snap-align:start}
.piece-gallery-thumbs .gallery-link{border:2px solid transparent;border-radius:12px;padding:2px}
.piece-gallery-thumbs .gallery-link[aria-current="true"]{border-color:#111}
.piece-gallery-thumbs .gallery-link:focus-visible,.piece-image-open:focus-visible{outline:2px solid #111;outline-offset:3px}
.piece-gallery-thumbs .gallery-item figcaption{text-align:center;font-variant-numeric:tabular-nums;margin:3px 0 0}
.piece-gallery-thumbs .gallery-item img{border-radius:8px;width:100%;height:auto;aspect-ratio:4/3;object-fit:contain}
.piece-gallery-pending{color:var(--g);font-size:13px;margin:12px 0 0}
@media(min-width:901px){
 /* Las dos tarjetas comparten altura natural; las miniaturas van debajo de la imagen. */
 .piece-detail .piece-gallery,.piece-detail .piece-facts{padding:20px}
 .piece-detail .piece-gallery .hero-img{max-height:410px}
 .piece-detail .piece-gallery-thumbs{grid-auto-columns:clamp(92px,10vw,130px);justify-content:safe center;gap:12px}
}
.piece-detail .piece-facts{padding:20px}
.piece-facts h2{font-size:21px;margin:0}
.piece-facts .kv{grid-template-columns:minmax(95px,.7fr) minmax(0,1.5fr);margin:14px 0 0;padding-top:8px;gap:0;align-items:baseline;font-size:14px}
.piece-facts .kv dt,.piece-facts .kv dd{padding:7px 0;min-width:0;overflow-wrap:anywhere;border-bottom:1px solid #eee}
.piece-facts .kv dt{padding-right:10px}
.piece-facts .kv .tag{font-size:12px;max-width:100%;overflow-wrap:anywhere}
.piece-detail .piece-description .lead{max-width:none;margin-bottom:0;font-size:17px}
.piece-detail .content-card>ul:last-child{margin-bottom:0}
.piece-detail>.game-intro-card{margin-top:22px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,400px);gap:24px;align-items:center}
.piece-intro-info{min-width:0}
.piece-intro-info p{max-width:500px;margin-bottom:12px}
.piece-video-link{font-size:14px;font-weight:700;color:inherit;text-underline-offset:3px}
.piece-detail>.game-intro-card video{max-width:400px;margin:0;min-width:0}
@media(max-width:700px){
 .piece-detail>.game-intro-card{grid-template-columns:minmax(0,1fr);gap:12px;padding:16px}
 .piece-detail>.game-intro-card video{max-width:100%;margin:0}
}
.piece-secondary-actions{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:28px;align-items:stretch}
.piece-secondary-actions>section{margin:0;min-width:0;display:flex;flex-direction:column;justify-content:space-between}
.piece-footer-actions{margin-top:18px}
.piece-lightbox{width:min(96vw,1100px);max-width:96vw;max-height:94dvh;padding:14px;border:0;border-radius:16px;background:#111;color:#fff;overflow:auto}
.piece-lightbox::backdrop{background:rgba(0,0,0,.82)}
.piece-lightbox-bar{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:10px}
.piece-lightbox-bar button,.piece-lightbox-nav button{background:#fff;color:#111;border:0;border-radius:8px;font:inherit;font-weight:700;padding:8px 14px;cursor:pointer}
.piece-lightbox img{display:block;width:100%;height:auto;max-height:72dvh;object-fit:contain;background:#202020;touch-action:pan-y pinch-zoom}
.piece-lightbox-nav{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:10px;flex-wrap:wrap}
.piece-lightbox-nav a{color:#fff;font-size:13px}
.piece-lightbox button:disabled{opacity:.45;cursor:default}
@media(max-width:900px){
 .piece-detail .piece-overview,.piece-secondary-actions{grid-template-columns:minmax(0,1fr)}
 .piece-detail .piece-section-nav{flex-wrap:nowrap;overflow-x:auto;white-space:nowrap;gap:16px;margin-bottom:14px;padding-block:8px}
 .piece-detail .piece-section-nav a{flex:none}
 .piece-detail .piece-heading{padding-bottom:10px}
 .piece-detail [id]{scroll-margin-top:145px}
 .piece-detail .piece-gallery{padding:12px}
 .piece-detail .piece-facts{padding:16px}
}
@media(min-width:481px) and (max-width:900px){
 .piece-detail .piece-gallery-thumbs{grid-auto-columns:130px;justify-content:safe center}
}
@media(max-width:480px){
 .piece-detail .breadcrumbs{padding-block:12px}
 .piece-detail .piece-gallery-heading h2{font-size:18px}
 .piece-detail .piece-facts .kv{grid-template-columns:minmax(116px,.7fr) minmax(0,1.5fr)}
 .piece-detail .piece-gallery-thumbs{grid-auto-columns:calc((100% - 20px)/3);gap:10px}
 .piece-lightbox{padding:10px}
 .piece-lightbox-nav button{padding:8px 10px}
}
"""

PIECE_GALLERY_JS = r"""
/* Mejora progresiva: sin JS todos los enlaces conservan su fotografía original. */
(function(){
  'use strict';
  const gallery=document.querySelector('.piece-detail .piece-gallery');
  if(!gallery)return;
  const hero=gallery.querySelector('.hero-img');
  const open=gallery.querySelector('[data-gallery-open]');
  const caption=gallery.querySelector('[data-gallery-caption]');
  const thumbs=Array.from(gallery.querySelectorAll('[data-gallery-thumb]'));
  if(!open||!thumbs.length)return;
  const originalCaption=caption.textContent;
  const originalAlt=hero.alt;
  let index=0;
  let trigger=null;
  const dialog=document.createElement('dialog');
  if(typeof dialog.showModal!=='function')return;
  dialog.className='piece-lightbox';
  dialog.setAttribute('aria-label','Fotografía documental ampliada');
  dialog.innerHTML='<div class="piece-lightbox-bar"><strong aria-live="polite" data-count></strong><button type="button" data-close autofocus>Cerrar ×</button></div><img alt=""><div class="piece-lightbox-nav"><button type="button" data-prev>‹ Anterior</button><a target="_blank" rel="noopener">Abrir original ↗</a><button type="button" data-next>Siguiente ›</button></div>';
  document.body.appendChild(dialog);
  const expanded=dialog.querySelector('img');
  const original=dialog.querySelector('a');
  const prev=dialog.querySelector('[data-prev]');
  const next=dialog.querySelector('[data-next]');
  const count=dialog.querySelector('[data-count]');
  const close=dialog.querySelector('[data-close]');
  function select(i,scroll){
    if(i<0||i>=thumbs.length)return;
    const thumb=thumbs[i];
    index=i;
    const img=thumb.querySelector('img');
    // La ruta de cada foto ya está inventariada por el generador.
    hero.onerror=null;
    hero.classList.remove('missing');
    hero.src=thumb.href;
    hero.alt=i===0?originalAlt:img.alt;
    open.href=thumb.href;
    caption.textContent=i===0?originalCaption:thumb.getAttribute('aria-label');
    thumbs.forEach((a,n)=>{if(n===i)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');});
    if(scroll){
      const strip=thumb.parentElement.parentElement;
      const item=thumb.parentElement.getBoundingClientRect(), viewport=strip.getBoundingClientRect();
      if(item.left<viewport.left)strip.scrollLeft+=item.left-viewport.left;
      else if(item.right>viewport.right)strip.scrollLeft+=item.right-viewport.right;
      if(item.top<viewport.top)strip.scrollTop+=item.top-viewport.top;
      else if(item.bottom>viewport.bottom)strip.scrollTop+=item.bottom-viewport.bottom;
    }
    if(dialog.open)render();
  }
  function render(){
    expanded.src=thumbs[index].href;
    expanded.alt=thumbs[index].querySelector('img').alt;
    original.href=thumbs[index].href;
    count.textContent='Fotografía '+(index+1)+' de '+thumbs.length;
    prev.disabled=index===0;
    next.disabled=index===thumbs.length-1;
  }
  function plainClick(e){return e.button===0&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey;}
  thumbs.forEach((a,i)=>a.addEventListener('click',e=>{
    if(!plainClick(e))return;
    if(a.querySelector('img').complete&&!a.querySelector('img').naturalWidth)return;
    e.preventDefault();select(i,false);
  }));
  open.addEventListener('click',e=>{
    if(!plainClick(e)||hero.classList.contains('missing'))return;
    e.preventDefault();trigger=open;dialog.showModal();render();close.focus();
  });
  close.addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
  dialog.addEventListener('close',()=>{if(trigger)trigger.focus();});
  prev.addEventListener('click',()=>select(index-1,true));
  next.addEventListener('click',()=>select(index+1,true));
  dialog.addEventListener('keydown',e=>{
    if(e.key==='ArrowLeft'){e.preventDefault();select(index-1,true);}
    if(e.key==='ArrowRight'){e.preventDefault();select(index+1,true);}
  });
  let touch=null;
  function swipe(el){
    el.addEventListener('touchstart',e=>{const t=e.changedTouches[0];touch={x:t.clientX,y:t.clientY};},{passive:true});
    el.addEventListener('touchend',e=>{
      if(!touch)return;
      const t=e.changedTouches[0], dx=t.clientX-touch.x,dy=t.clientY-touch.y;
      touch=null;
      if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.5)select(index+(dx<0?1:-1),true);
    },{passive:true});
  }
  swipe(expanded);
  swipe(hero);
})();
"""

if __name__ == "__main__":
    raise SystemExit(main())
