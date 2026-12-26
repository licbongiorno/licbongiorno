#!/usr/bin/env python3
"""Generador del sitio del Lic. Nicolás Raúl Bongiorno.

Uso:
    python3 build.py               # genera public/ (solo artículos publicados)
    python3 build.py --borradores  # incluye artículos en borrador (con noindex) para revisarlos

Sin dependencias externas: solo la biblioteca estándar de Python 3.12+.

Estructura:
    sitio.json              configuración central (WhatsApp, dirección, dominio, redes, GA4...)
    contenido/paginas/*.html  cuerpo de cada página, con metadatos en un comentario inicial <!--{ json }-->
    contenido/blog/*.md       artículos (cabecera clave: valor + Markdown sencillo)
    contenido/*.json          datos reutilizables (motivos, preguntas frecuentes, reseñas)
    assets/                   CSS, JS, tipografías e imágenes (se copian tal cual)
    public/                   SALIDA. Es la carpeta que se publica. No editar a mano.
"""
import base64
import hashlib
import html
import json
import urllib.parse
import math
import re
import shutil
import sys
import unicodedata
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SALIDA = RAIZ / "public"
CONTENIDO = RAIZ / "contenido"
BORRADORES = "--borradores" in sys.argv

C = json.loads((RAIZ / "sitio.json").read_text(encoding="utf-8"))
URL = C["url"].rstrip("/")
D = C["direccion"]
R = C["redes"]
NOMBRE_COMPLETO = f'{C["prefijo"]} {C["nombre"]}'
WA_BASE = f'https://wa.me/{C["whatsapp_numero"]}'
HOY = C.get("fecha_actualizacion") or date.today().isoformat()


def _fechas_git():
    """Última fecha de commit de cada archivo de contenido/ (una sola llamada a git)."""
    import subprocess
    try:
        out = subprocess.run(["git", "log", "--format=@%cs", "--name-only", "--", "contenido"],
                             cwd=RAIZ, capture_output=True, text=True, timeout=120).stdout
    except Exception:
        return {}
    d, cur = {}, None
    for l in out.splitlines():
        if l.startswith("@"):
            cur = l[1:]
        elif l.strip() and l not in d:
            d[l] = cur
    return d


FECHAS_GIT = _fechas_git()
MESES_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
            "septiembre", "octubre", "noviembre", "diciembre"]


def fecha_git(f):
    return FECHAS_GIT.get(str(Path(f).resolve().relative_to(RAIZ)), HOY)


def fecha_larga(iso):
    a, m, d = iso.split("-")
    return f"{int(d)} de {MESES_ES[int(m) - 1]} de {a}"

REGLAS_ESPECULACION = json.dumps({"prerender": [{"source": "document", "where": {"and": [
    {"href_matches": "/*"}, {"not": {"href_matches": "/assets/*"}}, {"not": {"selector_matches": "[target=_blank]"}}]},
    "eagerness": "moderate"}]}, separators=(",", ":"))

# Script en línea mínimo: marca que hay JS antes del primer pintado (evita parpadeos).
JS_INLINE = ('var d=document.documentElement;d.classList.add("js");'
             'try{var t=localStorage.getItem("nb-tema");if(t==="oscuro"||t==="claro")d.setAttribute("data-tema",t)}catch(e){}'
             'try{if(sessionStorage.getItem("nb-logo"))d.classList.add("logo-visto");else sessionStorage.setItem("nb-logo","1")}catch(e){}'
             'try{if(location.pathname==="/"&&!sessionStorage.getItem("nb-telon")&&!matchMedia("(prefers-reduced-motion: reduce)").matches){d.classList.add("telon");sessionStorage.setItem("nb-telon","1")}}catch(e){}')
JS_INLINE_HASH = base64.b64encode(hashlib.sha256(JS_INLINE.encode()).digest()).decode()


def esc(t):
    return html.escape(str(t), quote=True)


def wa(mensaje=None, ubicacion="otro"):
    from urllib.parse import quote
    return f'{WA_BASE}?text={quote(mensaje or C["whatsapp_mensaje"])}'


# --------------------------------------------------------------------------- íconos
ICON = {
    "flecha": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "flecha-izq": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>',
    "externo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>',
    "chevron": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><use href="#i-wa"/></svg>',
    "whatsapp_simbolo": '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="i-wa" viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></symbol></svg>',
    "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.94 5a1.94 1.94 0 1 1-3.88 0 1.94 1.94 0 0 1 3.88 0zM3.3 8.6h3.4V20H3.3zM9 8.6h3.26v1.56h.05c.45-.86 1.56-1.76 3.22-1.76 3.44 0 4.07 2.26 4.07 5.2V20h-3.4v-5.6c0-1.34-.02-3.06-1.86-3.06-1.87 0-2.15 1.46-2.15 2.96V20H9z"/></svg>',
    "doctoralia": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.5 14.6 9l5.9.6-4.4 4 1.3 5.9L12 16.4l-5.4 3.1 1.3-5.9-4.4-4L9.4 9z"/></svg>',
    "mapa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "pantalla": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M8.5 20h7M12 16.5V20"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/></svg>',
    "estrella": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.6l2.5 5.2 5.7.8-4.1 4 1 5.6L12 16.5l-5.1 2.7 1-5.6-4.1-4 5.7-.8z"/></svg>',
    "calendario": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/><path d="M8 13.5h2M14 13.5h2M8 16.5h2"/></svg>',
    "birrete": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 9 12 4.5 21.5 9 12 13.5z"/><path d="M6.5 11v4.2c0 1.5 2.5 2.8 5.5 2.8s5.5-1.3 5.5-2.8V11"/><path d="M21.5 9v5"/></svg>',
    "credencial": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><circle cx="8.5" cy="11" r="2"/><path d="M5.8 16c.6-1.4 1.6-2 2.7-2s2.1.6 2.7 2M14 10h4M14 13.5h3"/></svg>',
    "telefono": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3.5h3l1.5 4-2 1.3a11 11 0 0 0 5.7 5.7l1.3-2 4 1.5v3a2 2 0 0 1-2 2A16.5 16.5 0 0 1 3 5.5a2 2 0 0 1 2-2z"/></svg>',
    "globo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.5 3.5 5.3 3.5 8.5s-1.1 6-3.5 8.5c-2.4-2.5-3.5-5.3-3.5-8.5s1.1-6 3.5-8.5z"/></svg>',
    "palabra": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5h16v10H9.5L5.5 19v-3.5H4z"/><path d="M8 10.5h8"/></svg>',
    "espiral": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 12c0-1 1.5-1.5 2-.5s-.5 2.5-2 2.5-3-1.5-3-3.5 2-4 4.5-4S18 8.5 18 12s-3 6-6 6-7-2.5-7-7 3.5-8 7-8"/></svg>',
    "marco": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 19V9a7 7 0 0 1 14 0v10z"/><path d="M3.5 19h17"/></svg>',
    "arriba": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 18V6M6.5 11.5 12 6l5.5 5.5"/></svg>',
    "comillas": '<svg viewBox="0 0 40 32" fill="currentColor" aria-hidden="true"><path d="M0 32V19.6C0 8.9 5.4 2.4 16.2 0l1.7 3.9C11.7 5.8 8.6 9.6 8.4 15.3H16V32zm22.1 0V19.6C22.1 8.9 27.5 2.4 38.3 0L40 3.9c-6.2 1.9-9.3 5.7-9.5 11.4h7.6V32z"/></svg>',
}

# Símbolo de marca: un círculo abierto (ensō: proceso, no clausura) que aloja una semilla (lo que te habita).
SIMBOLO = ('<svg class="marca__simbolo" viewBox="0 0 512 512" aria-hidden="true">'
           '<path d="M117.4 394.6A196 196 0 1 1 394.6 394.6" fill="none" stroke="currentColor" stroke-width="46" stroke-linecap="round"/><path d="M236.5 304.2A52 52 0 1 1 275.5 304.2" fill="none" stroke="#B49A6E" stroke-width="10" stroke-linecap="round"/><line x1="256.0" y1="204.0" x2="256.0" y2="176.0" stroke="#B49A6E" stroke-width="10" stroke-linecap="round"/><path d="M286.0 181.8A80 80 0 1 1 226.0 181.8" fill="none" stroke="#B49A6E" stroke-width="10" stroke-linecap="round"/><line x1="256.0" y1="336.0" x2="256.0" y2="364.0" stroke="#B49A6E" stroke-width="10" stroke-linecap="round"/><path d="M215.5 356.1A108 108 0 1 1 296.5 356.1" fill="none" stroke="#B49A6E" stroke-width="10" stroke-linecap="round"/><line x1="256.0" y1="148.0" x2="256.0" y2="120.0" stroke="#B49A6E" stroke-width="10" stroke-linecap="round"/><path d="M306.9 129.9A136 136 0 1 1 205.1 129.9" fill="none" stroke="#B49A6E" stroke-width="10" stroke-linecap="round"/><line x1="256.0" y1="392.0" x2="256.0" y2="420.0" stroke="#B49A6E" stroke-width="10" stroke-linecap="round"/><path d="M194.6 408.1A164 164 0 1 1 317.4 408.1" fill="none" stroke="#B49A6E" stroke-width="10" stroke-linecap="round"/><circle cx="256.0" cy="232.0" r="19" fill="#B49A6E"/><circle cx="280.0" cy="256.0" r="19" fill="#B49A6E"/><circle cx="256.0" cy="280.0" r="19" fill="#B49A6E"/><circle cx="232.0" cy="256.0" r="19" fill="#B49A6E"/><circle cx="256" cy="256" r="12" fill="#B49A6E"/><path d="M256 270 L256 326" stroke="#B49A6E" stroke-width="9" stroke-linecap="round"/></svg>')



def _simbolo_telon():
    """El símbolo de marca preparado para dibujarse por partes en el telón de entrada del inicio."""
    svg, n = SIMBOLO.replace('class="marca__simbolo"', 'class="telon__svg"'), [0]

    def trazo(m):
        n[0] += 1
        return f'<{m.group(1)} class="telon__trazo" pathLength="1" style="--i:{n[0]}" '

    def semilla(m):
        n[0] += 1
        return f'<circle class="telon__semilla" style="--i:{n[0]}" '
    svg = re.sub(r"<(path|line) ", trazo, svg)
    return re.sub(r"<circle ", semilla, svg)


# Lo que trae a alguien a consulta: flota en el telón y se acerca al centro, donde es escuchado.
TELON_VOCES = ["la ansiedad", "un duelo", "un sueño que vuelve", "lo que se repite", "una pregunta que no se va",
               "el enojo", "la pareja", "lo que callás", "una crisis", "el miedo", "un cambio de etapa", "el cansancio"]


def telon_html():
    """Telón de entrada del inicio: lo que nos habita se acerca, es escuchado, toma forma y abre un umbral."""
    import math
    voces = []
    for i, v in enumerate(TELON_VOCES):
        ang = -90 + i * (360 / len(TELON_VOCES)) + (11 if i % 2 else -7)
        r = 1 if i % 2 else .82
        x, y = math.cos(math.radians(ang)) * 38 * r, math.sin(math.radians(ang)) * 34 * r
        voces.append(f'<span class="telon__voz" style="--x:{x:.1f};--y:{y:.1f};--i:{i}">{v}</span>')
    return ('<div class="telon-capa">'
            '<div class="telon__escena" aria-hidden="true">'
            '<div class="telon__ondas"><i></i><i></i><i></i></div>'
            f'<div class="telon__voces">{"".join(voces)}</div>'
            f'<div class="telon__centro">{_simbolo_telon()}'
            '<p class="telon__frase"><span>Lo que</span> <em>te habita</em></p>'
            '<p class="telon__firma"><span>Lic. Nicolás Raúl Bongiorno, psicólogo clínico</span>'
            '<span>Psicoterapia para adolescentes y adultos, en Alta Gracia y online</span></p></div>'
            '<div class="telon__anillo"></div><div class="telon__avance"></div></div>'
            '<button class="telon__saltar" type="button">Saltar introducción</button></div>')


FORMAS = [  # formas orgánicas para las tarjetas (piedra, onda, hoja, círculo abierto)
    '<svg class="motivo__forma" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M8 25c0-8 6.5-13 13.5-13S33 16.5 33 23.5 27 32 19.5 32 8 31 8 25z"/></svg>',
    '<svg class="motivo__forma" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><ellipse cx="20" cy="22" rx="16" ry="5"/><ellipse cx="20" cy="22" rx="9" ry="2.6"/><circle cx="20" cy="12" r="3"/></svg>',
    '<svg class="motivo__forma" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" aria-hidden="true"><path d="M8 32C9 17 18 8 33 7c-1 15-10 24-25 25z"/><path d="M8 32 24 16"/></svg>',
    '<svg class="motivo__forma" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" aria-hidden="true"><path d="M33 14A15 15 0 1 0 34 25"/><circle cx="22" cy="21" r="3" fill="currentColor" stroke="none"/></svg>',
]

DECO_ENSO = ('<svg viewBox="0 0 200 200" fill="none" stroke="currentColor" aria-hidden="true">'
             '<path class="trazo" pathLength="1" d="M172 70A80 80 0 1 0 178 118" stroke-width="10" stroke-linecap="round"/>'
             '<path class="trazo trazo--2" pathLength="1" d="M160 52A82 82 0 0 0 40 50" stroke-width="3" stroke-linecap="round" opacity=".6"/>'
             '<circle class="semilla" cx="112" cy="110" r="16" fill="currentColor" stroke="none" opacity=".7"/></svg>')

ARTE_HERO = '''<svg class="umbral__arte" viewBox="0 0 400 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="g-cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3EEE4"/><stop offset=".62" stop-color="#E4E8D9"/><stop offset="1" stop-color="#D3DBC3"/></linearGradient>
    <linearGradient id="g-agua" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9C4A3"/><stop offset="1" stop-color="#8F9F76"/></linearGradient>
    <radialGradient id="g-luz" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FBE3C8"/><stop offset="1" stop-color="#FBE3C8" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="400" height="500" fill="url(#g-cielo)"/>
  <circle cx="200" cy="168" r="150" fill="url(#g-luz)"/>
  <circle cx="200" cy="168" r="62" fill="#F7D3AE" opacity=".75"/>
  <path d="M328 120A132 132 0 1 0 336 212" fill="none" stroke="#4A5A3C" stroke-width="3" stroke-linecap="round" opacity=".55"/>
  <path d="M312 92A136 136 0 0 0 98 80" fill="none" stroke="#4A5A3C" stroke-width="1.2" stroke-linecap="round" opacity=".35"/>
  <g class="flota">
    <path d="M400 30C350 50 316 82 296 126" fill="none" stroke="#4A5A3C" stroke-width="1.6" stroke-linecap="round"/>
    <path d="M352 50c-2-16 8-28 22-30-1 15-9 26-22 30z" fill="#7F8F66"/>
    <path d="M330 70c-12-10-12-26-3-36 9 11 10 25 3 36z" fill="#A3B18A"/>
    <path d="M318 92c2-15 14-24 28-23-4 14-14 22-28 23z" fill="#6E7E57"/>
    <path d="M304 112c-11-9-13-24-5-34 9 9 11 23 5 34z" fill="#A3B18A"/>
  </g>
  <rect y="352" width="400" height="148" fill="url(#g-agua)"/>
  <path d="M0 352h400" stroke="#F6F1EB" stroke-width="1" opacity=".6"/>
  <g fill="none" stroke="#F6F1EB" stroke-width="1.3">
    <ellipse class="onda" cx="200" cy="404" rx="150" ry="26"/>
    <ellipse class="onda onda--2" cx="200" cy="404" rx="150" ry="26"/>
    <ellipse class="onda onda--3" cx="200" cy="404" rx="150" ry="26"/>
  </g>
  <g opacity=".28" transform="translate(0 708) scale(1 -1)">
    <path d="M128 356c2-22 34-34 74-34s72 10 72 32c0 6-3 10-6 12H134c-4-2-6-6-6-10z" fill="#4D493F"/>
  </g>
  <path d="M128 356c2-22 34-34 74-34s72 10 72 32c0 6-3 10-6 12H134c-4-2-6-6-6-10z" fill="#77736A"/>
  <path d="M150 322c0-16 24-28 54-28s50 10 50 26c0 9-20 12-52 12s-52-2-52-10z" fill="#ABA394"/>
  <path d="M172 292c0-13 14-22 32-22 17 0 30 8 30 19 0 8-12 10-30 10-19 0-32-1-32-7z" fill="#D9C6AE"/>
  <path d="M184 266c0-11 9-18 21-18 11 0 19 6 19 15 0 6-8 8-19 8-12 0-21-1-21-5z" fill="#E9965A"/>
  <path d="M192 256c3-3 8-4 13-4" stroke="#F9D9BD" stroke-width="2" stroke-linecap="round" fill="none" opacity=".8"/>
</svg>'''


def orbitas_svg():
    """Diagrama de la perspectiva integrativa: psicología analítica al centro, base y marcos en diálogo, y recursos alrededor."""
    cx = cy = 300
    anillo1 = [("Psicoanálisis", -90), ("Terapia sistémica", 0), ("Gestalt", 90), ("Cognitivo-conductual", 180)]
    anillo2 = [("Humanista", -45), ("Logoterapia", 15), ("Mindfulness", 60), ("ACT · DBT", 120), ("Transpersonal", 140), ("Psicología positiva", 222), ("Contextuales", 255)]
    partes = ['<svg viewBox="0 0 600 600" role="img" aria-labelledby="orb-t orb-d">',
              '<title id="orb-t">Perspectiva integrativa</title>',
              '<desc id="orb-d">En el centro, la psicología analítica de C. G. Jung como eje clínico. '
              'Alrededor, la base psicoanalítica y los marcos con los que dialogo: terapia sistémica, Gestalt y cognitivo-conductual. '
              'En el anillo exterior, recursos y lecturas: humanista, logoterapia, mindfulness, ACT y DBT, transpersonal, psicología positiva y terapias contextuales.</desc>',
              f'<circle class="orbita orbita--punteada" cx="{cx}" cy="{cy}" r="262"/>',
              f'<circle class="orbita orbita--trazo" pathLength="1" cx="{cx}" cy="{cy}" r="172"/>',
              f'<circle cx="{cx}" cy="{cy}" r="96" fill="#DDE3D2"/>',
              f'<circle class="orbita-centro" pathLength="1" cx="{cx}" cy="{cy}" r="96" fill="none" stroke="#4A5A3C" stroke-width="1.2"/>',
              f'<text class="centro-titulo" x="{cx}" y="{cy - 12}" text-anchor="middle">Psicología</text>',
              f'<text class="centro-titulo" x="{cx}" y="{cy + 18}" text-anchor="middle">analítica</text>',
              f'<text class="centro-sub" x="{cx}" y="{cy + 44}" text-anchor="middle">C. G. JUNG · EJE</text>',
              f'<g class="giro"><circle cx="{cx + 172}" cy="{cy}" r="4" fill="#F4A261"/><circle cx="{cx - 172}" cy="{cy}" r="3" fill="#A3B18A"/></g>',
              f'<g class="giro giro--inverso"><circle cx="{cx}" cy="{cy - 262}" r="3.5" fill="#A3B18A"/><circle cx="{cx}" cy="{cy + 262}" r="2.5" fill="#F4A261"/></g>']
    for texto, ang in anillo1:
        a = math.radians(ang)
        x, y = cx + 172 * math.cos(a), cy + 172 * math.sin(a)
        partes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#FBF8F3" stroke="#4A5A3C" stroke-width="1.2"/>')
        ty = y + 30 if ang == 90 else y - 18
        tx, anchor = x, "middle"
        partes.append(f'<text class="etiqueta" style="--i:{len(partes)}" x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}">{esc(texto)}</text>')
    for texto, ang in anillo2:
        a = math.radians(ang)
        x, y = cx + 262 * math.cos(a), cy + 262 * math.sin(a)
        partes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#AFAFAF"/>')
        dx = math.cos(a)
        anchor = "start" if dx > .3 else ("end" if dx < -.3 else "middle")
        tx = x - 12 * dx if anchor != "middle" else x
        ty = y + (math.sin(a) * -14) + 4
        anchor = {"start": "end", "end": "start"}.get(anchor, "middle")
        partes.append(f'<text class="etiqueta etiqueta--externa" style="--i:{len(partes)}" x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}">{esc(texto)}</text>')
    partes.append("</svg>")
    return "\n".join(partes)


# --------------------------------------------------------------------------- datos
def cargar_json(nombre):
    return json.loads((CONTENIDO / nombre).read_text(encoding="utf-8"))


MOTIVOS = cargar_json("motivos.json")
FAQ = cargar_json("faq.json")
RESENAS = cargar_json("resenas.json")
GLOSARIO = cargar_json("glosario.json")
GLOSARIO_FIORINI = cargar_json("glosario-fiorini.json")
GLOSARIO_CLINICO = cargar_json("glosario-clinico.json")
# Glosarios culturales: (archivo, ruta, nombre, teaser del menú, parcial). Sumar uno nuevo = una línea acá.
GLOSARIOS_CULTURALES = [
    ("glosario-japones.json", "/glosario-de-psicologia-japonesa/", "Glosario de psicología japonesa", "Arugamama, amae, wabi-sabi…", "glosario_japones"),
    ("glosario-chino.json", "/glosario-de-psicologia-china/", "Glosario de psicología china", "Wu wei, mianzi, qi…", "glosario_chino"),
    ("glosario-ruso.json", "/glosario-de-psicologia-rusa/", "Glosario de psicología rusa", "Vygotsky, Luria, Bajtín…", "glosario_ruso"),
    ("glosario-coreano.json", "/glosario-de-psicologia-coreana/", "Glosario de psicología coreana", "Han, jeong, nunchi…", "glosario_coreano"),
    ("glosario-indio.json", "/glosario-de-psicologia-india/", "Glosario de psicología india", "Citta, kleshas, gunas…", "glosario_indio"),
    ("glosario-islamico.json", "/glosario-de-psicologia-islamica-medieval/", "Glosario de psicología islámica medieval", "Nafs, wahm, bimaristán…", "glosario_islamico"),
    ("glosario-sufi.json", "/glosario-de-psicologia-sufi/", "Glosario de psicología sufí", "Nafs, qalb, dhikr…", "glosario_sufi"),
    ("glosario-latinoamericano.json", "/glosario-de-psicologia-latinoamericana/", "Glosario de psicología latinoamericana", "Concientización, ECRO, Pichon…", "glosario_latinoamericano"),
    ("glosario-tibetano.json", "/glosario-de-psicologia-budista-tibetana/", "Glosario de psicología budista tibetana", "Lojong, bodhichitta, rigpa…", "glosario_tibetano"),
    ("glosario-judio.json", "/glosario-de-psicologia-judia/", "Glosario de psicología judía", "Yetzer hará, teshuvá, musar…", "glosario_judio"),
    ("glosario-griego.json", "/glosario-de-psicologia-griega-antigua/", "Glosario de psicología griega antigua", "Eudaimonía, ataraxia, phrónesis…", "glosario_griego"),
    ("glosario-pueblos-originarios.json", "/glosario-de-psicologia-de-los-pueblos-originarios/", "Glosario de psicología de los pueblos originarios", "Sumak kawsay, ayni, küme mongen…", "glosario_originarios"),
    ("glosario-africano.json", "/glosario-de-psicologia-africana/", "Glosario de psicología africana", "Ubuntu, kufungisisa, Fanon…", "glosario_africano"),
    ("glosario-pacifico.json", "/glosario-de-psicologias-del-pacifico/", "Glosario de psicologías del Pacífico", "Kapwa, mana, fonofale…", "glosario_pacifico"),
    ("glosario-persa.json", "/glosario-de-psicologia-persa/", "Glosario de psicología persa", "Ta'arof, aberu, Hafez…", "glosario_persa"),
    ("glosario-aborigen.json", "/glosario-de-psicologia-aborigen-australiana/", "Glosario de psicología aborigen australiana", "Country, dadirri, yarning…", "glosario_aborigen"),
    ("glosario-sudeste-asiatico.json", "/glosario-de-psicologias-del-sudeste-asiatico/", "Glosario de psicologías del Sudeste asiático", "Khyâl cap, kreng jai, interser…", "glosario_sudeste"),
    ("glosario-artico.json", "/glosario-de-psicologias-del-artico/", "Glosario de psicologías del Ártico", "Isuma, joik, birget…", "glosario_artico"),
    ("glosario-caribe-brasil.json", "/glosario-de-psicologias-del-caribe-y-brasil/", "Glosario de psicologías del Caribe y Brasil", "Saudade, lwa, Nise…", "glosario_caribe"),
    ("glosario-occidental.json", "/glosario-de-la-psicologia-occidental/", "Glosario de la psicología occidental", "Wundt, Fechner, Gestalt, apego…", "glosario_occidental"),
    ("glosario-egipcio.json", "/glosario-de-psicologia-del-antiguo-egipto/", "Glosario de psicología del antiguo Egipto", "Ka, ba, akh…", "glosario_egipcio"),
    ("glosario-mesoamericano.json", "/glosario-de-psicologia-mesoamericana/", "Glosario de psicología mesoamericana", "Tonalli, teyolia, ihiyotl…", "glosario_mesoamericano"),
    ("glosario-mitologias.json", "/glosario-de-mitologias-del-mundo/", "Glosario de mitologías del mundo", "Árbol del mundo, embaucador, descenso…", "glosario_mitologias"),
]
GLOSARIOS_CULTURALES = [(cargar_json(a), r, n, t, p) for a, r, n, t, p in GLOSARIOS_CULTURALES if (CONTENIDO / a).exists()]
GLOSARIOS = [(GLOSARIO, "/glosario-junguiano/", "Glosario de psicología analítica junguiana"),
             (GLOSARIO_FIORINI, "/glosario-fiorini/", "Glosario de la psicoterapia breve focalizada de Héctor Fiorini"),
             (GLOSARIO_CLINICO, "/glosario-clinico/", "Glosario de psicología clínica y psicoterapia")] + \
            [(l, r, n) for l, r, n, _, _ in GLOSARIOS_CULTURALES]


# --------------------------------------------------------------------------- Markdown mínimo
def inline_md(t):
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", t)
    t = re.sub(r"\[(.+?)\]\((.+?)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    return t


# Figuras estáticas para artículos: contenido/figuras/<nombre>.svg + figuras.json (título, descripción, enlace).
FIGURAS = json.loads((RAIZ / "contenido/figuras/figuras.json").read_text(encoding="utf-8")) if (RAIZ / "contenido/figuras/figuras.json").exists() else {}


def figura_html(nombre):
    m = FIGURAS.get(nombre)
    svg_path = RAIZ / "contenido/figuras" / f"{nombre}.svg"
    if not m or not svg_path.exists():
        raise SystemExit(f"Falta la figura «{nombre}» en contenido/figuras/")
    svg = svg_path.read_text(encoding="utf-8").strip()
    fid = f"fig-{nombre}"
    svg = svg.replace("<svg ", f'<svg role="img" aria-labelledby="{fid}-t {fid}-d" ', 1)
    svg = svg.replace(">", f'><title id="{fid}-t">{esc(m["titulo"])}</title>', 1)
    enlace = f'<a class="enlace-flecha" href="{m["enlace"][1]}">{esc(m["enlace"][0])} {ICON["flecha"]}</a>' if m.get("enlace") else ""
    return (f'<figure class="figura-articulo escena revelar" id="{fid}">{svg}'
            f'<figcaption><p id="{fid}-d">{esc(m["desc"])}</p>{enlace}</figcaption></figure>')


# --------------------------------------------------------------------------- mapa de autores
MAPA = json.loads((RAIZ / "contenido/mapa_autores.json").read_text(encoding="utf-8")) if (RAIZ / "contenido/mapa_autores.json").exists() else None
MAPA_RUTA = "/recursos/mapa-de-la-psicologia/"
import voces_sitio  # noqa: E402  «Voces que nos habitan»
import ilustraciones as IL  # noqa: E402  sistema visual: una ilustración propia por artículo
VOCES = voces_sitio.cargar(MAPA)


def _mapa_nombres():
    nombres = {}
    for a in MAPA["autores"]:
        f = RAIZ / "contenido/blog" / f'{a["slug"]}.md'
        if not f.exists():
            raise SystemExit(f"Mapa de autores: falta el artículo {a['slug']}")
        m = re.search(r"^titulo:\s*(.+)$", f.read_text(encoding="utf-8"), re.M)
        nombres[a["slug"]] = m.group(1).split(":")[0].strip()
    ids = set(nombres)
    for r in MAPA["relaciones"]:
        if r["de"] not in ids or r["a"] not in ids:
            raise SystemExit(f"Mapa de autores: relación con un autor inexistente: {r}")
    return nombres


MAPA_NOMBRES = _mapa_nombres() if MAPA else {}
MAPA_ESCUELAS = {e["id"]: e["nombre"] for e in MAPA["escuelas"]} if MAPA else {}


def _mapa_vinculos(slug):
    """Devuelve (recibió, influyó, diálogo): listas de (slug, tipo, nota)."""
    recibio, influyo, dialogo = [], [], []
    for r in MAPA["relaciones"]:
        simetrica = r["tipo"] in ("dialogo", "colaboracion")
        if r["a"] == slug:
            (dialogo if simetrica else recibio).append((r["de"], r["tipo"], r["nota"]))
        elif r["de"] == slug:
            (dialogo if simetrica else influyo).append((r["a"], r["tipo"], r["nota"]))
    return recibio, influyo, dialogo


def _mapa_lista(items):
    return ", ".join(f'<a href="/recursos/{s}/">{esc(MAPA_NOMBRES[s])}</a> <span class="mapa-nota">({esc(n)})</span>' for s, t, n in items)


MAPA_FRASES = {"fil": "la filosofía", "ori": "las tradiciones orientales", "cor": "la psicología corporal", "trans": "la psicología transpersonal", "ini": "los comienzos de la psicología científica", "pa": "el psicoanálisis", "rio": "el psicoanálisis rioplatense", "jung": "la psicología analítica",
               "hum": "la psicología humanista y existencial", "ges": "la Gestalt y el análisis transaccional",
               "cc": "las corrientes conductuales y cognitivas", "sis": "la terapia sistémica", "des": "la psicología del desarrollo y el apego"}


def _mapa_trayectoria(a):
    if a.get("origen"):
        return esc(("de " + MAPA_FRASES[a["origen"]]).replace("de el ", "del ") + (" a " + MAPA_FRASES[a["escuela"]]).replace(" a el ", " al "))
    return esc(MAPA_ESCUELAS[a["escuela"]])


def _mapa_relaciones_html(slug):
    recibio, influyo, dialogo = _mapa_vinculos(slug)
    filas = []
    if recibio:
        filas.append(f'<p><span class="mapa-etiqueta">Recibió influencia de</span> {_mapa_lista(recibio)}</p>')
    if influyo:
        filas.append(f'<p><span class="mapa-etiqueta">Influyó en</span> {_mapa_lista(influyo)}</p>')
    if dialogo:
        filas.append(f'<p><span class="mapa-etiqueta">En diálogo con</span> {_mapa_lista(dialogo)}</p>')
    return "".join(filas)


def mapa_autores_svg():
    ancho, x0, anio0, escala = 1960, 570, 1826, 9.5
    fila_alto, fila_ancho_letra = 26, 7.6
    antes = sorted([a for a in MAPA["autores"] if a["x"] < anio0], key=lambda a: a["x"])
    pos_antes = {a["slug"]: 40 + i * (470 / max(1, len(antes) - 1)) for i, a in enumerate(antes)}
    def px(anio, slug=None):
        if slug in pos_antes:
            return pos_antes[slug]
        return x0 + (anio - anio0) * escala
    # Ubicación: por carril, filas para que los nombres no se pisen
    pos, carriles, y = {}, [], 46
    for e in MAPA["escuelas"]:
        autores = sorted([a for a in MAPA["autores"] if a["escuela"] == e["id"]], key=lambda a: a["x"])
        fin_fila = []
        for a in autores:
            x = px(a["x"], a["slug"])
            fila = next((i for i, f in enumerate(fin_fila) if x > f + 10), None)
            if fila is None:
                fila = len(fin_fila); fin_fila.append(0)
            fin_fila[fila] = x + 14 + len(a["corto"]) * fila_ancho_letra
            pos[a["slug"]] = (x, fila)
        alto = 30 + max(1, len(fin_fila)) * fila_alto
        carriles.append((e, y, alto))
        for a in autores:
            x, fila = pos[a["slug"]]
            pos[a["slug"]] = (x, y + 30 + fila * fila_alto)
        y += alto + 8
    alto_total = y + 10
    carril_y = {e["id"]: yy for e, yy, h in carriles}
    p = [f'<svg class="mapa__svg" viewBox="0 0 {ancho} {alto_total}" aria-labelledby="mapa-t mapa-d" data-mapa>',
         '<title id="mapa-t">Mapa de la psicología</title>',
         '<desc id="mapa-d">Los autores de la serie ubicados por año de nacimiento y por escuela, con las influencias, formaciones, rupturas y diálogos entre ellos. Cada nombre lleva a su artículo. Debajo del mapa está el mismo contenido como índice.</desc>',
         '<defs><marker id="mapa-flecha" viewBox="0 0 10 10" refX="19" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" class="mapa-flecha"/></marker></defs>']
    for i, (e, yy, h) in enumerate(carriles):
        p.append(f'<g class="mapa-carril" data-escuela="{e["id"]}"><rect x="0" y="{yy}" width="{ancho}" height="{h}" rx="10" class="mapa-carril__fondo mapa-carril__fondo--{i % 2}"/>'
                 f'<text x="16" y="{yy + 20}" class="mapa-carril__nombre">{esc(e["nombre"])}</text></g>')
    if antes:
        p.append(f'<text x="{(40 + 510) / 2:.0f}" y="28" text-anchor="middle" class="mapa-anio">antes de 1830</text>'
                 f'<line x1="545" y1="36" x2="545" y2="{alto_total - 10}" class="mapa-guia mapa-guia--corte"/>')
    for d in range(1830, 1980, 10):
        p.append(f'<text x="{px(d):.0f}" y="28" text-anchor="middle" class="mapa-anio">{d}</text>'
                 f'<line x1="{px(d):.0f}" y1="36" x2="{px(d):.0f}" y2="{alto_total - 10}" class="mapa-guia"/>')
    # Trayectorias (de una escuela a otra)
    for a in MAPA["autores"]:
        if a.get("origen"):
            x, yn = pos[a["slug"]]
            yo = carril_y[a["origen"]] + 14
            p.append(f'<g class="mapa-trayectoria" data-id="{a["slug"]}"><circle cx="{x:.0f}" cy="{yo}" r="4" class="mapa-fantasma"/>'
                     f'<path d="M{x:.0f} {yo} V {yn}" class="mapa-trayectoria__linea"/></g>')
    # Relaciones, en orden cronológico
    rel = sorted(MAPA["relaciones"], key=lambda r: max(next(a["x"] for a in MAPA["autores"] if a["slug"] == r["de"]),
                                                       next(a["x"] for a in MAPA["autores"] if a["slug"] == r["a"])))
    for i, r in enumerate(rel):
        x1, y1 = pos[r["de"]]; x2, y2 = pos[r["a"]]
        if abs(y1 - y2) < 1:
            d = f'M{x1:.0f} {y1} Q {(x1 + x2) / 2:.0f} {y1 - 34} {x2:.0f} {y2}'
        else:
            ym = (y1 + y2) / 2
            d = f'M{x1:.0f} {y1} C {x1:.0f} {ym:.0f}, {x2:.0f} {ym:.0f}, {x2:.0f} {y2}'
        flecha = '' if r["tipo"] in ("dialogo", "colaboracion") else ' marker-end="url(#mapa-flecha)"'
        p.append(f'<path d="{d}" class="mapa-rel mapa-rel--{r["tipo"]}" data-de="{r["de"]}" data-a="{r["a"]}" data-tipo="{r["tipo"]}" style="--i:{i}"{flecha}><title>{esc(MAPA_NOMBRES[r["de"]])} → {esc(MAPA_NOMBRES[r["a"]])}: {esc(r["nota"])}</title></path>')
    # Nodos
    for a in MAPA["autores"]:
        x, yn = pos[a["slug"]]
        p.append(f'<a class="mapa-nodo" href="/recursos/{a["slug"]}/" data-id="{a["slug"]}" data-escuela="{a["escuela"]}" '
                 f'aria-label="{esc(MAPA_NOMBRES[a["slug"]])}, {esc(a["anios"])}, {esc(MAPA_ESCUELAS[a["escuela"]])}">'
                 f'<circle cx="{x:.0f}" cy="{yn}" r="7" class="mapa-nodo__punto mapa-nodo__punto--{a["escuela"]}"/>'
                 f'<text x="{x + 12:.0f}" y="{yn + 5}" class="mapa-nodo__nombre">{esc(a["corto"])}</text></a>')
    p.append("</svg>")
    filtros_esc = "".join(f'<button class="mapa-chip" type="button" data-filtro-escuela="{e["id"]}" aria-pressed="false">{esc(e["nombre"])}</button>' for e in MAPA["escuelas"])
    filtros_tipo = "".join(f'<button class="mapa-chip mapa-chip--tipo mapa-chip--{k}" type="button" data-filtro-tipo="{k}" aria-pressed="true"><span class="mapa-chip__muestra" aria-hidden="true"></span>{esc(v)}</button>' for k, v in MAPA["tipos"].items())
    return (f'<div class="mapa revelar">'
            f'<div class="mapa__filtros" role="group" aria-label="Filtrar por escuela"><button class="mapa-chip" type="button" data-filtro-escuela="" aria-pressed="true">Todas</button>{filtros_esc}</div>'
            f'<div class="mapa__filtros mapa__filtros--tipos" role="group" aria-label="Tipos de relación">{filtros_tipo}</div>'
            f'<p class="mapa__aviso">Deslizá para ver todo el mapa. Tocá un nombre para ver sus relaciones.</p>'
            f'<div class="mapa__marco" tabindex="0" role="region" aria-label="Mapa de autores, se puede desplazar">{"".join(p)}</div>'
            f'<div class="mapa__ficha" data-mapa-ficha aria-live="polite" hidden></div>'
            f'</div>')


def indice_autores_html():
    partes = []
    for e in MAPA["escuelas"]:
        autores = sorted([a for a in MAPA["autores"] if a["escuela"] == e["id"]], key=lambda a: a["x"])
        items = "".join(
            f'<li id="autor-{a["slug"]}" class="mapa-indice__autor" data-escuela="{e["id"]}">'
            f'<h3><a href="/recursos/{a["slug"]}/">{esc(MAPA_NOMBRES[a["slug"]])}</a></h3>'
            f'<p class="mapa-indice__datos">{esc(a["anios"])} · {_mapa_trayectoria(a)}</p>'
            f'<p>{esc(a["resumen"])}</p>{_mapa_relaciones_html(a["slug"])}</li>' for a in autores)
        partes.append(f'<section class="mapa-indice__escuela" aria-labelledby="escuela-{e["id"]}"><h2 id="escuela-{e["id"]}">{esc(e["nombre"])}</h2><ul>{items}</ul></section>')
    return f'<div class="mapa-indice">{"".join(partes)}</div>'


def bloque_mapa(slug):
    if not MAPA or slug not in MAPA_NOMBRES:
        return ""
    a = next(x for x in MAPA["autores"] if x["slug"] == slug)
    return (f'<aside class="mapa-caja" aria-label="En el mapa de la psicología"><p class="mapa-caja__titulo">En el mapa de la psicología</p>'
            f'<p class="mapa-indice__datos">{_mapa_trayectoria(a)[:1].upper() + _mapa_trayectoria(a)[1:]}</p>{_mapa_relaciones_html(slug)}'
            f'<a class="enlace-flecha" href="{MAPA_RUTA}#autor-{slug}">Ver en el mapa {ICON["flecha"]}</a></aside>')


_LABS_POR_ARTICULO = None
_LABS_GARANTIZADOS = None


def labs_de_articulo(slug):
    """Laboratorios que citan este artículo en sus «articulos», para enlazarlos de vuelta.
    Cada laboratorio tiene garantizado un lugar en el artículo que lo cita con menos competencia."""
    global _LABS_POR_ARTICULO, _LABS_GARANTIZADOS
    if _LABS_POR_ARTICULO is None:
        _LABS_POR_ARTICULO = {}
        for f in sorted((CONTENIDO / "paginas").glob("laboratorio*.html")):
            m = re.match(r"<!--(.*?)-->", f.read_text(encoding="utf-8"), re.S)
            if not m:
                continue
            meta = json.loads(m.group(1))
            if meta.get("ruta") == "/laboratorios/" or meta.get("borrador"):
                continue
            for i, art in enumerate(meta.get("articulos", [])):
                _LABS_POR_ARTICULO.setdefault(art, []).append((i, meta["ruta"]))
        citas = {}
        for art, lista in _LABS_POR_ARTICULO.items():
            for _, r in lista:
                citas.setdefault(r, []).append(art)
        _LABS_GARANTIZADOS = {}
        for r in sorted(citas, key=lambda r: (len(citas[r]), r)):
            art = min(citas[r], key=lambda a: (len(_LABS_GARANTIZADOS.get(a, [])), len(_LABS_POR_ARTICULO[a]), a))
            _LABS_GARANTIZADOS.setdefault(art, []).append(r)
    garant = _LABS_GARANTIZADOS.get(slug, [])
    resto = [r for _, r in sorted(_LABS_POR_ARTICULO.get(slug, [])) if r not in garant]
    return garant + resto


def bloque_labs_articulo(slug, cuerpo):
    """Caja «Practicalo en un laboratorio»: los laboratorios que citan el artículo y no están ya enlazados en el texto."""
    datos = {l["ruta"]: l for l in LABORATORIOS}
    rutas = [r for r in labs_de_articulo(slug) if r in datos and f'href="{r}"' not in cuerpo]
    rutas = rutas[:max(5, len([r for r in rutas if r in (_LABS_GARANTIZADOS or {}).get(slug, [])]))]
    if not rutas:
        return ""
    items = "".join(f'<li><a href="{r}">{esc(datos[r]["titulo"])}</a> <span class="mapa-nota">{esc(datos[r]["descripcion"])}</span></li>' for r in rutas)
    return (f'<aside class="mapa-caja labs-caja" aria-label="Laboratorios relacionados"><p class="mapa-caja__titulo">Practicalo en un laboratorio</p>'
            f'<ul>{items}</ul><a class="enlace-flecha" href="/laboratorios/">Ver todos los laboratorios {ICON["flecha"]}</a></aside>')


def markdown(md):
    salida, parrafo, lista, tipo = [], [], [], None

    def cerrar():
        nonlocal parrafo, lista, tipo
        if parrafo:
            salida.append(f"<p>{inline_md(' '.join(parrafo))}</p>")
            parrafo = []
        if lista:
            salida.append(f"<{tipo}>" + "".join(f"<li>{inline_md(i)}</li>" for i in lista) + f"</{tipo}>")
            lista, tipo = [], None

    for linea in md.splitlines():
        s = linea.strip()
        if not s:
            cerrar(); continue
        m = re.match(r"^(#{2,3})\s+(.*)", s)
        if m:
            cerrar()
            n = len(m.group(1))
            ident = slug(m.group(2))
            salida.append(f'<h{n} id="{ident}">{inline_md(m.group(2))}</h{n}>'); continue
        mf = re.match(r"^\{\{figura:([a-z0-9-]+)\}\}$", s)
        if mf:
            cerrar(); salida.append(figura_html(mf.group(1))); continue
        if s.startswith("> "):
            cerrar(); salida.append(f"<blockquote><p>{inline_md(s[2:])}</p></blockquote>"); continue
        m = re.match(r"^(?:[-*]|\d+\.)\s+(.*)", s)
        if m:
            if parrafo:
                salida.append(f"<p>{inline_md(' '.join(parrafo))}</p>"); parrafo = []
            t = "ol" if s[0].isdigit() else "ul"
            if tipo and tipo != t:
                cerrar()
            tipo = t; lista.append(m.group(1)); continue
        if s.startswith(":::"):
            cerrar()
            clase = s[3:].strip()
            salida.append(f'<div class="destacado {("destacado--" + clase) if clase else ""}">' if clase != "fin" else "</div>")
            if clase == "fin":
                salida[-1] = "</div>"
            continue
        if lista:
            cerrar()
        parrafo.append(s)
    cerrar()
    return "\n".join(salida)


def slug(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


# --------------------------------------------------------------------------- piezas comunes
NAV = [
    ("Explorar", "/explorar/", None),
    ("Sobre mí", "/sobre-mi/", None),
    ("Terapia", None, [
        ("Terapia junguiana", "/terapia-junguiana/", "Psicología analítica de C. G. Jung"),
        ("Mi enfoque integrativo", "/enfoque/", "Jung, psicoanálisis y otras corrientes"),
        ("Motivos de consulta", "/motivos-de-consulta/", "Ansiedad, duelo, vínculos, crisis y más"),
        ("Presencial en Alta Gracia", "/psicologo-alta-gracia/", f'Consultorio en {D["calle"]}'),
        ("Terapia online", "/terapia-online/", "Argentina y el exterior, en español"),
        ("Valle de Paravachasca", "/psicologo-valle-de-paravachasca/", "Anisacate, La Bolsa, Los Aromos…"),
        ("Terapia online por país", "/terapia-online-por-pais/", "Horarios y qué tener en cuenta"),
        ("Tu primera consulta", "/primera-consulta/", "Paso a paso, sin sorpresas"),
        ("Preguntas frecuentes", "/preguntas-frecuentes/", "Dudas habituales antes de empezar"),
        ("Opiniones de pacientes", "/opiniones/", "Más de 100 reseñas en Google"),
    ]),
    ("Aprender", None, [
        ("Rutas de aprendizaje", "/rutas/", "Siete pasos para entender un tema de punta a punta"),
        ("Artículos", "/recursos/", "Psicología para la vida cotidiana"),
        ("Psicologías del mundo", "/psicologias-del-mundo/", "Mapas y glosarios de tradiciones de todo el mundo"),
        ("Atlas del cerebro y la mente", "/atlas/cerebro-y-mente/", "Anatomía, redes, emociones y neurotransmisores"),
        ("Atlas de las emociones", "/atlas/emociones/", "Rueda, cuerpo y palabras del mundo"),
        ("Psicología y otras disciplinas", "/psicologia-y-otras-disciplinas/", "Salud, espacios, comida, tecnología, arte y más"),
        ("Experimentos famosos", "/experimentos-de-psicologia/", "Más de 100 experimentos que explican el comportamiento"),
        ("En la cultura", "/en-la-cultura/", "Películas, series, libros y música para pensar"),
        ("Línea de tiempo de la psicología", "/linea-de-tiempo-de-la-psicologia/", "De la filosofía antigua a la inteligencia artificial"),
        ("Glosario junguiano", "/glosario-junguiano/", "Sombra, arquetipos, individuación…"),
        ("Glosario de psicoterapia", "/glosario-clinico/", "Encuadre, transferencia, apego…"),
        ("Voces que nos habitan", "/recursos/voces-que-nos-habitan/", "Citas verificadas de grandes pensadores"),
        ("Para descargar", "/recursos/#para-descargar", "Diario de sueños en PDF"),
    ]),
    ("Practicar", None, [
        ("¿Por dónde empiezo?", "/por-donde-empezar/", "Te sugiero qué leer y practicar según lo que te pasa"),
        ("Laboratorios", "/laboratorios/", "Prácticas interactivas para emociones, vínculos y más"),
        ("Tests y escalas", "/tests/", "Autoconocimiento, escalas breves y ejercicios"),
        ("El mapa de lo que me habita", "/el-mapa-de-lo-que-me-habita/", "Un recorrido para pensarte en nueve estaciones"),
        ("Mapa de laboratorios", "/mapa-de-laboratorios/", "Todos los laboratorios por enfoque y por tema"),
        ("Práctica del día", "/practica-del-dia/", "Un ejercicio breve para hoy"),
        ("Mi recorrido", "/mi-recorrido/", "Tus guardados, tu avance y tu diario privado"),
    ]),
]


# Laboratorios de práctica (interactivos). El orden es el de publicación.
LABORATORIOS = [
    {"titulo": "Laboratorio de creatividad", "ruta": "/laboratorio-de-creatividad/", "tipo": "Creatividad",
     "descripcion": "Combinar ideas, usos imposibles, escritura, el juego del garabato, imágenes simbólicas y un recorrido propio."},
    {"titulo": "Laboratorio de comunicación no violenta", "ruta": "/laboratorio-de-comunicacion-no-violenta/", "tipo": "Vínculos",
     "descripcion": "Distinguir hechos de juicios, nombrar lo que sentís y necesitás, y armar un pedido claro en cuatro pasos."},
    {"titulo": "Laboratorio de habilidades inspiradas en DBT", "ruta": "/laboratorio-de-habilidades-dbt/", "tipo": "Emociones intensas",
     "descripcion": "Atención plena, STOP, kit de crisis, acción opuesta y pedir con claridad: herramientas para cuando la emoción sube."},
    {"titulo": "DBT: atención plena", "ruta": "/laboratorio-dbt-atencion-plena/", "tipo": "DBT · Módulo 1",
     "descripcion": "Mente sabia, observar, describir y participar, no juzgar, una cosa a la vez y con efectividad."},
    {"titulo": "DBT: tolerancia al malestar", "ruta": "/laboratorio-dbt-tolerancia-al-malestar/", "tipo": "DBT · Módulo 2",
     "descripcion": "Distraerse con sabiduría, autocalmarse con los sentidos, mejorar el momento, aceptación radical y girar la mente."},
    {"titulo": "DBT: regulación emocional", "ruta": "/laboratorio-dbt-regulacion-emocional/", "tipo": "DBT · Módulo 3",
     "descripcion": "Para qué sirven las emociones, describirlas, acumular lo positivo, construir maestría, anticiparse y resolver problemas."},
    {"titulo": "DBT: efectividad interpersonal", "ruta": "/laboratorio-dbt-efectividad-interpersonal/", "tipo": "DBT · Módulo 4",
     "descripcion": "Objetivos y prioridades, lo que se interpone, cuánto pedir, validarse y el camino del medio."},
    {"titulo": "Gestalt nivel 1: el darse cuenta", "ruta": "/laboratorio-gestalt-darse-cuenta/", "tipo": "Gestalt · Nivel básico",
     "descripcion": "Continuo de conciencia, aquí y ahora, figura y fondo, los sentidos como contacto, la actitud gestáltica y el cambio paradójico."},
    {"titulo": "Gestalt nivel 2: el contacto", "ruta": "/laboratorio-gestalt-contacto/", "tipo": "Gestalt · Nivel medio",
     "descripcion": "Masticar lo que te dan, las interrupciones del contacto, un «debería» masticado, contacto y retirada, y el autoapoyo."},
    {"titulo": "Gestalt nivel 3: los experimentos", "ruta": "/laboratorio-gestalt-experimentos/", "tipo": "Gestalt · Nivel avanzado",
     "descripcion": "Reglas del lenguaje, «me hago responsable», exagerar, invertir, ser el sueño y dialogar con el síntoma."},
    {"titulo": "Laboratorio de psicología positiva", "ruta": "/laboratorio-de-psicologia-positiva/", "tipo": "Psicología positiva",
     "descripcion": "Puerta de entrada: el modelo PERMA de Seligman, qué es y qué no es la psicología positiva, y tres niveles de ejercicios."},
    {"titulo": "Psicología positiva nivel 1: emociones positivas", "ruta": "/laboratorio-psicologia-positiva-emociones/", "tipo": "Psicología positiva · Nivel básico",
     "descripcion": "Ampliar y construir, tres cosas buenas, saborear y la carta de gratitud."},
    {"titulo": "Psicología positiva nivel 2: fortalezas y fluir", "ruta": "/laboratorio-psicologia-positiva-fortalezas/", "tipo": "Psicología positiva · Nivel medio",
     "descripcion": "Las 24 fortalezas, usar una de una manera nueva, la experiencia de fluir y tu mejor yo posible."},
    {"titulo": "Psicología positiva nivel 3: vínculos, esperanza y sentido", "ruta": "/laboratorio-psicologia-positiva-vinculos-y-sentido/", "tipo": "Psicología positiva · Nivel avanzado",
     "descripcion": "Responder a las buenas noticias, un día de bondad, la esperanza como camino y el sentido."},
    {"titulo": "Laboratorio del bienestar psicológico", "ruta": "/laboratorio-del-bienestar-psicologico/", "tipo": "Psicología positiva",
     "descripcion": "Las seis dimensiones de Ryff, florecer o languidecer con Keyes, el bienestar subjetivo de Diener y el diario de bienestar de Fava."},
{"titulo": "Laboratorio del análisis existencial", "ruta": "/laboratorio-del-analisis-existencial/", "tipo": "Psicología positiva",
     "descripcion": "Las cuatro motivaciones de Längle, el análisis existencial personal y la modulación de actitudes de Lukas."},
{"titulo": "Laboratorio de los triángulos del conflicto", "ruta": "/laboratorio-de-los-triangulos-del-conflicto/", "tipo": "Psicología positiva",
     "descripcion": "El triángulo del conflicto y el de las personas de Malan, las defensas según Davanloo y la fobia al afecto."},
{"titulo": "Laboratorio de la terapia estratégica", "ruta": "/laboratorio-de-la-terapia-estrategica/", "tipo": "Psicología positiva",
     "descripcion": "Las reglas de tu familia, jerarquías y coaliciones, la función de un síntoma y cómo empeorar un problema."},
{"titulo": "Laboratorio de la formulación cognitiva", "ruta": "/laboratorio-de-la-formulacion-cognitiva/", "tipo": "Psicología positiva",
     "descripcion": "Los tres niveles del pensamiento, la flecha descendente, las reglas, el continuo y un experimento conductual."},
{"titulo": "Laboratorio de la percepción gestáltica", "ruta": "/laboratorio-de-la-percepcion-gestaltica/", "tipo": "Psicología positiva",
     "descripcion": "Las leyes de la forma en tu vida, un problema que pide insight, el mundo como se te presenta y achicar el mundo."},
{"titulo": "Laboratorio de los estados de conciencia", "ruta": "/laboratorio-de-los-estados-de-conciencia/", "tipo": "Psicología positiva",
     "descripcion": "El mapa de tu día, el trance de consenso, las experiencias meseta y lo que sabés según tu estado."},
{"titulo": "Laboratorio de la conciencia de la finitud", "ruta": "/laboratorio-de-la-conciencia-de-la-finitud/", "tipo": "Psicología positiva",
     "descripcion": "Tus proyectos de inmortalidad, cómo esquivás pensar la muerte, una experiencia que te despertó y vivir sabiendo."},
{"titulo": "Laboratorio de las actitudes ante la muerte", "ruta": "/laboratorio-de-las-actitudes-ante-la-muerte/", "tipo": "Psicología positiva",
     "descripcion": "Tu actitud ante la muerte, qué te da miedo exactamente, la muerte en tu familia y en tu cultura."},
{"titulo": "Laboratorio del proceso dual del duelo", "ruta": "/laboratorio-del-proceso-dual-del-duelo/", "tipo": "Psicología positiva",
     "descripcion": "Tu oscilación entre pérdida y restauración, el mundo que se rompió, tu estilo de duelo y cuándo consultar."},
{"titulo": "Laboratorio del legado y la dignidad", "ruta": "/laboratorio-del-legado-y-la-dignidad/", "tipo": "Psicología positiva",
     "descripcion": "La pregunta de la dignidad, tu legado, las cuatro frases y la historia que contás de una pérdida."},
{"titulo": "Laboratorio de la actividad", "ruta": "/laboratorio-de-la-actividad/", "tipo": "Psicología positiva",
     "descripcion": "Motivo, acción y operación, el sentido personal de lo que hacés, la actividad que organiza tu vida y tu posición interna."},
{"titulo": "Laboratorio de la zona de desarrollo", "ruta": "/laboratorio-de-la-zona-de-desarrollo/", "tipo": "Psicología positiva",
     "descripcion": "Tu zona de desarrollo próximo, el juego de roles, aprender de lo abstracto a lo concreto y amplificar en vez de acelerar."},
{"titulo": "Laboratorio del movimiento y la anticipación", "ruta": "/laboratorio-del-movimiento-y-la-anticipacion/", "tipo": "Psicología positiva",
     "descripcion": "Repetición sin repetición, lo que tu cuerpo anticipa, aprender un movimiento nuevo y corregir con el error."},
{"titulo": "Laboratorio de la vivencia", "ruta": "/laboratorio-de-la-vivencia/", "tipo": "Psicología positiva",
     "descripcion": "Un mismo hecho y distintas vivencias, tu situación crítica, tu forma de vivir una crisis y lo que muere para que algo nazca."},
{"titulo": "Laboratorio del yo entre otros", "ruta": "/laboratorio-del-yo-entre-otros/", "tipo": "Psicología positiva",
     "descripcion": "El «yo soy» independiente e interdependiente, tu aidagara, el kapwa y sentir el ambiente."},
{"titulo": "Laboratorio del amae y el Ajase", "ruta": "/laboratorio-del-amae-y-el-ajase/", "tipo": "Psicología positiva",
     "descripcion": "Dónde te permitís depender, tu omote y tu ura, la culpa de ser perdonado y cómo vivís el tiempo."},
{"titulo": "Laboratorio de la cara y el favor", "ruta": "/laboratorio-de-la-cara-y-el-favor/", "tipo": "Psicología positiva",
     "descripcion": "La cara que cuidás, los favores que debés, por quién decidís y tradición y modernidad en vos."},
{"titulo": "Laboratorio de la mente descolonizada", "ruta": "/laboratorio-de-la-mente-descolonizada/", "tipo": "Psicología positiva",
     "descripcion": "El enemigo íntimo, ideas que no te calzan, palabras sin traducción y una psicología desde adentro."},
{"titulo": "Laboratorio de las penas", "ruta": "/laboratorio-de-las-penas/", "tipo": "Psicología positiva",
     "descripcion": "Lo prestado, las pérdidas que ya superaste, la tristeza que pide ayuda y el pensamiento que vuelve."},
{"titulo": "Laboratorio del carácter", "ruta": "/laboratorio-del-caracter/", "tipo": "Psicología positiva",
     "descripcion": "El punto medio, un hábito contrario, lo que otros ven en vos y las enfermedades del corazón."},
{"titulo": "Laboratorio del collar de la paloma", "ruta": "/laboratorio-del-collar-de-la-paloma/", "tipo": "Psicología positiva",
     "descripcion": "Las señales del amor, cómo empezó, el secreto y la separación, según Ibn Hazm."},
{"titulo": "Laboratorio del solitario y el grupo", "ruta": "/laboratorio-del-solitario-y-el-grupo/", "tipo": "Psicología positiva",
     "descripcion": "Lo que aprendiste solo, ver es juzgar, la imaginación en los sueños y la cohesión de tus grupos."},
{"titulo": "Laboratorio de la aldea terapéutica", "ruta": "/laboratorio-de-la-aldea-terapeutica/", "tipo": "Psicología positiva",
     "descripcion": "Quién te acompañaría, la ronda de conversación, tu red de cuidado y las áreas de la terapia interpersonal."},
{"titulo": "Laboratorio de pensar demasiado", "ruta": "/laboratorio-de-pensar-demasiado/", "tipo": "Psicología positiva",
     "descripcion": "Las vueltas, dónde las sentís, resolver un problema paso a paso y una actividad que ayude."},
{"titulo": "Laboratorio del desarrollo en contexto", "ruta": "/laboratorio-del-desarrollo-en-contexto/", "tipo": "Psicología positiva",
     "descripcion": "Quiénes te criaron, tus responsabilidades de chico, tus etapas como persona y tus rituales."},
{"titulo": "Laboratorio de la mirada y la identidad", "ruta": "/laboratorio-de-la-mirada-y-la-identidad/", "tipo": "Psicología positiva",
     "descripcion": "La mirada que te define, el cuerpo bajo esa mirada, dos formas de curar y una biografía breve."},
{"titulo": "Laboratorio del aferramiento y la privación", "ruta": "/laboratorio-del-aferramiento-y-la-privacion/", "tipo": "Psicología positiva",
     "descripcion": "De qué te aferrás, las cinco necesidades de la infancia, lo que no se ve y lo que hoy podés darte."},
{"titulo": "Laboratorio del respeto al niño", "ruta": "/laboratorio-del-respeto-al-nino/", "tipo": "Psicología positiva",
     "descripcion": "Cuando no te respetaron, el derecho al error, un tribunal de pares y una carta al chico que fuiste."},
{"titulo": "Laboratorio del trabajo y el curso de la vida", "ruta": "/laboratorio-del-trabajo-y-el-curso-de-la-vida/", "tipo": "Psicología positiva",
     "descripcion": "Las funciones ocultas del trabajo, una semana sin estructura, tus metas y un balance provisorio."},
{"titulo": "Laboratorio del destino familiar", "ruta": "/laboratorio-del-destino-familiar/", "tipo": "Psicología positiva",
     "descripcion": "Lo que se repite, tu intercambio con el mundo, la familia como lugar de cambio y lo que querés dejar."},
{"titulo": "Laboratorio de las atribuciones", "ruta": "/laboratorio-de-las-atribuciones/", "tipo": "Psicología positiva",
     "descripcion": "Vos y el otro, buscar la situación, calidez y competencia, y lo que te gusta por familiar."},
{"titulo": "Laboratorio del espectador", "ruta": "/laboratorio-del-espectador/", "tipo": "Psicología positiva",
     "descripcion": "Los cinco pasos para ayudar, romper la difusión, el abogado del diablo y un objetivo que una."},
{"titulo": "Laboratorio de las representaciones sociales", "ruta": "/laboratorio-de-las-representaciones-sociales/", "tipo": "Psicología positiva",
     "descripcion": "Lo que se dice de la salud mental, las distancias no dichas, la minoría constante y el estereotipo."},
{"titulo": "Laboratorio de la persuasión y la evidencia", "ruta": "/laboratorio-de-la-persuasion-y-la-evidencia/", "tipo": "Psicología positiva",
     "descripcion": "Los principios de la persuasión, lo que te costó, darte tiempo y leer un titular con criterio."},
{"titulo": "Laboratorio de la voz propia", "ruta": "/laboratorio-de-la-voz-propia/", "tipo": "Psicología positiva",
     "descripcion": "Lo que callás, dos voces morales, las cinco cosas buenas de un vínculo y cuando sostuviste tu posición."},
{"titulo": "Laboratorio de los roles de género", "ruta": "/laboratorio-de-los-roles-de-genero/", "tipo": "Psicología positiva",
     "descripcion": "Rasgos permitidos, mandatos de la infancia, poner una creencia a prueba y quién cuida."},
{"titulo": "Laboratorio del cuidado y la carga", "ruta": "/laboratorio-del-cuidado-y-la-carga/", "tipo": "Psicología positiva",
     "descripcion": "El inventario del cuidado, la carga invisible, el amor como práctica y el malestar en su contexto."},
{"titulo": "Laboratorio de seguridad y reconexión", "ruta": "/laboratorio-de-seguridad-y-reconexion/", "tipo": "Psicología positiva",
     "descripcion": "Tu mapa de seguridad, reconocer el ciclo de la violencia, las tres etapas y los vínculos que sostienen."},
{"titulo": "Laboratorio del átomo social", "ruta": "/laboratorio-del-atomo-social/", "tipo": "Psicología positiva",
     "descripcion": "Tu átomo social, elecciones en un grupo, los clusters de roles y un genosociograma con cuidado."},
{"titulo": "Laboratorio del teatro del oprimido", "ruta": "/laboratorio-del-teatro-del-oprimido/", "tipo": "Psicología positiva",
     "descripcion": "Una escena de opresión, parar y volver a jugar, la imagen con el cuerpo y el policía en la cabeza."},
{"titulo": "Laboratorio de la escena y el rol", "ruta": "/laboratorio-de-la-escena-y-el-rol/", "tipo": "Psicología positiva",
     "descripcion": "Realidad suplementaria, hablar a través de un objeto, multiplicar una escena y ensayar un rol nuevo."},
{"titulo": "Laboratorio del ecosistema", "ruta": "/laboratorio-del-ecosistema/", "tipo": "Psicología positiva",
     "descripcion": "Los círculos de tu ecosistema, tus factores protectores, los puntos de giro y la cooperación."},
{"titulo": "Laboratorio del temperamento y el ambiente", "ruta": "/laboratorio-del-temperamento-y-el-ambiente/", "tipo": "Psicología positiva",
     "descripcion": "Un temperamento, la bondad de ajuste, el contacto y un ambiente preparado para la autonomía."},
{"titulo": "Laboratorio de la identidad y el relato", "ruta": "/laboratorio-de-la-identidad-y-el-relato/", "tipo": "Psicología positiva",
     "descripcion": "Tus estados de identidad, la adultez emergente, tu relato de vida y el andamiaje."},
{"titulo": "Laboratorio de envejecer bien", "ruta": "/laboratorio-de-envejecer-bien/", "tipo": "Psicología positiva",
     "descripcion": "Selección, optimización y compensación, tu horizonte temporal, los vínculos que importan y la sabiduría."},
{"titulo": "Laboratorio del estilo de vida", "ruta": "/laboratorio-del-estilo-de-vida/", "tipo": "Psicología positiva",
     "descripcion": "Tu primer recuerdo, tu lugar entre los hermanos, tus convicciones básicas y lo que compensás."},
{"titulo": "Laboratorio del aliento", "ruta": "/laboratorio-del-aliento/", "tipo": "Psicología positiva",
     "descripcion": "Las cuatro metas del mal comportamiento, alentar en lugar de elogiar, consecuencias y reunión familiar."},
{"titulo": "Laboratorio del coraje y la comunidad", "ruta": "/laboratorio-del-coraje-y-la-comunidad/", "tipo": "Psicología positiva",
     "descripcion": "Separar las tareas, las tres tareas de la vida, contribuir y actuar como si."},
{"titulo": "Laboratorio de los rasgos", "ruta": "/laboratorio-de-los-rasgos/", "tipo": "Psicología positiva",
     "descripcion": "Los Cinco Grandes en tu vida, honestidad y humildad, tu freno y tu acelerador, y cómo cambiaron tus rasgos."},
{"titulo": "Laboratorio de situaciones y relatos", "ruta": "/laboratorio-de-situaciones-y-relatos/", "tipo": "Psicología positiva",
     "descripcion": "Tus perfiles si… entonces, estrategias para esperar, los tres niveles y un capítulo de tu historia."},
{"titulo": "Laboratorio de la inteligencia y la herencia", "ruta": "/laboratorio-de-la-inteligencia-y-la-herencia/", "tipo": "Psicología positiva",
     "descripcion": "Las etiquetas de la infancia, fluida y cristalizada, el efecto Flynn y lo heredado y lo vivido."},
{"titulo": "Laboratorio de las emociones como alarmas", "ruta": "/laboratorio-de-las-emociones-como-alarmas/", "tipo": "Psicología positiva",
     "descripcion": "Para qué sirve cada emoción, tu detector de humo, la tristeza que desiste y los celos sin control."},
{"titulo": "Laboratorio del cerebro social", "ruta": "/laboratorio-del-cerebro-social/", "tipo": "Psicología positiva",
     "descripcion": "Tus círculos de Dunbar, el chisme, la reciprocidad y la reconciliación."},
{"titulo": "Laboratorio del desajuste evolutivo", "ruta": "/laboratorio-del-desajuste-evolutivo/", "tipo": "Psicología positiva",
     "descripcion": "Tus desajustes cotidianos, tu red de cuidado, la atención a lo nuevo y una explicación puesta a prueba."},
{"titulo": "Laboratorio de la relación terapéutica", "ruta": "/laboratorio-de-la-relacion-terapeutica/", "tipo": "Psicología positiva",
     "descripcion": "Tus patrones en los vínculos, necesidades de la infancia, mentalizar y animarte a pedir."},
{"titulo": "Laboratorio de la pareja y la aceptación", "ruta": "/laboratorio-de-la-pareja-y-la-aceptacion/", "tipo": "Psicología positiva",
     "descripcion": "La diferencia de siempre, la unión empática, la distancia unificada y un pedido de cambio."},
{"titulo": "Laboratorio de los procesos", "ruta": "/laboratorio-de-los-procesos/", "tipo": "Psicología positiva",
     "descripcion": "Palabras que duelen, el pensamiento como evento, tu red de problemas y qué ayuda de verdad."},
{"titulo": "Laboratorio de la memoria maleable", "ruta": "/laboratorio-de-la-memoria-maleable/", "tipo": "Psicología positiva",
     "descripcion": "Un recuerdo compartido, la palabra que cambia todo, recuerdo o relato y preguntar sin sugerir."},
{"titulo": "Laboratorio del interrogatorio y la prueba", "ruta": "/laboratorio-del-interrogatorio-y-la-prueba/", "tipo": "Psicología positiva",
     "descripcion": "Ceder ante la presión, la seguridad no es prueba, tus señales de mentira y una rueda justa."},
{"titulo": "Laboratorio del riesgo y el cambio", "ruta": "/laboratorio-del-riesgo-y-el-cambio/", "tipo": "Psicología positiva",
     "descripcion": "Etiquetas que pesan, «tiene cara de», factores que cambian y segundas oportunidades."},
{"titulo": "Laboratorio de la coherencia y la salud", "ruta": "/laboratorio-de-la-coherencia-y-la-salud/", "tipo": "Psicología positiva",
     "descripcion": "Tu sentido de coherencia, las tres miradas, tu teoría sobre la enfermedad y la actitud de desafío."},
{"titulo": "Laboratorio de las etapas del cambio", "ruta": "/laboratorio-de-las-etapas-del-cambio/", "tipo": "Psicología positiva",
     "descripcion": "Tu etapa del cambio, la balanza de la ambivalencia, tus propias razones y las recaídas."},
{"titulo": "Laboratorio del cuerpo que escucha", "ruta": "/laboratorio-del-cuerpo-que-escucha/", "tipo": "Psicología positiva",
     "descripcion": "Tu alarma de lucha o huida, la compuerta del dolor, expectativas y nocebo, y tus vínculos."},
{"titulo": "Laboratorio de las dimensiones culturales", "ruta": "/laboratorio-de-las-dimensiones-culturales/", "tipo": "Psicología positiva",
     "descripcion": "Yo y nosotros, la distancia de poder, la incertidumbre y cómo mirás una escena."},
{"titulo": "Laboratorio de la aculturación", "ruta": "/laboratorio-de-la-aculturacion/", "tipo": "Psicología positiva",
     "descripcion": "Tu estrategia de aculturación, los siete duelos, tu modelo explicativo y lo que llevás con vos."},
{"titulo": "Laboratorio de la mente cultural", "ruta": "/laboratorio-de-la-mente-cultural/", "tipo": "Psicología positiva",
     "descripcion": "Cómo aprendiste, tus tres éticas, la adolescencia en tu cultura y qué tan WEIRD sos."},
{"titulo": "Laboratorio de la atención restaurada", "ruta": "/laboratorio-de-la-atencion-restaurada/", "tipo": "Psicología positiva",
     "descripcion": "Tu fatiga de atención, la fascinación suave, tu ventana y tus dos horas por semana."},
{"titulo": "Laboratorio de la tierra que duele", "ruta": "/laboratorio-de-la-tierra-que-duele/", "tipo": "Psicología positiva",
     "descripcion": "Un lugar que cambió, tu ansiedad climática, la espiral de Macy y esperanza activa."},
{"titulo": "Laboratorio de los animales compañeros", "ruta": "/laboratorio-de-los-animales-companeros/", "tipo": "Psicología positiva",
     "descripcion": "Los animales de tu vida, mirar como un animal, lo que te dan y el duelo por ellos."},
{"titulo": "Laboratorio del cerebro que recuerda", "ruta": "/laboratorio-del-cerebro-que-recuerda/", "tipo": "Psicología positiva",
     "descripcion": "Recuerdos y saberes, el lugar que trae recuerdos, un recuerdo repartido y viajar en el tiempo."},
{"titulo": "Laboratorio del mapa del cuerpo", "ruta": "/laboratorio-del-mapa-del-cuerpo/", "tipo": "Psicología positiva",
     "descripcion": "Tu homúnculo, la ilusión del espejo, tu miedo rápido y cómo reconocés a alguien."},
{"titulo": "Laboratorio de las funciones ejecutivas", "ruta": "/laboratorio-de-las-funciones-ejecutivas/", "tipo": "Psicología positiva",
     "descripcion": "Tu director de orquesta, una tarea desarmada, tus ayudas externas y la persona detrás del puntaje."},
{"titulo": "Laboratorio de las demandas y los recursos", "ruta": "/laboratorio-de-las-demandas-y-los-recursos/", "tipo": "Psicología positiva",
     "descripcion": "Tu demanda y tu control, esfuerzo y recompensa, señales de desgaste y tus recursos."},
{"titulo": "Laboratorio del sentido del trabajo", "ruta": "/laboratorio-del-sentido-del-trabajo/", "tipo": "Psicología positiva",
     "descripcion": "Higiene y motivadores, trabajo prescrito y real, reconocimiento y lo que te da el trabajo."},
{"titulo": "Laboratorio del equipo y la cultura", "ruta": "/laboratorio-del-equipo-y-la-cultura/", "tipo": "Psicología positiva",
     "descripcion": "Seguridad psicológica, niveles de la cultura, teoría X o Y y las normas informales."},
{"titulo": "Laboratorio del aprendizaje significativo", "ruta": "/laboratorio-del-aprendizaje-significativo/", "tipo": "Psicología positiva",
     "descripcion": "Lo que ya sabés, un organizador previo, los niveles de Bloom y cómo bajar la carga."},
{"titulo": "Laboratorio de la práctica y la dificultad", "ruta": "/laboratorio-de-la-practica-y-la-dificultad/", "tipo": "Psicología positiva",
     "descripcion": "La ilusión de saber, espaciar e intercalar, práctica deliberada y transferencia."},
{"titulo": "Laboratorio de las expectativas en el aula", "ruta": "/laboratorio-de-las-expectativas-en-el-aula/", "tipo": "Psicología positiva",
     "descripcion": "Las expectativas que recibiste y las que tenés, la mediación y la retroalimentación."},
{"titulo": "Laboratorio del sentido de comunidad", "ruta": "/laboratorio-del-sentido-de-comunidad/", "tipo": "Psicología positiva",
     "descripcion": "Tus cuatro elementos de comunidad, tu mapa de redes, vínculo y puente, y el ecosistema del barrio."},
{"titulo": "Laboratorio de la investigación acción", "ruta": "/laboratorio-de-la-investigacion-accion/", "tipo": "Psicología positiva",
     "descripcion": "Un problema compartido, los saberes de la comunidad, preguntas propias y un plan de acción."},
{"titulo": "Laboratorio de la prevención y el poder", "ruta": "/laboratorio-de-la-prevencion-y-el-poder/", "tipo": "Psicología positiva",
     "descripcion": "La ecuación de Albee, ayuda o empoderamiento, tres niveles del bienestar y la salud mental cercana."},
{"titulo": "Laboratorio de los aceleradores y frenos", "ruta": "/laboratorio-de-los-aceleradores-y-frenos/", "tipo": "Psicología positiva",
     "descripcion": "Para adultos: tus aceleradores y frenos, deseo espontáneo o responsivo y atención al presente."},
{"titulo": "Laboratorio del deseo en la pareja", "ruta": "/laboratorio-del-deseo-en-la-pareja/", "tipo": "Psicología positiva",
     "descripcion": "Para adultos: seguridad y aventura, distancia, presión por rendir y hablar del deseo."},
{"titulo": "Laboratorio de la diversidad y el estigma", "ruta": "/laboratorio-de-la-diversidad-y-el-estigma/", "tipo": "Psicología positiva",
     "descripcion": "El continuo de Kinsey, lo que aprendiste, el estudio de Hooker y cómo acompañar."},
{"titulo": "Laboratorio de la zona óptima", "ruta": "/laboratorio-de-la-zona-optima/", "tipo": "Psicología positiva",
     "descripcion": "Tu mejor y peor actuación, tu zona, nervios como energía y escribir antes de competir."},
{"titulo": "Laboratorio de la atención en juego", "ruta": "/laboratorio-de-la-atencion-en-juego/", "tipo": "Psicología positiva",
     "descripcion": "Tus estilos atencionales, callar la voz crítica, una rutina previa y una visualización."},
{"titulo": "Laboratorio del equipo y la motivación", "ruta": "/laboratorio-del-equipo-y-la-motivacion/", "tipo": "Psicología positiva",
     "descripcion": "Tarea o ego, el clima del equipo, la cohesión y empezar a moverte."},
{"titulo": "Laboratorio de los atajos mentales", "ruta": "/laboratorio-de-los-atajos-mentales/", "tipo": "Psicología positiva",
     "descripcion": "Tus heurísticas, el ancla, lo suficientemente bueno y el riesgo en frecuencias."},
{"titulo": "Laboratorio del dinero y la mente", "ruta": "/laboratorio-del-dinero-y-la-mente/", "tipo": "Psicología positiva",
     "descripcion": "Tus cuentas mentales, lo que no soltás, la escasez y decidir una vez."},
{"titulo": "Laboratorio de los empujones y la justicia", "ruta": "/laboratorio-de-los-empujones-y-la-justicia/", "tipo": "Psicología positiva",
     "descripcion": "Los empujones que recibís, tu propio nudge, el ultimátum y tu yo frío y caliente."},
{"titulo": "Laboratorio de la imagen de Dios", "ruta": "/laboratorio-de-la-imagen-de-dios/", "tipo": "Psicología positiva",
     "descripcion": "Tu imagen de Dios o de lo sagrado, de dónde viene, cómo cambió y el deseo de protección."},
{"titulo": "Laboratorio del afrontamiento espiritual", "ruta": "/laboratorio-del-afrontamiento-espiritual/", "tipo": "Psicología positiva",
     "descripcion": "Lo que te sostiene, las luchas espirituales, tu comunidad y el sentido."},
{"titulo": "Laboratorio de lo sagrado y la experiencia", "ruta": "/laboratorio-de-lo-sagrado-y-la-experiencia/", "tipo": "Psicología positiva",
     "descripcion": "Lo numinoso, la unidad, cómo se aprende la fe y tu camino."},
{"titulo": "Laboratorio del autoritarismo y el grupo", "ruta": "/laboratorio-del-autoritarismo-y-el-grupo/", "tipo": "Psicología positiva",
     "descripcion": "La multitud, la autoridad, los de afuera y la jerarquía."},
{"titulo": "Laboratorio de los fundamentos morales", "ruta": "/laboratorio-de-los-fundamentos-morales/", "tipo": "Psicología positiva",
     "descripcion": "Tus fundamentos morales, la intuición, tus marcos y el statu quo."},
{"titulo": "Laboratorio de la polarización", "ruta": "/laboratorio-de-la-polarizacion/", "tipo": "Psicología positiva",
     "descripcion": "Tu termómetro, lo que creés que piensa el otro, pensar como zorro y conversar."},
{"titulo": "Laboratorio de la mirada estética", "ruta": "/laboratorio-de-la-mirada-estetica/", "tipo": "Psicología positiva",
     "descripcion": "Tus preferencias, tu punto justo de complejidad, las fuerzas de una imagen y hacer especial lo cotidiano."},
{"titulo": "Laboratorio de la escucha musical", "ruta": "/laboratorio-de-la-escucha-musical/", "tipo": "Psicología positiva",
     "descripcion": "El momento que esperás, por qué una canción te emociona, tu música cotidiana y la música triste."},
{"titulo": "Laboratorio de la expresión artística", "ruta": "/laboratorio-de-la-expresion-artistica/", "tipo": "Psicología positiva",
     "descripcion": "Dibujar una emoción, mirar lo que hiciste, crear por placer y dar forma."},
{"titulo": "Laboratorio de la transparencia psíquica", "ruta": "/laboratorio-de-la-transparencia-psiquica/", "tipo": "Psicología positiva",
     "descripcion": "Los recuerdos que vuelven, el bebé imaginado, fantasmas y ángeles, y la matrescencia."},
{"titulo": "Laboratorio del diálogo con el bebé", "ruta": "/laboratorio-del-dialogo-con-el-bebe/", "tipo": "Psicología positiva",
     "descripcion": "Lo que tu bebé ya sabe, desencuentro y reparación, pensar su mente y pedir apoyo."},
{"titulo": "Laboratorio del posparto", "ruta": "/laboratorio-del-posparto/", "tipo": "Psicología positiva",
     "descripcion": "Cómo estás, el relato de tu parto, cómo está tu pareja y tu plan de alarma."},
{"titulo": "Laboratorio del medio y el mensaje", "ruta": "/laboratorio-del-medio-y-el-mensaje/", "tipo": "Psicología positiva",
     "descripcion": "Cómo un medio cambia tu día, el mundo que te muestran y tus vínculos parasociales."},
{"titulo": "Laboratorio de las máquinas que hablan", "ruta": "/laboratorio-de-las-maquinas-que-hablan/", "tipo": "Psicología positiva",
     "descripcion": "Cómo tratás a las máquinas, lo que le contás a un chatbot y recuperar la conversación."},
{"titulo": "Laboratorio de la vida en línea", "ruta": "/laboratorio-de-la-vida-en-linea/", "tipo": "Psicología positiva",
     "descripcion": "Tu desinhibición, qué hacés con la pantalla, tus disparadores y el FOMO."},
{"titulo": "Laboratorio de la memoria de trabajo", "ruta": "/laboratorio-de-la-memoria-de-trabajo/", "tipo": "Psicología positiva",
     "descripcion": "Agrupar para recordar, tu espacio mental, descargar la mente y procesar con sentido."},
{"titulo": "Laboratorio de la atención selectiva", "ruta": "/laboratorio-de-la-atencion-selectiva/", "tipo": "Psicología positiva",
     "descripcion": "El efecto cóctel, buscar con la mirada, lo que no ves y una tarea a la vez."},
{"titulo": "Laboratorio del recuerdo que se reconstruye", "ruta": "/laboratorio-del-recuerdo-que-se-reconstruye/", "tipo": "Psicología positiva",
     "descripcion": "Contar un recuerdo dos veces, tus esquemas, un recuerdo vívido y comparar versiones."},
{"titulo": "Laboratorio del cuerpo de la emoción", "ruta": "/laboratorio-del-cuerpo-de-la-emocion/", "tipo": "Psicología positiva",
     "descripcion": "Dónde la sentís, qué nombre le ponés, tu cara y cambiar el cuerpo."},
{"titulo": "Laboratorio de la evaluación emocional", "ruta": "/laboratorio-de-la-evaluacion-emocional/", "tipo": "Psicología positiva",
     "descripcion": "Tu rueda, lo que te importa, las preguntas rápidas y la tendencia a la acción."},
{"titulo": "Laboratorio de las estrategias de regulación", "ruta": "/laboratorio-de-las-estrategias-de-regulacion/", "tipo": "Psicología positiva",
     "descripcion": "Las cinco estrategias, reevaluar, el costo de suprimir y elegir cuándo."},
{"titulo": "Laboratorio del ritmo del sueño", "ruta": "/laboratorio-del-ritmo-del-sueno/", "tipo": "Psicología positiva",
     "descripcion": "Tu reloj interno, la presión de sueño, tu deuda de sueño y el sueño adolescente."},
{"titulo": "Laboratorio de la noche que sueña", "ruta": "/laboratorio-de-la-noche-que-suena/", "tipo": "Psicología positiva",
     "descripcion": "Un diario de sueños, el sueño absurdo, lo que procesás de noche y el cuerpo quieto."},
{"titulo": "Laboratorio de las pesadillas y los sueños lúcidos", "ruta": "/laboratorio-de-las-pesadillas-y-los-suenos-lucidos/", "tipo": "Psicología positiva",
     "descripcion": "Tus sueños de peligro, reescribir una pesadilla, ensayarla y preguntarte si soñás."},
{"titulo": "Laboratorio de la cooperación y el conflicto", "ruta": "/laboratorio-de-la-cooperacion-y-el-conflicto/", "tipo": "Psicología positiva",
     "descripcion": "Metas vinculadas, intereses detrás de las posiciones, opciones de beneficio mutuo y tu alternativa."},
{"titulo": "Laboratorio de las narrativas del conflicto", "ruta": "/laboratorio-de-las-narrativas-del-conflicto/", "tipo": "Psicología positiva",
     "descripcion": "Tu relato, la violencia que no se ve, el relato del otro y un contacto posible."},
{"titulo": "Laboratorio de la reconciliación", "ruta": "/laboratorio-de-la-reconciliacion/", "tipo": "Psicología positiva",
     "descripcion": "Los pasos pequeños, el espectador activo, el modelo REACH y la memoria que repara."},
{"titulo": "Laboratorio del reloj social", "ruta": "/laboratorio-del-reloj-social/", "tipo": "Psicología positiva",
     "descripcion": "Tu reloj social, ir a destiempo, actividad o retiro y qué es para vos envejecer bien."},
{"titulo": "Laboratorio de la revisión de vida", "ruta": "/laboratorio-de-la-revision-de-vida/", "tipo": "Psicología positiva",
     "descripcion": "Una foto que cuenta, los capítulos de tu vida, un pendiente y lo que trasciende."},
{"titulo": "Laboratorio de los estereotipos de edad", "ruta": "/laboratorio-de-los-estereotipos-de-edad/", "tipo": "Psicología positiva",
     "descripcion": "Tus creencias sobre la vejez, el edadismo cotidiano, tu reserva cognitiva y la calma."},
{"titulo": "Laboratorio de la función del consumo", "ruta": "/laboratorio-de-la-funcion-del-consumo/", "tipo": "Psicología positiva",
     "descripcion": "Qué alivia el consumo, tu entorno, el cerebro que pide y otras formas de alivio."},
{"titulo": "Laboratorio de la prevención de recaídas", "ruta": "/laboratorio-de-la-prevencion-de-recaidas/", "tipo": "Psicología positiva",
     "descripcion": "Tus situaciones de riesgo, surfear el impulso, después de un desliz y tus premios."},
{"titulo": "Laboratorio de los caminos de salida", "ruta": "/laboratorio-de-los-caminos-de-salida/", "tipo": "Psicología positiva",
     "descripcion": "Cómo pensás tu consumo, tu meta, la ayuda mutua y un primer paso."},
{"titulo": "Laboratorio de qué harías vos", "ruta": "/laboratorio-de-que-harias-vos/", "tipo": "Psicología positiva",
     "descripcion": "Asch, Milgram, el efecto espectador y el buen samaritano: qué harías vos."},
{"titulo": "Laboratorio de las trampas de la mente", "ruta": "/laboratorio-de-las-trampas-de-la-mente/", "tipo": "Psicología positiva",
     "descripcion": "El problema de Linda, el anclaje, las tarjetas de Wason y el gorila invisible."},
{"titulo": "Laboratorio de los experimentos cotidianos", "ruta": "/laboratorio-de-los-experimentos-cotidianos/", "tipo": "Psicología positiva",
     "descripcion": "La curva del olvido, el premio que quita las ganas, la gratitud y las 36 preguntas."},
{"titulo": "Laboratorio de lo que nos hace reír", "ruta": "/laboratorio-de-lo-que-nos-hace-reir/", "tipo": "Psicología positiva",
     "descripcion": "Freud, Bergson, Koestler y McGraw: por qué algo te da gracia."},
{"titulo": "Laboratorio de tus estilos de humor", "ruta": "/laboratorio-de-tus-estilos-de-humor/", "tipo": "Psicología positiva",
     "descripcion": "Tu estilo de humor, el miedo a la burla, el humor ante el dolor y la provocación con cariño."},
{"titulo": "Laboratorio de la risa compartida", "ruta": "/laboratorio-de-la-risa-compartida/", "tipo": "Psicología positiva",
     "descripcion": "Con quién te reís, el juego, la risa que alivia y reír sin motivo."},
{"titulo": "Laboratorio de tus mentiras cotidianas", "ruta": "/laboratorio-de-tus-mentiras-cotidianas/", "tipo": "Psicología positiva",
     "descripcion": "Tu diario de mentiras, por qué mentís, la prueba de Bok y las mentiras de la infancia."},
{"titulo": "Laboratorio del engaño y la manipulación", "ruta": "/laboratorio-del-engano-y-la-manipulacion/", "tipo": "Psicología positiva",
     "descripcion": "La verdad por defecto, preguntar detalles, el gaslighting y frenar la manipulación."},
{"titulo": "Laboratorio de los secretos y el autoengaño", "ruta": "/laboratorio-de-los-secretos-y-el-autoengano/", "tipo": "Psicología positiva",
     "descripcion": "Lo que no querés ver, tus ilusiones, el peso de un secreto y a quién contarlo."},
{"titulo": "Laboratorio del tiempo que se estira", "ruta": "/laboratorio-del-tiempo-que-se-estira/", "tipo": "Psicología positiva",
     "descripcion": "Tu ahora, la paradoja de las vacaciones, el tiempo en un susto y en el cuerpo."},
{"titulo": "Laboratorio de tu perspectiva temporal", "ruta": "/laboratorio-de-tu-perspectiva-temporal/", "tipo": "Psicología positiva",
     "descripcion": "Tu orientación según Zimbardo, abrir el futuro y atarte al mástil."},
{"titulo": "Laboratorio del viaje mental en el tiempo", "ruta": "/laboratorio-del-viaje-mental-en-el-tiempo/", "tipo": "Psicología positiva",
     "descripcion": "Revivir un recuerdo, imaginar el futuro, la nostalgia y una carta a tu yo futuro."},
{"titulo": "Laboratorio de tu relación con el dinero", "ruta": "/laboratorio-de-tu-relacion-con-el-dinero/", "tipo": "Psicología positiva",
     "descripcion": "Tu guion del dinero, lo que escuchabas de chico, tus valores y la cinta hedónica."},
{"titulo": "Laboratorio de gastar mejor", "ruta": "/laboratorio-de-gastar-mejor/", "tipo": "Psicología positiva",
     "descripcion": "Experiencias o cosas, gastar en otros, comprar tiempo y comprar para mostrar."},
{"titulo": "Laboratorio de las compras y las deudas", "ruta": "/laboratorio-de-las-compras-y-las-deudas/", "tipo": "Psicología positiva",
     "descripcion": "Antes de comprar, la pausa, mirar tus deudas y pedir ayuda."},
{"titulo": "Laboratorio de tu imagen corporal", "ruta": "/laboratorio-de-tu-imagen-corporal/", "tipo": "Psicología positiva",
     "descripcion": "Tu historia, lo que evitás, cuánto te revisás y lo que tu cuerpo hace."},
{"titulo": "Laboratorio del cuerpo y la mirada de los otros", "ruta": "/laboratorio-del-cuerpo-y-la-mirada-de-los-otros/", "tipo": "Psicología positiva",
     "descripcion": "Mirarte desde afuera, tus ideales, el efecto halo y el estigma del peso."},
{"titulo": "Laboratorio del cuerpo en las pantallas", "ruta": "/laboratorio-del-cuerpo-en-las-pantallas/", "tipo": "Psicología positiva",
     "descripcion": "Después de las redes, tus filtros, ordenar lo que seguís y una foto sin retoques."},
{"titulo": "Laboratorio de tu curiosidad", "ruta": "/laboratorio-de-tu-curiosidad/", "tipo": "Psicología positiva",
     "descripcion": "Tu tipo de curiosidad, una pregunta que te intriga, aprender con preguntas y curiosidad por el otro."},
{"titulo": "Laboratorio del aburrimiento", "ruta": "/laboratorio-del-aburrimiento/", "tipo": "Psicología positiva",
     "descripcion": "Qué te aburre, el aburrimiento como señal, diez minutos a solas y la mente que divaga."},
{"titulo": "Laboratorio del asombro", "ruta": "/laboratorio-del-asombro/", "tipo": "Psicología positiva",
     "descripcion": "Un momento de asombro, un paseo, mirar el cielo y compartir la maravilla."},
{"titulo": "Laboratorio de tus amistades", "ruta": "/laboratorio-de-tus-amistades/", "tipo": "Psicología positiva",
     "descripcion": "Tus círculos, qué te une a tus amigos, los vínculos ambivalentes y cómo cambiaron."},
{"titulo": "Laboratorio de cultivar la amistad", "ruta": "/laboratorio-de-cultivar-la-amistad/", "tipo": "Psicología positiva",
     "descripcion": "Sumar horas, un mensaje inesperado, tu liking gap y recuperar una amistad."},
{"titulo": "Laboratorio de la amistad y la salud", "ruta": "/laboratorio-de-la-amistad-y-la-salud/", "tipo": "Psicología positiva",
     "descripcion": "A las tres de la mañana, tu fitness social, tu amigo de la infancia y dar apoyo."},
{"titulo": "Laboratorio de tus hábitos", "ruta": "/laboratorio-de-tus-habitos/", "tipo": "Psicología positiva",
     "descripcion": "Tus automáticos, lo que los dispara, el bucle y el hábito que querés."},
{"titulo": "Laboratorio de crear un hábito", "ruta": "/laboratorio-de-crear-un-habito/", "tipo": "Psicología positiva",
     "descripcion": "Tu plan si-entonces, achicar al mínimo, el ancla y los 66 días."},
{"titulo": "Laboratorio de dejar un hábito", "ruta": "/laboratorio-de-dejar-un-habito/", "tipo": "Psicología positiva",
     "descripcion": "Registrar, una respuesta que compite, agregar fricción y surfear el impulso."},
{"titulo": "Laboratorio de tu forma de amar", "ruta": "/laboratorio-de-tu-forma-de-amar/", "tipo": "Psicología positiva",
     "descripcion": "Tu triángulo, tu estilo de amor, tu apego en pareja y los cuatro elementos de Fromm."},
{"titulo": "Laboratorio del enamoramiento", "ruta": "/laboratorio-del-enamoramiento/", "tipo": "Psicología positiva",
     "descripcion": "La limerencia, pasión y compañerismo, el cerebro enamorado y preguntas para acercarse."},
{"titulo": "Laboratorio del desamor", "ruta": "/laboratorio-del-desamor/", "tipo": "Psicología positiva",
     "descripcion": "Lo que perdiste, el contacto y las redes, cuidar el cuerpo y quién sos sin el otro."},
{"titulo": "Laboratorio del lenguaje y el pensamiento", "ruta": "/laboratorio-del-lenguaje-y-el-pensamiento/", "tipo": "Psicología positiva",
     "descripcion": "Palabras que faltan, tu voz interior, quién sos en cada lengua y las palabras que te definen."},
{"titulo": "Laboratorio de cómo aprendemos a hablar", "ruta": "/laboratorio-de-como-aprendemos-a-hablar/", "tipo": "Psicología positiva",
     "descripcion": "Tus primeras palabras, turnos con un bebé, aprender de adulto e innato o aprendido."},
{"titulo": "Laboratorio de las dificultades del lenguaje", "ruta": "/laboratorio-de-las-dificultades-del-lenguaje/", "tipo": "Psicología positiva",
     "descripcion": "Mitos, cómo acompañar, las etiquetas y cuándo consultar."},
{"titulo": "Laboratorio de los mitos de la psicología", "ruta": "/laboratorio-de-los-mitos-de-la-psicologia/", "tipo": "Psicología positiva",
     "descripcion": "Lo que creías, de dónde lo aprendiste, cómo ponerlo a prueba y un mito para conversar."},
{"titulo": "Laboratorio de la mente y la conciencia", "ruta": "/laboratorio-de-la-mente-y-la-conciencia/", "tipo": "Psicología positiva",
     "descripcion": "Lo que se siente ser vos, el yo como historia, si una máquina siente y tu mente extendida."},
{"titulo": "Laboratorio del reconocimiento y la identidad", "ruta": "/laboratorio-del-reconocimiento-y-la-identidad/", "tipo": "Psicología positiva",
     "descripcion": "Tu historia, las formas de reconocimiento, las normas que repetís y la casa de tu infancia."},
{"titulo": "Laboratorio de la vida contemporánea", "ruta": "/laboratorio-de-la-vida-contemporanea/", "tipo": "Psicología positiva",
     "descripcion": "Lo normal, tus vínculos, discutir para entender y lo que dicen tus emociones."},
{"titulo": "Laboratorio de la mente y los números", "ruta": "/laboratorio-de-la-mente-y-los-numeros/", "tipo": "Psicología positiva",
     "descripcion": "La diferencia que notás, tus falsas alarmas, lo que esperás ver y la mente como computadora."},
{"titulo": "Laboratorio del diseño y el error humano", "ruta": "/laboratorio-del-diseno-y-el-error-humano/", "tipo": "Psicología positiva",
     "descripcion": "Objetos que confunden, tus errores, el queso suizo y cómo prevenir."},
{"titulo": "Laboratorio de la historia, el lugar y el relato", "ruta": "/laboratorio-de-la-historia-el-lugar-y-el-relato/", "tipo": "Psicología positiva",
     "descripcion": "Tu comunidad emocional, tu lugar, tu historia de salud y lo que te protegió."},
{"titulo": "Laboratorio de tu estilo de liderazgo", "ruta": "/laboratorio-de-tu-estilo-de-liderazgo/", "tipo": "Psicología positiva",
     "descripcion": "Tu estilo, la situación, lo que necesita cada persona e inspirar."},
{"titulo": "Laboratorio del poder y sus trampas", "ruta": "/laboratorio-del-poder-y-sus-trampas/", "tipo": "Psicología positiva",
     "descripcion": "Cuando tuviste poder, la empatía, el liderazgo tóxico y por qué seguimos."},
{"titulo": "Laboratorio de liderar sin cargo", "ruta": "/laboratorio-de-liderar-sin-cargo/", "tipo": "Psicología positiva",
     "descripcion": "Servir, qué seguidor sos, las barreras e influir desde tu lugar."},
{"titulo": "Laboratorio de las razones para vivir", "ruta": "/laboratorio-de-las-razones-para-vivir/", "tipo": "Psicología positiva",
     "descripcion": "Tus razones, tus vínculos, otras salidas y a quién pedir ayuda."},
{"titulo": "Laboratorio de las mentes diversas", "ruta": "/laboratorio-de-las-mentes-diversas/", "tipo": "Psicología positiva",
     "descripcion": "Tu forma de procesar, el costo de encajar, la doble empatía y el tiempo."},
{"titulo": "Laboratorio de la discapacidad y el entorno", "ruta": "/laboratorio-de-la-discapacidad-y-el-entorno/", "tipo": "Psicología positiva",
     "descripcion": "Las barreras, el estigma, contar o no contar y otros caminos."},
{"titulo": "Laboratorio de vivir con una enfermedad crónica", "ruta": "/laboratorio-de-vivir-con-una-enfermedad-cronica/", "tipo": "Psicología positiva",
     "descripcion": "Tu malestar, quién sos hoy, tu relato y un plan de acción."},
{"titulo": "Laboratorio de acompañar a quien cuidamos", "ruta": "/laboratorio-de-acompanar-a-quien-cuidamos/", "tipo": "Psicología positiva",
     "descripcion": "Tu sobrecarga, sus necesidades, el trato y tu respiro."},
{"titulo": "Laboratorio de la historia de origen", "ruta": "/laboratorio-de-la-historia-de-origen/", "tipo": "Psicología positiva",
     "descripcion": "Cómo se habla, las preguntas, ganancias y pérdidas, y la búsqueda."},
{"titulo": "Laboratorio de las familias de hoy", "ruta": "/laboratorio-de-las-familias-de-hoy/", "tipo": "Psicología positiva",
     "descripcion": "El mapa de tu familia, los vínculos, la vida ensamblada y las lealtades."},
{"titulo": "Laboratorio de la discriminación cotidiana", "ruta": "/laboratorio-de-la-discriminacion-cotidiana/", "tipo": "Psicología positiva",
     "descripcion": "Lo que aprendiste, las microagresiones, esconderse y ser apoyo."},
{"titulo": "Laboratorio de la percepción", "ruta": "/laboratorio-de-la-percepcion/", "tipo": "Psicología positiva",
     "descripcion": "Lo que esperás ver, las affordances, el color y las caras."},
{"titulo": "Laboratorio del razonamiento", "ruta": "/laboratorio-del-razonamiento/", "tipo": "Psicología positiva",
     "descripcion": "Las cuatro cartas, alternativas, lo que querés creer y usos nuevos."},
{"titulo": "Laboratorio de criar con calidez y límites", "ruta": "/laboratorio-de-criar-con-calidez-y-limites/", "tipo": "Psicología positiva",
     "descripcion": "Tu estilo, hablar para que escuchen, las emociones y resolver juntos."},
{"titulo": "Laboratorio de las masculinidades", "ruta": "/laboratorio-de-las-masculinidades/", "tipo": "Psicología positiva",
     "descripcion": "Lo que aprendiste, las emociones, pedir ayuda y tu presencia."},
{"titulo": "Laboratorio del juego en terapia", "ruta": "/laboratorio-del-juego-en-terapia/", "tipo": "Psicología positiva",
     "descripcion": "Seguir su guía, nombrar lo que siente, el método ACT y construir un mundo."},
{"titulo": "Laboratorio de la sugestión y la hipnosis", "ruta": "/laboratorio-de-la-sugestion-y-la-hipnosis/", "tipo": "Psicología positiva",
     "descripcion": "Los brazos que se acercan, la absorción, la expectativa y un lugar seguro."},
{"titulo": "Laboratorio de la creatividad", "ruta": "/laboratorio-de-la-creatividad/", "tipo": "Psicología positiva",
     "descripcion": "Usos de una caja, asociaciones remotas, creatividad cotidiana y pausas."},
{"titulo": "Laboratorio de la motivación", "ruta": "/laboratorio-de-la-motivacion/", "tipo": "Psicología positiva",
     "descripcion": "Una meta específica, tu motivo, cómo explicás un fracaso y el WOOP."},
{"titulo": "Laboratorio de la adolescencia", "ruta": "/laboratorio-de-la-adolescencia/", "tipo": "Psicología positiva",
     "descripcion": "La audiencia imaginaria, los pares, separarse y los adultos de confianza."},
{"titulo": "Laboratorio de la pareja que dura", "ruta": "/laboratorio-de-la-pareja-que-dura/", "tipo": "Psicología positiva",
     "descripcion": "Compromiso, estrés, buenas noticias y un diálogo de escucha."},
{"titulo": "Laboratorio de la memoria cotidiana", "ruta": "/laboratorio-de-la-memoria-cotidiana/", "tipo": "Psicología positiva",
     "descripcion": "La curva del olvido, tus pecados, recordar activamente y un recuerdo destello."},
{"titulo": "Laboratorio de la atención", "ruta": "/laboratorio-de-la-atencion/", "tipo": "Psicología positiva",
     "descripcion": "Tu fiesta de cóctel, un Stroop casero, la multitarea y las pausas."},
{"titulo": "Laboratorio de los dilemas morales", "ruta": "/laboratorio-de-los-dilemas-morales/", "tipo": "Psicología positiva",
     "descripcion": "El tranvía, moral o convención, tus justificaciones y la licencia moral."},
{"titulo": "Laboratorio de la mente animal", "ruta": "/laboratorio-de-la-mente-animal/", "tipo": "Psicología positiva",
     "descripcion": "Observar como Goodall, las pistas que damos, el espejo y el vínculo."},
{"titulo": "Laboratorio de la relación con la comida", "ruta": "/laboratorio-de-la-relacion-con-la-comida/", "tipo": "Psicología positiva",
     "descripcion": "Tus gustos, el asco, comer con emociones y una comida con atención."},
{"titulo": "Laboratorio de la autoestima y el yo", "ruta": "/laboratorio-de-la-autoestima-y-el-yo/", "tipo": "Psicología positiva",
     "descripcion": "Tus tres yoes, de qué depende tu valor, el sociómetro y el efecto foco."},
{"titulo": "Laboratorio del aprendizaje", "ruta": "/laboratorio-del-aprendizaje/", "tipo": "Psicología positiva",
     "descripcion": "Tu mapa cognitivo, una aversión al sabor, el principio de Premack y el miedo que vuelve."},
{"titulo": "Laboratorio de la migración", "ruta": "/laboratorio-de-la-migracion/", "tipo": "Psicología positiva",
     "descripcion": "Tu curva de adaptación, lo que extrañás, tus dos culturas y los vínculos a distancia."},
{"titulo": "Laboratorio de la ayuda y la bondad", "ruta": "/laboratorio-de-la-ayuda-y-la-bondad/", "tipo": "Psicología positiva",
     "descripcion": "Tu círculo de preocupación, cuándo intervenís, un acto de bondad y la cadena."},
{"titulo": "Laboratorio de la mente del bebé", "ruta": "/laboratorio-de-la-mente-del-bebe/", "tipo": "Psicología positiva",
     "descripcion": "Qué mira, cómo imita, qué lo sorprende y qué experimentos hace."},
{"titulo": "Laboratorio de la soledad", "ruta": "/laboratorio-de-la-soledad/", "tipo": "Psicología positiva",
     "descripcion": "Qué soledad sentís, el círculo de la soledad, un paso pequeño y la soledad elegida."},
{"titulo": "Laboratorio de emergencias y desastres", "ruta": "/laboratorio-de-emergencias-y-desastres/", "tipo": "Psicología positiva",
     "descripcion": "Tu trayectoria, los primeros auxilios psicológicos, tu plan y lo que aprendiste."},
{"titulo": "Laboratorio de la persuasión", "ruta": "/laboratorio-de-la-persuasion/", "tipo": "Psicología positiva",
     "descripcion": "Qué te convenció, reconocer la manipulación, el pie en la puerta y lo que repetís."},
{"titulo": "Laboratorio de la comunicación no verbal", "ruta": "/laboratorio-de-la-comunicacion-no-verbal/", "tipo": "Psicología positiva",
     "descripcion": "Tus distancias, el tono, tus primeras impresiones y la mirada."},
{"titulo": "Laboratorio del consumo", "ruta": "/laboratorio-del-consumo/", "tipo": "Psicología positiva",
     "descripcion": "El motivo oculto, maximizar o satisfacer, el señuelo y lo que armaste vos."},
{"titulo": "Laboratorio de los videojuegos", "ruta": "/laboratorio-de-los-videojuegos/", "tipo": "Psicología positiva",
     "descripcion": "Qué tipo de jugador sos, qué te da el juego, señales de alerta y un acuerdo familiar."},
{"titulo": "Laboratorio de la ciudad", "ruta": "/laboratorio-de-la-ciudad/", "tipo": "Psicología positiva",
     "descripcion": "Tu extraño familiar, un espacio descuidado, el ruido y un refugio urbano."},
{"titulo": "Laboratorio de la guerra y el regreso", "ruta": "/laboratorio-de-la-guerra-y-el-regreso/", "tipo": "Psicología positiva",
     "descripcion": "Una carga moral, el regreso, tus apoyos y la memoria."},
{"titulo": "Laboratorio de la pobreza y la desigualdad", "ruta": "/laboratorio-de-la-pobreza-y-la-desigualdad/", "tipo": "Psicología positiva",
     "descripcion": "Cómo explicás la pobreza, la aporofobia, la escasez y lo que se puede hacer."},
{"titulo": "Laboratorio del juego", "ruta": "/laboratorio-del-juego/", "tipo": "Psicología positiva",
     "descripcion": "Tu historia de juego, tu tipo de juego, un rato libre y el juego de los chicos."},
{"titulo": "Laboratorio de la mente y la IA", "ruta": "/laboratorio-de-la-mente-y-la-ia/", "tipo": "Psicología positiva",
     "descripcion": "Cuánto confiás, cuándo verificás, qué le atribuís y su lugar en tus vínculos."},
{"titulo": "Laboratorio de los ambientes extremos", "ruta": "/laboratorio-de-los-ambientes-extremos/", "tipo": "Psicología positiva",
     "descripcion": "Tu kit para el aislamiento, la convivencia, las rutinas y mirar desde lejos."},
{"titulo": "Laboratorio de las multitudes", "ruta": "/laboratorio-de-las-multitudes/", "tipo": "Psicología positiva",
     "descripcion": "Un momento de efervescencia, tu identidad en el grupo, el anonimato y cómo miramos a las masas."},
{"titulo": "Laboratorio del rumor y el chisme", "ruta": "/laboratorio-del-rumor-y-el-chisme/", "tipo": "Psicología positiva",
     "descripcion": "El teléfono descompuesto, para qué chismeás, lo que compartís y una leyenda que creíste."},
{"titulo": "Laboratorio de las altas capacidades", "ruta": "/laboratorio-de-las-altas-capacidades/", "tipo": "Psicología positiva",
     "descripcion": "Qué es la inteligencia, los tres anillos, el aburrimiento y lo que un test no mide."},
{"titulo": "Laboratorio de la atracción", "ruta": "/laboratorio-de-la-atraccion/", "tipo": "Psicología positiva",
     "descripcion": "La primera impresión, la belleza, la similitud y la cercanía."},
{"titulo": "Laboratorio de los sentidos olvidados", "ruta": "/laboratorio-de-los-sentidos/", "tipo": "Psicología positiva",
     "descripcion": "Un olor de tu infancia, tus sabores, el contacto que calma y sentir tu cuerpo."},
{"titulo": "Laboratorio del arrepentimiento", "ruta": "/laboratorio-del-arrepentimiento/", "tipo": "Psicología positiva",
     "descripcion": "Lo que no hiciste, tus tipos de arrepentimiento, comparar hacia abajo y la lección."},
{"titulo": "Laboratorio de genes y ambiente", "ruta": "/laboratorio-de-genes-y-ambiente/", "tipo": "Psicología positiva",
     "descripcion": "Lo que heredaste, lo que cambió el ambiente, los mitos del gen y tu margen de cambio."},
{"titulo": "Laboratorio de la magia", "ruta": "/laboratorio-de-la-magia/", "tipo": "Psicología positiva",
     "descripcion": "Un truco que te sorprendió, tu atención, las elecciones guiadas y las afirmaciones extraordinarias."},
{"titulo": "Laboratorio de la superstición", "ruta": "/laboratorio-de-la-supersticion/", "tipo": "Psicología positiva",
     "descripcion": "Tus cábalas, cuándo aparecen, la ilusión de control y los objetos con «algo»."},
{"titulo": "Laboratorio del juego de azar", "ruta": "/laboratorio-del-juego-de-azar/", "tipo": "Psicología positiva",
     "descripcion": "Tu relación con las apuestas, el casi acierto, la falacia del jugador y los límites."},
{"titulo": "Laboratorio de los hermanos", "ruta": "/laboratorio-de-los-hermanos/", "tipo": "Psicología positiva",
     "descripcion": "Lo que aprendiste, la rivalidad, la familia distinta de cada uno y el vínculo hoy."},
{"titulo": "Laboratorio de la coparentalidad", "ruta": "/laboratorio-de-la-coparentalidad/", "tipo": "Psicología positiva",
     "descripcion": "El vínculo con tu ex, sacar a los chicos del medio, acuerdos mínimos y el progenitor afín."},
{"titulo": "Laboratorio de la lectura", "ruta": "/laboratorio-de-la-lectura/", "tipo": "Psicología positiva",
     "descripcion": "Tu historia como lector, papel o pantalla, la ilusión de comprender y leer con otros."},
{"titulo": "Laboratorio de los objetos", "ruta": "/laboratorio-de-los-objetos/", "tipo": "Psicología positiva",
     "descripcion": "Un objeto que te define, lo que no podés tirar, tus colecciones y los objetos que guardan a alguien."},
{"titulo": "Laboratorio de los abuelos", "ruta": "/laboratorio-de-los-abuelos/", "tipo": "Psicología positiva",
     "descripcion": "Estilos de ser abuelo, historias familiares, el refugio y la dosis justa de cuidado."},
{"titulo": "Laboratorio del llanto", "ruta": "/laboratorio-del-llanto/", "tipo": "Psicología positiva",
     "descripcion": "Lo que aprendiste sobre llorar, la última vez, quién te acompaña y cuando no salen las lágrimas."},
{"titulo": "Laboratorio de la segunda oportunidad", "ruta": "/laboratorio-de-la-segunda-oportunidad/", "tipo": "Psicología positiva",
     "descripcion": "Lo que creés sobre la cárcel, un relato de redención, lo que necesita quien sale y los hijos."},
{"titulo": "Laboratorio del cine", "ruta": "/laboratorio-del-cine/", "tipo": "Psicología positiva",
     "descripcion": "La película que te transportó, el miedo, las películas tristes y los spoilers."},
{"titulo": "Laboratorio del perdón", "ruta": "/laboratorio-del-perdon/", "tipo": "Psicología positiva",
     "descripcion": "Una ofensa que pesa, una disculpa que debés, perdonarte y distinguir perdón de reconciliación."},
{"titulo": "Laboratorio de los nombres", "ruta": "/laboratorio-de-los-nombres/", "tipo": "Psicología positiva",
     "descripcion": "La historia de tu nombre, tus letras, tus apodos y los estereotipos."},
{"titulo": "Laboratorio del lugar", "ruta": "/laboratorio-del-lugar/", "tipo": "Psicología positiva",
     "descripcion": "Un lugar que es parte tuya, lo que extrañás, tus mudanzas y qué hace hogar a tu casa."},
{"titulo": "Laboratorio de la espera", "ruta": "/laboratorio-de-la-espera/", "tipo": "Psicología positiva",
     "descripcion": "Lo que esperás, el tiempo vacío, la incertidumbre y la paciencia."},
{"titulo": "Laboratorio de la voz", "ruta": "/laboratorio-de-la-voz/", "tipo": "Psicología positiva",
     "descripcion": "Una voz que te calma, la llamada pendiente, escuchar al que piensa distinto y tu propia voz."},
{"titulo": "Laboratorio de los regalos y los rituales", "ruta": "/laboratorio-de-los-regalos-y-los-rituales/", "tipo": "Psicología positiva",
     "descripcion": "Un regalo que te marcó, tu próximo regalo, un ritual para una pérdida y los rituales familiares."},
{"titulo": "Laboratorio del orgullo y la humildad", "ruta": "/laboratorio-del-orgullo-y-la-humildad/", "tipo": "Psicología positiva",
     "descripcion": "Un logro propio, una opinión que podrías cambiar, alguien que admirás y tu envidia."},
{"titulo": "Laboratorio del tiempo libre", "ruta": "/laboratorio-del-tiempo-libre/", "tipo": "Psicología positiva",
     "descripcion": "Tu semana de ocio, un hobby, tu ritual de desconexión y la culpa por descansar."},
{"titulo": "Laboratorio de los secretos", "ruta": "/laboratorio-de-los-secretos/", "tipo": "Psicología positiva",
     "descripcion": "Cuánto pesa un secreto, un posible confidente, lo que no se habla y tu privacidad."},
{"titulo": "Laboratorio de los gestos", "ruta": "/laboratorio-de-los-gestos/", "tipo": "Psicología positiva",
     "descripcion": "Tu sonrisa, el contagio del bostezo, las cosquillas y los abrazos de tu semana."},
{"titulo": "Laboratorio de las lenguas", "ruta": "/laboratorio-de-las-lenguas/", "tipo": "Psicología positiva",
     "descripcion": "Quién sos en cada idioma, las palabras que pesan, decidir en otra lengua y la lengua de tu familia."},
{"titulo": "Laboratorio de la lateralidad", "ruta": "/laboratorio-de-la-lateralidad/", "tipo": "Psicología positiva",
     "descripcion": "Tu lado dominante, la historia zurda de tu familia, los zurdos corregidos y el lado de la cuna."},
{"titulo": "Laboratorio del clima y los ritmos", "ruta": "/laboratorio-del-clima-y-los-ritmos/", "tipo": "Psicología positiva",
     "descripcion": "Tu cronotipo, tu jet lag social, el clima y tu ánimo, y tu invierno."},
{"titulo": "Laboratorio del tránsito", "ruta": "/laboratorio-del-transito/", "tipo": "Psicología positiva",
     "descripcion": "Cómo te evaluás como conductor, qué te enoja, tu celular y el cansancio al volante."},
{"titulo": "Laboratorio de la confianza", "ruta": "/laboratorio-de-la-confianza/", "tipo": "Psicología positiva",
     "descripcion": "Tu punto de partida, el juego de la confianza, la billetera perdida y reparar la confianza."},
{"titulo": "Laboratorio de la gratitud", "ruta": "/laboratorio-de-la-gratitud/", "tipo": "Psicología positiva",
     "descripcion": "Contar bendiciones, tres cosas buenas, una carta de gratitud y gracias en lo cotidiano."},
{"titulo": "Laboratorio del canto", "ruta": "/laboratorio-del-canto/", "tipo": "Psicología positiva",
     "descripcion": "Tu historia con cantar, las canciones de tu infancia, cantar con otros y probar sin miedo."},
{"titulo": "Laboratorio del apuro", "ruta": "/laboratorio-del-apuro/", "tipo": "Psicología positiva",
     "descripcion": "Cuánto tardás de verdad, tu falacia de la planificación, tu puntualidad y tu hambre de tiempo."},
{"titulo": "Laboratorio de la mesa", "ruta": "/laboratorio-de-la-mesa/", "tipo": "Psicología positiva",
     "descripcion": "Con quién comés, tu comida reconfortante, comer sin pantallas y la mesa de tu infancia."},
{"titulo": "Laboratorio de los tatuajes", "ruta": "/laboratorio-de-los-tatuajes/", "tipo": "Psicología positiva",
     "descripcion": "La historia de un tatuaje, tu cuerpo, un tatuaje en memoria y vos en diez años."},
{"titulo": "Laboratorio del silencio", "ruta": "/laboratorio-del-silencio/", "tipo": "Psicología positiva",
     "descripcion": "Los silencios incómodos, la ley del hielo, cuando te ignoraron y el silencio elegido."},
{"titulo": "Laboratorio de las fechas", "ruta": "/laboratorio-de-las-fechas/", "tipo": "Psicología positiva",
     "descripcion": "Tu nuevo comienzo, un propósito, tu cumpleaños y las fechas que te remueven."},
{"titulo": "Laboratorio del hincha", "ruta": "/laboratorio-del-hincha/", "tipo": "Psicología positiva",
     "descripcion": "Tu camiseta, ganamos o perdieron, el partido que viste distinto y tu cuerpo en una final."},
{"titulo": "Laboratorio de la estatura", "ruta": "/laboratorio-de-la-estatura/", "tipo": "Psicología positiva",
     "descripcion": "Tu estatura, el estatus y la altura, tus preferencias y los mitos."},
{"titulo": "Laboratorio de la familia política", "ruta": "/laboratorio-de-la-familia-politica/", "tipo": "Psicología positiva",
     "descripcion": "Tu relación con tus suegros, los sentimientos mixtos, los límites y los triángulos."},
{"titulo": "Laboratorio de la queja", "ruta": "/laboratorio-de-la-queja/", "tipo": "Psicología positiva",
     "descripcion": "Para qué te quejás, la charla en círculo, de crítica a queja y salir de la rumiación."},
{"titulo": "Laboratorio de las propinas", "ruta": "/laboratorio-de-las-propinas/", "tipo": "Psicología positiva",
     "descripcion": "De qué depende cuánto dejás, los pequeños gestos, la reciprocidad y las normas."},
{"titulo": "Laboratorio de los exámenes", "ruta": "/laboratorio-de-los-examenes/", "tipo": "Psicología positiva",
     "descripcion": "Tu ansiedad, escribir las preocupaciones, los nervios como energía y el plan de estudio."},
{"titulo": "Laboratorio de la entrevista de trabajo", "ruta": "/laboratorio-de-la-entrevista-de-trabajo/", "tipo": "Psicología positiva",
     "descripcion": "Tus ejemplos, los primeros minutos, la ansiedad y tu defecto real."},
{"titulo": "Laboratorio de pedir ayuda", "ruta": "/laboratorio-de-pedir-ayuda/", "tipo": "Psicología positiva",
     "descripcion": "Qué te frena, cuántos dirían que sí, a quién pedir consejo y el primer paso."},
{"titulo": "Laboratorio de la donación", "ruta": "/laboratorio-de-la-donacion/", "tipo": "Psicología positiva",
     "descripcion": "Qué te mueve a dar, la cara y la cifra, el brillo cálido y tu decisión."},
{"titulo": "Laboratorio de la jubilación", "ruta": "/laboratorio-de-la-jubilacion/", "tipo": "Psicología positiva",
     "descripcion": "Tu fase, lo que te daba el trabajo, la pareja y un proyecto con sentido."},
{"titulo": "Laboratorio de las reuniones", "ruta": "/laboratorio-de-las-reuniones/", "tipo": "Psicología positiva",
     "descripcion": "Tu semana de reuniones, rediseñar una, que todos hablen y las videollamadas."},
{"titulo": "Laboratorio de las promesas", "ruta": "/laboratorio-de-las-promesas/", "tipo": "Psicología positiva",
     "descripcion": "Cómo prometés, una promesa pendiente, tus plazos y reparar una promesa rota."},
{"titulo": "Laboratorio de decir que no", "ruta": "/laboratorio-de-decir-que-no/", "tipo": "Psicología positiva",
     "descripcion": "Tu estilo, un sí que te pesa, tu no claro y lo que temés."},
{"titulo": "Laboratorio de los elogios", "ruta": "/laboratorio-de-los-elogios/", "tipo": "Psicología positiva",
     "descripcion": "Un cumplido que no dijiste, del rasgo al proceso, recibir y agradecer."},
{"titulo": "Laboratorio del café", "ruta": "/laboratorio-del-cafe/", "tipo": "Psicología positiva",
     "descripcion": "Tu consumo, un día sin cafeína, ansiedad y sueño, y el ritual."},
{"titulo": "Laboratorio del trabajo nuevo", "ruta": "/laboratorio-del-trabajo-nuevo/", "tipo": "Psicología positiva",
     "descripcion": "Tus tres claves, lo que aportás, tus preguntas y a quién pedir guía."},
{"titulo": "Laboratorio de las interrupciones", "ruta": "/laboratorio-de-las-interrupciones/", "tipo": "Psicología positiva",
     "descripcion": "De dónde vienen, un plan de retorno, qué silenciar y el celular lejos."},
{"titulo": "Laboratorio de la siesta", "ruta": "/laboratorio-de-la-siesta/", "tipo": "Psicología positiva",
     "descripcion": "Tu siesta, cómo te despertás, para qué y un plan para probar."},
{"titulo": "Laboratorio del trabajo por turnos", "ruta": "/laboratorio-del-trabajo-por-turnos/", "tipo": "Psicología positiva",
     "descripcion": "Tu sueño, la luz, una siesta antes y el tiempo juntos."},
{"titulo": "Laboratorio del alcohol", "ruta": "/laboratorio-del-alcohol/", "tipo": "Psicología positiva",
     "descripcion": "Tu consumo, lo que esperás, el «todos toman» y un plan para salir."},
{"titulo": "Laboratorio de las fotos", "ruta": "/laboratorio-de-las-fotos/", "tipo": "Psicología positiva",
     "descripcion": "Para quién, mirar antes, una foto y su recuerdo, y elegir para volver."},
{"titulo": "Laboratorio de hablar en público", "ruta": "/laboratorio-de-hablar-en-publico/", "tipo": "Psicología positiva",
     "descripcion": "Lo que temés, lo que se nota, una escalera de práctica, muletillas y gestos."},
{"titulo": "Laboratorio de caminar", "ruta": "/laboratorio-de-caminar/", "tipo": "Psicología positiva",
     "descripcion": "Caminar para pensar, para el ánimo, con verde y con alguien."},
{"titulo": "Laboratorio del campo analítico", "ruta": "/laboratorio-del-campo-analitico/", "tipo": "Psicología positiva",
     "descripcion": "Lo que otro te hace sentir, el campo que arman dos, el baluarte de un vínculo y tu estilo al hablar."},
{"titulo": "Laboratorio de la culpa y la migración", "ruta": "/laboratorio-de-la-culpa-y-la-migracion/", "tipo": "Psicología positiva",
     "descripcion": "Culpa que castiga o repara, volverte lo que otro proyecta, los duelos de migrar y lo que llevás."},
{"titulo": "Laboratorio de lo vincular", "ruta": "/laboratorio-de-lo-vincular/", "tipo": "Psicología positiva",
     "descripcion": "Lo ajeno del otro, los acuerdos implícitos, lo que te ata y te sostiene y tus recursos sanos."},
{"titulo": "Laboratorio del jugar y la subjetividad", "ruta": "/laboratorio-del-jugar-y-la-subjetividad/", "tipo": "Psicología positiva",
     "descripcion": "Los juegos de tu infancia, antes de etiquetar a un niño, tu autoestima y las palabras que repetís."},
{"titulo": "Laboratorio del reconocimiento mutuo", "ruta": "/laboratorio-del-reconocimiento-mutuo/", "tipo": "Psicología positiva",
     "descripcion": "Reconocer y ser reconocido, salir del «vos me hacés», construir un tercero y distinguir rendirse de someterse."},
{"titulo": "Laboratorio de los estados del self", "ruta": "/laboratorio-de-los-estados-del-self/", "tipo": "Psicología positiva",
     "descripcion": "Tus estados del self, estar en los espacios, lo que nunca pusiste en palabras y lo que sentís como no-yo."},
{"titulo": "Laboratorio de las rupturas y reparaciones", "ruta": "/laboratorio-de-las-rupturas-y-reparaciones/", "tipo": "Psicología positiva",
     "descripcion": "Retirarse o confrontar, metacomunicar, tu círculo vicioso y qué está pasando acá."},
{"titulo": "Laboratorio de los momentos de encuentro", "ruta": "/laboratorio-de-los-momentos-de-encuentro/", "tipo": "Psicología positiva",
     "descripcion": "Un momento presente, un momento de encuentro, tu ensoñación y ritual y espontaneidad."},
{"titulo": "Laboratorio de las necesidades del self", "ruta": "/laboratorio-de-las-necesidades-del-self/", "tipo": "Psicología positiva",
     "descripcion": "Tu mapa de selfobjetos, el brillo en los ojos, lo que te hiere y tus ambiciones e ideales."},
{"titulo": "Laboratorio de la empatía y la respuesta óptima", "ruta": "/laboratorio-de-la-empatia-y-la-respuesta-optima/", "tipo": "Psicología positiva",
     "descripcion": "Introspección vicaria, ruptura y reparación, la respuesta que necesitabas y el borde que avanza."},
{"titulo": "Laboratorio de la intersubjetividad", "ruta": "/laboratorio-de-la-intersubjetividad/", "tipo": "Psicología positiva",
     "descripcion": "Tus principios organizadores, un conflicto desde dos mundos, la acomodación y escuchar con confianza."},
{"titulo": "Laboratorio de la motivación y el vínculo temprano", "ruta": "/laboratorio-de-la-motivacion-y-el-vinculo-temprano/", "tipo": "Psicología positiva",
     "descripcion": "Tus sistemas motivacionales, regulación y reparación, la escisión vertical y el deseo detrás del desánimo."},
{"titulo": "Laboratorio de la fantasía inconsciente", "ruta": "/laboratorio-de-la-fantasia-inconsciente/", "tipo": "Psicología positiva",
     "descripcion": "La escena detrás de un miedo, cuando el símbolo se vuelve la cosa, la máscara que protege y cuando mejorar da culpa."},
{"titulo": "Laboratorio de la transferencia y los refugios psíquicos", "ruta": "/laboratorio-de-la-transferencia-y-los-refugios-psiquicos/", "tipo": "Psicología positiva",
     "descripcion": "Lo que el otro te hace sentir, la escena que armás, tus refugios psíquicos y la voz que ataca lo que necesitás."},
{"titulo": "Laboratorio de la piel psíquica y la observación", "ruta": "/laboratorio-de-la-piel-psiquica-y-la-observacion/", "tipo": "Psicología positiva",
     "descripcion": "Lo que te sostiene, tu segunda piel, observar sin interpretar y la belleza que conmueve."},
{"titulo": "Laboratorio de los independientes", "ruta": "/laboratorio-de-los-independientes/", "tipo": "Psicología positiva",
     "descripcion": "Una vida propia, lo sabido no pensado, tus objetos transformacionales y el tercer espacio."},
{"titulo": "Laboratorio del significante", "ruta": "/laboratorio-del-significante/", "tipo": "Psicología positiva",
     "descripcion": "Las palabras que te nombraron, el estadio del espejo, los tres registros y los equívocos de tu lengua."},
{"titulo": "Laboratorio del deseo y el goce", "ruta": "/laboratorio-del-deseo-y-el-goce/", "tipo": "Psicología positiva",
     "descripcion": "Necesidad, demanda y deseo, qué quiere el Otro de mí, un goce que se repite y lo que causa tu deseo."},
{"titulo": "Laboratorio de la herencia y el Nombre del Padre", "ruta": "/laboratorio-de-la-herencia-y-el-nombre-del-padre/", "tipo": "Psicología positiva",
     "descripcion": "El niño maravilloso, reconquistar la herencia, el lugar que te ofrecieron y la función que pone límite."},
{"titulo": "Laboratorio del sujeto y el lazo social", "ruta": "/laboratorio-del-sujeto-y-el-lazo-social/", "tipo": "Psicología positiva",
     "descripcion": "Los cuatro discursos, la identidad en el mercado, la soledad común y el «sé muy bien, pero aun así»."},
{"titulo": "Laboratorio del ego y el despertar", "ruta": "/laboratorio-del-ego-y-el-despertar/", "tipo": "Psicología positiva",
     "descripcion": "Ser alguien antes de ser nadie, pensamientos sin pensador, volver a la fuente y un vacío que solés tapar."},
{"titulo": "Laboratorio de la práctica con corazón", "ruta": "/laboratorio-de-la-practica-con-corazon/", "tipo": "Psicología positiva",
     "descripcion": "RAIN con una emoción difícil, después del éxtasis, las siete prácticas y el servicio."},
{"titulo": "Laboratorio del discernimiento espiritual", "ruta": "/laboratorio-del-discernimiento-espiritual/", "tipo": "Psicología positiva",
     "descripcion": "Criterios de una espiritualidad sana, problemas religiosos o espirituales, la sed de plenitud y muchas cumbres."},
{"titulo": "Laboratorio de la coraza y los segmentos", "ruta": "/laboratorio-de-la-coraza-y-los-segmentos/", "tipo": "Psicología positiva",
     "descripcion": "Los siete segmentos de Reich y Navarro, un recorrido suave, la historia de una tensión y una mirada crítica."},
{"titulo": "Laboratorio de la energía y el carácter", "ruta": "/laboratorio-de-la-energia-y-el-caracter/", "tipo": "Psicología positiva",
     "descripcion": "Máscara y núcleo, centrarse, enraizarse y enfrentar, músculos tensos o rendidos y lo que quedó sin digerir."},
{"titulo": "Laboratorio de la conciencia sensorial", "ruta": "/laboratorio-de-la-conciencia-sensorial/", "tipo": "Psicología positiva",
     "descripcion": "Un acto simple, la respiración perceptible, tu relación con la gravedad y una emoción en movimiento."},
{"titulo": "Laboratorio del cuerpo y la memoria", "ruta": "/laboratorio-del-cuerpo-y-la-memoria/", "tipo": "Psicología positiva",
     "descripcion": "Frenos y aceleradores, lo que el cuerpo recuerda, las cinco necesidades básicas y el cuerpo en relación."},
{"titulo": "Laboratorio del contacto y el self", "ruta": "/laboratorio-del-contacto-y-el-self/", "tipo": "Psicología positiva",
     "descripcion": "Las fases del contacto, tus funciones de contacto, dónde se corta tu ciclo y los personajes que te habitan."},
{"titulo": "Laboratorio de la Gestalt relacional", "ruta": "/laboratorio-de-la-gestalt-relacional/", "tipo": "Psicología positiva",
     "descripcion": "El diálogo en un vínculo, tu situación como campo, quién sos según la situación y lo que falta."},
{"titulo": "Laboratorio del cuerpo y la creatividad", "ruta": "/laboratorio-del-cuerpo-y-la-creatividad/", "tipo": "Psicología positiva",
     "descripcion": "Un experimento creativo, lo que no podés cambiar, el diálogo con una parte del cuerpo y el vacío fértil."},
{"titulo": "Laboratorio de la inoculación de estrés", "ruta": "/laboratorio-de-la-inoculacion-de-estres/", "tipo": "Psicología positiva",
     "descripcion": "El perfil multimodal, la escala de malestar, las autoinstrucciones y un plan para prepararse ante el estrés."},
{"titulo": "Laboratorio de la metacognición", "ruta": "/laboratorio-de-la-metacognicion/", "tipo": "Psicología positiva",
     "descripcion": "Creencias sobre la preocupación, la atención, la responsabilidad y las conductas impulsadas por la emoción."},
{"titulo": "Laboratorio cognitivo constructivista", "ruta": "/laboratorio-cognitivo-constructivista/", "tipo": "Psicología positiva",
     "descripcion": "La moviola, experiencia y explicación, los procesos centrales y el cambio como desorden."},
{"titulo": "Laboratorio de la escuela de Milán", "ruta": "/laboratorio-de-la-escuela-de-milan/", "tipo": "Psicología positiva",
     "descripcion": "Hipótesis sistémicas, connotación positiva, curiosidad e irreverencia y un ritual familiar."},
{"titulo": "Laboratorio de las generaciones y el ciclo vital", "ruta": "/laboratorio-de-las-generaciones-y-el-ciclo-vital/", "tipo": "Psicología positiva",
     "descripcion": "El libro de lo dado y recibido, la parentificación, la exoneración, el ciclo vital familiar y el juego."},
{"titulo": "Laboratorio de la conversación colaborativa", "ruta": "/laboratorio-de-la-conversacion-colaborativa/", "tipo": "Psicología positiva",
     "descripcion": "La posición de no saber, un equipo reflexivo, todas las voces y la nutrición relacional."},
{"titulo": "Laboratorio del tiempo limitado", "ruta": "/laboratorio-del-tiempo-limitado/", "tipo": "Psicología positiva",
     "descripcion": "El tema central de Mann, los finales, la experiencia emocional correctiva y la motivación para cambiar."},
{"titulo": "Laboratorio de los patrones relacionales", "ruta": "/laboratorio-de-los-patrones-relacionales/", "tipo": "Psicología positiva",
     "descripcion": "El tema relacional de Luborsky, el patrón cíclico de Strupp y Binder y los roles recíprocos de Ryle."},
{"titulo": "Laboratorio de la crisis y el foco interpersonal", "ruta": "/laboratorio-de-la-crisis-y-el-foco-interpersonal/", "tipo": "Psicología positiva",
     "descripcion": "El hecho precipitante de Bellak, las fases del estrés de Horowitz y las áreas de la terapia interpersonal."},
{"titulo": "Laboratorio de fenomenología y daseinsanálisis", "ruta": "/laboratorio-de-fenomenologia-y-daseinsanalisis/", "tipo": "Psicología positiva",
     "descripcion": "Describir sin explicar, las cuatro dimensiones de van Deurzen, un sueño según Boss y tu visión del mundo."},
{"titulo": "Laboratorio de la presencia y el encuentro", "ruta": "/laboratorio-de-la-presencia-y-el-encuentro/", "tipo": "Psicología positiva",
     "descripcion": "La presencia de Bugental, la autorrevelación de Jourard, la soledad de Moustakas y el asombro de Schneider."},
{"titulo": "Laboratorio del curso de la vida y la madurez", "ruta": "/laboratorio-del-curso-de-la-vida-y-la-madurez/", "tipo": "Psicología positiva",
     "descripcion": "Las metas de Bühler, la madurez de Allport, las situaciones límite de Jaspers y la conexión creativa."},
    {"titulo": "Laboratorio de la motivación y la autodeterminación", "ruta": "/laboratorio-de-la-motivacion-y-la-autodeterminacion/", "tipo": "Psicología positiva",
     "descripcion": "Autonomía, competencia y vinculación, el continuo de la motivación, apoyar la autonomía de otro y tus metas, con Deci y Ryan."},
    {"titulo": "Laboratorio de la esperanza y la resiliencia", "ruta": "/laboratorio-de-la-esperanza-y-la-resiliencia/", "tipo": "Psicología positiva",
     "descripcion": "Metas, caminos y agencia con Snyder, el ABCDE de Seligman, los sistemas de protección de Masten y las emociones de Fredrickson."},
    {"titulo": "Laboratorio del sentido y la psicoterapia positiva", "ruta": "/laboratorio-del-sentido-y-la-psicoterapia-positiva/", "tipo": "Psicología positiva",
     "descripcion": "Presencia y búsqueda de sentido, los cuatro pilares, el modelo PURE, la presentación positiva y un recuerdo abierto."},
    {"titulo": "Humanista nivel 1: convertirse en persona", "ruta": "/laboratorio-humanista-rogers/", "tipo": "Humanista · Nivel básico",
     "descripcion": "Rogers: condiciones de valía, congruencia, la brújula interna y la persona en pleno funcionamiento."},
    {"titulo": "Humanista nivel 2: necesidades y crecimiento", "ruta": "/laboratorio-humanista-necesidades/", "tipo": "Humanista · Nivel medio",
     "descripcion": "Maslow: mapa de necesidades, falta o crecimiento, los valores del ser, y el focusing de Gendlin."},
    {"titulo": "Humanista nivel 3: las preguntas existenciales", "ruta": "/laboratorio-humanista-existencial/", "tipo": "Humanista · Nivel avanzado",
     "descripcion": "Yalom: la muerte, la libertad, el aislamiento y el sentido."},
    {"titulo": "ACT nivel 1: abrirse", "ruta": "/laboratorio-act-abierto/", "tipo": "ACT · Nivel básico",
     "descripcion": "Aceptación y defusión: las arenas movedizas, el costo de evitar, hacer lugar, nombrar la historia y la palabra repetida."},
    {"titulo": "ACT nivel 2: estar consciente", "ruta": "/laboratorio-act-consciente/", "tipo": "ACT · Nivel medio",
     "descripcion": "El momento presente y el yo observador: notar que notás, el tablero de ajedrez y el cielo y el clima."},
    {"titulo": "ACT nivel 3: comprometerse", "ruta": "/laboratorio-act-comprometido/", "tipo": "ACT · Nivel avanzado",
     "descripcion": "Valores en cada área, los pasajeros del colectivo, de FEAR a DARE y la acción comprometida."},
    {"titulo": "Logoterapia nivel 1: la voluntad de sentido", "ruta": "/laboratorio-logoterapia-voluntad-de-sentido/", "tipo": "Logoterapia · Nivel básico",
     "descripcion": "El vacío existencial, autodistanciamiento y autotrascendencia, según Frankl."},
    {"titulo": "Logoterapia nivel 2: las técnicas", "ruta": "/laboratorio-logoterapia-tecnicas/", "tipo": "Logoterapia · Nivel medio",
     "descripcion": "Intención paradójica para la ansiedad anticipatoria y derreflexión para salir de la hiperreflexión."},
    {"titulo": "Logoterapia nivel 3: el optimismo trágico", "ruta": "/laboratorio-logoterapia-optimismo-tragico/", "tipo": "Logoterapia · Nivel avanzado",
     "descripcion": "La tríada trágica (dolor, culpa y muerte), los valores de actitud y el granero del pasado."},
    {"titulo": "Recorrido psicoanalítico", "ruta": "/laboratorio-recorrido-psicoanalitico/", "tipo": "Psicoanálisis · Puerta de entrada",
     "descripcion": "De Freud a Winnicott en tres niveles, con mitos sobre el psicoanálisis y laboratorios relacionados."},
    {"titulo": "Psicoanálisis nivel 1: el inconsciente cotidiano", "ruta": "/laboratorio-psicoanalisis-freud/", "tipo": "Psicoanálisis · Nivel básico",
     "descripcion": "Actos fallidos, mecanismos de defensa y la compulsión a repetir, con Sigmund y Anna Freud."},
    {"titulo": "Psicoanálisis nivel 3: amor, odio y verdadero self", "ruta": "/laboratorio-psicoanalisis-klein-winnicott/", "tipo": "Psicoanálisis · Nivel avanzado",
     "descripcion": "Escisión e integración, reparación, verdadero y falso self y la capacidad de estar solo, con Klein y Winnicott."},
    {"titulo": "Laboratorio de terapia de esquemas", "ruta": "/laboratorio-de-esquemas/", "tipo": "Esquemas",
     "descripcion": "Los 18 esquemas de Jeffrey Young, los modos y un diálogo entre el crítico y el adulto sano."},
    {"titulo": "Compasión nivel 1: los tres sistemas", "ruta": "/laboratorio-compasion-tres-sistemas/", "tipo": "Compasión",
     "descripcion": "Paul Gilbert: amenaza, logro y calma, la respiración de ritmo calmante y el lugar seguro."},
    {"titulo": "Compasión nivel 2: el yo compasivo", "ruta": "/laboratorio-compasion-yo-compasivo/", "tipo": "Compasión",
     "descripcion": "Las cualidades del yo compasivo y la diferencia entre atacarse y corregirse con compasión."},
    {"titulo": "Compasión nivel 3: los tres flujos", "ruta": "/laboratorio-compasion-tres-flujos/", "tipo": "Compasión",
     "descripcion": "Compasión hacia otros, desde otros y hacia uno, y los miedos a la compasión."},
    {"titulo": "Laboratorio de mentalización", "ruta": "/laboratorio-de-mentalizacion/", "tipo": "Mentalización",
     "descripcion": "Bateman y Fonagy: entender la mente propia y la ajena, pausar y rebobinar, la confianza epistémica."},
    {"titulo": "Laboratorio de psicodrama", "ruta": "/laboratorio-de-psicodrama/", "tipo": "Psicodrama",
     "descripcion": "Moreno en la escena: soliloquio, doble, espejo e inversión de roles, adaptados para hacer a solas."},
    {"titulo": "Laboratorio de terapia focalizada en las emociones", "ruta": "/laboratorio-focalizado-en-las-emociones/", "tipo": "Emociones",
     "descripcion": "Leslie Greenberg: emociones primarias, secundarias e instrumentales, y cambiar emoción con emoción."},
    {"titulo": "Sistémica nivel 2: Bowen y la diferenciación", "ruta": "/laboratorio-sistemica-bowen/", "tipo": "Sistémico",
     "descripcion": "Diferenciación del self, triángulos, corte emocional y la posición del yo."},
    {"titulo": "Sistémica nivel 3: soluciones intentadas y cambio", "ruta": "/laboratorio-sistemica-comunicacion/", "tipo": "Sistémico",
     "descripcion": "Palo Alto: cuando lo que hacemos para resolver un problema lo mantiene. Cambio 1 y cambio 2."},
    {"titulo": "Narrativa nivel 2: reautoría", "ruta": "/laboratorio-narrativa-reautoria/", "tipo": "Narrativo",
     "descripcion": "Michael White: los paisajes de la acción y de la identidad, engrosar historias y re-membranza."},
    {"titulo": "Narrativa nivel 3: testigos y documentos", "ruta": "/laboratorio-narrativa-testigos/", "tipo": "Narrativo",
     "descripcion": "Ceremonias de definición, cartas narrativas, certificados y el andamiaje de las preguntas."},
    {"titulo": "Meditaciones del corazón", "ruta": "/laboratorio-meditaciones-del-corazon/", "tipo": "Meditación · Puerta de entrada",
     "descripcion": "Amor bondadoso, compasión, alegría empática y ecuanimidad: las cuatro moradas y sus enemigos."},
    {"titulo": "Amor bondadoso (metta)", "ruta": "/laboratorio-de-amor-bondadoso/", "tipo": "Meditación · Nivel 1",
     "descripcion": "Desear el bien, a vos y a los demás, con frases guiadas para seis destinatarios."},
    {"titulo": "Compasión y tonglen", "ruta": "/laboratorio-de-compasion-y-tonglen/", "tipo": "Meditación · Nivel 2",
     "descripcion": "Karuna y tonglen con la psicología de la compasión: empatía, autocompasión, miedos y quienes cuidan."},
    {"titulo": "Alegría empática (mudita)", "ruta": "/laboratorio-de-alegria-empatica/", "tipo": "Meditación · Nivel 3",
     "descripcion": "Alegrarse por el bien ajeno: la envidia, las buenas noticias de otros y saborear."},
    {"titulo": "Ecuanimidad (upekkha)", "ruta": "/laboratorio-de-ecuanimidad/", "tipo": "Meditación · Nivel 4",
     "descripcion": "Paz y serenidad sin indiferencia: los ocho vientos, lo que depende de vos y la montaña."},
    {"titulo": "Laboratorio de paz interior", "ruta": "/laboratorio-de-paz-interior/", "tipo": "Paz · Puerta de entrada",
     "descripcion": "Paz o anestesia, siete escuelas y siete puertas, del «tengo que» al «preferiría», lo que depende de vos y respirar con frases."},
    {"titulo": "Paz en los vínculos", "ruta": "/laboratorio-de-paz-en-los-vinculos/", "tipo": "Paz · Vínculos",
     "descripcion": "Discutir sin romperse: los cuatro jinetes de Gottman, la pausa, el arranque suave, la reparación y la posición del yo."},
    {"titulo": "Calma en la tormenta", "ruta": "/laboratorio-calma-en-la-tormenta/", "tipo": "Paz · Acompañar",
     "descripcion": "Dar paz a otros aunque estés mal: regularte primero, frases que calman, observar, escuchar, conectar y cuidarte después."},
    {"titulo": "Cultura de paz", "ruta": "/laboratorio-de-cultura-de-paz/", "tipo": "Paz · Convivir",
     "descripcion": "Las tres violencias de Galtung, paz positiva, metas comunes, transformar un conflicto y una conversación restaurativa."},
    {"titulo": "Laboratorio de apego seguro", "ruta": "/laboratorio-de-apego-seguro/", "tipo": "Apego · Puerta de entrada",
     "descripcion": "Tu lugar en el mapa, refugio y base, subir o bajar el volumen, tus modelos internos y contar tu historia con coherencia."},
    {"titulo": "Del apego ansioso a la seguridad", "ruta": "/laboratorio-del-apego-ansioso/", "tipo": "Apego · Ansioso",
     "descripcion": "La alarma en el cuerpo, hechos e historias, de la protesta al pedido directo, tolerar la espera y ser tu propio refugio."},
    {"titulo": "Del apego evitativo a la seguridad", "ruta": "/laboratorio-del-apego-evitativo/", "tipo": "Apego · Evitativo",
     "descripcion": "Estrategias de distancia, el cuerpo que sí siente, dosis de cercanía, irse avisando y quedarse cuando el otro sufre."},
    {"titulo": "Apego temeroso y desorganizado", "ruta": "/laboratorio-del-apego-temeroso-y-desorganizado/", "tipo": "Apego · Temeroso",
     "descripcion": "Querer y temer a la vez: volver al presente, tu ventana de tolerancia, el vaivén, dos partes y personas seguras."},
    {"titulo": "Seguridad en la pareja", "ruta": "/laboratorio-de-seguridad-en-la-pareja/", "tipo": "Apego · Pareja",
     "descripcion": "El baile del que persigue y el que se aleja, girar hacia el otro, la conversación de apego, rituales y acuerdos."},
    {"titulo": "Mi plan de seguridad", "ruta": "/laboratorio-plan-de-seguridad/", "tipo": "Prevención del suicidio",
     "descripcion": "Un plan para momentos de crisis, basado en Stanley y Brown: señales, a quién llamar y cómo cuidarte."},
    {"titulo": "Alcohol y otros consumos", "ruta": "/laboratorio-de-alcohol-y-consumos/", "tipo": "Consumos",
     "descripcion": "El AUDIT-C, las unidades, la entrevista motivacional, el impulso y cómo reducir daños."},
    {"titulo": "Ataques de pánico", "ruta": "/laboratorio-de-ataques-de-panico/", "tipo": "Pánico",
     "descripcion": "El círculo del pánico de Clark, las conductas de seguridad y la exposición a las sensaciones."},
    {"titulo": "Insomnio (TCC-I)", "ruta": "/laboratorio-de-insomnio/", "tipo": "Sueño · TCC-I",
     "descripcion": "Diario de sueño con ventana calculada, control de estímulos y restricción del sueño."},
    {"titulo": "Resolver problemas", "ruta": "/laboratorio-de-resolucion-de-problemas/", "tipo": "Resolución de problemas",
     "descripcion": "Un resolvedor guiado en seis pasos, basado en la terapia de D'Zurilla y Nezu y en el programa de la OMS."},
    {"titulo": "Laboratorio de psicoterapia breve focalizada", "ruta": "/laboratorio-de-psicoterapia-breve-focalizada/", "tipo": "Psicoterapia breve",
     "descripcion": "Las ideas de Héctor Fiorini: el foco, la situación, las funciones del yo, las intervenciones y el psiquismo creador, para ensayar sobre tu propia consulta."},
    {"titulo": "El foco y la situación (Fiorini, nivel 1)", "ruta": "/laboratorio-fiorini-el-foco/", "tipo": "Psicoterapia breve",
     "descripcion": "Del motivo de consulta al conflicto nuclear, los planos de la situación y un foco que cambia, según Héctor Fiorini."},
    {"titulo": "El yo y las intervenciones (Fiorini, nivel 2)", "ruta": "/laboratorio-fiorini-intervenciones/", "tipo": "Psicoterapia breve",
     "descripcion": "Las funciones del yo, las once intervenciones verbales del terapeuta, el encuadre y la relación de trabajo."},
    {"titulo": "El psiquismo creador (Fiorini, nivel 3)", "ruta": "/laboratorio-fiorini-psiquismo-creador/", "tipo": "Psicoterapia breve",
     "descripcion": "Los procesos terciarios, la tópica de lo dado a lo posible, forma y movimiento, las fases de la creación y el proyecto."},
    {"titulo": "Qué pasa en un psicodiagnóstico", "ruta": "/laboratorio-del-psicodiagnostico/", "tipo": "Evaluación psicológica",
     "descripcion": "El proceso de evaluación paso a paso: la entrevista, las técnicas psicométricas y proyectivas, tus derechos, la devolución y el informe."},
    {"titulo": "Laboratorio de Platón", "ruta": "/laboratorio-de-platon/", "tipo": "Filosofía",
     "descripcion": "La caverna, el carro alado del alma, el diálogo socrático, Eros y el conocete a vos mismo, como ejercicios de pensamiento."},
    {"titulo": "Naturaleza y psique: laboratorio de estar afuera", "ruta": "/laboratorio-de-naturaleza-y-psique/", "tipo": "Psicología ambiental",
     "descripcion": "Doce estaciones desde la psicología: caminar, mirar, plantas, aves, animales de compañía y duelo ecológico, con fuentes verificadas y sus límites."},
    {"titulo": "Separarse sin perderse", "ruta": "/laboratorio-separarse-sin-perderse/", "tipo": "Transiciones de vida",
     "descripcion": "Siete estaciones para una separación con conflicto: pérdida ambigua, lo que depende de vos, la bronca, la culpa, el perdón, los valores y los hijos."},
    {"titulo": "Conflicto alto y seguridad en la separación", "ruta": "/laboratorio-conflicto-alto-y-seguridad/", "tipo": "Seguridad y conflicto",
     "descripcion": "Siete estaciones prácticas para una separación con violencia o conflicto alto: seguridad, documentar, control, escribir breve y firme, hijos y apoyo."},
    {"titulo": "Laboratorio de las fortalezas: seis virtudes en práctica", "ruta": "/laboratorio-de-fortalezas-y-virtudes/", "tipo": "Psicología positiva",
     "descripcion": "Una práctica para cada una de las 24 fortalezas de Peterson y Seligman, su sombra cuando se usan de más y mitos, con fuentes y límites."},
    {"titulo": "Laboratorio de mi mejor versión", "ruta": "/laboratorio-mi-mejor-version/", "tipo": "Psicología positiva",
     "descripcion": "Los yo posibles, escribir tu mejor yo posible, el ideal de quién, el perfeccionismo, los valores y un cuestionario sin puntaje."},
    {"titulo": "Laboratorio de Wundt", "ruta": "/laboratorio-de-wundt/", "tipo": "Historia de la psicología",
     "descripcion": "El laboratorio de Leipzig, la introspección entrenada, las tres dimensiones del sentimiento y un registro de autoobservación."},
    {"titulo": "Laboratorio de inteligencias múltiples", "ruta": "/laboratorio-de-inteligencias-multiples/", "tipo": "Aprendizaje",
     "descripcion": "Las ocho inteligencias de Gardner, lo que dice la evidencia y un ejercicio de reflexión sobre fortalezas."},
    {"titulo": "Laboratorio de psicoterapia integrativa", "ruta": "/laboratorio-de-psicoterapia-integrativa/", "tipo": "Enfoques",
     "descripcion": "Factores comunes, vías de integración, etapas del cambio y un formulario para pensar qué necesitás de una terapia."},
    {"titulo": "Laboratorio de flexibilidad yoica", "ruta": "/laboratorio-de-flexibilidad-yoica/", "tipo": "Autoconocimiento",
     "descripcion": "Las tres sillas, otras explicaciones posibles, el diálogo con tus voces internas y tus defensas."},
    {"titulo": "Laboratorio de la sabiduría de las emociones", "ruta": "/laboratorio-de-la-sabiduria-de-las-emociones/", "tipo": "Emociones",
     "descripcion": "Inspirado en Norberto Levy: leer el miedo, el enojo, la culpa, la envidia y la vergüenza como señales de un problema a resolver."},
    {"titulo": "Laboratorio de emociones", "ruta": "/laboratorio-de-emociones/", "tipo": "Emociones",
     "descripcion": "Un mapa para ponerle nombre a lo que sentís, un termómetro de intensidad y un diario emocional."},
    {"titulo": "Recorrido de mindfulness", "ruta": "/laboratorio-recorrido-mindfulness/", "tipo": "Mindfulness · Puerta de entrada",
     "descripcion": "Las siete actitudes de Kabat-Zinn y un recorrido en tres niveles: presencia, mindfulness en la vida diaria y meditación formal."},
    {"titulo": "Laboratorio de presencia", "ruta": "/laboratorio-de-presencia/", "tipo": "Atención plena",
     "descripcion": "Respiración guiada, anclaje 5-4-3-2-1, escaneo corporal y un temporizador con campana."},
    {"titulo": "Laboratorio de sueños", "ruta": "/laboratorio-de-suenos/", "tipo": "Jung",
     "descripcion": "Registrá un sueño, amplificá sus imágenes y dialogá con una de sus figuras, desde la mirada de Jung."},
    {"titulo": "Laboratorio de valores y sentido", "ruta": "/laboratorio-de-valores/", "tipo": "Sentido",
     "descripcion": "Elegí y ordená tus valores, armá tu brújula y tu rueda de la vida."},
    {"titulo": "Laboratorio de aprender a aprender", "ruta": "/laboratorio-de-aprender-a-aprender/", "tipo": "Aprendizaje",
     "descripcion": "Mitos y evidencia, evocación activa, repasos espaciados para tu calendario y una autoevaluación."},
    {"titulo": "Laboratorio de ansiedad y preocupación", "ruta": "/laboratorio-de-ansiedad/", "tipo": "Ansiedad",
     "descripcion": "Preocupación útil o rumiación, descatastrofizar, registro de pensamientos y escalera de exposición."},
    {"titulo": "Laboratorio de autoestima y autocompasión", "ruta": "/laboratorio-de-autocompasion/", "tipo": "Autoestima",
     "descripcion": "Reescribir la voz crítica, una pausa de autocompasión, una carta para vos y un registro de logros."},
    {"titulo": "Laboratorio de vínculos y límites", "ruta": "/laboratorio-de-vinculos/", "tipo": "Vínculos",
     "descripcion": "Tu mapa de vínculos, señales de alarma, cómo decir que no y tu forma de vincularte."},
    {"titulo": "Laboratorio de no violencia hacia uno mismo", "ruta": "/laboratorio-de-no-violencia-interior/", "tipo": "Autotrato",
     "descripcion": "Detectar la autoagresión, distinguirla de la autocrítica que ayuda, rastrear de dónde viene esa voz y practicar un trato firme y respetuoso."},
    {"titulo": "Laboratorio de buen trato y paz", "ruta": "/laboratorio-de-buen-trato/", "tipo": "Buen trato",
     "descripcion": "Decir no en paz, reparar después de un conflicto y practicar microgestos de respeto, con habilidades de la DBT y la mirada de Gilbert."},
    {"titulo": "Laboratorio del jardinero interior", "ruta": "/laboratorio-del-jardinero-interior/", "tipo": "Cultivo",
     "descripcion": "Cultivar lo que te nutre y podar lo que te desgasta: darse cuenta, malezas y semillas, y un plan de cultivo semanal."},
    {"titulo": "Laboratorio de asertividad", "ruta": "/laboratorio-de-asertividad/", "tipo": "Asertividad",
     "descripcion": "Distinguir conductas pasivas, asertivas y agresivas, revisar derechos asertivos, armar un guion de tres partes y ensayar situaciones."},
    {"titulo": "Laboratorio de higiene sensorial", "ruta": "/laboratorio-de-higiene-sensorial/", "tipo": "Bienestar",
     "descripcion": "Lo que entra por los ojos y los oídos: separar estímulo e interpretación, registrar tus entradas y probar un experimento de una semana."},
    {"titulo": "Laboratorio de flexibilidad ante las expectativas", "ruta": "/laboratorio-de-flexibilidad-ante-expectativas/", "tipo": "Flexibilidad",
     "descripcion": "Distinguir preferencias de exigencias, separar valores de metas y ensayar pensamientos con distancia, según Ellis y la ACT."},
    {"titulo": "Laboratorio de violencia en el vínculo", "ruta": "/laboratorio-de-violencia-en-el-vinculo/", "tipo": "Violencia",
     "descripcion": "Distinguir un conflicto de la violencia, sus formas y su ciclo, por qué cuesta irse, un plan de seguridad y cómo acompañar."},
    {"titulo": "Laboratorio del perdón y el cierre", "ruta": "/laboratorio-del-perdon/", "tipo": "Reparación",
     "descripcion": "Qué es y qué no es perdonar, perdón y reconciliación, los pasos de REACH, reparar un daño propio y una carta que no se envía."},
    {"titulo": "Laboratorio de psicotanatología", "ruta": "/laboratorio-de-psicotanatologia/", "tipo": "Psicotanatología",
     "descripcion": "Mitos del duelo, deseos para el final, duelo anticipado, dolor total, las tareas del duelo, el vínculo que continúa y los duelos no reconocidos."},
    {"titulo": "Laboratorio de ansiedad social", "ruta": "/laboratorio-de-ansiedad-social/", "tipo": "Ansiedad social",
     "descripcion": "El círculo de la ansiedad social según Clark y Wells, conductas de seguridad, atención hacia afuera y experimentos."},
    {"titulo": "Laboratorio de procrastinación", "ruta": "/laboratorio-de-procrastinacion/", "tipo": "Procrastinación",
     "descripcion": "La emoción que se evita, el primer paso mínimo, el yo futuro y perdonarse para seguir."},
    {"titulo": "Laboratorio de culpa y vergüenza", "ruta": "/laboratorio-de-culpa-y-verguenza/", "tipo": "Culpa y vergüenza",
     "descripcion": "Distinguir la culpa de la vergüenza, separar responsabilidad de autocastigo y reparar el daño sin hundirse."},
    {"titulo": "Laboratorio de perfeccionismo", "ruta": "/laboratorio-de-perfeccionismo/", "tipo": "Perfeccionismo",
     "descripcion": "El costo de la vara alta, el chequeo y la evitación, estándares suficientemente buenos y experimentos conductuales."},
    {"titulo": "Laboratorio de celos", "ruta": "/laboratorio-de-celos/", "tipo": "Celos",
     "descripcion": "Qué dispara los celos, hechos frente a interpretaciones, conductas de chequeo y cómo preparar una conversación difícil."},
    {"titulo": "Laboratorio de soledad y conexión", "ruta": "/laboratorio-de-soledad-y-conexion/", "tipo": "Soledad",
     "descripcion": "Soledad elegida y no elegida, el mapa de tu red, los sesgos de la soledad y pequeños gestos de contacto."},
    {"titulo": "Laboratorio de jubilación y nuevas etapas", "ruta": "/laboratorio-de-jubilacion-y-nuevas-etapas/", "tipo": "Jubilación",
     "descripcion": "Qué aportaba el trabajo, la semana con estructura, la identidad más allá del oficio, un proyecto propio y los vínculos."},
    {"titulo": "Laboratorio de burnout", "ruta": "/laboratorio-de-burnout/", "tipo": "Burnout",
     "descripcion": "Las tres dimensiones de Maslach, lo que depende de vos y lo que es de la organización, límites y recuperación."},
    {"titulo": "Laboratorio de kaizen", "ruta": "/laboratorio-de-kaizen/", "tipo": "Kaizen",
     "descripcion": "La pregunta de un minuto, el paso más pequeño posible, registrar avances mínimos y distinguir un paso kaizen de un salto."},
    {"titulo": "Laboratorio Morita y Naikan", "ruta": "/laboratorio-morita-y-naikan/", "tipo": "Morita y Naikan",
     "descripcion": "Arugamama de Morita para actuar con la emoción presente, las tres preguntas del Naikan, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de wabi-sabi y kintsugi", "ruta": "/laboratorio-de-wabi-sabi-y-kintsugi/", "tipo": "Wabi-sabi y kintsugi",
     "descripcion": "Escribir sobre una grieta propia, observar objetos gastados, distinguir perfeccionismo de cuidado y un recorrido propio."},
    {"titulo": "Laboratorio taoísta", "ruta": "/laboratorio-taoista/", "tipo": "Taoísta",
     "descripcion": "¿Forzar o fluir?, el yin y el yang de tu vida, escritura con una frase del Tao Te Ching, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio confuciano de vínculos", "ruta": "/laboratorio-confuciano-de-vinculos/", "tipo": "Confuciano",
     "descripcion": "Mapa de vínculos y deberes, respeto o obediencia, un ritual de cuidado, gratitud hacia los mayores sin justificar maltrato y un recorrido propio."},
    {"titulo": "Laboratorio de qigong y tai chi", "ruta": "/laboratorio-de-qigong-y-tai-chi/", "tipo": "Qigong y tai chi",
     "descripcion": "Práctica breve de movimiento suave y respiración paso a paso, registro antes y después (0 a 10), mitos y verdades y un recorrido propio."},
    {"titulo": "Laboratorio de Te Whare Tapa Whā", "ruta": "/laboratorio-te-whare-tapa-wha/", "tipo": "Te Whare Tapa Whā",
     "descripcion": "Autoevaluación de las cuatro paredes del bienestar maorí, qué pared está floja, apuntalamientos pequeños, el suelo y el contexto, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de ubuntu", "ruta": "/laboratorio-de-ubuntu/", "tipo": "Ubuntu",
     "descripcion": "Quiénes te sostienen y a quiénes sostenés, reciprocidad, apoyo mutuo o presión, críticas al ubuntu, una viñeta, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de musar", "ruta": "/laboratorio-de-musar/", "tipo": "Musar",
     "descripcion": "Elegir una middá, el justo medio de Maimónides, el registro nocturno (jeshbon hanefesh), una viñeta, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de lojong", "ruta": "/laboratorio-de-lojong/", "tipo": "Lojong",
     "descripcion": "Una situación difícil, tres consignas del lojong, chequeo de bypass espiritual y autoculpa, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio epicúreo", "ruta": "/laboratorio-epicureo/", "tipo": "Epicureísmo",
     "descripcion": "Clasificar deseos, el tetrafármaco, amistad y placer sereno, un mapa de perturbaciones hacia la ataraxia, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de dadirri", "ruta": "/laboratorio-de-dadirri/", "tipo": "Dadirri",
     "descripcion": "Escucha atenta a alguien, a un lugar y a uno mismo, esperar sin apurar, cómo nombrarla con respeto, mitos y verdades y un recorrido propio."},
    {"titulo": "Laboratorio de isuma", "ruta": "/laboratorio-isuma/", "tipo": "Isuma",
     "descripcion": "Observar el enojo, un quiz de situaciones, responder con calma, el juego y la pregunta, lo que se guarda, mitos y verdades y un recorrido propio."},
    {"titulo": "Laboratorio de interser", "ruta": "/laboratorio-de-interser/", "tipo": "Interser",
     "descripcion": "Caminar consciente, rastrear lo que hace posible un objeto cotidiano, respirar con gathas, qué respaldo tiene el mindfulness, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de saudade", "ruta": "/laboratorio-de-saudade/", "tipo": "Saudade",
     "descripcion": "Distinguir saudade, nostalgia y duelo, una carta a lo que se extraña, objetos y lugares, cuándo consultar, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de grupo operativo", "ruta": "/laboratorio-grupo-operativo/", "tipo": "Grupo operativo",
     "descripcion": "Tarea explícita e implícita, roles en tu grupo, el cono invertido, los miedos ante el cambio y el ECRO de Pichon-Rivière, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio sufí", "ruta": "/laboratorio-sufi/", "tipo": "Sufismo",
     "descripcion": "Revisión del día (muhasaba), observar el nafs, paciencia y gratitud, un cuento de Nasrudín, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de sankofa", "ruta": "/laboratorio-de-sankofa/", "tipo": "Sankofa",
     "descripcion": "Línea de vida, herencias familiares que conservar o soltar, una carta a un antepasado o a quien fuiste, integración, recorrido propio y quiz de mitos y verdades."},
    {"titulo": "Laboratorio del palaver", "ruta": "/laboratorio-del-palaver/", "tipo": "Palaver",
     "descripcion": "Preparar una conversación difícil, turnos de palabra, escuchar hasta poder resumir, buscar un acuerdo, recorrido propio y quiz de mitos y verdades."},
    {"titulo": "Laboratorio Yo-Tú", "ruta": "/laboratorio-yo-tu/", "tipo": "Filosofía del diálogo",
     "descripcion": "Registrá tus vínculos Yo-Tú y Yo-Ello, volvete hacia alguien, confirmá lo valioso del otro, practicá la inclusión, recorrido propio y quiz de mitos y verdades."},
    {"titulo": "Laboratorio de wu wei", "ruta": "/laboratorio-de-wu-wei/", "tipo": "Taoísmo",
     "descripcion": "Dónde empujás de más, esfuerzo útil o lucha inútil (quiz), práctica de soltar con respiración y cuerpo, una acción con menos fuerza y recorrido propio."},
    {"titulo": "Laboratorio de mono no aware", "ruta": "/laboratorio-de-mono-no-aware/", "tipo": "Japón",
     "descripcion": "Registrar lo que cambia, saborear un momento, un encuentro ichigo ichie, escribir una despedida, integración y recorrido propio."},
    {"titulo": "Laboratorio de karma yoga", "ruta": "/laboratorio-de-karma-yoga/", "tipo": "Karma yoga",
     "descripcion": "Elegir una tarea que da ansiedad, separar lo que depende de vos del resultado, definir la acción por su valor, hacerla con atención plena, registrar qué pasó y un recorrido propio."},
    {"titulo": "Laboratorio de originación dependiente", "ruta": "/laboratorio-de-originacion-dependiente/", "tipo": "Originación dependiente",
     "descripcion": "Seguir la cadena de una emoción en un episodio tuyo, encontrar el eslabón donde intervenir, observar su impermanencia, un quiz de eslabones y un recorrido propio."},
    {"titulo": "Laboratorio de ayni", "ruta": "/laboratorio-de-ayni/", "tipo": "Pueblos originarios",
     "descripcion": "Mapa de dar y recibir, dónde hay desequilibrio, cómo pedir y recibir, una minka para hacer con otros, una viñeta y un recorrido propio."},
    {"titulo": "Laboratorio de küme mongen", "ruta": "/laboratorio-de-kume-mongen/", "tipo": "Pueblos originarios",
     "descripcion": "Rueda de equilibrio personal, comunitario y con el lugar, qué te desequilibra, un vínculo con tu territorio, una viñeta y un recorrido propio."},
    {"titulo": "Laboratorio del absurdo", "ruta": "/laboratorio-del-absurdo/", "tipo": "Camus y el sentido",
     "descripcion": "Registro de un «¿para qué?», absurdo o depresión, tu roca de Sísifo, rebelión como compromiso y recorrido propio."},
    {"titulo": "Laboratorio de simplicidad", "ruta": "/laboratorio-de-simplicidad/", "tipo": "Simplicidad voluntaria",
     "descripcion": "Inventario de lo que te pesa, qué te da bienestar real, una semana de «menos», simplicidad sin culpa ni estatus y recorrido propio."},
    {"titulo": "Laboratorio del cuidado de sí", "ruta": "/laboratorio-del-cuidado-de-si/", "tipo": "Filosofía antigua",
     "descripcion": "Examen de la noche, premeditación de males, mirada desde arriba, cuaderno de citas, cuidado de sí frente al autocuidado de consumo y recorrido propio."},
    {"titulo": "Laboratorio de autenticidad", "ruta": "/laboratorio-de-autenticidad/", "tipo": "Psicología humanista",
     "descripcion": "Dónde usás máscara, autenticidad frente a impulsividad, congruencia (Rogers), una conversación auténtica con respeto, viñeta y recorrido propio."},
    {"titulo": "Laboratorio Gottman", "ruta": "/laboratorio-gottman/", "tipo": "Pareja",
     "descripcion": "Los cuatro jinetes en escenas, antídotos, intentos de reparación, mapa del amor y recorrido propio."},
    {"titulo": "Laboratorio centrado en soluciones", "ruta": "/laboratorio-centrado-en-soluciones/", "tipo": "Terapia breve",
     "descripcion": "La pregunta del milagro, escalas del 0 al 10, excepciones, recursos propios y recorrido propio."},
    {"titulo": "Laboratorio del estar", "ruta": "/laboratorio-del-estar/", "tipo": "Rodolfo Kusch",
     "descripcion": "Inspirado en Kusch: cuánto de tu día es «ser alguien» y cuánto «estar», un momento sin hacer, un saber popular y un recorrido propio."},
    {"titulo": "Laboratorio del marcador somático", "ruta": "/laboratorio-del-marcador-somatico/", "tipo": "Neurociencia",
     "descripcion": "Registrar la señal corporal ante tres decisiones, quiz de escenas, decidir con cuerpo y razón y recorrido propio, a partir de Damasio."},
    {"titulo": "Laboratorio de mentalidad de crecimiento", "ruta": "/laboratorio-de-mentalidad-de-crecimiento/", "tipo": "Psicología cognitiva",
     "descripcion": "Detectar frases de mentalidad fija, reescribirlas sin positividad forzada, un desafío pequeño, cómo elogiar a otros y recorrido propio."},
    {"titulo": "Laboratorio de influencia social", "ruta": "/laboratorio-de-influencia-social/", "tipo": "Psicología social",
     "descripcion": "Escenas de conformidad, obediencia y sesgo de grupo, dónde cedés y dónde te plantás, un desacuerdo respetuoso y un recorrido propio."},
    {"titulo": "Laboratorio de los mensajes enigmáticos", "ruta": "/laboratorio-de-los-mensajes-enigmaticos/", "tipo": "Psicoanálisis",
     "descripcion": "Un álbum de frases de la infancia, cómo resuenan hoy, hipótesis o certeza, lecturas posibles, lo sin palabras y un recorrido propio."},
    {"titulo": "Laboratorio del ensayo de sí", "ruta": "/laboratorio-del-ensayo-de-si/", "tipo": "Filosofía",
     "descripcion": "Ensayo breve sobre una contradicción propia, el yo a lo largo de un día, quiz de autoexplotación, una pausa elegida y recorrido propio."},
    {"titulo": "Ilusiones visuales: ver es predecir", "ruta": "/ilusiones-visuales-y-cerebro/", "tipo": "Juego",
     "descripcion": "Siete ilusiones interactivas: Müller-Lyer, Ebbinghaus, contraste, Kanizsa, pared del café, cubo de Necker y efecto Stroop, con su explicación."},
    {"titulo": "Laboratorio de interocepción", "ruta": "/laboratorio-de-interocepcion/", "tipo": "Interocepción",
     "descripcion": "Qué es la interocepción, escaneo corporal guiado, contar latidos sin tomarse el pulso, registro de señales y emociones, mitos y verdades y recorrido propio."},
    {"titulo": "Mito o verdad: el cerebro", "ruta": "/juego-mito-o-verdad-del-cerebro/", "tipo": "Juego",
     "descripcion": "Tres rondas de siete afirmaciones sobre neuromitos y datos reales del cerebro, con explicación y fuente en cada respuesta, y enlaces a la serie Neuromitos."},
    {"titulo": "Juegos del cerebro", "ruta": "/juegos-del-cerebro/", "tipo": "Juego",
     "descripcion": "Armá el cerebro ubicando lóbulos y áreas, el homúnculo y el experimento de los dos puntos, tiempo de reacción y memoria de trabajo."},
    {"titulo": "Laboratorio de Zhuangzi", "ruta": "/laboratorio-de-zhuangzi/", "tipo": "Zhuangzi",
     "descripcion": "El sueño de la mariposa como ejercicio de perspectivas, un quiz sobre lo que parece inútil y sostiene, «la alegría de los peces», un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de pensamiento dialéctico", "ruta": "/laboratorio-de-pensamiento-dialectico/", "tipo": "Pensamiento dialéctico",
     "descripcion": "¿Todo o nada, o ambas cosas?, el «y» en lugar del «pero», tesis, antítesis y síntesis de un conflicto personal, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de Zeigarnik", "ruta": "/laboratorio-de-zeigarnik/", "tipo": "Pendientes",
     "descripcion": "Inventario de pendientes, cerrar, posponer con un plan o soltar, estacionar tareas antes de dormir, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de andamiaje", "ruta": "/laboratorio-de-andamiaje/", "tipo": "Andamiaje",
     "descripcion": "Elegir algo para aprender, el mapa de lo que podés solo/a y con ayuda, ayuda que andamia o que reemplaza, retirar el andamio y un recorrido propio."},
    {"titulo": "Laboratorio de nunchi", "ruta": "/laboratorio-de-nunchi/", "tipo": "Nunchi",
     "descripcion": "Observar señales no verbales, percepción, suposición o proyección, nunchi o complacencia, chequear en vez de adivinar, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de pena y enojo", "ruta": "/laboratorio-de-pena-y-enojo/", "tipo": "Pena y enojo",
     "descripcion": "Mapa corporal de la ira y la pena, expresar, contener o tragarse, escritura expresiva, el enojo dicho con firmeza, respiración, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de jeong", "ruta": "/laboratorio-de-jeong/", "tipo": "Jeong",
     "descripcion": "El mapa de los lazos que formó el tiempo, goun jeong y miun jeong, rituales que sostienen un vínculo, cariño y ambivalencia, un recorrido propio y mitos y verdades."},
    {"titulo": "Laboratorio de habla interna", "ruta": "/laboratorio-de-habla-interna/", "tipo": "Habla interna",
     "descripcion": "Escuchar el propio diálogo interno, instrucción, ánimo o crítica, guiarse en voz alta, hablarse en segunda persona, la voz crítica y la voz amable y un recorrido propio."},
    {"titulo": "Laboratorio del yo y el nosotros", "ruta": "/laboratorio-del-yo-y-el-nosotros/", "tipo": "Yo y nosotros",
     "descripcion": "Un autochequeo reflexivo sin puntaje, independiente o interdependiente, el yo según el contexto, la historia familiar, el yo y el nosotros en conflicto y un recorrido propio."},
    {"titulo": "Laboratorio de los Yoga Sutras", "ruta": "/laboratorio-de-los-yoga-sutras/", "tipo": "Yoga Sutras",
     "descripcion": "Observar las vrittis, reconocer los cinco kleshas, los samskaras y los hábitos, práctica sostenida y desapego, respiración lenta y un recorrido propio."},
    {"titulo": "Laboratorio de crianza", "ruta": "/laboratorio-de-crianza/", "tipo": "Crianza",
     "descripcion": "Afecto y exigencia, acompañar las emociones de los hijos, reparar después de un error y límites con cariño."},
    {"titulo": "Laboratorio para entender el trauma", "ruta": "/laboratorio-de-trauma/", "tipo": "Trauma",
     "descripcion": "Información sobre el trauma: cómo se manifiesta, la ventana de tolerancia, anclaje, las etapas de la recuperación y cómo pedir ayuda."},
    {"titulo": "Laboratorio de enfermedad crónica y dolor", "ruta": "/laboratorio-de-dolor-cronico/", "tipo": "Dolor crónico",
     "descripcion": "La compuerta del dolor, dosificar la energía, hacer lugar al dolor, preparar la consulta y más que un diagnóstico."},
    {"titulo": "Laboratorio de conductas compulsivas", "ruta": "/laboratorio-de-conductas-compulsivas/", "tipo": "Conductas compulsivas",
     "descripcion": "Pantallas, compras, apuestas: la cadena de la conducta, surfear el impulso, la necesidad detrás y cambiar el entorno."},
    {"titulo": "Laboratorio de duelo", "ruta": "/laboratorio-de-duelo/", "tipo": "Pérdidas",
     "descripcion": "El ir y venir del duelo, una carta a quien ya no está, lo que te dejó, rituales y fechas difíciles."},
    {"titulo": "Recorrido junguiano", "ruta": "/laboratorio-recorrido-junguiano/", "tipo": "Jung · Puerta de entrada",
     "descripcion": "Los laboratorios de Jung en cuatro niveles: persona y sombra, complejos y tipos, el lenguaje de lo inconsciente y la individuación."},
    {"titulo": "Laboratorio de complejos y tipos", "ruta": "/laboratorio-de-complejos-y-tipos/", "tipo": "Jung · Nivel 2",
     "descripcion": "Un experimento de asociación de palabras, cuando un complejo se activa, los tipos psicológicos y la función inferior."},
    {"titulo": "Laboratorio de sombra y arquetipos", "ruta": "/laboratorio-de-sombra-y-arquetipos/", "tipo": "Jung",
     "descripcion": "Lo que te molesta en otros, la sombra dorada, tus arquetipos y la máscara que mostrás."},
    {"titulo": "Laboratorio de estrés y agotamiento", "ruta": "/laboratorio-de-estres/", "tipo": "Estrés",
     "descripcion": "Un semáforo de señales, tu mapa de cargas, micro pausas y un límite en el trabajo."},
    {"titulo": "Laboratorio de afrontamiento", "ruta": "/laboratorio-de-afrontamiento/", "tipo": "Estrés",
     "descripcion": "Tu caja de herramientas: qué depende de vos, qué herramienta usar, las trampas, probar y ajustar, y un plan para la próxima vez."},
    {"titulo": "Laboratorio de ikigai", "ruta": "/laboratorio-de-ikigai/", "tipo": "Psicología positiva",
     "descripcion": "Lo que te da vida hoy, el ikigai de Kamiya, los cuatro círculos con su origen, sin grandiosidad y a lo largo de la vida."},
    {"titulo": "Laboratorio de decisiones", "ruta": "/laboratorio-de-decisiones/", "tipo": "Herramientas",
     "descripcion": "Qué tipo de decisión es, maximizar o satisfacer, tus valores como criterio, el miedo a equivocarte y decidir para revisar."},
    {"titulo": "Laboratorio de pantallas", "ruta": "/laboratorio-de-pantallas/", "tipo": "Hábitos",
     "descripcion": "Cómo y para qué usás las pantallas, qué desplazan, la comparación y un experimento de una semana, sin culpa."},
    {"titulo": "Laboratorio de miedos y fobias", "ruta": "/laboratorio-de-miedos-y-fobias/", "tipo": "Ansiedad",
     "descripcion": "Cómo funciona el miedo, tu escalera de exposición gradual, qué hacer con la ansiedad y cuándo pedir ayuda."},
    {"titulo": "Laboratorio de apuestas y juego", "ruta": "/laboratorio-de-apuestas-y-juego/", "tipo": "Consumos",
     "descripcion": "Cómo es tu juego, por qué engancha, señales para mirar, un plan de cambio y qué hacer si te preocupa un adolescente."},
    {"titulo": "Laboratorio para quien cuida", "ruta": "/laboratorio-para-quien-cuida/", "tipo": "Cuidado",
     "descripcion": "Para quien cuida a un familiar: lo que hacés y sentís, señales de sobrecarga, repartir tareas, descansos y el duelo que empieza antes."},
    {"titulo": "Laboratorio de descanso y sueño", "ruta": "/laboratorio-de-descanso/", "tipo": "Sueño",
     "descripcion": "Mitos del dormir, hábitos que ayudan, un diario de sueño y pasos para la mente que no para."},
    {"titulo": "Laboratorio de hábitos y pequeños cambios", "ruta": "/laboratorio-de-habitos/", "tipo": "Cambio",
     "descripcion": "Cuánto tarda un hábito, planes «cuando… voy a…», empezar pequeño, tu racha de 30 días y tres cosas buenas."},
    {"titulo": "Laboratorio de respiraciones", "ruta": "/laboratorio-de-respiraciones/", "tipo": "Respiración",
     "descripcion": "Diez técnicas guiadas, de la cuadrada a la alterna por fosas nasales, con su sentido psicológico y sus precauciones."},
    {"titulo": "Laboratorio de meditación", "ruta": "/laboratorio-de-meditacion/", "tipo": "Meditación",
     "descripcion": "Nueve prácticas de Oriente y Occidente: zazen, vipassana, metta, relajación progresiva, un mandala y más."},
    {"titulo": "Laboratorio de pensamientos que se repiten", "ruta": "/laboratorio-de-pensamientos-repetitivos/", "tipo": "Defusión",
     "descripcion": "Diez ejercicios para la rumiación: detectar el bucle, tomar distancia de los pensamientos, del por qué al cómo y salir."},
    {"titulo": "Laboratorio de mindfulness", "ruta": "/laboratorio-de-mindfulness/", "tipo": "Atención plena",
     "descripcion": "Diez prácticas del MBSR y el MBCT para la vida diaria: la pasa, el espacio de respiración, surfear el impulso, RAIN y más."},
    {"titulo": "Laboratorio Gestalt", "ruta": "/laboratorio-gestalt/", "tipo": "Gestalt",
     "descripcion": "Darse cuenta, hablar en primera persona, la silla vacía, asuntos inconclusos y el ciclo de la experiencia."},
    {"titulo": "Laboratorio humanista", "ruta": "/laboratorio-humanista/", "tipo": "Humanista",
     "descripcion": "Yo real y yo ideal, escucha empática, aceptación incondicional y experiencias cumbre, desde Rogers y Maslow."},
    {"titulo": "Laboratorio narrativo", "ruta": "/laboratorio-narrativo/", "tipo": "Narrativa",
     "descripcion": "Externalizar el problema, buscar excepciones, dos historias, el club de la vida y el árbol de la vida."},
    {"titulo": "Laboratorio sistémico", "ruta": "/laboratorio-sistemico/", "tipo": "Sistémica",
     "descripcion": "Tu genograma dibujado en pantalla, preguntas circulares, secuencias que se repiten, mandatos y límites."},
    {"titulo": "Laboratorio de diálogo socrático", "ruta": "/laboratorio-de-dialogo-socratico/", "tipo": "Pensamiento",
     "descripcion": "Reconocer preguntas que abren, los seis tipos de preguntas, un diálogo guiado con tu creencia y cómo preguntar a otros."},
    {"titulo": "Laboratorio de imaginación activa", "ruta": "/laboratorio-de-imaginacion-activa/", "tipo": "Jung",
     "descripcion": "Los pasos de la imaginación activa, un diálogo con una figura interior y un mandala para dibujar con simetría."},
    {"titulo": "Laboratorio de mito personal", "ruta": "/laboratorio-mito-personal/", "tipo": "Jung",
     "descripcion": "Tu viaje del héroe, tu línea de vida en capítulos y la figura de mito o cuento que te acompaña."},
    {"titulo": "Laboratorio de Hillman", "ruta": "/laboratorio-de-hillman/", "tipo": "Jung",
     "descripcion": "Tu bellota, qué dios habla en un síntoma, darle rostro a un estado de ánimo, hacer alma con lo que duele y el alma del mundo."},
    {"titulo": "Laboratorio de la escuela clásica junguiana", "ruta": "/laboratorio-de-la-escuela-clasica-junguiana/", "tipo": "Jung",
     "descripcion": "Complejo, arquetipo y símbolo con Jacobi, un cuento leído como sueño con von Franz, la vida provisoria y las etapas de la conciencia de Neumann."},
    {"titulo": "Laboratorio de la escuela evolutiva junguiana", "ruta": "/laboratorio-de-la-escuela-evolutiva-junguiana/", "tipo": "Jung",
     "descripcion": "Abrirte y volver a juntarte con Fordham, lo que se repite de los primeros vínculos y la psique política de Samuels."},
    {"titulo": "Laboratorio de la escuela arquetipal", "ruta": "/laboratorio-de-la-escuela-arquetipal/", "tipo": "Jung",
     "descripcion": "Hermes en tu vida, lo titánico y Dioniso en exilio con López-Pedraza, y pensar una imagen hasta el final con Giegerich."},
    {"titulo": "Laboratorio de mitologías del mundo", "ruta": "/laboratorio-de-mitologias-del-mundo/", "tipo": "Jung",
     "descripcion": "Tu pregunta en mitos de varias culturas, tu conflicto como mito, tu símbolo, tu panteón interior, lo excluido y tu talón de Aquiles."},
    {"titulo": "Laboratorio de sentido", "ruta": "/laboratorio-de-sentido/", "tipo": "Logoterapia",
     "descripcion": "Las tres vías del sentido de Frankl, preguntas de sentido, la pregunta invertida y una carta desde tu yo futuro."},
    {"titulo": "Laboratorio de escritura expresiva", "ruta": "/laboratorio-de-escritura-expresiva/", "tipo": "Escritura",
     "descripcion": "Cuatro días escribiendo sobre algo difícil, con reloj y contador de palabras, relectura y lo que encontraste."},
    {"titulo": "Laboratorio de ánimo", "ruta": "/laboratorio-de-animo/", "tipo": "Desánimo",
     "descripcion": "El círculo del desánimo, un registro de placer y logro, actividades pequeñas y una agenda amable."},
    {"titulo": "Laboratorio de regulación", "ruta": "/laboratorio-de-regulacion/", "tipo": "Cuerpo y trauma",
     "descripcion": "Tu ventana de tolerancia, anclar en el presente, un mapa del cuerpo, pendulación y un kit de recursos."},
    {"titulo": "Laboratorio de crisis vitales", "ruta": "/laboratorio-de-crisis-vitales/", "tipo": "Transiciones",
     "descripcion": "Las tres fases de una transición, lo que termina y lo que empieza, un ritual de pasaje y el duelo migratorio."},
    {"titulo": "Laboratorio de aceptación y compromiso", "ruta": "/laboratorio-act/", "tipo": "ACT",
     "descripcion": "Tomar distancia de un pensamiento, hojas en el río, soltar la cuerda, la matriz ACT y acciones comprometidas."},
    {"titulo": "Laboratorio de la angustia", "ruta": "/laboratorio-de-la-angustia/", "tipo": "Existencia",
     "descripcion": "Distinguir angustia y miedo, el vértigo de elegir, volver a lo cotidiano y sostenerse, con Kierkegaard, Heidegger y Yalom."},
    {"titulo": "Laboratorio de virtudes", "ruta": "/laboratorio-de-virtudes/", "tipo": "Virtudes",
     "descripcion": "El término medio entre dos extremos, la virtud como hábito, exceso o defecto y una actividad que vale por sí misma, con Aristóteles."},
    {"titulo": "Laboratorio de la vida que no es breve", "ruta": "/laboratorio-de-la-vida-que-no-es-breve/", "tipo": "Sentido",
     "descripcion": "Mirar en qué se va el tiempo, vivir un momento completo, pensar la finitud sin angustia y elegir lo que queremos dejar, con Séneca."},
    {"titulo": "Laboratorio de Séneca", "ruta": "/laboratorio-de-seneca/", "tipo": "Estoicismo",
     "descripcion": "Pausar la ira antes de responder, inventariar el tiempo, escribir una carta a un amigo y consolar, con Séneca."},
    {"titulo": "Laboratorio de Marco Aurelio", "ruta": "/laboratorio-de-marco-aurelio/", "tipo": "Estoicismo",
     "descripcion": "Empezar el día con propósito, ver las cosas como son, recordar lo breve y mirar a otros con benevolencia."},
    {"titulo": "Laboratorio del amor como arte", "ruta": "/laboratorio-del-amor-como-arte/", "tipo": "Amor",
     "descripcion": "Cuidado, responsabilidad, respeto y conocimiento, y la diferencia entre tener y ser, con Erich Fromm."},
    {"titulo": "Laboratorio de los lenguajes del amor", "ruta": "/laboratorio-de-los-lenguajes-del-amor/", "tipo": "Amor",
     "descripcion": "Palabras, tiempo, servicio, contacto y regalos: cinco formas de dar y recibir cariño, con Gary Chapman."},
    {"titulo": "Laboratorio estoico", "ruta": "/laboratorio-estoico/", "tipo": "Estoicismo",
     "descripcion": "Lo que depende de mí, anticipar un contratiempo, el examen nocturno y la opinión sobre uno mismo, con Epicteto."},
    {"titulo": "Laboratorio de grupos", "ruta": "/laboratorio-de-grupos/", "tipo": "Grupos",
     "descripcion": "La tarea explícita e implícita de un grupo, información, emoción y producción, la universalidad y la esperanza."},
    {"titulo": "Laboratorio de psicología corporal", "ruta": "/laboratorio-de-psicologia-corporal/", "tipo": "Cuerpo",
     "descripcion": "Apoyarte en el suelo, notar dónde guardás la tensión, escuchar una sensación sentida y aflojar, con Reich, Lowen y Gendlin."},
    {"titulo": "Laboratorio de terapias corporales", "ruta": "/laboratorio-de-terapias-corporales/", "tipo": "Cuerpo",
     "descripcion": "Escuelas corporales con su evidencia, una pausa de interocepción, un movimiento Feldenkrais, la sensación sentida y los mitos del cuerpo."},
    {"titulo": "Laboratorio de focusing", "ruta": "/laboratorio-de-focusing/", "tipo": "Cuerpo",
     "descripcion": "Los seis pasos de Gendlin: hacer espacio, la sensación sentida, el asidero, resonar, preguntar y recibir."},
    {"titulo": "Laboratorio de tono, postura y movimiento", "ruta": "/laboratorio-de-tono-postura-y-movimiento/", "tipo": "Cuerpo",
     "descripcion": "Eutonía, técnica Alexander y psicomotricidad: el apoyo, el tono, la pausa antes de moverte y lo que no se hace solo en EMDR."},
    {"titulo": "Laboratorio de psicosíntesis", "ruta": "/laboratorio-de-psicosintesis/", "tipo": "Transpersonal · Nivel 2",
     "descripcion": "El mapa del huevo de Assagioli, los aspectos de la voluntad, el modelo ideal y las palabras evocadoras."},
    {"titulo": "Laboratorio de psicología transpersonal", "ruta": "/laboratorio-de-psicologia-transpersonal/", "tipo": "Transpersonal",
     "descripcion": "Dialogar con una subpersonalidad, practicar la desidentificación, ubicar niveles de una experiencia y un momento de asombro."},
    {"titulo": "Laboratorio de espiritualidad y psique", "ruta": "/laboratorio-de-espiritualidad-y-psique/", "tipo": "Transpersonal",
     "descripcion": "Espiritualidad y religión, lo numinoso, la experiencia mística, el afrontamiento espiritual, el bypass y la crisis espiritual."},
    {"titulo": "Laboratorio de pesadillas y noche agitada", "ruta": "/laboratorio-de-pesadillas/", "tipo": "Sueño",
     "descripcion": "Cambiar el final de una pesadilla repetida, volver al cuarto al despertar, escribir la preocupación y volver a dormir."},
    {"titulo": "Laboratorio de pareja", "ruta": "/laboratorio-de-pareja/", "tipo": "Pareja",
     "descripcion": "Una pausa antes de discutir, reparar después de un conflicto, pasar de los celos a un pedido claro y un acuerdo chico."},
    {"titulo": "Laboratorio de adolescentes", "ruta": "/laboratorio-de-adolescentes/", "tipo": "Adolescencia",
     "descripcion": "Dos partes: para adolescentes, sobre cambios, identidad, pantallas y pedir ayuda; y para adultos, sobre escuchar y poner límites."},
    {"titulo": "Laboratorio de psicoanálisis en práctica", "ruta": "/laboratorio-de-psicoanalisis-en-practica/", "tipo": "Psicoanálisis",
     "descripcion": "Asociación libre, un objeto que consuela, recibir y nombrar lo confuso, y sentirse comprendido: Freud, Winnicott, Bion y Kohut."},
    {"titulo": "Laboratorio de relaciones y poder personal", "ruta": "/laboratorio-de-relaciones-y-poder-personal/", "tipo": "Relaciones",
     "descripcion": "Un acto de interés social, yo real y yo ideal, yo bueno y yo malo, y lo que esperás del otro: Adler, Horney y Sullivan."},
    {"titulo": "Laboratorio de aprendizaje y hábito", "ruta": "/laboratorio-de-aprendizaje-y-habito/", "tipo": "Aprendizaje",
     "descripcion": "Registro de antecedente, conducta y consecuencia, señales que disparan emociones, tareas en pasos y el primer paso de un hábito."},
    {"titulo": "Laboratorio del desarrollo y el apego", "ruta": "/laboratorio-del-desarrollo-y-el-apego/", "tipo": "Desarrollo",
     "descripcion": "Ver desde otro lugar, la ayuda justa, la etapa que vivís y una base segura: Piaget, Vygotsky, Erikson, Bowlby y Ainsworth."},
    {"titulo": "Laboratorio de transacciones y estados del yo", "ruta": "/laboratorio-de-transacciones-y-estados-del-yo/", "tipo": "Transacciones",
     "descripcion": "Padre, adulto y niño en una conversación, transacciones paralelas o cruzadas, juegos que se repiten y el contacto en la frontera."},
    {"titulo": "Laboratorio del guion de vida", "ruta": "/laboratorio-del-guion-de-vida/", "tipo": "Transacciones",
     "descripcion": "Mandatos y decisiones tempranas, impulsores, la economía de las caricias, los guiones banales y una redecisión."},
    {"titulo": "Laboratorio de análisis transaccional relacional", "ruta": "/laboratorio-de-analisis-transaccional-relacional/", "tipo": "Transacciones",
     "descripcion": "Las necesidades relacionales de Erskine, la sintonía, el sistema de rebusque, tres transferencias y lo que guarda el cuerpo."},
    {"titulo": "Laboratorio de adaptaciones y juegos psicológicos", "ruta": "/laboratorio-de-adaptaciones-y-juegos-psicologicos/", "tipo": "Transacciones",
     "descripcion": "Las seis adaptaciones de la personalidad, descuentos y pasividad, el triángulo dramático y la fórmula de un juego."},
    {"titulo": "Laboratorio de autonomía y sentido", "ruta": "/laboratorio-de-autonomia-y-sentido/", "tipo": "Transacciones",
     "descripcion": "Conciencia, espontaneidad e intimidad, un contrato de cambio, autorreparentalización, physis y las cinco relaciones."},
    {"titulo": "Laboratorio de la psique y la imagen", "ruta": "/laboratorio-de-la-psique-y-la-imagen/", "tipo": "Psique",
     "descripcion": "Una imagen que insiste, desde dónde miro, las preguntas de la segunda mitad de la vida y la trampa de la perfección."},
    {"titulo": "Laboratorio de duda y percepción", "ruta": "/laboratorio-de-duda-y-percepcion/", "tipo": "Filosofía",
     "descripcion": "Descartes, Locke y Husserl en práctica: revisar lo que das por sentado, rastrear el origen de una idea y describir sin explicar."},
    {"titulo": "Laboratorio del cuerpo vivido", "ruta": "/laboratorio-del-cuerpo-vivido/", "tipo": "Filosofía",
     "descripcion": "Merleau-Ponty y Spinoza para sentir el cuerpo: tocar y ser tocado, ubicar la mano sin mirarla, nombrar un afecto y la pausa antes del reflejo."},
    {"titulo": "Laboratorio de la libertad", "ruta": "/laboratorio-de-la-libertad/", "tipo": "Filosofía",
     "descripcion": "Sartre, Heidegger y Kierkegaard: detectar la mala fe, la mirada del otro, estar en el mundo y los estadios de la vida."},
    {"titulo": "Laboratorio de tradiciones orientales", "ruta": "/laboratorio-de-las-tradiciones-orientales/", "tipo": "Oriente",
     "descripcion": "El Buda, Lao Tse, Patañjali y Suzuki: las cuatro verdades en tu día, el wu wei, una sola cosa y un koan."},
    {"titulo": "Laboratorio de razón y autonomía", "ruta": "/laboratorio-de-la-razon-y-la-autonomia/", "tipo": "Filosofía",
     "descripcion": "Kant, Epicteto, Schopenhauer y Nietzsche: separar lo recibido de lo agregado, fines y medios, y de «debo» a «quiero»."},
    {"titulo": "Laboratorio del encuentro", "ruta": "/laboratorio-del-encuentro/", "tipo": "Filosofía",
     "descripcion": "Buber y Hegel para la vida con otros: Yo-Tú o Yo-Ello, el reconocimiento, dos verdades a la vez y escuchar de verdad."},
    {"titulo": "Mi mapa de vínculos", "ruta": "/laboratorio-mi-mapa-de-vinculos/", "tipo": "Vínculos y genograma",
     "descripcion": "Tu mundo vincular en dos capas, la red actual y el genograma: cercanía, intercambios, límites, roles y repeticiones."},    {"titulo": "La rueda de las emociones", "ruta": "/laboratorio-rueda-de-las-emociones/", "tipo": "Emociones",
     "descripcion": "La rueda de Plutchik con intensidades y combinaciones, el plano de Russell y un recorrido guiado hasta tu mapa emocional."},
    {"titulo": "Respirar, volver al presente", "ruta": "/laboratorio-respirar-volver-al-presente/", "tipo": "Respiración",
     "descripcion": "Un visualizador para acompañar la respiración: libre, cuadrada, 4-7-8, exhalación prolongada o tu propio ritmo."},
]

TEMAS_LAB = {
    "/laboratorio-de-creatividad/": "Aprendizaje y cambio", "/laboratorio-de-comunicacion-no-violenta/": "Vínculos",
    "/laboratorio-de-habilidades-dbt/": "Emociones", "/laboratorio-dbt-atencion-plena/": "Emociones", "/laboratorio-dbt-tolerancia-al-malestar/": "Emociones", "/laboratorio-dbt-regulacion-emocional/": "Emociones", "/laboratorio-dbt-efectividad-interpersonal/": "Vínculos", "/laboratorio-de-flexibilidad-yoica/": "Jung y autoconocimiento",
    "/laboratorio-de-emociones/": "Emociones", "/laboratorio-de-la-sabiduria-de-las-emociones/": "Emociones", "/laboratorio-de-presencia/": "Cuerpo y respiración",
    "/laboratorio-de-suenos/": "Jung y autoconocimiento", "/laboratorio-de-valores/": "Jung y autoconocimiento",
    "/laboratorio-de-aprender-a-aprender/": "Aprendizaje y cambio", "/laboratorio-de-ansiedad/": "Emociones", "/laboratorio-de-pensamientos-repetitivos/": "Emociones",
    "/laboratorio-de-autocompasion/": "Emociones", "/laboratorio-de-vinculos/": "Vínculos", "/laboratorio-de-duelo/": "Emociones", "/laboratorio-de-ansiedad-social/": "Emociones", "/laboratorio-de-procrastinacion/": "Aprendizaje y cambio", "/laboratorio-de-culpa-y-verguenza/": "Emociones", "/laboratorio-de-perfeccionismo/": "Emociones", "/laboratorio-de-celos/": "Vínculos", "/laboratorio-de-soledad-y-conexion/": "Vínculos", "/laboratorio-de-jubilacion-y-nuevas-etapas/": "Psicología en práctica", "/laboratorio-de-burnout/": "Emociones", "/laboratorio-de-kaizen/": "Aprendizaje y cambio", "/laboratorio-morita-y-naikan/": "Enfoques", "/laboratorio-de-wabi-sabi-y-kintsugi/": "Emociones", "/laboratorio-taoista/": "Filosofía en práctica", "/laboratorio-confuciano-de-vinculos/": "Vínculos", "/laboratorio-de-qigong-y-tai-chi/": "Cuerpo y respiración", "/laboratorio-de-zhuangzi/": "Filosofía en práctica", "/laboratorio-de-pensamiento-dialectico/": "Emociones", "/laboratorio-de-zeigarnik/": "Aprendizaje y cambio", "/laboratorio-de-andamiaje/": "Aprendizaje y cambio", "/laboratorio-de-nunchi/": "Vínculos", "/laboratorio-de-pena-y-enojo/": "Emociones", "/laboratorio-de-jeong/": "Vínculos", "/laboratorio-del-yo-y-el-nosotros/": "Vínculos", "/laboratorio-de-los-yoga-sutras/": "Cuerpo y respiración", "/laboratorio-de-habla-interna/": "Aprendizaje y cambio", "/laboratorio-de-crianza/": "Vínculos", "/laboratorio-de-trauma/": "Emociones", "/laboratorio-de-dolor-cronico/": "Cuerpo y respiración", "/laboratorio-de-conductas-compulsivas/": "Aprendizaje y cambio", "/laboratorio-de-psicotanatologia/": "Emociones", "/laboratorio-de-la-conciencia-de-la-finitud/": "Emociones", "/laboratorio-de-las-actitudes-ante-la-muerte/": "Emociones", "/laboratorio-del-proceso-dual-del-duelo/": "Emociones", "/laboratorio-del-legado-y-la-dignidad/": "Emociones",
    "/laboratorio-de-apego-seguro/": "Vínculos", "/laboratorio-del-apego-ansioso/": "Vínculos", "/laboratorio-del-apego-evitativo/": "Vínculos", "/laboratorio-del-apego-temeroso-y-desorganizado/": "Vínculos", "/laboratorio-de-seguridad-en-la-pareja/": "Vínculos",
    "/laboratorio-de-paz-interior/": "Emociones", "/laboratorio-de-paz-en-los-vinculos/": "Vínculos", "/laboratorio-calma-en-la-tormenta/": "Vínculos", "/laboratorio-de-cultura-de-paz/": "Vínculos",
    "/laboratorio-de-no-violencia-interior/": "Emociones", "/laboratorio-de-buen-trato/": "Vínculos", "/laboratorio-de-violencia-en-el-vinculo/": "Vínculos", "/laboratorio-del-perdon/": "Emociones", "/laboratorio-del-jardinero-interior/": "Emociones", "/laboratorio-de-asertividad/": "Vínculos", "/laboratorio-de-higiene-sensorial/": "Cuerpo y respiración", "/laboratorio-de-flexibilidad-ante-expectativas/": "Enfoques", "/laboratorio-de-psicoterapia-breve-focalizada/": "Enfoques", "/laboratorio-fiorini-el-foco/": "Enfoques", "/laboratorio-de-los-triangulos-del-conflicto/": "Enfoques", "/laboratorio-del-tiempo-limitado/": "Enfoques", "/laboratorio-de-los-patrones-relacionales/": "Enfoques", "/laboratorio-de-la-crisis-y-el-foco-interpersonal/": "Enfoques", "/laboratorio-fiorini-intervenciones/": "Enfoques", "/laboratorio-fiorini-psiquismo-creador/": "Enfoques", "/laboratorio-del-psicodiagnostico/": "Psicología en práctica", "/laboratorio-de-platon/": "Filosofía en práctica", "/laboratorio-de-wundt/": "Psicología en práctica", "/laboratorio-de-naturaleza-y-psique/": "Psicología en práctica", "/laboratorio-separarse-sin-perderse/": "Psicología en práctica", "/laboratorio-conflicto-alto-y-seguridad/": "Psicología en práctica", "/laboratorio-de-inteligencias-multiples/": "Aprendizaje y cambio", "/laboratorio-de-psicoterapia-integrativa/": "Enfoques", "/laboratorio-de-resolucion-de-problemas/": "Aprendizaje y cambio", "/laboratorio-plan-de-seguridad/": "Emociones", "/laboratorio-de-alcohol-y-consumos/": "Aprendizaje y cambio", "/laboratorio-de-ataques-de-panico/": "Emociones", "/laboratorio-de-insomnio/": "Cuerpo y respiración", "/laboratorio-meditaciones-del-corazon/": "Emociones", "/laboratorio-de-amor-bondadoso/": "Emociones", "/laboratorio-de-compasion-y-tonglen/": "Emociones", "/laboratorio-de-alegria-empatica/": "Emociones", "/laboratorio-de-ecuanimidad/": "Emociones", "/laboratorio-de-esquemas/": "Enfoques", "/laboratorio-compasion-tres-sistemas/": "Emociones", "/laboratorio-compasion-yo-compasivo/": "Emociones", "/laboratorio-compasion-tres-flujos/": "Emociones", "/laboratorio-de-mentalizacion/": "Vínculos", "/laboratorio-de-psicodrama/": "Enfoques", "/laboratorio-focalizado-en-las-emociones/": "Emociones",
    "/laboratorio-de-sombra-y-arquetipos/": "Jung y autoconocimiento", "/laboratorio-recorrido-junguiano/": "Jung y autoconocimiento", "/laboratorio-de-complejos-y-tipos/": "Jung y autoconocimiento", "/laboratorio-de-estres/": "Cuerpo y respiración", "/laboratorio-de-afrontamiento/": "Psicología en práctica", "/laboratorio-de-ikigai/": "Enfoques", "/laboratorio-de-decisiones/": "Aprendizaje y cambio", "/laboratorio-de-pantallas/": "Aprendizaje y cambio", "/laboratorio-de-miedos-y-fobias/": "Emociones", "/laboratorio-de-apuestas-y-juego/": "Aprendizaje y cambio", "/laboratorio-para-quien-cuida/": "Vínculos",
    "/laboratorio-de-descanso/": "Cuerpo y respiración", "/laboratorio-de-habitos/": "Aprendizaje y cambio",
    "/laboratorio-de-respiraciones/": "Cuerpo y respiración", "/laboratorio-de-meditacion/": "Cuerpo y respiración",
    "/laboratorio-de-mindfulness/": "Cuerpo y respiración", "/laboratorio-recorrido-mindfulness/": "Cuerpo y respiración",
    "/laboratorio-gestalt/": "Enfoques", "/laboratorio-gestalt-darse-cuenta/": "Enfoques", "/laboratorio-gestalt-contacto/": "Enfoques", "/laboratorio-gestalt-experimentos/": "Enfoques", "/laboratorio-humanista/": "Enfoques", "/laboratorio-de-psicologia-positiva/": "Enfoques", "/laboratorio-psicologia-positiva-emociones/": "Enfoques", "/laboratorio-psicologia-positiva-fortalezas/": "Enfoques", "/laboratorio-de-fortalezas-y-virtudes/": "Enfoques", "/laboratorio-mi-mejor-version/": "Enfoques", "/laboratorio-psicologia-positiva-vinculos-y-sentido/": "Enfoques", "/laboratorio-del-bienestar-psicologico/": "Enfoques", "/laboratorio-del-analisis-existencial/": "Enfoques", "/laboratorio-de-fenomenologia-y-daseinsanalisis/": "Enfoques", "/laboratorio-de-la-presencia-y-el-encuentro/": "Enfoques", "/laboratorio-del-curso-de-la-vida-y-la-madurez/": "Enfoques", "/laboratorio-de-la-motivacion-y-la-autodeterminacion/": "Enfoques", "/laboratorio-de-la-esperanza-y-la-resiliencia/": "Enfoques", "/laboratorio-del-sentido-y-la-psicoterapia-positiva/": "Enfoques", "/laboratorio-humanista-rogers/": "Enfoques", "/laboratorio-humanista-necesidades/": "Enfoques", "/laboratorio-humanista-existencial/": "Enfoques", "/laboratorio-narrativo/": "Enfoques", "/laboratorio-narrativa-reautoria/": "Enfoques", "/laboratorio-narrativa-testigos/": "Enfoques",
    "/laboratorio-sistemico/": "Vínculos", "/laboratorio-de-la-terapia-estrategica/": "Vínculos", "/laboratorio-de-la-formulacion-cognitiva/": "Enfoques", "/laboratorio-de-la-percepcion-gestaltica/": "Enfoques", "/laboratorio-del-contacto-y-el-self/": "Enfoques", "/laboratorio-de-la-gestalt-relacional/": "Enfoques", "/laboratorio-del-cuerpo-y-la-creatividad/": "Enfoques", "/laboratorio-de-la-inoculacion-de-estres/": "Enfoques", "/laboratorio-de-la-metacognicion/": "Enfoques", "/laboratorio-cognitivo-constructivista/": "Enfoques", "/laboratorio-de-la-escuela-de-milan/": "Vínculos", "/laboratorio-de-las-generaciones-y-el-ciclo-vital/": "Vínculos", "/laboratorio-de-la-conversacion-colaborativa/": "Vínculos", "/laboratorio-sistemica-bowen/": "Vínculos", "/laboratorio-sistemica-comunicacion/": "Vínculos", "/laboratorio-de-dialogo-socratico/": "Aprendizaje y cambio",
    "/laboratorio-de-imaginacion-activa/": "Jung y autoconocimiento", "/laboratorio-mito-personal/": "Jung y autoconocimiento", "/laboratorio-de-mitologias-del-mundo/": "Jung y autoconocimiento", "/laboratorio-de-hillman/": "Jung y autoconocimiento", "/laboratorio-de-la-escuela-clasica-junguiana/": "Jung y autoconocimiento", "/laboratorio-de-la-escuela-evolutiva-junguiana/": "Jung y autoconocimiento", "/laboratorio-de-la-escuela-arquetipal/": "Jung y autoconocimiento",
    "/laboratorio-de-sentido/": "Jung y autoconocimiento", "/laboratorio-logoterapia-voluntad-de-sentido/": "Enfoques", "/laboratorio-logoterapia-tecnicas/": "Enfoques", "/laboratorio-logoterapia-optimismo-tragico/": "Enfoques", "/laboratorio-de-escritura-expresiva/": "Emociones",
    "/laboratorio-de-animo/": "Emociones", "/laboratorio-de-regulacion/": "Cuerpo y respiración",
    "/laboratorio-de-crisis-vitales/": "Aprendizaje y cambio", "/laboratorio-act/": "Enfoques", "/laboratorio-act-abierto/": "Enfoques", "/laboratorio-act-consciente/": "Enfoques", "/laboratorio-act-comprometido/": "Enfoques",
    "/laboratorio-de-duda-y-percepcion/": "Filosofía en práctica", "/laboratorio-del-cuerpo-vivido/": "Filosofía en práctica",
    "/laboratorio-de-la-libertad/": "Filosofía en práctica", "/laboratorio-de-las-tradiciones-orientales/": "Filosofía en práctica",
    "/laboratorio-de-la-razon-y-la-autonomia/": "Filosofía en práctica", "/laboratorio-del-encuentro/": "Filosofía en práctica",
    "/laboratorio-de-psicoanalisis-en-practica/": "Psicología en práctica", "/laboratorio-recorrido-psicoanalitico/": "Psicología en práctica", "/laboratorio-psicoanalisis-freud/": "Psicología en práctica", "/laboratorio-de-caminar/": "Psicología en práctica", "/laboratorio-de-hablar-en-publico/": "Psicología en práctica", "/laboratorio-de-las-fotos/": "Psicología en práctica", "/laboratorio-del-alcohol/": "Psicología en práctica", "/laboratorio-del-trabajo-por-turnos/": "Psicología en práctica", "/laboratorio-de-la-siesta/": "Psicología en práctica", "/laboratorio-de-las-interrupciones/": "Psicología en práctica", "/laboratorio-del-trabajo-nuevo/": "Psicología en práctica", "/laboratorio-del-cafe/": "Psicología en práctica", "/laboratorio-de-los-elogios/": "Psicología en práctica", "/laboratorio-de-decir-que-no/": "Psicología en práctica", "/laboratorio-de-las-promesas/": "Psicología en práctica", "/laboratorio-de-las-reuniones/": "Psicología en práctica", "/laboratorio-de-la-jubilacion/": "Psicología en práctica", "/laboratorio-de-la-donacion/": "Psicología en práctica", "/laboratorio-de-pedir-ayuda/": "Psicología en práctica", "/laboratorio-de-la-entrevista-de-trabajo/": "Psicología en práctica", "/laboratorio-de-los-examenes/": "Psicología en práctica", "/laboratorio-de-las-propinas/": "Psicología en práctica", "/laboratorio-de-la-queja/": "Psicología en práctica", "/laboratorio-de-la-familia-politica/": "Psicología en práctica", "/laboratorio-de-la-estatura/": "Psicología en práctica", "/laboratorio-del-hincha/": "Psicología en práctica", "/laboratorio-de-las-fechas/": "Psicología en práctica", "/laboratorio-del-silencio/": "Psicología en práctica", "/laboratorio-de-los-tatuajes/": "Psicología en práctica", "/laboratorio-de-la-mesa/": "Psicología en práctica", "/laboratorio-del-apuro/": "Psicología en práctica", "/laboratorio-del-canto/": "Psicología en práctica", "/laboratorio-de-la-gratitud/": "Psicología en práctica", "/laboratorio-de-la-confianza/": "Psicología en práctica", "/laboratorio-del-transito/": "Psicología en práctica", "/laboratorio-del-clima-y-los-ritmos/": "Psicología en práctica", "/laboratorio-de-la-lateralidad/": "Psicología en práctica", "/laboratorio-de-las-lenguas/": "Psicología en práctica", "/laboratorio-de-los-gestos/": "Psicología en práctica", "/laboratorio-de-los-secretos/": "Psicología en práctica", "/laboratorio-del-tiempo-libre/": "Psicología en práctica", "/laboratorio-del-orgullo-y-la-humildad/": "Psicología en práctica", "/laboratorio-de-los-regalos-y-los-rituales/": "Psicología en práctica", "/laboratorio-de-la-voz/": "Psicología en práctica", "/laboratorio-de-la-espera/": "Psicología en práctica", "/laboratorio-del-lugar/": "Psicología en práctica", "/laboratorio-de-los-nombres/": "Psicología en práctica", "/laboratorio-del-perdon/": "Psicología en práctica", "/laboratorio-del-cine/": "Psicología en práctica", "/laboratorio-de-la-segunda-oportunidad/": "Psicología en práctica", "/laboratorio-del-llanto/": "Psicología en práctica", "/laboratorio-de-los-abuelos/": "Psicología en práctica", "/laboratorio-de-los-objetos/": "Psicología en práctica", "/laboratorio-de-la-lectura/": "Psicología en práctica", "/laboratorio-de-la-coparentalidad/": "Psicología en práctica", "/laboratorio-de-los-hermanos/": "Psicología en práctica", "/laboratorio-del-juego-de-azar/": "Psicología en práctica", "/laboratorio-de-la-supersticion/": "Psicología en práctica", "/laboratorio-de-la-magia/": "Psicología en práctica", "/laboratorio-de-genes-y-ambiente/": "Psicología en práctica", "/laboratorio-del-arrepentimiento/": "Psicología en práctica", "/laboratorio-de-los-sentidos/": "Psicología en práctica", "/laboratorio-de-la-atraccion/": "Psicología en práctica", "/laboratorio-de-las-altas-capacidades/": "Psicología en práctica", "/laboratorio-del-rumor-y-el-chisme/": "Psicología en práctica", "/laboratorio-de-las-multitudes/": "Psicología en práctica", "/laboratorio-de-los-ambientes-extremos/": "Psicología en práctica", "/laboratorio-de-la-mente-y-la-ia/": "Psicología en práctica", "/laboratorio-del-juego/": "Psicología en práctica", "/laboratorio-de-la-pobreza-y-la-desigualdad/": "Psicología en práctica", "/laboratorio-de-la-guerra-y-el-regreso/": "Psicología en práctica", "/laboratorio-de-la-ciudad/": "Psicología en práctica", "/laboratorio-de-los-videojuegos/": "Psicología en práctica", "/laboratorio-del-consumo/": "Psicología en práctica", "/laboratorio-de-la-comunicacion-no-verbal/": "Psicología en práctica", "/laboratorio-de-la-persuasion/": "Psicología en práctica", "/laboratorio-de-emergencias-y-desastres/": "Psicología en práctica", "/laboratorio-de-la-soledad/": "Psicología en práctica", "/laboratorio-de-la-mente-del-bebe/": "Psicología en práctica", "/laboratorio-de-la-ayuda-y-la-bondad/": "Psicología en práctica", "/laboratorio-de-la-migracion/": "Psicología en práctica", "/laboratorio-del-aprendizaje/": "Psicología en práctica", "/laboratorio-de-la-autoestima-y-el-yo/": "Psicología en práctica", "/laboratorio-de-la-relacion-con-la-comida/": "Psicología en práctica", "/laboratorio-de-la-mente-animal/": "Psicología en práctica", "/laboratorio-de-los-dilemas-morales/": "Psicología en práctica", "/laboratorio-de-la-atencion/": "Psicología en práctica", "/laboratorio-de-la-memoria-cotidiana/": "Psicología en práctica", "/laboratorio-de-la-pareja-que-dura/": "Psicología en práctica", "/laboratorio-de-la-adolescencia/": "Psicología en práctica", "/laboratorio-de-la-motivacion/": "Psicología en práctica", "/laboratorio-de-la-creatividad/": "Psicología en práctica", "/laboratorio-de-la-sugestion-y-la-hipnosis/": "Psicología en práctica", "/laboratorio-del-juego-en-terapia/": "Psicología en práctica", "/laboratorio-de-las-masculinidades/": "Psicología en práctica", "/laboratorio-de-criar-con-calidez-y-limites/": "Psicología en práctica", "/laboratorio-del-razonamiento/": "Psicología en práctica", "/laboratorio-de-la-percepcion/": "Psicología en práctica", "/laboratorio-de-la-discriminacion-cotidiana/": "Psicología en práctica", "/laboratorio-de-la-historia-de-origen/": "Psicología en práctica", "/laboratorio-de-las-familias-de-hoy/": "Psicología en práctica", "/laboratorio-de-vivir-con-una-enfermedad-cronica/": "Psicología en práctica", "/laboratorio-de-acompanar-a-quien-cuidamos/": "Psicología en práctica", "/laboratorio-de-las-mentes-diversas/": "Psicología en práctica", "/laboratorio-de-la-discapacidad-y-el-entorno/": "Psicología en práctica", "/laboratorio-de-las-razones-para-vivir/": "Psicología en práctica", "/laboratorio-de-tu-estilo-de-liderazgo/": "Psicología en práctica", "/laboratorio-del-poder-y-sus-trampas/": "Psicología en práctica", "/laboratorio-de-liderar-sin-cargo/": "Psicología en práctica", "/laboratorio-de-la-mente-y-los-numeros/": "Psicología en práctica", "/laboratorio-del-diseno-y-el-error-humano/": "Psicología en práctica", "/laboratorio-de-la-historia-el-lugar-y-el-relato/": "Psicología en práctica", "/laboratorio-de-la-mente-y-la-conciencia/": "Psicología en práctica", "/laboratorio-del-reconocimiento-y-la-identidad/": "Psicología en práctica", "/laboratorio-de-la-vida-contemporanea/": "Psicología en práctica", "/laboratorio-de-los-mitos-de-la-psicologia/": "Psicología en práctica", "/laboratorio-del-lenguaje-y-el-pensamiento/": "Psicología en práctica", "/laboratorio-de-como-aprendemos-a-hablar/": "Psicología en práctica", "/laboratorio-de-las-dificultades-del-lenguaje/": "Psicología en práctica", "/laboratorio-de-tu-forma-de-amar/": "Psicología en práctica", "/laboratorio-del-enamoramiento/": "Psicología en práctica", "/laboratorio-del-desamor/": "Psicología en práctica", "/laboratorio-de-tus-habitos/": "Psicología en práctica", "/laboratorio-de-crear-un-habito/": "Psicología en práctica", "/laboratorio-de-dejar-un-habito/": "Psicología en práctica", "/laboratorio-de-tus-amistades/": "Psicología en práctica", "/laboratorio-de-cultivar-la-amistad/": "Psicología en práctica", "/laboratorio-de-la-amistad-y-la-salud/": "Psicología en práctica", "/laboratorio-de-tu-curiosidad/": "Psicología en práctica", "/laboratorio-del-aburrimiento/": "Psicología en práctica", "/laboratorio-del-asombro/": "Psicología en práctica", "/laboratorio-de-tu-imagen-corporal/": "Psicología en práctica", "/laboratorio-del-cuerpo-y-la-mirada-de-los-otros/": "Psicología en práctica", "/laboratorio-del-cuerpo-en-las-pantallas/": "Psicología en práctica", "/laboratorio-de-tu-relacion-con-el-dinero/": "Psicología en práctica", "/laboratorio-de-gastar-mejor/": "Psicología en práctica", "/laboratorio-de-las-compras-y-las-deudas/": "Psicología en práctica", "/laboratorio-del-tiempo-que-se-estira/": "Psicología en práctica", "/laboratorio-de-tu-perspectiva-temporal/": "Psicología en práctica", "/laboratorio-del-viaje-mental-en-el-tiempo/": "Psicología en práctica", "/laboratorio-de-tus-mentiras-cotidianas/": "Psicología en práctica", "/laboratorio-del-engano-y-la-manipulacion/": "Psicología en práctica", "/laboratorio-de-los-secretos-y-el-autoengano/": "Psicología en práctica", "/laboratorio-de-lo-que-nos-hace-reir/": "Psicología en práctica", "/laboratorio-de-tus-estilos-de-humor/": "Psicología en práctica", "/laboratorio-de-la-risa-compartida/": "Psicología en práctica", "/laboratorio-de-que-harias-vos/": "Psicología en práctica", "/laboratorio-de-las-trampas-de-la-mente/": "Psicología en práctica", "/laboratorio-de-los-experimentos-cotidianos/": "Psicología en práctica", "/laboratorio-de-la-funcion-del-consumo/": "Psicología en práctica", "/laboratorio-de-la-prevencion-de-recaidas/": "Psicología en práctica", "/laboratorio-de-los-caminos-de-salida/": "Psicología en práctica", "/laboratorio-del-reloj-social/": "Psicología en práctica", "/laboratorio-de-la-revision-de-vida/": "Psicología en práctica", "/laboratorio-de-los-estereotipos-de-edad/": "Psicología en práctica", "/laboratorio-de-la-cooperacion-y-el-conflicto/": "Psicología en práctica", "/laboratorio-de-las-narrativas-del-conflicto/": "Psicología en práctica", "/laboratorio-de-la-reconciliacion/": "Psicología en práctica", "/laboratorio-del-ritmo-del-sueno/": "Psicología en práctica", "/laboratorio-de-la-noche-que-suena/": "Psicología en práctica", "/laboratorio-de-las-pesadillas-y-los-suenos-lucidos/": "Psicología en práctica", "/laboratorio-del-cuerpo-de-la-emocion/": "Psicología en práctica", "/laboratorio-de-la-evaluacion-emocional/": "Psicología en práctica", "/laboratorio-de-las-estrategias-de-regulacion/": "Psicología en práctica", "/laboratorio-de-la-memoria-de-trabajo/": "Psicología en práctica", "/laboratorio-de-la-atencion-selectiva/": "Psicología en práctica", "/laboratorio-del-recuerdo-que-se-reconstruye/": "Psicología en práctica", "/laboratorio-del-medio-y-el-mensaje/": "Psicología en práctica", "/laboratorio-de-las-maquinas-que-hablan/": "Psicología en práctica", "/laboratorio-de-la-vida-en-linea/": "Psicología en práctica", "/laboratorio-de-la-transparencia-psiquica/": "Psicología en práctica", "/laboratorio-del-dialogo-con-el-bebe/": "Psicología en práctica", "/laboratorio-del-posparto/": "Psicología en práctica", "/laboratorio-de-la-mirada-estetica/": "Psicología en práctica", "/laboratorio-de-la-escucha-musical/": "Psicología en práctica", "/laboratorio-de-la-expresion-artistica/": "Psicología en práctica", "/laboratorio-del-autoritarismo-y-el-grupo/": "Psicología en práctica", "/laboratorio-de-los-fundamentos-morales/": "Psicología en práctica", "/laboratorio-de-la-polarizacion/": "Psicología en práctica", "/laboratorio-de-la-imagen-de-dios/": "Psicología en práctica", "/laboratorio-del-afrontamiento-espiritual/": "Psicología en práctica", "/laboratorio-de-lo-sagrado-y-la-experiencia/": "Psicología en práctica", "/laboratorio-de-los-atajos-mentales/": "Psicología en práctica", "/laboratorio-del-dinero-y-la-mente/": "Psicología en práctica", "/laboratorio-de-los-empujones-y-la-justicia/": "Psicología en práctica", "/laboratorio-de-la-zona-optima/": "Psicología en práctica", "/laboratorio-de-la-atencion-en-juego/": "Psicología en práctica", "/laboratorio-del-equipo-y-la-motivacion/": "Psicología en práctica", "/laboratorio-de-los-aceleradores-y-frenos/": "Psicología en práctica", "/laboratorio-del-deseo-en-la-pareja/": "Psicología en práctica", "/laboratorio-de-la-diversidad-y-el-estigma/": "Psicología en práctica", "/laboratorio-del-sentido-de-comunidad/": "Psicología en práctica", "/laboratorio-de-la-investigacion-accion/": "Psicología en práctica", "/laboratorio-de-la-prevencion-y-el-poder/": "Psicología en práctica", "/laboratorio-del-aprendizaje-significativo/": "Psicología en práctica", "/laboratorio-de-la-practica-y-la-dificultad/": "Psicología en práctica", "/laboratorio-de-las-expectativas-en-el-aula/": "Psicología en práctica", "/laboratorio-de-las-demandas-y-los-recursos/": "Psicología en práctica", "/laboratorio-del-sentido-del-trabajo/": "Psicología en práctica", "/laboratorio-del-equipo-y-la-cultura/": "Psicología en práctica", "/laboratorio-del-cerebro-que-recuerda/": "Psicología en práctica", "/laboratorio-del-mapa-del-cuerpo/": "Psicología en práctica", "/laboratorio-de-las-funciones-ejecutivas/": "Psicología en práctica", "/laboratorio-de-la-atencion-restaurada/": "Psicología en práctica", "/laboratorio-de-la-tierra-que-duele/": "Psicología en práctica", "/laboratorio-de-los-animales-companeros/": "Psicología en práctica", "/laboratorio-de-las-dimensiones-culturales/": "Psicología en práctica", "/laboratorio-de-la-aculturacion/": "Psicología en práctica", "/laboratorio-de-la-mente-cultural/": "Psicología en práctica", "/laboratorio-de-la-coherencia-y-la-salud/": "Psicología en práctica", "/laboratorio-de-las-etapas-del-cambio/": "Psicología en práctica", "/laboratorio-del-cuerpo-que-escucha/": "Psicología en práctica", "/laboratorio-de-la-memoria-maleable/": "Psicología en práctica", "/laboratorio-del-interrogatorio-y-la-prueba/": "Psicología en práctica", "/laboratorio-del-riesgo-y-el-cambio/": "Psicología en práctica", "/laboratorio-de-la-relacion-terapeutica/": "Psicología en práctica", "/laboratorio-de-la-pareja-y-la-aceptacion/": "Psicología en práctica", "/laboratorio-de-los-procesos/": "Psicología en práctica", "/laboratorio-de-las-emociones-como-alarmas/": "Psicología en práctica", "/laboratorio-del-cerebro-social/": "Psicología en práctica", "/laboratorio-del-desajuste-evolutivo/": "Psicología en práctica", "/laboratorio-de-los-rasgos/": "Psicología en práctica", "/laboratorio-de-situaciones-y-relatos/": "Psicología en práctica", "/laboratorio-de-la-inteligencia-y-la-herencia/": "Psicología en práctica", "/laboratorio-del-estilo-de-vida/": "Psicología en práctica", "/laboratorio-del-aliento/": "Psicología en práctica", "/laboratorio-del-coraje-y-la-comunidad/": "Psicología en práctica", "/laboratorio-del-ecosistema/": "Psicología en práctica", "/laboratorio-del-temperamento-y-el-ambiente/": "Psicología en práctica", "/laboratorio-de-la-identidad-y-el-relato/": "Psicología en práctica", "/laboratorio-de-envejecer-bien/": "Psicología en práctica", "/laboratorio-del-atomo-social/": "Psicología en práctica", "/laboratorio-del-teatro-del-oprimido/": "Psicología en práctica", "/laboratorio-de-la-escena-y-el-rol/": "Psicología en práctica", "/laboratorio-de-la-voz-propia/": "Psicología en práctica", "/laboratorio-de-los-roles-de-genero/": "Psicología en práctica", "/laboratorio-del-cuidado-y-la-carga/": "Psicología en práctica", "/laboratorio-de-seguridad-y-reconexion/": "Psicología en práctica", "/laboratorio-de-las-atribuciones/": "Psicología en práctica", "/laboratorio-del-espectador/": "Psicología en práctica", "/laboratorio-de-las-representaciones-sociales/": "Psicología en práctica", "/laboratorio-de-la-persuasion-y-la-evidencia/": "Psicología en práctica", "/laboratorio-del-aferramiento-y-la-privacion/": "Psicología en práctica", "/laboratorio-del-respeto-al-nino/": "Psicología en práctica", "/laboratorio-del-trabajo-y-el-curso-de-la-vida/": "Psicología en práctica", "/laboratorio-del-destino-familiar/": "Psicología en práctica", "/laboratorio-de-la-aldea-terapeutica/": "Psicología en práctica", "/laboratorio-de-pensar-demasiado/": "Psicología en práctica", "/laboratorio-del-desarrollo-en-contexto/": "Psicología en práctica", "/laboratorio-de-la-mirada-y-la-identidad/": "Psicología en práctica", "/laboratorio-de-las-penas/": "Psicología en práctica", "/laboratorio-del-caracter/": "Psicología en práctica", "/laboratorio-del-collar-de-la-paloma/": "Psicología en práctica", "/laboratorio-del-solitario-y-el-grupo/": "Psicología en práctica", "/laboratorio-del-yo-entre-otros/": "Psicología en práctica", "/laboratorio-del-amae-y-el-ajase/": "Psicología en práctica", "/laboratorio-de-la-cara-y-el-favor/": "Psicología en práctica", "/laboratorio-de-la-mente-descolonizada/": "Psicología en práctica", "/laboratorio-de-la-actividad/": "Psicología en práctica", "/laboratorio-de-la-zona-de-desarrollo/": "Psicología en práctica", "/laboratorio-del-movimiento-y-la-anticipacion/": "Psicología en práctica", "/laboratorio-de-la-vivencia/": "Psicología en práctica", "/laboratorio-del-campo-analitico/": "Psicología en práctica", "/laboratorio-de-la-culpa-y-la-migracion/": "Psicología en práctica", "/laboratorio-de-lo-vincular/": "Psicología en práctica", "/laboratorio-del-jugar-y-la-subjetividad/": "Psicología en práctica", "/laboratorio-del-reconocimiento-mutuo/": "Psicología en práctica", "/laboratorio-de-los-estados-del-self/": "Psicología en práctica", "/laboratorio-de-las-rupturas-y-reparaciones/": "Psicología en práctica", "/laboratorio-de-los-momentos-de-encuentro/": "Psicología en práctica", "/laboratorio-de-las-necesidades-del-self/": "Psicología en práctica", "/laboratorio-de-la-empatia-y-la-respuesta-optima/": "Psicología en práctica", "/laboratorio-de-la-intersubjetividad/": "Psicología en práctica", "/laboratorio-de-la-motivacion-y-el-vinculo-temprano/": "Psicología en práctica", "/laboratorio-de-la-fantasia-inconsciente/": "Psicología en práctica", "/laboratorio-de-la-transferencia-y-los-refugios-psiquicos/": "Psicología en práctica", "/laboratorio-de-la-piel-psiquica-y-la-observacion/": "Psicología en práctica", "/laboratorio-de-los-independientes/": "Psicología en práctica", "/laboratorio-del-significante/": "Psicología en práctica", "/laboratorio-del-deseo-y-el-goce/": "Psicología en práctica", "/laboratorio-de-la-herencia-y-el-nombre-del-padre/": "Psicología en práctica", "/laboratorio-del-sujeto-y-el-lazo-social/": "Psicología en práctica", "/laboratorio-psicoanalisis-klein-winnicott/": "Psicología en práctica", "/laboratorio-de-relaciones-y-poder-personal/": "Psicología en práctica",
    "/laboratorio-de-aprendizaje-y-habito/": "Psicología en práctica", "/laboratorio-del-desarrollo-y-el-apego/": "Psicología en práctica",
    "/laboratorio-de-transacciones-y-estados-del-yo/": "Psicología en práctica", "/laboratorio-del-guion-de-vida/": "Psicología en práctica", "/laboratorio-de-analisis-transaccional-relacional/": "Psicología en práctica", "/laboratorio-de-adaptaciones-y-juegos-psicologicos/": "Psicología en práctica", "/laboratorio-de-autonomia-y-sentido/": "Psicología en práctica", "/laboratorio-de-la-psique-y-la-imagen/": "Psicología en práctica",
    "/laboratorio-de-pesadillas/": "Emociones", "/laboratorio-de-pareja/": "Vínculos", "/laboratorio-de-adolescentes/": "Vínculos",
    "/laboratorio-de-psicologia-corporal/": "Cuerpo y respiración", "/laboratorio-de-la-coraza-y-los-segmentos/": "Cuerpo y respiración", "/laboratorio-de-la-energia-y-el-caracter/": "Cuerpo y respiración", "/laboratorio-de-la-conciencia-sensorial/": "Cuerpo y respiración", "/laboratorio-del-cuerpo-y-la-memoria/": "Cuerpo y respiración", "/laboratorio-de-terapias-corporales/": "Cuerpo y respiración", "/laboratorio-de-focusing/": "Cuerpo y respiración", "/laboratorio-de-tono-postura-y-movimiento/": "Cuerpo y respiración", "/laboratorio-de-psicologia-transpersonal/": "Enfoques", "/laboratorio-de-los-estados-de-conciencia/": "Enfoques", "/laboratorio-del-ego-y-el-despertar/": "Enfoques", "/laboratorio-de-la-practica-con-corazon/": "Enfoques", "/laboratorio-del-discernimiento-espiritual/": "Enfoques", "/laboratorio-de-espiritualidad-y-psique/": "Enfoques", "/laboratorio-de-psicosintesis/": "Enfoques",
    "/laboratorio-del-amor-como-arte/": "Vínculos", "/laboratorio-de-los-lenguajes-del-amor/": "Vínculos", "/laboratorio-estoico/": "Filosofía en práctica", "/laboratorio-de-grupos/": "Vínculos",
    "/laboratorio-te-whare-tapa-wha/": "Psicología en práctica", "/laboratorio-de-ubuntu/": "Vínculos", "/laboratorio-de-musar/": "Filosofía en práctica", "/laboratorio-de-lojong/": "Filosofía en práctica", "/laboratorio-epicureo/": "Filosofía en práctica",
    "/laboratorio-de-dadirri/": "Vínculos",
    "/laboratorio-isuma/": "Emociones",
    "/laboratorio-de-interser/": "Cuerpo y respiración",
    "/laboratorio-de-saudade/": "Emociones",
    "/laboratorio-grupo-operativo/": "Vínculos",
    "/laboratorio-sufi/": "Filosofía en práctica",
    "/laboratorio-de-sankofa/": "Psicología en práctica",
    "/laboratorio-del-palaver/": "Vínculos",
    "/laboratorio-yo-tu/": "Filosofía en práctica",
    "/laboratorio-de-wu-wei/": "Filosofía en práctica",
    "/laboratorio-de-mono-no-aware/": "Filosofía en práctica",
    "/laboratorio-de-karma-yoga/": "Filosofía en práctica",
    "/laboratorio-de-originacion-dependiente/": "Filosofía en práctica",
    "/laboratorio-de-ayni/": "Vínculos",
    "/laboratorio-de-kume-mongen/": "Psicología en práctica",
    "/laboratorio-del-absurdo/": "Filosofía en práctica",
    "/laboratorio-de-simplicidad/": "Filosofía en práctica",
    "/laboratorio-del-cuidado-de-si/": "Filosofía en práctica",
    "/laboratorio-de-autenticidad/": "Psicología en práctica",
    "/laboratorio-gottman/": "Vínculos",
    "/laboratorio-centrado-en-soluciones/": "Psicología en práctica",
    "/laboratorio-del-estar/": "Filosofía en práctica",
    "/laboratorio-del-marcador-somatico/": "Emociones",
    "/laboratorio-de-mentalidad-de-crecimiento/": "Psicología en práctica",
    "/laboratorio-de-influencia-social/": "Vínculos",
    "/laboratorio-de-los-mensajes-enigmaticos/": "Psicología en práctica",
    "/laboratorio-del-ensayo-de-si/": "Filosofía en práctica",
    "/ilusiones-visuales-y-cerebro/": "Aprendizaje y cambio",
    "/laboratorio-de-interocepcion/": "Cuerpo y respiración",
    "/juego-mito-o-verdad-del-cerebro/": "Aprendizaje y cambio",
    "/juegos-del-cerebro/": "Aprendizaje y cambio",
    "/laboratorio-de-seneca/": "Filosofía en práctica", "/laboratorio-de-marco-aurelio/": "Filosofía en práctica",
    "/laboratorio-de-la-vida-que-no-es-breve/": "Filosofía en práctica",
    "/laboratorio-de-la-angustia/": "Filosofía en práctica", "/laboratorio-de-virtudes/": "Filosofía en práctica",
    "/laboratorio-mi-mapa-de-vinculos/": "Vínculos",
    "/laboratorio-rueda-de-las-emociones/": "Emociones", "/laboratorio-respirar-volver-al-presente/": "Cuerpo y respiración",
}
ORDEN_TEMAS = ["Emociones", "Vínculos", "Jung y autoconocimiento", "Cuerpo y respiración", "Enfoques", "Aprendizaje y cambio", "Filosofía en práctica", "Psicología en práctica"]


# Un glifo orgánico por tema del catálogo de laboratorios (24×24, trazo).
_G = '<svg class="lab-glifo" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{}</svg>'
GLIFOS_TEMA = {
    "Emociones": _G.format('<path d="M12 3c3.5 4.5 6 7.5 6 10.5a6 6 0 0 1-12 0C6 10.5 8.5 7.5 12 3z"/>'),
    "Vínculos": _G.format('<circle cx="9" cy="12" r="5.5"/><circle cx="15" cy="12" r="5.5"/>'),
    "Jung y autoconocimiento": _G.format('<path d="M18.4 7.6A8 8 0 1 0 19.8 13"/><circle cx="12" cy="12" r="1.6"/>'),
    "Cuerpo y respiración": _G.format('<circle cx="12" cy="12" r="2.5"/><path d="M6.5 8.5a6.5 6.5 0 0 0 0 7M17.5 8.5a6.5 6.5 0 0 1 0 7M3.5 6a10 10 0 0 0 0 12M20.5 6a10 10 0 0 1 0 12"/>'),
    "Enfoques": _G.format('<path d="M5 19C5 10 10 5 19 5c0 9-5 14-14 14z"/><path d="M5 19L13 11"/>'),
    "Psicología en práctica": _G.format('<path d="M12 21c-4-3-7-6-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 4-3 7-7 10z"/>'),
    "Filosofía en práctica": _G.format('<path d="M4 19V7l8-3 8 3v12"/><path d="M9 19v-6h6v6"/>'),
    "Aprendizaje y cambio": _G.format('<path d="M12 12c0-1 1-2 2-2s2.5 1 2.5 2.5S15 16 12.5 16 8 14 8 11s2.5-5.5 6-5.5 6 3 6 6.5"/>'),
}


LAB_MAPA = cargar_json("laboratorios-mapa.json")
ENFOQUES_ORDEN = [e["nombre"] for e in LAB_MAPA["enfoques"]]
ENFOQUE_LAB = {r: e["nombre"] for e in LAB_MAPA["enfoques"] for r in e["rutas"]}
NIVELES_ORDEN = ["Puerta de entrada", "Básico", "Medio", "Avanzado", "Independiente"]
RECORRIDOS = LAB_MAPA["recorridos"]


def _niveles_de_paginas():
    """Nivel de cada laboratorio según el antetítulo de su página."""
    niveles = {}
    for f in (CONTENIDO / "paginas").glob("laboratorio*.html"):
        t = f.read_text(encoding="utf-8")[:3000]
        r = re.search(r'"ruta": "([^"]*)"', t)
        a = re.search(r'"antetitulo": "([^"]*)"', t)
        if not r:
            continue
        a = a.group(1) if a else ""
        if "Puerta de entrada" in a or "Primeros auxilios" in a:
            n = "Puerta de entrada"
        elif re.search(r"Nivel 1\b", a):
            n = "Básico"
        elif re.search(r"Nivel 2\b", a):
            n = "Medio"
        elif re.search(r"Nivel [34]\b", a):
            n = "Avanzado"
        else:
            n = "Independiente"
        niveles[r.group(1)] = n
    return niveles


NIVEL_LAB = _niveles_de_paginas()


def slug_simple(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def bloque_laboratorios():
    items = []
    for l in LABORATORIOS:
        r = l["ruta"]
        tema, enf, niv = TEMAS_LAB.get(r, ""), ENFOQUE_LAB.get(r, ""), NIVEL_LAB.get(r, "Independiente")
        meta = esc(enf) + ("" if niv == "Independiente" else " · " + esc(niv if niv == "Puerta de entrada" else "nivel " + niv.lower()))
        items.append(
            f'<a class="lab-catalogo__item" href="{r}" data-tema="{esc(tema)}" data-enfoque="{esc(enf)}" data-nivel="{esc(niv)}">{GLIFOS_TEMA.get(tema, "")}<span class="recursos-indice__tipo">{esc(l["tipo"])}</span>'
            f'<strong>{esc(l["titulo"])}</strong><span>{esc(l["descripcion"])}</span><span class="lab-catalogo__meta">{meta}</span><span class="lab-catalogo__ir">Entrar al laboratorio →</span></a>')
    return f'<div class="lab-catalogo revelar" data-lab-catalogo>{"".join(items)}</div>'


def bloque_filtros_laboratorios():
    grupos = [("tema", "Tema", ORDEN_TEMAS), ("enfoque", "Enfoque", ENFOQUES_ORDEN), ("nivel", "Nivel", NIVELES_ORDEN)]
    html = ""
    for clave, nombre, valores in grupos:
        botones = f'<button type="button" class="lab-filtro" aria-pressed="true" data-grupo="{clave}" data-filtro="">Todos</button>' + "".join(
            f'<button type="button" class="lab-filtro" aria-pressed="false" data-grupo="{clave}" data-filtro="{esc(v)}" data-slug="{slug_simple(v)}">{esc(v)} <span class="lab-filtro__n" data-n></span></button>'
            for v in valores)
        html += (f'<div class="lab-filtros__grupo"><p class="lab-filtros__nombre" id="lf-{clave}">{nombre}</p>'
                 f'<div class="lab-filtros__fila" role="group" aria-labelledby="lf-{clave}">{botones}</div></div>')
    return (f'<div class="lab-filtros" data-lab-filtros hidden>{html}'
            f'<p class="lab-filtros__pie"><span class="lab-filtros__estado" role="status" data-lab-filtros-estado></span>'
            f'<button type="button" class="lab-filtros__limpiar" data-lab-filtros-limpiar hidden>Quitar filtros</button></p></div>')


def _nombre_lab():
    return {l["ruta"]: l["titulo"] for l in LABORATORIOS}


def bloque_recorridos():
    nombres = _nombre_lab()
    indice = "".join(f'<a class="lab-filtro" href="#{r["clave"]}">{esc(r["titulo"])}</a>' for r in RECORRIDOS)
    secciones = ""
    for r in RECORRIDOS:
        pasos = ""
        for i, (ruta, por_que) in enumerate(r["pasos"], 1):
            enf = ENFOQUE_LAB.get(ruta, "")
            pasos += (f'<li class="recorrido__paso" data-recorrido-paso="{ruta}"><span class="recorrido__num" aria-hidden="true">{i}</span>'
                      f'<div><a href="{ruta}?recorrido={r["clave"]}"><strong>{esc(nombres[ruta])}</strong></a>'
                      f'<span class="recorrido__enfoque">{esc(enf)}</span><p>{esc(por_que)}</p>'
                      f'<label class="recorrido__hecho"><input type="checkbox" value="{ruta}"> Lo hice</label></div></li>')
        secciones += (f'<section class="recorrido revelar" id="{r["clave"]}" aria-labelledby="t-{r["clave"]}" data-recorrido="{r["clave"]}">'
                      f'<h2 id="t-{r["clave"]}">{esc(r["titulo"])}</h2><p class="recorrido__intro">{esc(r["intro"])}</p>'
                      f'<ol class="recorrido__pasos">{pasos}</ol>'
                      f'<p class="recorrido__progreso" data-recorrido-progreso aria-live="polite"></p>'
                      f'<p><a class="boton boton--chico" href="{r["pasos"][0][0]}?recorrido={r["clave"]}">Empezar por el paso 1</a></p></section>')
    return f'<nav class="lab-filtros__fila recorridos-indice revelar" aria-label="Elegí un recorrido">{indice}</nav>{secciones}'


def bloque_mapa_laboratorios():
    nombres = _nombre_lab()
    por_enf = {e: [] for e in ENFOQUES_ORDEN}
    por_tema = {t: [] for t in ORDEN_TEMAS}
    for l in LABORATORIOS:
        por_enf[ENFOQUE_LAB[l["ruta"]]].append(l["ruta"])
        por_tema.setdefault(TEMAS_LAB.get(l["ruta"], ""), []).append(l["ruta"])
    orden_niv = {n: i for i, n in enumerate(NIVELES_ORDEN)}
    # Matriz enfoque × tema
    cab = "".join(f'<th scope="col"><span>{esc(t)}</span></th>' for t in ORDEN_TEMAS)
    filas = ""
    maximo = max(sum(1 for r in por_enf[e] if TEMAS_LAB.get(r) == t) for e in ENFOQUES_ORDEN for t in ORDEN_TEMAS) or 1
    for e in ENFOQUES_ORDEN:
        celdas = ""
        for t in ORDEN_TEMAS:
            n = sum(1 for r in por_enf[e] if TEMAS_LAB.get(r) == t)
            if n:
                celdas += (f'<td><a href="/laboratorios/?enfoque={slug_simple(e)}&amp;tema={slug_simple(t)}" style="--int:{0.18 + 0.82 * n / maximo:.2f}" '
                           f'aria-label="{n} de {esc(e)} en {esc(t)}">{n}</a></td>')
            else:
                celdas += '<td><span aria-hidden="true">·</span></td>'
        filas += f'<tr><th scope="row"><a href="/laboratorios/?enfoque={slug_simple(e)}">{esc(e)}</a> <small>{len(por_enf[e])}</small></th>{celdas}</tr>'
    matriz = (f'<div class="mapa-labs__tabla" tabindex="0" role="region" aria-label="Cantidad de laboratorios por enfoque y por tema">'
              f'<table><thead><tr><th scope="col">Enfoque</th>{cab}</tr></thead><tbody>{filas}</tbody></table></div>')

    def chip(r, etiqueta):
        niv = NIVEL_LAB.get(r, "Independiente")
        marca = "" if niv == "Independiente" else f'<span class="mapa-labs__nivel mapa-labs__nivel--{slug_simple(niv)}">{esc("Entrada" if niv == "Puerta de entrada" else niv)}</span>'
        return f'<li><a href="{r}">{marca}{esc(nombres[r])}</a><small>{esc(etiqueta)}</small></li>'

    desc = {e["nombre"]: e["descripcion"] for e in LAB_MAPA["enfoques"]}
    vista_enf = "".join(
        f'<section class="mapa-labs__grupo"><h3>{esc(e)} <span>{len(rs)}</span></h3><p>{esc(desc[e])}</p><ul>'
        + "".join(chip(r, TEMAS_LAB.get(r, "")) for r in sorted(rs, key=lambda r: (orden_niv[NIVEL_LAB.get(r, "Independiente")], nombres[r])))
        + "</ul></section>" for e, rs in por_enf.items())
    vista_tema = "".join(
        f'<section class="mapa-labs__grupo"><h3>{GLIFOS_TEMA.get(t, "")}{esc(t)} <span>{len(rs)}</span></h3><ul>'
        + "".join(chip(r, ENFOQUE_LAB[r]) for r in sorted(rs, key=lambda r: (ENFOQUES_ORDEN.index(ENFOQUE_LAB[r]), orden_niv[NIVEL_LAB.get(r, "Independiente")], nombres[r])))
        + "</ul></section>" for t, rs in por_tema.items() if rs)
    return (f'<section class="revelar" aria-labelledby="t-matriz"><h2 id="t-matriz">De un vistazo</h2>'
            f'<p>Cada número es la cantidad de laboratorios de ese enfoque en ese tema. Tocalo para verlos en el catálogo.</p>{matriz}</section>'
            f'<section class="revelar" aria-labelledby="t-todos" style="margin-top:var(--sec)"><h2 id="t-todos">Los {len(LABORATORIOS)} laboratorios</h2>'
            f'<div class="lab-tarjeta" data-lab-selector><div class="opciones" role="radiogroup" aria-label="Agrupar por">'
            f'<label class="opcion"><input type="radio" name="mapa-vista" value="enfoque" checked><span>Por enfoque</span></label>'
            f'<label class="opcion"><input type="radio" name="mapa-vista" value="tema"><span>Por tema</span></label></div>'
            f'<div class="lab-panel mapa-labs" data-lab-panel="enfoque">{vista_enf}</div>'
            f'<div class="lab-panel mapa-labs" data-lab-panel="tema" hidden>{vista_tema}</div></div></section>')


# Guía «¿Por dónde empiezo?»: tema → página de motivo, artículos y laboratorios sugeridos.
GUIA = [
    ("ansiedad", "Ansiedad o preocupación", "/ansiedad-y-ataques-de-panico/", ["ansiedad-cuando-el-cuerpo-habla", "ansiedad-social", "respiracion-y-emociones", "ansiedad-por-la-salud", "fobias", "ansiedad-generalizada", "trastorno-obsesivo-compulsivo"], ["/laboratorio-de-ansiedad/", "/laboratorio-de-pensamientos-repetitivos/", "/laboratorio-respirar-volver-al-presente/", "/laboratorio-de-respiraciones/", "/laboratorio-de-miedos-y-fobias/", "/laboratorio-morita-y-naikan/"]),
    ("panico", "Ataques de pánico", "/ansiedad-y-ataques-de-panico/", ["ataque-de-panico-que-hacer", "respiracion-y-emociones", "fobias"], ["/laboratorio-de-ataques-de-panico/", "/laboratorio-de-presencia/", "/laboratorio-de-miedos-y-fobias/"]),
    ("tristeza", "Tristeza o desgano", "/depresion/", ["como-saber-si-necesito-terapia", "psicologo-o-psiquiatra", "la-motivacion"], ["/laboratorio-de-animo/", "/laboratorio-de-pensamientos-repetitivos/", "/laboratorio-de-emociones/", "/laboratorio-de-autocompasion/"]),
    ("vinculos", "Vínculos o pareja", "/dificultades-vinculares/", ["patrones-que-se-repiten-en-los-vinculos", "apego-ansioso-y-evitativo", "terapia-de-pareja", "el-apego", "los-celos", "infidelidad", "narcisismo"], ["/laboratorio-mi-mapa-de-vinculos/", "/laboratorio-de-vinculos/", "/laboratorio-de-comunicacion-no-violenta/", "/laboratorio-de-celos/", "/laboratorio-de-nunchi/", "/laboratorio-de-jeong/", "/laboratorio-del-yo-y-el-nosotros/"]),
    ("familia", "Mi familia", "/dificultades-vinculares/", ["terapia-sistemica", "el-genograma", "padres-de-adolescentes"], ["/laboratorio-mi-mapa-de-vinculos/", "/laboratorio-sistemico/", "/laboratorio-confuciano-de-vinculos/"]),
    ("duelo", "Un duelo o una pérdida", "/duelo-y-perdidas/", ["duelo-migratorio", "la-resiliencia", "duelo-perinatal"], ["/laboratorio-de-duelo/", "/laboratorio-de-psicotanatologia/"]),
    ("estres", "Estrés o agotamiento", "/estres-y-agotamiento/", ["burnout", "la-motivacion", "respiracion-y-emociones"], ["/laboratorio-de-estres/", "/laboratorio-de-resolucion-de-problemas/", "/laboratorio-de-mindfulness/", "/laboratorio-de-meditacion/", "/laboratorio-de-burnout/", "/laboratorio-taoista/", "/laboratorio-de-zhuangzi/", "/laboratorio-de-qigong-y-tai-chi/", "/laboratorio-de-zeigarnik/", "/laboratorio-de-los-yoga-sutras/"]),
    ("autoestima", "Autoestima o autocrítica", "/autoestima/", ["autoexigencia-y-perfeccionismo", "la-culpa", "psicologia-humanista-carl-rogers", "la-verguenza", "mejor-version-posible"], ["/laboratorio-de-autocompasion/", "/laboratorio-humanista/", "/laboratorio-mi-mejor-version/", "/laboratorio-de-culpa-y-verguenza/"]),
    ("sueno", "Dormir mal", "/estres-y-agotamiento/", ["insomnio", "pesadillas", "respiracion-y-emociones"], ["/laboratorio-de-insomnio/", "/laboratorio-de-descanso/", "/laboratorio-de-suenos/", "/laboratorio-de-zeigarnik/"]),
    ("crisis", "Una crisis o un cambio de etapa", "/crisis-vitales/", ["crisis-de-la-mitad-de-la-vida", "logoterapia-y-sentido", "ikigai"], ["/laboratorio-de-crisis-vitales/", "/laboratorio-de-resolucion-de-problemas/", "/laboratorio-de-sentido/", "/laboratorio-de-valores/", "/laboratorio-de-ikigai/"]),
    ("conocerme", "Conocerme más", "/terapia-junguiana/", ["la-sombra-segun-jung", "que-es-el-eneagrama", "tipos-psicologicos-jung"], ["/laboratorio-de-sombra-y-arquetipos/", "/laboratorio-de-imaginacion-activa/", "/laboratorio-mito-personal/", "/laboratorio-de-zhuangzi/"]),
    ("emociones", "Emociones que me desbordan", "/ansiedad-y-ataques-de-panico/", ["las-emociones-segun-jung", "la-ventana-de-tolerancia", "trastorno-limite-de-la-personalidad"], ["/laboratorio-rueda-de-las-emociones/", "/laboratorio-de-regulacion/", "/laboratorio-de-habilidades-dbt/", "/laboratorio-de-emociones/", "/laboratorio-de-pensamiento-dialectico/", "/laboratorio-de-pena-y-enojo/"]),
    ("cambio", "Cambiar hábitos o empezar algo", "/crisis-vitales/", ["procrastinacion", "metahabilidades", "la-motivacion", "tomar-decisiones"], ["/laboratorio-de-habitos/", "/laboratorio-de-creatividad/", "/laboratorio-de-decisiones/", "/laboratorio-de-kaizen/", "/laboratorio-de-zeigarnik/", "/laboratorio-de-andamiaje/"]),
    ("meditar", "Empezar a meditar o respirar mejor", "/terapia-junguiana/", ["que-es-la-meditacion", "cuando-meditar-no-es-recomendable"], ["/laboratorio-de-mindfulness/", "/laboratorio-de-meditacion/", "/laboratorio-de-respiraciones/"]),
    ("cuerpo", "Síntomas en el cuerpo o tensión", "/ansiedad-y-ataques-de-panico/", ["psicologia-corporal", "dolor-cronico-y-psicologia", "ansiedad-por-la-salud", "interocepcion", "mapa-de-las-psicoterapias-corporales"], ["/laboratorio-de-psicologia-corporal/", "/laboratorio-de-terapias-corporales/", "/laboratorio-de-regulacion/", "/laboratorio-de-tono-postura-y-movimiento/", "/laboratorio-de-qigong-y-tai-chi/", "/laboratorio-de-pena-y-enojo/"]),
    ("trauma", "Después de algo traumático", "/trauma/", ["estres-postraumatico", "la-ventana-de-tolerancia", "emdr", "somatic-experiencing", "el-cuerpo-lleva-la-cuenta"], ["/laboratorio-de-trauma/", "/laboratorio-de-regulacion/", "/laboratorio-respirar-volver-al-presente/"]),
    ("separacion", "Una separación", "/separaciones-complicadas/", ["hijos-y-separacion", "la-culpa", "el-enojo", "la-resiliencia"], ["/laboratorio-separarse-sin-perderse/", "/laboratorio-conflicto-alto-y-seguridad/", "/laboratorio-de-duelo/"]),
    ("violencia", "Conflicto o violencia en un vínculo", "/dificultades-vinculares/", ["violencia-en-la-pareja", "los-celos", "el-enojo"], ["/laboratorio-de-violencia-en-el-vinculo/", "/laboratorio-conflicto-alto-y-seguridad/", "/laboratorio-plan-de-seguridad/", "/laboratorio-de-asertividad/"]),
    ("soledad", "Soledad", "/dificultades-vinculares/", ["la-soledad", "hikikomori", "pantallas-y-redes-sociales"], ["/laboratorio-de-vinculos/", "/laboratorio-mi-mapa-de-vinculos/", "/laboratorio-de-soledad-y-conexion/"]),
    ("apego", "Mi forma de apegarme (ansiosa o evitativa)", "/dificultades-vinculares/", ["seguridad-ganada", "como-trabajar-el-apego-ansioso", "como-trabajar-el-apego-evitativo", "apego-desorganizado-y-temeroso", "como-es-un-apego-seguro"], ["/laboratorio-de-apego-seguro/", "/laboratorio-del-apego-ansioso/", "/laboratorio-del-apego-evitativo/", "/laboratorio-del-apego-temeroso-y-desorganizado/", "/laboratorio-de-seguridad-en-la-pareja/"]),
    ("paz", "Busco paz interior", "/estres-y-agotamiento/", ["paz-interior-segun-las-escuelas-psicologicas", "la-falsa-paz", "la-paz-en-los-vinculos", "dar-paz-en-medio-de-la-tormenta"], ["/laboratorio-de-paz-interior/", "/laboratorio-de-ecuanimidad/", "/laboratorio-de-paz-en-los-vinculos/", "/laboratorio-calma-en-la-tormenta/"]),
    ("enojo", "Enojo o bronca", "/dificultades-vinculares/", ["el-enojo", "la-culpa"], ["/laboratorio-de-emociones/", "/laboratorio-dbt-regulacion-emocional/", "/laboratorio-de-comunicacion-no-violenta/", "/laboratorio-de-pena-y-enojo/"]),
    ("perfeccionismo", "Autoexigencia o perfeccionismo", "/autoestima/", ["autoexigencia-y-perfeccionismo", "mejor-version-posible", "la-verguenza"], ["/laboratorio-mi-mejor-version/", "/laboratorio-de-autocompasion/", "/laboratorio-de-valores/", "/laboratorio-de-perfeccionismo/", "/laboratorio-de-wabi-sabi-y-kintsugi/"]),
    ("verguenza", "Vergüenza", "/autoestima/", ["la-verguenza", "la-culpa", "ansiedad-social"], ["/laboratorio-de-autocompasion/", "/laboratorio-compasion-tres-sistemas/", "/laboratorio-de-culpa-y-verguenza/"]),
    ("afrontar", "Afrontar algo difícil", "/estres-y-agotamiento/", ["estrategias-de-afrontamiento", "la-resiliencia", "burnout"], ["/laboratorio-de-afrontamiento/", "/laboratorio-de-resolucion-de-problemas/", "/laboratorio-dbt-tolerancia-al-malestar/"]),
    ("decidir", "Tomar una decisión difícil", "/crisis-vitales/", ["tomar-decisiones", "autoexigencia-y-perfeccionismo"], ["/laboratorio-de-decisiones/", "/laboratorio-de-resolucion-de-problemas/", "/laboratorio-de-valores/"]),
    ("proposito", "Propósito o vocación", "/crisis-vitales/", ["ikigai", "mejor-version-posible", "logoterapia-y-sentido"], ["/laboratorio-de-ikigai/", "/laboratorio-de-valores/", "/laboratorio-de-fortalezas-y-virtudes/"]),
    ("sentido", "Sentido o espiritualidad", "/crisis-vitales/", ["mapa-de-las-psicologias-espirituales", "logoterapia-y-sentido", "psicologia-positiva-existencial", "crisis-espiritual"], ["/laboratorio-de-sentido/", "/laboratorio-de-espiritualidad-y-psique/", "/laboratorio-de-ikigai/"]),
    ("consumos", "Alcohol u otros consumos", "/motivos-de-consulta/", ["estrategias-de-afrontamiento"], ["/laboratorio-de-alcohol-y-consumos/", "/laboratorio-de-conductas-compulsivas/"]),
    ("pantallas", "Uso de pantallas o redes", "/motivos-de-consulta/", ["pantallas-y-redes-sociales", "la-soledad"], ["/laboratorio-de-pantallas/", "/laboratorio-de-habitos/"]),
    ("comida", "Mi relación con la comida o con el cuerpo", "/motivos-de-consulta/", ["trastornos-de-la-conducta-alimentaria", "autoexigencia-y-perfeccionismo"], ["/laboratorio-de-autocompasion/"]),
    ("concentracion", "Me cuesta concentrarme u organizarme", "/motivos-de-consulta/", ["tdah-en-adultos", "procrastinacion"], ["/laboratorio-de-habitos/", "/laboratorio-de-aprendizaje-y-habito/", "/laboratorio-de-zeigarnik/", "/laboratorio-de-andamiaje/", "/laboratorio-de-habla-interna/"]),
    ("envejecer", "Envejecer o jubilarme", "/terapia-para-adultos-mayores/", ["vejez-y-jubilacion", "ikigai", "erik-erikson"], ["/laboratorio-de-crisis-vitales/", "/laboratorio-de-ikigai/", "/laboratorio-de-sentido/", "/laboratorio-de-jubilacion-y-nuevas-etapas/"]),
    ("sexualidad", "Sexualidad", "/dificultades-vinculares/", ["sexualidad", "la-verguenza"], ["/laboratorio-de-pareja/", "/laboratorio-de-vinculos/"]),
    ("riesgo", "Me preocupa que alguien se haga daño", "/motivos-de-consulta/", ["prevencion-del-suicidio", "autolesiones", "como-acompanar-a-alguien-con-depresion"], ["/laboratorio-plan-de-seguridad/", "/laboratorio-dbt-tolerancia-al-malestar/"]),
    ("apuestas", "Apuestas o juego", "/motivos-de-consulta/", ["apuestas-online", "pantallas-y-redes-sociales"], ["/laboratorio-de-apuestas-y-juego/", "/laboratorio-de-alcohol-y-consumos/", "/laboratorio-de-conductas-compulsivas/"]),
    ("cuidar", "Cuido a un familiar", "/terapia-para-adultos-mayores/", ["cuidar-a-un-familiar", "burnout", "vejez-y-jubilacion"], ["/laboratorio-para-quien-cuida/", "/laboratorio-de-autocompasion/", "/laboratorio-de-duelo/"]),
    ("hijos", "Mis hijos y una separación", "/separaciones-complicadas/", ["hijos-y-separacion", "padres-de-adolescentes"], ["/laboratorio-separarse-sin-perderse/", "/laboratorio-conflicto-alto-y-seguridad/", "/laboratorio-de-crianza/"]),
    ("animo", "Cambios de ánimo muy intensos", "/depresion/", ["trastorno-bipolar", "como-saber-si-necesito-terapia"], ["/laboratorio-de-animo/", "/laboratorio-de-insomnio/"]),
    ("familiar", "Me preocupa la salud mental de un familiar", "/motivos-de-consulta/", ["primer-episodio-psicotico", "trastorno-bipolar", "cuidar-a-un-familiar"], ["/laboratorio-para-quien-cuida/", "/laboratorio-de-autocompasion/"]),
    ("acoso", "Acoso en la escuela o en el trabajo", "/motivos-de-consulta/", ["acoso-escolar-y-laboral", "burnout"], ["/laboratorio-de-asertividad/", "/laboratorio-de-adolescentes/"]),
    ("diversidad", "Orientación sexual o identidad de género", "/motivos-de-consulta/", ["diversidad-sexual-e-identidad-de-genero", "sexualidad", "la-verguenza"], ["/laboratorio-de-autocompasion/", "/laboratorio-de-adolescentes/"]),
]


NOMBRES_MOTIVO = {"/ansiedad-y-ataques-de-panico/": "Ansiedad y ataques de pánico", "/depresion/": "Depresión",
                  "/dificultades-vinculares/": "Dificultades vinculares", "/duelo-y-perdidas/": "Duelo y pérdidas",
                  "/estres-y-agotamiento/": "Estrés y agotamiento", "/autoestima/": "Autoestima", "/crisis-vitales/": "Crisis vitales",
                  "/terapia-junguiana/": "Terapia junguiana", "/trauma/": "Trauma", "/separaciones-complicadas/": "Separaciones complicadas", "/motivos-de-consulta/": "Motivos de consulta", "/terapia-para-adultos-mayores/": "Terapia para adultos mayores"}


GUIA_TESTS = {
    "cuerpo": [("Test de conciencia corporal", "/test-de-conciencia-corporal/")],
    "afrontar": [("Test de afrontamiento del estrés", "/test-de-afrontamiento-del-estres/")],
    "sentido": [("Test de sentido y espiritualidad", "/test-de-sentido-y-espiritualidad/")],
    "proposito": [("Test de fortalezas", "/test-de-fortalezas/"), ("Test de sentido y espiritualidad", "/test-de-sentido-y-espiritualidad/")],
    "perfeccionismo": [("Escala de autocompasión de Neff", "/escala-de-autocompasion/"), ("Test de fortalezas", "/test-de-fortalezas/")],
    "trauma": [("Test de conciencia corporal", "/test-de-conciencia-corporal/")],
    "ansiedad": [("Escala de ansiedad GAD-7", "/escala-de-ansiedad-gad-7/")],
    "panico": [("Escala de ansiedad GAD-7", "/escala-de-ansiedad-gad-7/")],
    "tristeza": [("Cuestionario de ánimo PHQ-9", "/escala-de-animo-phq-9/"), ("Índice de bienestar WHO-5", "/indice-de-bienestar-who-5/"), ("Escala de Edimburgo (embarazo y posparto)", "/escala-de-depresion-perinatal-edimburgo/")],
    "vinculos": [("Test de estilos de apego", "/test-de-estilos-de-apego/")],
    "apego": [("Test de estilos de apego", "/test-de-estilos-de-apego/")],
    "estres": [("Escala de estrés percibido PSS-10", "/escala-de-estres-percibido/"), ("Inventario de burnout de Copenhague", "/escala-de-burnout-de-copenhague/"), ("Test de afrontamiento del estrés", "/test-de-afrontamiento-del-estres/")],
    "consumos": [("Cuestionario de alcohol AUDIT (OMS)", "/escala-de-alcohol-audit/")],
    "cuidar": [("Inventario de burnout de Copenhague", "/escala-de-burnout-de-copenhague/")],
    "autoestima": [("Escala de autoestima de Rosenberg", "/escala-de-autoestima-rosenberg/"), ("Escala de autocompasión de Neff", "/escala-de-autocompasion/")],
    "conocerme": [("El mapa de lo que me habita", "/el-mapa-de-lo-que-me-habita/"), ("Test de eneagrama", "/test-de-eneagrama/"), ("Test de mecanismos de defensa", "/test-de-mecanismos-de-defensa/"), ("Si no fueras una persona, ¿qué serías?", "/ejercicio-desiderativo/")],
    "emociones": [("Test de mecanismos de defensa", "/test-de-mecanismos-de-defensa/")],
    "crisis": [("Una persona bajo la lluvia", "/ejercicio-persona-bajo-la-lluvia/")],
}


def bloque_guia():
    arts = {a["archivo"][:-3]: a for a in ARTICULOS if a["publicado"]}
    labs = {l["ruta"]: l["titulo"] for l in LABORATORIOS}
    datos = {}
    for clave, nombre, motivo, slugs_a, rutas_l in GUIA:
        datos[clave] = {"n": nombre, "m": motivo, "mn": NOMBRES_MOTIVO.get(motivo, motivo),
                        "a": [[arts[x]["titulo"], arts[x]["ruta"]] for x in slugs_a if x in arts],
                        "l": [[labs[r], r] for r in rutas_l if r in labs],
                        "t": [list(x) for x in GUIA_TESTS.get(clave, [])]}
        ru = {"tristeza": "animo", "vinculos": "pareja", "sueno": "dormir", "conocerme": "jung", "cambio": "perfeccionismo",
              "cuerpo": "dolor", "violencia": "vinculos-que-danan", "enojo": "emociones", "meditar": "sabidurias"}.get(clave, clave)
        r_ruta = next((r for r in RUTAS if r["clave"] == ru), None)
        if r_ruta:
            datos[clave]["ru"] = [r_ruta["titulo"], f'/rutas/{ru}/']
        rc = LAB_MAPA["guia_a_recorrido"].get(clave)
        if rc:
            datos[clave]["r"] = [next(r["titulo"] for r in RECORRIDOS if r["clave"] == rc), f"/recorridos-de-laboratorios/#{rc}"]
    chips = "".join(f'<label class="opcion"><input type="checkbox" name="guia" value="{c}"><span>{esc(n)}</span></label>' for c, n, *_ in GUIA)
    jd = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")
    return (f'<fieldset class="lab-tarjeta guia" data-guia><legend class="lab-paso__titulo">¿Qué te está pasando? <span class="lab-paso__ayuda">Podés elegir varias.</span></legend>'
            f'<div class="opciones">{chips}</div></fieldset>'
            f'<div class="guia-resultado" data-guia-resultado aria-live="polite"></div>'
            f'<script type="application/json" id="guia-datos">{jd}</script>')


def cabecera(ruta):
    items = []
    for i, (txt, href, sub) in enumerate(NAV):
        if sub:
            actual = any(ruta == s[1] for s in sub) or (txt == "Aprender" and ruta.startswith("/recursos/"))
            subitems = "".join(
                f'<li><a href="{h}"{" aria-current=\"page\"" if ruta == h else ""}>{esc(t)}<small>{esc(d)}</small></a></li>' for t, h, d in sub)
            items.append(
                f'<li class="nav__item--sub"><button class="nav__desplegar" type="button" aria-expanded="false" aria-controls="sub-{i}"'
                f'{" data-actual" if actual else ""}>{esc(txt)}{ICON["chevron"]}</button>'
                f'<ul class="nav__sub" id="sub-{i}">{subitems}</ul></li>')
        else:
            cur = ' aria-current="page"' if ruta == href or (href != "/" and ruta.startswith(href)) else ""
            items.append(f'<li><a class="nav__enlace" href="{href}"{cur}>{esc(txt)}</a></li>')
    movil = []
    for txt, href, sub in NAV:
        if sub:
            actual = any(ruta == h for _, h, _ in sub) or (txt == "Aprender" and ruta.startswith("/recursos/"))
            enlaces = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if ruta == h else ""}>{esc(t)}<small>{esc(d)}</small></a></li>' for t, h, d in sub)
            movil.append(f'<li class="menu-movil__grupo"><details{" open" if actual else ""}><summary>{esc(txt)}<span class="menu-movil__signo" aria-hidden="true"></span></summary><ul>{enlaces}</ul></details></li>')
        else:
            cur = ' aria-current="page"' if ruta == href or (href != "/" and ruta.startswith(href)) else ""
            movil.append(f'<li><a href="{href}"{cur}>{esc("Motivos de consulta" if txt == "Motivos" else txt)}</a></li>')
    movil.append(f'<li><a href="/contacto/"{" aria-current=\"page\"" if ruta == "/contacto/" else ""}>Contacto</a></li>')
    return f'''<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="cabecera">
  <div class="contenedor cabecera__fila">
    <a class="marca" href="/">
      {SIMBOLO}
      <span class="marca__texto"><span class="marca__nombre">Nicolás Bongiorno</span><span class="marca__rol">Psicólogo clínico integrativo · {esc(C["matricula"])}</span></span>
    </a>
    <nav class="nav" aria-label="Principal">
      <ul class="nav__lista">{"".join(items)}</ul>
      <a class="tema-boton buscar-boton" href="/buscar/" aria-label="Buscar en el sitio" title="Buscar (atajo: /)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg></a>
      <button class="tema-boton" type="button" aria-label="Cambiar entre modo claro y oscuro" title="Modo claro / oscuro"><svg class="luna" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.5 14.5A8.5 8.5 0 0 1 9.5 3.5a8.5 8.5 0 1 0 11 11z"/></svg><svg class="sol" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg></button>
      <a class="boton boton--chico cabecera__cta" href="/contacto/">Pedir una entrevista</a>
    </nav>
    <div class="cabecera__movil"><a class="tema-boton tema-boton--movil buscar-boton" href="/buscar/" aria-label="Buscar en el sitio" title="Buscar (atajo: /)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg></a><button class="tema-boton tema-boton--movil" type="button" aria-label="Cambiar entre modo claro y oscuro" title="Modo claro / oscuro"><svg class="luna" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.5 14.5A8.5 8.5 0 0 1 9.5 3.5a8.5 8.5 0 1 0 11 11z"/></svg><svg class="sol" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg></button><button class="menu-boton" type="button" aria-expanded="false" aria-controls="menu-movil"><span class="menu-boton__texto">Menú</span><span class="menu-boton__lineas" aria-hidden="true"></span></button></div>
  </div>
</header>
<div class="menu-movil" id="menu-movil">
  <nav aria-label="Principal (móvil)"><ul>{"".join(movil)}</ul></nav>
  <div class="menu-movil__pie">
    <a class="boton" href="/contacto/">Pedir una primera entrevista</a>
    <a class="boton boton--secundario boton--whatsapp" href="{wa()}" target="_blank" rel="noopener" data-ubicacion="menu">{ICON["whatsapp"]} Escribirme por WhatsApp</a>
  </div>
</div>'''


def redes_html():
    return f'''<div class="redes">
  <a href="{R["instagram"]}" target="_blank" rel="noopener me" aria-label="Instagram {esc(R["instagram_usuario"])}">{ICON["instagram"]}</a>
  <a href="{R["facebook"]}" target="_blank" rel="noopener me" aria-label="Facebook">{ICON["facebook"]}</a>
  <a href="{R["linkedin"]}" target="_blank" rel="noopener me" aria-label="LinkedIn">{ICON["linkedin"]}</a>
  <a href="{R["doctoralia"]}" target="_blank" rel="noopener" aria-label="Opiniones en Doctoralia">{ICON["doctoralia"]}</a>
</div>'''


def pie():
    anio = HOY[:4]
    return f'''<footer class="pie">
  <div class="contenedor">
    <div class="pie__grilla">
      <div>
        <a class="marca" href="/">{SIMBOLO}<span class="marca__texto"><span class="marca__nombre">Nicolás Bongiorno</span><span class="marca__rol">Psicólogo clínico integrativo · {esc(C["matricula"])}</span></span></a>
        <p class="pie__lema">Lo que te habita también merece ser escuchado.</p>
        <p>{esc(NOMBRE_COMPLETO)}. Psicólogo clínico integrativo, egresado de la {esc(C["facultad"])} de la {esc(C["universidad"])}. Atención presencial en {esc(D["localidad"])} y online.</p>
        {redes_html()}
      </div>
      <div>
        <h2>El espacio</h2>
        <ul>
          <li><a href="/sobre-mi/">Sobre mí</a></li>
          <li><a href="/terapia-junguiana/">Terapia junguiana</a></li>
          <li><a href="/enfoque/">Enfoque terapéutico</a></li>
          <li><a href="/motivos-de-consulta/">Motivos de consulta</a></li>
          <li><a href="/recursos/">Recursos</a></li>
          <li><a href="/glosario-junguiano/">Glosario junguiano</a></li>
          <li><a href="/glosario-clinico/">Glosario de psicoterapia</a></li>
          <li><a href="/psicologias-del-mundo/">Psicologías del mundo</a></li>
          <li><a href="/linea-de-tiempo-de-la-psicologia/">Línea de tiempo de la psicología</a></li>
          <li><a href="/primera-consulta/">Tu primera consulta</a></li>
          <li><a href="/preguntas-frecuentes/">Preguntas frecuentes</a></li>
          <li><a href="/opiniones/">Opiniones de pacientes</a></li>
        </ul>
      </div>
      <div>
        <h2>Modalidades</h2>
        <ul>
          <li><a href="/psicologo-alta-gracia/">Psicólogo en Alta Gracia</a></li>
          <li><a href="/terapia-online/">Terapia online en español</a></li>
          <li><a href="/terapia-online-por-pais/">Terapia online por país</a></li>
          <li><a href="/psicologo-valle-de-paravachasca/">Valle de Paravachasca</a></li>
          <li><a href="/psicoterapia-para-adultos/">Adultos</a></li>
          <li><a href="/psicologo-para-adolescentes/">Adolescentes</a></li>
          <li><a href="/terapia-para-adultos-mayores/">Adultos mayores</a></li>
          <li><a href="/contacto/">Pedir una primera entrevista</a></li>
        </ul>
      </div>
      <div>
        <h2>Consultorio</h2>
        <address>{esc(D["calle"])}<br>{esc(D["localidad"])}, {esc(D["provincia"])}<br>{esc(D["pais_nombre"])}</address>
        <ul style="margin-top:1rem">
          <li><a href="{D["maps_url"]}" target="_blank" rel="noopener">Ver en Google Maps</a></li>
          <li><a href="{wa()}" target="_blank" rel="noopener" data-ubicacion="pie">WhatsApp {esc(C["whatsapp_visible"])}</a></li>
        </ul>
      </div>
    </div>
    <div class="pie__legal">
      <p>© {anio} {esc(NOMBRE_COMPLETO)} · {esc(C["matricula"])} ({esc(C["matricula_entidad"])}). La información de este sitio es orientativa y no reemplaza una consulta profesional. Ante una emergencia, llamá al 911.</p>
      <p><a href="/ayuda-urgente/">Ayuda urgente</a> · <a href="/mapa-del-sitio/">Mapa del sitio</a> · <a href="/privacidad/">Privacidad</a></p>
    </div>
  </div>
</footer>'''


def wa_flotante():
    return (f'<aside aria-label="Contacto rápido por WhatsApp"><a class="wa-flotante" href="{wa()}" target="_blank" rel="noopener" data-ubicacion="flotante" '
            f'aria-label="Escribime por WhatsApp al {esc(C["whatsapp_visible"])}">{ICON["whatsapp"]}<span class="wa-flotante__texto">Escribime</span></a></aside>')


def consentimiento():
    if not C.get("ga4_id"):
        return ""
    return '''<div class="consentimiento" id="consentimiento" role="region" aria-label="Preferencias de privacidad" hidden>
  <p>Uso una herramienta de estadísticas (Google Analytics) para saber qué páginas resultan útiles. No se activa sin tu permiso. <a href="/privacidad/">Más información</a>.</p>
  <div class="acciones"><button class="boton boton--chico" type="button" data-consentir="si">Aceptar</button><button class="boton boton--chico boton--secundario" type="button" data-consentir="no">Rechazar</button></div>
</div>'''


def migas_html(migas):
    if not migas:
        return ""
    lis = ['<li><a href="/">Inicio</a></li>']
    for i, (t, h) in enumerate(migas):
        if i == len(migas) - 1:
            lis.append(f'<li aria-current="page">{esc(t)}</li>')
        else:
            lis.append(f'<li><a href="{h}">{esc(t)}</a></li>')
    return f'<nav class="migas" aria-label="Ruta de navegación"><ol>{"".join(lis)}</ol></nav>'


# --------------------------------------------------------------------------- bloques reutilizables
def bloque_motivos(limite=None):
    items = MOTIVOS[:limite] if limite else MOTIVOS
    out = []
    for i, m in enumerate(items):
        out.append(f'''<article class="motivo revelar" style="--retraso:{(i % 3) * 0.08:.2f}s" id="{slug(m["titulo"])}">
  {FORMAS[i % len(FORMAS)]}
  <span class="motivo__num">{i + 1:02d}</span>
  <h3>{esc(m["titulo"])}</h3>
  <p>{esc(m["texto"])}</p>
  {f'<a class="motivo__enlace" href="{m["pagina"]}">Leer más<span class="visualmente-oculto"> sobre {esc(m["titulo"].lower())}</span> {ICON["flecha"]}</a>' if m.get("pagina") else ""}
</article>''')
    return f'<div class="motivos">{"".join(out)}</div>'


def bloque_faq(ids=None):
    items = [f for f in FAQ if not ids or f["id"] in ids]
    out = []
    for f in items:
        resp = "".join(f"<p>{inline_md(p)}</p>" for p in f["respuesta"])
        out.append(f'''<details id="{f["id"]}">
  <summary><span>{esc(f["pregunta"])}</span><span class="faq__signo" aria-hidden="true"></span></summary>
  <div class="faq__respuesta">{resp}</div>
</details>''')
    return f'<div class="faq">{"".join(out)}</div>'


def faq_schema(ids=None):
    items = [f for f in FAQ if not ids or f["id"] in ids]
    return {
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question", "name": f["pregunta"],
            "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[(.+?)\]\(.+?\)", r"\1", " ".join(f["respuesta"])).replace("**", "")}
        } for f in items]
    }


def bloque_resenas():
    r = RESENAS
    citas = []
    for c in r["citas"]:
        citas.append(f'''<figure class="resena">
  <span class="resena__comillas">{ICON["comillas"]}</span>
  <blockquote><p>{esc(c["texto"])}</p></blockquote>
  <figcaption>Paciente · Reseña en {esc(c["fuente"])} · {esc(c["fecha"])}</figcaption>
</figure>''')
    botones = "".join(
        f'<a class="boton {"boton--claro" if i == 0 else "boton--secundario"}" href="{p["url"]}" target="_blank" rel="noopener">'
        f'{esc(p["cantidad"])} en {esc(p["nombre"])} {ICON["externo"]}</a>' for i, p in enumerate(r["plataformas"]))
    d = r["destacado"]
    return f'''<div class="resenas__cabecera">
  <div class="encabezado-seccion" style="margin:0">
    <h3 class="resenas__titulo">Más opiniones, <em>tal como fueron escritas</em></h3>
  </div>
  <div class="resenas__dato"><strong data-contar="{esc(d["cantidad"]).lstrip("+")}" data-prefijo="+">{esc(d["cantidad"])}</strong><span>{esc(d["texto"])} <small>(relevado en {esc(r["fecha_relevamiento"])})</small></span></div>
</div>
<div class="carrusel">
  <div class="carrusel__pista" tabindex="0" role="region" aria-label="Fragmentos de opiniones de pacientes">{"".join(citas)}</div>
  <div class="acciones resenas__acciones" style="margin-top:2rem;justify-content:space-between">
    <div class="acciones">{botones}</div>
    <div class="carrusel__controles">
      <div class="carrusel__puntos" aria-hidden="true"></div>
      <button class="carrusel__boton" type="button" data-carrusel="prev" aria-label="Opinión anterior">{ICON["flecha-izq"]}</button>
      <button class="carrusel__boton" type="button" data-carrusel="next" aria-label="Opinión siguiente">{ICON["flecha"]}</button>
    </div>
  </div>
</div>
<p class="resenas__nota">{esc(r["nota"])}</p>'''


def bloque_opiniones():
    temas = {}
    for c in RESENAS.get("todas", []):
        temas.setdefault(c["tema"], []).append(c)
    out = []
    for tema, citas in temas.items():
        figs = "".join(f'''<figure class="opinion revelar"><span class="opinion__comillas">{ICON["comillas"]}</span><blockquote><p>{esc(c["texto"])}</p></blockquote>
  <figcaption>Paciente · Google · {esc(c["fecha"])}</figcaption></figure>''' for c in citas)
        out.append(f'<section class="opiniones-tema" id="{slug(tema)}"><h2>{esc(tema)}</h2><div class="opiniones">{figs}</div></section>')
    indice = "".join(f'<li><a href="#{slug(t)}">{esc(t)}</a></li>' for t in temas)
    return f'<ul class="indice-enfoques" aria-label="Temas">{indice}</ul>' + "".join(out)


def bloque_glosario(lista=None):
    lista = GLOSARIO if lista is None else lista
    out = []
    for t in lista:
        out.append(f'''<div class="termino revelar" id="{slug(t["termino"])}">
  <dt>{esc(t["termino"])}{f' <span>{esc(t["original"])}</span>' if t.get("original") else ""}</dt>
  <dd>{"".join(f"<p>{inline_md(p)}</p>" for p in t["definicion"])}</dd>
</div>''')
    indice = "".join(f'<li><a href="#{slug(t["termino"])}">{esc(t["termino"])}</a></li>' for t in lista)
    return f'<ul class="indice-enfoques" aria-label="Términos">{indice}</ul><dl class="glosario">{"".join(out)}</dl>'


def rutas_viejas_todas():
    """Pares (ruta vieja, ruta actual) declarados en páginas (rutas_viejas: lista) y artículos (rutas_viejas: a, b)."""
    pares = []
    for f in sorted((CONTENIDO / "paginas").glob("*.html")):
        meta, _ = leer_pagina(f)
        pares += [(v, meta["ruta"]) for v in meta.get("rutas_viejas", [])]
    for a in ARTICULOS:
        if a["publicado"]:
            pares += [(v.strip(), a["ruta"]) for v in a.get("rutas_viejas", "").split(",") if v.strip()]
    return pares


def glosario_schema(ruta="/glosario-junguiano/"):
    lista, _, nombre = next(g for g in GLOSARIOS if g[1] == ruta)
    return {"@type": "DefinedTermSet", "@id": f"{URL}{ruta}#glosario", "name": nombre,
            "inLanguage": C["idioma"],
            "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t["termino"], "url": f'{URL}{ruta}#{slug(t["termino"])}',
                                "description": re.sub(r"\[(.+?)\]\(.+?\)", r"\1", " ".join(t["definicion"])).replace("*", "")} for t in lista]}



def datos_mapa_mundi():
    """mapa-mundi.json sin las series ni autores cuyo artículo todavía no existe (evita enlaces rotos)."""
    d = cargar_json("mapa-mundi.json")
    existe = lambda u: not u.startswith("/recursos/") or (CONTENIDO / "blog" / (u.strip("/").split("/")[-1] + ".md")).exists()
    d["series"] = {k: v for k, v in d["series"].items() if existe(v["mapa"])}
    d["autores"] = {p: [a for a in l if existe(f"/recursos/{a[0]}/")] for p, l in d.get("autores", {}).items()}
    d["paises"] = {p: [v[0], [k for k in v[1] if k in d["series"]]] for p, v in d["paises"].items()
                   if [k for k in v[1] if k in d["series"]] or d["autores"].get(p)}
    for m in d["marcas"]:
        m["series"] = [k for k in m["series"] if k in d["series"]]
    return d


REGIONES_LT = {"occidente": "Occidente", "oriente": "Oriente", "medio-oriente": "Medio Oriente", "america": "América",
               "africa": "África", "oceania": "Oceanía", "global": "Global"}


def bloque_linea_de_tiempo():
    """Línea de tiempo de la psicología (contenido/linea-de-tiempo.json), renderizada en HTML estático; el JS solo filtra."""
    if not (CONTENIDO / "linea-de-tiempo.json").exists():
        return ""
    d = cargar_json("linea-de-tiempo.json")
    hitos = sorted(d["hitos"], key=lambda h: h["anio"])
    nav = "".join(f'<li><a href="#era-{e["id"]}">{esc(e["nombre"])}</a></li>' for e in d["eras"])
    regiones = sorted({h.get("region", "global") for h in hitos}, key=list(REGIONES_LT).index)
    filtro = ('<div class="lt-filtro" data-lt-filtro hidden><span>Mostrar:</span><button type="button" data-region="" aria-pressed="true">Todo</button>'
              + "".join(f'<button type="button" data-region="{r}" aria-pressed="false">{REGIONES_LT[r]}</button>' for r in regiones) + "</div>")
    out = []
    for e in d["eras"]:
        hs = [h for h in hitos if h["era"] == e["id"]]
        if not hs:
            continue
        items = "".join(
            f'<li class="lt-hito revelar" id="{id_hito(h)}" data-region="{h.get("region", "global")}"><p class="lt-fecha">{esc(h["fecha"])}</p>'
            f'<div class="lt-cuerpo"><h3>{esc(h["titulo"])}</h3><p>{inline_md(h["texto"])}</p>'
            + (('<ul class="lt-enlaces">' + "".join(f'<li><a href="{esc(l["u"])}">{esc(l["t"])}</a></li>' for l in h.get("enlaces", [])) + "</ul>") if h.get("enlaces") else "")
            + "</div></li>" for h in hs)
        out.append(f'<section class="lt-era" id="era-{e["id"]}" aria-labelledby="era-t-{e["id"]}"><header class="lt-era__cab">'
                   f'<p class="lt-era__rango">{esc(e["desde"])} – {esc(e["hasta"])}</p><h2 id="era-t-{e["id"]}">{esc(e["nombre"])}</h2>'
                   f'<p>{inline_md(e["desc"])}</p></header><ol class="lt-hitos">{items}</ol></section>')
    return (f'<nav class="lt-nav" aria-label="Épocas"><ul>{nav}</ul></nav>{filtro}'
            f'<div class="lt" data-linea-tiempo>{"".join(out)}</div>')


def id_hito(h):
    return f'hito-{slug(h["titulo"])}'


def bloque_ubicar_articulo(slug_art):
    """Caja «Ubicalo en la historia y en el mapa»: hitos de la línea de tiempo y países del mapa que remiten al artículo."""
    url = f"/recursos/{slug_art}/"
    items = []
    if (CONTENIDO / "linea-de-tiempo.json").exists():
        lt = cargar_json("linea-de-tiempo.json")
        for h in sorted(lt["hitos"], key=lambda h: h["anio"]):
            if any(l["u"] == url for l in h.get("enlaces", [])):
                items.append(f'<li><a href="/linea-de-tiempo-de-la-psicologia/#{id_hito(h)}">{esc(h["fecha"])}: {esc(h["titulo"])}</a> '
                             f'<span class="mapa-nota">En la línea de tiempo de la psicología</span></li>')
        items = items[:3]
    if (CONTENIDO / "mapa-mundi.json").exists():
        mm = datos_mapa_mundi()
        series = {k for k, v in mm["series"].items() if v["mapa"] == url}
        paises = [p for p, l in mm["autores"].items() if any(a[0] == slug_art for a in l)]
        paises += [p for p, v in mm["paises"].items() if series & set(v[1]) and p not in paises] if len(series) and not paises else []
        if paises:
            nombres = [mm["paises"][p][0] for p in paises[:4] if p in mm["paises"]]
            primero = paises[0]
            items.append(f'<li><a href="/psicologias-del-mundo/?pais={urllib.parse.quote(primero)}#mapa">Ver en el mapa: {esc(", ".join(nombres))}</a> '
                         f'<span class="mapa-nota">En el mapa de psicologías del mundo</span></li>')
    art = next((a for a in ARTICULOS if a["ruta"] == url), None)
    if art:
        cz_e, cz_f = cz_de_articulo(slug_art)
        if cz_e or cz_f:
            enl = " · ".join([f'<a href="{CZ_RUTA}{e["id"]}/">{esc(e["nombre"])}</a>' for e in cz_e[:5]] + [f'<a href="{CZ_RUTA}fenomenos/{f["id"]}/">{esc(f["titulo"])}</a>' for f in cz_f[:3]])
            items.append(f'<li>En el cerebro: {enl} <span class="mapa-nota">En el <a href="{CZ_RUTA}">Atlas del cerebro y la mente</a></span></li>')
    if art and art.get("territorios") and TERRITORIOS:
        tn = {t["id"]: t["nombre"] for t in TERRITORIOS}
        enl = " · ".join(f'<a href="/explorar/{x}/">{esc(tn[x])}</a>' for x in art["territorios"] if x in tn)
        items.insert(0, f'<li>Territorio: {enl} <span class="mapa-nota">En el mandala de <a href="/explorar/">Explorar</a></span></li>')
    if not items:
        return ""
    return (f'<aside class="mapa-caja" aria-label="Dónde se ubica este tema"><p class="mapa-caja__titulo">Dónde se ubica este tema</p>'
            f'<ul>{"".join(items)}</ul></aside>')


def _disparador(slug_art):
    f = CONTENIDO / "disparadores" / f"{slug_art}.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


SERIES_ORDEN = json.loads((CONTENIDO / "series.json").read_text(encoding="utf-8")) if (CONTENIDO / "series.json").exists() else {}


def bloque_experimentos(slug_art):
    """Experimentos famosos vinculados a un artículo."""
    if not EXP:
        return ""
    xs = [e for e in EXP["experimentos"] if slug_art in e.get("art", [])][:6]
    if not xs:
        return ""
    lis = "".join(f'<li><a href="{EXP_RUTA}{e["id"]}/">{esc(e["titulo"])}</a> ({esc(e["fecha"])})</li>' for e in xs)
    return f'<aside class="destacado"><p><strong>Experimentos relacionados</strong></p><ul>{lis}</ul><p><a href="{EXP_RUTA}">Ver todos los experimentos famosos de la psicología</a></p></aside>'


def bloque_serie(slug_art):
    """Navegación dentro de una serie de psicologías del mundo: «Serie X · n de N», anterior y siguiente."""
    series = cargar_json("mapa-mundi.json")["series"]
    nombres = {a["archivo"][:-3]: a["titulo"] for a in ARTICULOS}
    for clave, lista in SERIES_ORDEN.items():
        if clave not in series:
            continue
        mapa = series[clave]["mapa"].strip("/").split("/")[-1]
        orden = [mapa] + [x for x in lista if x in nombres]
        if slug_art not in orden:
            continue
        i = orden.index(slug_art)
        enl = lambda j, txt: f'<a class="serie-nav__{txt}" href="/recursos/{orden[j]}/" rel="{"prev" if txt == "ant" else "next"}"><small>{"← Anterior" if txt == "ant" else "Siguiente →"}</small>{esc(nombres[orden[j]])}</a>'
        return (f'<nav class="serie-nav" aria-label="Serie {esc(series[clave]["nombre"])}">'
                f'<p class="serie-nav__titulo">Serie <a href="/recursos/{mapa}/">{esc(series[clave]["nombre"])}</a> · {i + 1} de {len(orden)}</p>'
                f'<div class="serie-nav__fila">{enl(i - 1, "ant") if i > 0 else "<span></span>"}{enl(i + 1, "sig") if i < len(orden) - 1 else ""}</div></nav>')
    return ""


def bloque_ruta_de(ruta_pagina):
    """Aviso «Parte de la ruta…» en los artículos y laboratorios que son paso de alguna ruta de aprendizaje."""
    en = [(r, i) for r in RUTAS for i, x in enumerate(r["pasos"], 2) if x[0] == ruta_pagina]
    if not en:
        return ""
    items = "".join(f'<li><a href="/rutas/{r["clave"]}/">{esc(r["titulo"])}</a> <span>· paso {i} de {len(r["pasos"]) + 2}</span></li>' for r, i in en[:3])
    return (f'<aside class="ruta-aviso" aria-label="Rutas de aprendizaje"><p class="ruta-aviso__titulo">'
            f'{"Es parte de la ruta" if len(en) == 1 else "Es parte de las rutas"}</p><ul>{items}</ul></aside>')


def bloque_disparador(slug_art, cuerpo, plegado=False):
    """«Antes de leer»: un enigma cotidiano, una hipótesis propia y la respuesta del autor (qué, cómo lo supo, qué se discute)."""
    d = _disparador(slug_art)
    if not d:
        return ""
    ids = {html.unescape(re.sub(r"<[^>]+>", "", t)).strip(): i for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', cuerpo)}
    autor = esc(d["autor"]) if d.get("autor") else ""
    boton = f"Ver qué respondió {autor}" if autor else "Ver qué dice la psicología"
    l_r, l_c = ("Qué respondió.", "Cómo llegó a eso.") if autor else ("Qué dice la psicología.", "Cómo se sabe.")
    items = []
    for n, q in enumerate(d["preguntas"], 1):
        k = f"{slug_art}-{n}"
        ops = "".join(f'<label class="disparador__op"><input type="radio" name="disp-{k}" value="{i}" data-disparador-op="{k}"> {inline_md(o)}</label>'
                      for i, o in enumerate(q.get("opciones", [])))
        mas = f'<p class="disparador__mas"><a href="#{ids[q["seccion"]]}">Leer más en el artículo</a></p>' if q.get("seccion") in ids else ""
        items.append(
            f'<li class="disparador__item">'
            f'<p class="disparador__enigma">{inline_md(q["enigma"])}</p>'
            f'<p class="disparador__p">{inline_md(q["p"])}</p>'
            f'<fieldset class="disparador__ops"><legend class="visualmente-oculto">Tu hipótesis</legend>{ops}'
            f'<label class="disparador__otra"><span>Otra idea:</span> <textarea data-disparador="{k}" rows="1" '
            f'placeholder="Escribila con tus palabras"></textarea></label></fieldset>'
            f'<button type="button" class="disparador__ver" aria-expanded="false" aria-controls="disp-r-{k}">{boton}</button>'
            f'<div class="disparador__r" id="disp-r-{k}">'
            f'<p><strong>{l_r}</strong> {inline_md(q["r"])}</p>'
            + (f'<p><strong>{l_c}</strong> {inline_md(q["como"])}</p>' if q.get("como") else "")
            + (f'<p><strong>Qué se discute hoy.</strong> {inline_md(q["debate"])}</p>' if q.get("debate") else "")
            + f'{mas}</div></li>')
    n = len(d["preguntas"])
    abrir = (f'<button type="button" class="disparador__abrir" aria-expanded="false" aria-controls="disp-cuerpo">'
             f'{"Responder la pregunta" if n == 1 else f"Responder las {n} preguntas"} <span>(1 minuto)</span></button>') if plegado else ""
    return (f'<section class="disparador{" disparador--plegado" if plegado else ""}" aria-labelledby="disp-titulo"><p class="disparador__titulo" id="disp-titulo">Antes de leer: ¿vos qué pensás?</p>'
            + (f'<p class="disparador__adelanto">{inline_md(d["preguntas"][0]["p"])}</p>{abrir}' if plegado else "")
            + f'<div class="disparador__cuerpo" id="disp-cuerpo"><p class="disparador__intro">Elegí la idea que más te convenza o escribí la tuya. No hay respuestas incorrectas: '
            + (f'muchas personas pensaron lo mismo que vos antes de {autor}.</p>' if autor else 'son las mismas preguntas que se hizo la psicología.</p>')
            + f'<ol>{"".join(items)}</ol></div></section>')

RUTAS = json.loads((CONTENIDO / "rutas.json").read_text(encoding="utf-8")) if (CONTENIDO / "rutas.json").exists() else []


def pagina_ruta(r, nombres):
    """Ruta de aprendizaje: disparador, cinco pasos (leer, mirarte, practicar) con progreso y un cierre."""
    clave = r["clave"]
    total = len(r["pasos"]) + 2
    pasos = (f'<li class="recorrido__paso ruta__paso--fijo"><span class="recorrido__num" aria-hidden="true">1</span><div>'
             f'<a href="#disparador"><strong>Una pregunta para empezar</strong></a><span class="recorrido__enfoque">Pensar</span>'
             f'<p>Antes de leer nada, jugate por una respuesta. Al final vas a volver a ella.</p></div></li>')
    for i, (ruta, tipo, por_que) in enumerate(r["pasos"], 2):
        pasos += (f'<li class="recorrido__paso" data-recorrido-paso="{ruta}"><span class="recorrido__num" aria-hidden="true">{i}</span>'
                  f'<div><a href="{ruta}?recorrido=ruta-{clave}"><strong>{esc(nombres[ruta])}</strong></a>'
                  f'<span class="recorrido__enfoque">{esc(tipo)}</span><p>{esc(por_que)}</p>'
                  f'<label class="recorrido__hecho"><input type="checkbox" value="{ruta}"> Lo hice</label></div></li>')
    pasos += (f'<li class="recorrido__paso ruta__paso--fijo"><span class="recorrido__num" aria-hidden="true">{total}</span><div>'
              f'<a href="#cierre"><strong>Volvé a tu respuesta</strong></a><span class="recorrido__enfoque">Cerrar</span>'
              f'<p>Mirá qué cambió en lo que pensabas, qué te llevás y cuándo conviene consultar.</p></div></li>')
    llevar = "".join(f"<li>{esc(x)}</li>" for x in r["llevar"])
    disp = bloque_disparador(f"ruta-{clave}", "")
    cierre = bloque_disparador_cierre(f"ruta-{clave}")
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor contenedor--texto">
<div id="disparador">{disp}</div>
<section class="recorrido" data-recorrido="ruta-{clave}" aria-labelledby="t-pasos" style="margin-top:2.5rem">
<h2 id="t-pasos">Los {total} pasos</h2>
<div class="ruta-progreso" aria-hidden="true"><span data-ruta-barra></span></div>
<p class="recorrido__progreso" data-recorrido-progreso aria-live="polite"></p>
<ol class="recorrido__pasos">{pasos}</ol>
<p><a class="boton boton--chico" href="{r["pasos"][0][0]}?recorrido=ruta-{clave}">Empezar por el paso 2</a></p>
</section>
<section id="cierre" aria-labelledby="t-cierre" style="margin-top:var(--sec)">
<h2 id="t-cierre">Para cerrar</h2>
{cierre}
<h3>Qué llevarte</h3><ul>{llevar}</ul>
<h3>Cuándo consultar</h3><p>{esc(r["consultar"])}</p>
<p>A tu ritmo: un paso por día o por semana está bien. Lo que marques y escribas queda solo en este navegador.</p>
</section>
<p style="margin-top:2rem"><a class="enlace-flecha" href="/rutas/">Ver todas las rutas {{{{icono_flecha}}}}</a></p>
<div style="margin-top:var(--sec)">{bloque_cta()}</div>
</div></section>'''


def bloque_disparador_cierre(slug_art):
    """Cierre: volver a la hipótesis propia y una pregunta que sigue abierta."""
    d = _disparador(slug_art)
    if not d:
        return ""
    vuelta = "".join(f'<li data-disparador-vuelta="{slug_art}-{n}"><span class="disparador__vp">{inline_md(q["p"])}</span> '
                     f'<span class="disparador__tuya" hidden>Tu idea: <em data-disparador-tuya></em></span></li>'
                     for n, q in enumerate(d["preguntas"], 1))
    abierta = f'<p class="disparador__abierta"><strong>Una pregunta que sigue abierta.</strong> {inline_md(d["abierta"])}</p>' if d.get("abierta") else ""
    return (f'<aside class="disparador disparador--cierre" aria-label="Volver a tu respuesta"><p class="disparador__titulo">Volvé a tu respuesta</p>'
            f'<p class="disparador__intro">Después de leer, ¿cambiarías algo de lo que pensaste al principio?</p>'
            f'<ul>{vuelta}</ul>{abierta}</aside>')

def bloque_datos_clave():
    filas = [
        ("Nombre", NOMBRE_COMPLETO),
        ("Profesión", f'{C["profesion"]}, {C["matricula"]} ({C["matricula_entidad"]})'),
        ("Formación de grado", f'Licenciatura en Psicología, {C["facultad"]}, {C["universidad"]}'),
        ("Trayectoria", f'{C["anios_experiencia"].capitalize()} de práctica clínica'),
        ("Enfoque", "Psicología analítica de C. G. Jung como eje, base psicoanalítica, psicoterapia breve focalizada y perspectiva integrativa"),
        ("Atiende a", "Adolescentes, adultos y adultos mayores"),
        ("Modalidades", f'Presencial en {D["calle"]}, {D["localidad"]}, {D["provincia"]} · Online por videollamada, en español'),
        ("Honorarios", "Atención particular, con factura para solicitar reintegro a la obra social o prepaga"),
        ("Pago desde el exterior", "Remitly, Western Union, Global66 u otras plataformas de pago internacional"),
        ("Opiniones", "Más de 100 reseñas en Google y 80 en Doctoralia"),
        ("Contacto", f'WhatsApp {C["whatsapp_visible"]}'),
    ]
    dl = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in filas)
    return f'<aside class="datos-clave" aria-labelledby="titulo-datos-clave"><h2 id="titulo-datos-clave">Datos clave</h2><dl>{dl}</dl></aside>'


WIKI = {
    "viktor-frankl": ("Viktor Frankl", "https://es.wikipedia.org/wiki/Viktor_Frankl"),
    "peter-levine": ("Peter A. Levine", "https://en.wikipedia.org/wiki/Peter_A._Levine"),
    "daniel-siegel": ("Daniel J. Siegel", "https://en.wikipedia.org/wiki/Daniel_J._Siegel"),
    "steven-hayes": ("Steven C. Hayes", "https://en.wikipedia.org/wiki/Steven_C._Hayes"),
    "socrates": ("Sócrates", "https://es.wikipedia.org/wiki/S%C3%B3crates"),
    "metodo-socratico": ("Método socrático", "https://es.wikipedia.org/wiki/M%C3%A9todo_socr%C3%A1tico"),
    "mayeutica": ("Mayéutica", "https://es.wikipedia.org/wiki/May%C3%A9utica"),
    "aaron-beck": ("Aaron T. Beck", "https://es.wikipedia.org/wiki/Aaron_T._Beck"),
    "jung": ("Carl Gustav Jung", "https://es.wikipedia.org/wiki/Carl_Gustav_Jung"),
    "freud": ("Sigmund Freud", "https://es.wikipedia.org/wiki/Sigmund_Freud"),
    "ferenczi": ("Sándor Ferenczi", "https://es.wikipedia.org/wiki/S%C3%A1ndor_Ferenczi"),
    "anna-freud": ("Anna Freud", "https://es.wikipedia.org/wiki/Anna_Freud"),
    "melanie-klein": ("Melanie Klein", "https://es.wikipedia.org/wiki/Melanie_Klein"),
    "winnicott": ("Donald Winnicott", "https://es.wikipedia.org/wiki/Donald_Winnicott"),
    "bion": ("Wilfred Bion", "https://es.wikipedia.org/wiki/Wilfred_Bion"),
    "lacan": ("Jacques Lacan", "https://es.wikipedia.org/wiki/Jacques_Lacan"),
    "kohut": ("Heinz Kohut", "https://es.wikipedia.org/wiki/Heinz_Kohut"),
    "pichon-riviere": ("Enrique Pichon-Rivière", "https://es.wikipedia.org/wiki/Enrique_Pichon-Rivi%C3%A8re"),
    "aberastury": ("Arminda Aberastury", "https://es.wikipedia.org/wiki/Arminda_Aberastury"),
    "psicoanalisis": ("Psicoanálisis", "https://es.wikipedia.org/wiki/Psicoan%C3%A1lisis"),
    "von-franz": ("Marie-Louise von Franz", "https://es.wikipedia.org/wiki/Marie-Louise_von_Franz"),
    "neumann": ("Erich Neumann", "https://en.wikipedia.org/wiki/Erich_Neumann_(psychologist)"),
    "fordham": ("Michael Fordham", "https://en.wikipedia.org/wiki/Michael_Fordham"),
    "edinger": ("Edward Edinger", "https://en.wikipedia.org/wiki/Edward_Edinger"),
    "hillman": ("James Hillman", "https://es.wikipedia.org/wiki/James_Hillman"),
    "woodman": ("Marion Woodman", "https://en.wikipedia.org/wiki/Marion_Woodman"),
    "bolen": ("Jean Shinoda Bolen", "https://en.wikipedia.org/wiki/Jean_Shinoda_Bolen"),
    "estes": ("Clarissa Pinkola Estés", "https://en.wikipedia.org/wiki/Clarissa_Pinkola_Est%C3%A9s"),
    "hollis": ("James Hollis", "https://en.wikipedia.org/wiki/James_Hollis"),
    "rogers": ("Carl Rogers", "https://es.wikipedia.org/wiki/Carl_Rogers"),
    "maslow": ("Abraham Maslow", "https://es.wikipedia.org/wiki/Abraham_Maslow"),
    "fromm": ("Erich Fromm", "https://es.wikipedia.org/wiki/Erich_Fromm"),
    "rollo-may": ("Rollo May", "https://es.wikipedia.org/wiki/Rollo_May"),
    "yalom": ("Irvin D. Yalom", "https://en.wikipedia.org/wiki/Irvin_D._Yalom"),
    "fritz-perls": ("Fritz Perls", "https://es.wikipedia.org/wiki/Fritz_Perls"),
    "laura-perls": ("Laura Perls", "https://en.wikipedia.org/wiki/Laura_Perls"),
    "naranjo": ("Claudio Naranjo", "https://es.wikipedia.org/wiki/Claudio_Naranjo"),
    "berne": ("Eric Berne", "https://es.wikipedia.org/wiki/Eric_Berne"),
    "pavlov": ("Iván Pávlov", "https://es.wikipedia.org/wiki/Iv%C3%A1n_P%C3%A1vlov"),
    "watson": ("John B. Watson", "https://es.wikipedia.org/wiki/John_B._Watson"),
    "skinner": ("B. F. Skinner", "https://es.wikipedia.org/wiki/B._F._Skinner"),
    "bandura": ("Albert Bandura", "https://es.wikipedia.org/wiki/Albert_Bandura"),
    "ellis": ("Albert Ellis", "https://es.wikipedia.org/wiki/Albert_Ellis"),
    "seligman": ("Martin Seligman", "https://es.wikipedia.org/wiki/Martin_Seligman"),
    "linehan": ("Marsha M. Linehan", "https://en.wikipedia.org/wiki/Marsha_M._Linehan"),
    "kabat-zinn": ("Jon Kabat-Zinn", "https://en.wikipedia.org/wiki/Jon_Kabat-Zinn"),
    "bateson": ("Gregory Bateson", "https://es.wikipedia.org/wiki/Gregory_Bateson"),
    "watzlawick": ("Paul Watzlawick", "https://es.wikipedia.org/wiki/Paul_Watzlawick"),
    "satir": ("Virginia Satir", "https://es.wikipedia.org/wiki/Virginia_Satir"),
    "minuchin": ("Salvador Minuchin", "https://es.wikipedia.org/wiki/Salvador_Minuchin"),
    "bowen": ("Murray Bowen", "https://en.wikipedia.org/wiki/Murray_Bowen"),
    "piaget": ("Jean Piaget", "https://es.wikipedia.org/wiki/Jean_Piaget"),
    "vygotsky": ("Lev Vygotski", "https://es.wikipedia.org/wiki/Lev_Vygotski"),
    "ainsworth": ("Mary Ainsworth", "https://es.wikipedia.org/wiki/Mary_Ainsworth"),
    "erikson": ("Erik Erikson", "https://es.wikipedia.org/wiki/Erik_Erikson"),
    "wundt": ("Wilhelm Wundt", "https://es.wikipedia.org/wiki/Wilhelm_Wundt"),
    "platon": ("Platón", "https://es.wikipedia.org/wiki/Plat%C3%B3n"),
    "aristoteles": ("Aristóteles", "https://es.wikipedia.org/wiki/Arist%C3%B3teles"),
    "epicteto": ("Epicteto", "https://es.wikipedia.org/wiki/Epicteto"),
    "spinoza": ("Baruch Spinoza", "https://es.wikipedia.org/wiki/Baruch_Spinoza"),
    "kant": ("Immanuel Kant", "https://es.wikipedia.org/wiki/Immanuel_Kant"),
    "hegel": ("Georg Wilhelm Friedrich Hegel", "https://es.wikipedia.org/wiki/Georg_Wilhelm_Friedrich_Hegel"),
    "schopenhauer": ("Arthur Schopenhauer", "https://es.wikipedia.org/wiki/Arthur_Schopenhauer"),
    "kierkegaard": ("Søren Kierkegaard", "https://es.wikipedia.org/wiki/S%C3%B8ren_Kierkegaard"),
    "nietzsche": ("Friedrich Nietzsche", "https://es.wikipedia.org/wiki/Friedrich_Nietzsche"),
    "buber": ("Martin Buber", "https://es.wikipedia.org/wiki/Martin_Buber"),
    "seneca": ("Séneca", "https://es.wikipedia.org/wiki/S%C3%A9neca"),
    "marco-aurelio": ("Marco Aurelio", "https://es.wikipedia.org/wiki/Marco_Aurelio"),
    "lowen": ("Alexander Lowen", "https://es.wikipedia.org/wiki/Alexander_Lowen"),
    "gendlin": ("Eugene Gendlin", "https://es.wikipedia.org/wiki/Eugene_Gendlin"),
    "grof": ("Stanislav Grof", "https://es.wikipedia.org/wiki/Stanislav_Grof"),
    "wilber": ("Ken Wilber", "https://es.wikipedia.org/wiki/Ken_Wilber"),
    "assagioli": ("Roberto Assagioli", "https://es.wikipedia.org/wiki/Roberto_Assagioli"),
    "descartes": ("René Descartes", "https://es.wikipedia.org/wiki/Ren%C3%A9_Descartes"),
    "locke": ("John Locke", "https://es.wikipedia.org/wiki/John_Locke"),
    "husserl": ("Edmund Husserl", "https://es.wikipedia.org/wiki/Edmund_Husserl"),
    "heidegger": ("Martin Heidegger", "https://es.wikipedia.org/wiki/Martin_Heidegger"),
    "sartre": ("Jean-Paul Sartre", "https://es.wikipedia.org/wiki/Jean-Paul_Sartre"),
    "merleau-ponty": ("Maurice Merleau-Ponty", "https://es.wikipedia.org/wiki/Maurice_Merleau-Ponty"),
    "buda": ("Buda Gautama", "https://es.wikipedia.org/wiki/Buda_Gautama"),
    "lao-tse": ("Lao-Tse", "https://es.wikipedia.org/wiki/Lao-Tse"),
    "patanjali": ("Patañjali", "https://es.wikipedia.org/wiki/Pata%C3%B1jali"),
    "suzuki": ("D. T. Suzuki", "https://es.wikipedia.org/wiki/Daisetsu_Teitaro_Suzuki"),
    "william-james": ("William James", "https://es.wikipedia.org/wiki/William_James"),
    "adler": ("Alfred Adler", "https://es.wikipedia.org/wiki/Alfred_Adler"),
    "rank": ("Otto Rank", "https://es.wikipedia.org/wiki/Otto_Rank"),
    "reich": ("Wilhelm Reich", "https://es.wikipedia.org/wiki/Wilhelm_Reich"),
    "horney": ("Karen Horney", "https://es.wikipedia.org/wiki/Karen_Horney"),
    "sullivan": ("Harry Stack Sullivan", "https://es.wikipedia.org/wiki/Harry_Stack_Sullivan"),
    "binswanger": ("Ludwig Binswanger", "https://es.wikipedia.org/wiki/Ludwig_Binswanger"),
    "laing": ("Ronald D. Laing", "https://es.wikipedia.org/wiki/Ronald_David_Laing"),
    "langer": ("Marie Langer", "https://es.wikipedia.org/wiki/Marie_Langer"),
    "bowlby": ("John Bowlby", "https://es.wikipedia.org/wiki/John_Bowlby"),
    "psicologia-analitica": ("Psicología analítica", "https://es.wikipedia.org/wiki/Psicolog%C3%ADa_anal%C3%ADtica"),
    "ansiedad": ("Ansiedad", "https://es.wikipedia.org/wiki/Ansiedad"),
    "duelo": ("Duelo", "https://es.wikipedia.org/wiki/Duelo_(sentimiento)"),
    "depresion": ("Depresión", "https://es.wikipedia.org/wiki/Depresi%C3%B3n"),
    "personalidad": ("Personalidad", "https://es.wikipedia.org/wiki/Personalidad"),
    "inteligencia": ("Inteligencia", "https://es.wikipedia.org/wiki/Inteligencia"),
    "inteligencia-emocional": ("Inteligencia emocional", "https://es.wikipedia.org/wiki/Inteligencia_emocional"),
    "inteligencias-multiples": ("Teoría de las inteligencias múltiples", "https://es.wikipedia.org/wiki/Teor%C3%ADa_de_las_inteligencias_m%C3%BAltiples"),
    "apego": ("Teoría del apego", "https://es.wikipedia.org/wiki/Teor%C3%ADa_del_apego"),
    "mecanismos-de-defensa": ("Mecanismo de defensa", "https://es.wikipedia.org/wiki/Mecanismo_de_defensa"),
    "memoria": ("Memoria", "https://es.wikipedia.org/wiki/Memoria_(proceso)"),
    "motivacion": ("Motivación", "https://es.wikipedia.org/wiki/Motivaci%C3%B3n"),
    "resiliencia": ("Resiliencia", "https://es.wikipedia.org/wiki/Resiliencia_(psicolog%C3%ADa)"),
    "empatia": ("Empatía", "https://es.wikipedia.org/wiki/Empat%C3%ADa"),
    "metacognicion": ("Metacognición", "https://es.wikipedia.org/wiki/Metacognici%C3%B3n"),
    "creatividad": ("Creatividad", "https://es.wikipedia.org/wiki/Creatividad"),
    "meditacion": ("Meditación", "https://es.wikipedia.org/wiki/Meditaci%C3%B3n"),
    "mindfulness": ("Mindfulness", "https://es.wikipedia.org/wiki/Mindfulness"),
    "zen": ("Zen", "https://es.wikipedia.org/wiki/Zen"),
    "vipassana": ("Vipassana", "https://es.wikipedia.org/wiki/Vipassana"),
    "meditacion-trascendental": ("Meditación trascendental", "https://es.wikipedia.org/wiki/Meditaci%C3%B3n_trascendental"),
    "pranayama": ("Pranayama", "https://es.wikipedia.org/wiki/Pranayama"),
    "gestalt": ("Terapia Gestalt", "https://es.wikipedia.org/wiki/Terapia_Gestalt"),
    "humanista": ("Psicología humanista", "https://es.wikipedia.org/wiki/Psicolog%C3%ADa_humanista"),
    "narrativa": ("Terapia narrativa", "https://es.wikipedia.org/wiki/Terapia_narrativa"),
    "sistemica": ("Terapia familiar", "https://es.wikipedia.org/wiki/Terapia_familiar"),
    "genograma": ("Genograma", "https://es.wikipedia.org/wiki/Genograma"),
    "eneagrama": ("Eneagrama de la personalidad", "https://es.wikipedia.org/wiki/Eneagrama_de_la_personalidad"),
}

CATEGORIAS_INTRO = {
    "Jung y psicología analítica": ["Carl Gustav Jung (1875-1961) se separó de Freud en 1913 y construyó la psicología analítica: una forma de entender la psique donde el inconsciente no es solo lo reprimido, sino también una fuente de imágenes, símbolos y posibilidades de desarrollo.",
                                    "Acá vas a encontrar sus conceptos centrales (complejos, arquetipos, sombra, tipos psicológicos, individuación) y cómo se trabajan en una terapia de orientación junguiana, con los sueños y la imaginación activa como herramientas."],
    "Ansiedad y emociones": ["La ansiedad es una respuesta normal ante la amenaza; se vuelve un problema cuando aparece sin peligro real, dura demasiado o empieza a decidir por vos. Las emociones difíciles, como la vergüenza o el miedo, también tienen una función y algo para decir.",
                             "Los artículos combinan aportes de la terapia cognitivo-conductual, de la terapia de aceptación y compromiso, del psicoanálisis y de la neurobiología de la regulación emocional, con pautas para saber cuándo conviene consultar."],
    "Vínculos y relaciones": ["Buena parte de lo que nos hace sufrir pasa en los vínculos: pareja, familia, amistades, cuidado de otros. La teoría del apego de John Bowlby y la terapia sistémica muestran cómo los modos de vincularnos se aprenden temprano y tienden a repetirse.",
                              "Estos artículos tratan la dependencia emocional, la infidelidad, la soledad, las separaciones y lo que implica cuidar a un familiar, para entender qué se repite y qué se puede empezar a hacer distinto."],
    "Salud mental": ["Información clara sobre cuadros y situaciones frecuentes en consulta (trastorno bipolar, TDAH en adultos, trastornos de la conducta alimentaria, autolesiones, consumo y apuestas), y sobre cómo acompañar a alguien que está pasando un mal momento.",
                     "Ningún artículo reemplaza una evaluación profesional. Si estás en riesgo, la página de ayuda urgente tiene los teléfonos de asistencia en Argentina."],
    "Psicología contemporánea": ["Las psicoterapias de las últimas décadas: los enfoques corporales y somáticos, la terapia de aceptación y compromiso, la terapia narrativa, la sistémica, la Gestalt, la logoterapia y los diálogos entre psicología y espiritualidad.",
                                 "Cada artículo presenta de dónde viene el enfoque, sus autores de referencia, qué evidencia lo respalda y cuáles son sus límites, para que puedas orientarte entre tantas propuestas."],
    "Psicología básica": ["Los conceptos que sostienen todo lo demás: personalidad, inteligencia, emociones, apego, memoria, aprendizaje y motivación, explicados con sus teorías y autores principales.",
                          "Es un buen punto de partida si estudiás psicología o si querés entender mejor cómo funciona la mente antes de leer sobre enfoques terapéuticos."],
    "Meditación y respiración": ["Las tradiciones contemplativas de Oriente y Occidente, y lo que la psicología investigó sobre ellas desde el programa de reducción del estrés de Jon Kabat-Zinn (1979) en adelante.",
                                 "Vas a encontrar distintos tipos de meditación y de respiración, sus beneficios posibles y también sus contraindicaciones: hay momentos en que meditar no es lo más indicado."],
    "Evaluación psicológica": ["Cómo evalúa la psicología: técnicas proyectivas como el HTP, el desiderativo o las frases incompletas, y técnicas psicométricas con escalas estandarizadas.",
                               "También se explica qué es el apto psicológico para la licencia de conducir y qué se puede (y qué no) concluir de un test hecho en internet."],
    "Eneagrama": ["El eneagrama de la personalidad describe nueve estilos a partir de sus motivaciones y miedos centrales. Llegó a la psicología por Oscar Ichazo y Claudio Naranjo, y tiene un respaldo empírico limitado.",
                  "Estos artículos lo presentan como una herramienta de autoconocimiento, no como un diagnóstico, y lo comparan con modelos de personalidad más estudiados."],
    "Historia de la psicología": ["La psicología tiene apenas un siglo y medio como disciplina, desde el laboratorio de Wilhelm Wundt en Leipzig (1879). En ese tiempo surgieron el psicoanálisis, el conductismo, la psicología humanista, la cognitiva y muchas escuelas más.",
                                  "Esta serie recorre a sus autores: su vida, sus ideas principales, sus obras y lo que dejaron a la práctica clínica de hoy. El mapa de la psicología los ubica por escuela y por época."],
    "Desarrollo personal": ["Crecer no es volverse otra persona sino poder ser más plenamente quien sos. Jung lo llamó individuación; Viktor Frankl puso el acento en el sentido, y la psicología positiva de Martin Seligman estudió las fortalezas del carácter.",
                            "Acá vas a encontrar artículos sobre crisis vitales, decisiones, propósito, fortalezas y envejecimiento, con ejercicios para pensar tu propio recorrido."],
}

CATEGORIAS = {
    "Jung y psicología analítica": "Sueños, sombra, arquetipos e individuación: la psicología analítica de Carl Gustav Jung, explicada para la vida cotidiana.",
    "Ansiedad y emociones": "Ansiedad, ataques de pánico y emociones difíciles: qué nos dicen, por qué aparecen y cómo atravesarlas con ayuda.",
    "Vínculos y relaciones": "Patrones que se repiten, dependencia emocional, infidelidad, soledad, separaciones y cuidado de familiares: cómo nos vinculamos con los otros.",
    "Salud mental": "Cuándo consultar, cómo acompañar a alguien que sufre y qué saber sobre cuadros como el bipolar, el TDAH o los trastornos alimentarios.",
    "Psicología contemporánea": "Psicoterapia integrativa, terapia online, duelo migratorio y otros temas de la psicología de hoy, en lenguaje claro.",
    "Psicología básica": "Personalidad, inteligencia, emociones, apego, memoria y motivación: los conceptos básicos de la psicología, explicados en lenguaje claro.",
    "Meditación y respiración": "Tipos de meditación de Oriente y Occidente, técnicas de respiración y lo que dice la psicología sobre ellas: beneficios, límites y cuidados.",
    "Evaluación psicológica": "Apto psicológico para la licencia de conducir, técnicas proyectivas como el HTP y el desiderativo, y técnicas psicométricas: qué son y cómo se usan.",
    "Eneagrama": "El eneagrama de la personalidad y sus nueve eneatipos: motivaciones, miedos, alas y caminos de crecimiento, desde una mirada psicológica y crítica.",
    "Historia de la psicología": "Quiénes hicieron la psicología: la vida, las ideas y los conceptos fundamentales de sus autores, del psicoanálisis al presente.",
    "Desarrollo personal": "Crisis vitales, decisiones, sentido, fortalezas del carácter y envejecer: crecer desde la psicología junguiana, existencial y positiva.",
}


def ruta_categoria(cat):
    return f"/recursos/{slug(cat)}/"


def respuesta_breve(texto):
    if not texto:
        return ""
    return (f'<div class="respuesta-breve" role="note"><p class="respuesta-breve__titulo">En pocas palabras</p>'
            f'<p>{inline_md(texto)}</p></div>')


def faq_html(items, titulo=None):
    out = []
    for i, f in enumerate(items):
        resp = "".join(f"<p>{inline_md(p)}</p>" for p in f["respuesta"])
        out.append(f'''<details id="pregunta-{i + 1}">
  <summary><span>{esc(f["pregunta"])}</span><span class="faq__signo" aria-hidden="true"></span></summary>
  <div class="faq__respuesta">{resp}</div>
</details>''')
    cab = f'<h2 id="preguntas-frecuentes">{esc(titulo)}</h2>' if titulo else ""
    return f'{cab}<div class="faq">{"".join(out)}</div>'


def faq_schema_items(items):
    return {"@type": "FAQPage", "mainEntity": [{
        "@type": "Question", "name": f["pregunta"],
        "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[(.+?)\]\(.+?\)", r"\1", " ".join(f["respuesta"])).replace("**", "").replace("*", "")}
    } for f in items]}


def extraer_faq(md):
    """Separa la sección «## Preguntas frecuentes» (### pregunta + párrafos) del resto del Markdown."""
    m = re.search(r"^## Preguntas frecuentes\s*$", md, re.M)
    if not m:
        return md, []
    antes, seccion = md[:m.start()], md[m.end():]
    sig = re.search(r"^## ", seccion, re.M)
    despues = seccion[sig.start():] if sig else ""
    seccion = seccion[:sig.start()] if sig else seccion
    items = []
    for bloque in re.split(r"^### ", seccion, flags=re.M)[1:]:
        lineas = bloque.strip().split("\n", 1)
        pars = [p.strip().replace("\n", " ") for p in (lineas[1] if len(lineas) > 1 else "").split("\n\n") if p.strip()]
        items.append({"pregunta": lineas[0].strip(), "respuesta": pars})
    return antes + despues, items


TERMINOS_GLOSARIO = [
    ("/glosario-junguiano/", "psicologia-analitica", r"psicología analítica"),
    ("/glosario-junguiano/", "inconsciente-colectivo", r"inconsciente colectivo"),
    ("/glosario-junguiano/", "arquetipo", r"arquetipos?"),
    ("/glosario-junguiano/", "sombra", r"(?<!dar )sombra"),
    ("/glosario-junguiano/", "individuacion", r"individuación"),
    ("/glosario-junguiano/", "proyeccion", r"proyecci(?:ón|ones)"),
    ("/glosario-junguiano/", "sincronicidad", r"sincronicidad"),
    ("/glosario-junguiano/", "anima-y-animus", r"ánima"),
    ("/glosario-junguiano/", "si-mismo", r"sí-mismo"),
    ("/glosario-junguiano/", "imaginacion-activa", r"imaginación activa"),
    ("/glosario-junguiano/", "amplificacion", r"amplificación"),
    ("/glosario-junguiano/", "mandala", r"mandalas?"),
    ("/glosario-junguiano/", "tipos-psicologicos", r"tipos psicológicos"),
    ("/glosario-junguiano/", "complejo", r"complejos"),
    ("/glosario-de-psicologia-coreana/", "hwa-byung", r"hwa-byung"),
    ("/glosario-de-psicologia-coreana/", "mudang", r"mudang"),
    ("/glosario-de-psicologia-coreana/", "oemo-jisang-juui", r"oemo jisang juui"),
    ("/glosario-de-psicologia-india/", "sindrome-de-dhat", r"síndrome de dhat"),
    ("/glosario-de-psicologia-islamica-medieval/", "sentidos-internos", r"sentidos internos"),
    ("/glosario-de-psicologia-islamica-medieval/", "hombre-volante", r"hombre volante"),
    ("/glosario-de-psicologia-islamica-medieval/", "waswasa", r"waswasa"),
    ("/glosario-de-psicologia-islamica-medieval/", "bimaristan", r"bimarist[aá]n(?:es)?"),
    ("/glosario-de-psicologia-islamica-medieval/", "asabiyya", r"asabiyya"),
    ("/glosario-de-psicologia-india/", "klesha", r"kleshas?"),
    ("/glosario-de-psicologia-india/", "gunas", r"gunas"),
    ("/glosario-de-psicologia-india/", "doshas", r"doshas"),
    ("/glosario-de-psicologia-india/", "samskara", r"samskaras?"),
    ("/glosario-de-psicologia-india/", "teoria-de-los-deseos-opuestos", r"deseos opuestos"),
    ("/glosario-de-psicologia-coreana/", "nunchi", r"nunchi"),
    ("/glosario-de-psicologia-coreana/", "jeong", r"jeong"),
    ("/glosario-de-psicologia-coreana/", "godoksa", r"godoksa"),
    ("/glosario-de-psicologia-coreana/", "chemyeon", r"chemyeon"),
    ("/glosario-de-psicologia-rusa/", "zona-de-desarrollo-proximo", r"zona de desarrollo próximo"),
    ("/glosario-de-psicologia-rusa/", "efecto-zeigarnik", r"efecto Zeigarnik"),
    ("/glosario-de-psicologia-rusa/", "esquizofrenia-lenta", r"esquizofrenia lenta"),
    ("/glosario-de-psicologia-rusa/", "dialogismo", r"dialogismo"),
    ("/glosario-de-psicologia-rusa/", "polifonia", r"polifonía"),
    ("/glosario-de-psicologia-rusa/", "ustanovka", r"ustanovka"),
    ("/glosario-de-psicologia-rusa/", "patopsicologia", r"patopsicología"),
    ("/glosario-de-psicologia-rusa/", "habla-interna", r"habla interna"),
    ("/glosario-de-psicologia-china/", "si-duan", r"cuatro brotes"),
    ("/glosario-de-psicologia-china/", "zhi-xing-he-yi", r"unidad (?:del|de) conocimiento y (?:la )?acción"),
    ("/glosario-de-psicologia-china/", "wu-yong-zhi-yong", r"utilidad de lo inútil"),
    ("/glosario-de-psicologia-china/", "shenjing-shuairuo", r"shenjing shuairuo"),
    ("/glosario-de-psicologia-china/", "wu-wei", r"wu wei"),
    ("/glosario-de-psicologia-china/", "mianzi", r"mianzi"),
    ("/glosario-de-psicologia-china/", "guanxi", r"guanxi"),
    ("/glosario-de-psicologia-china/", "renqing", r"renqing"),
    ("/glosario-de-psicologia-china/", "zhongyong", r"zhongyong"),
    ("/glosario-de-psicologia-china/", "suo-yang", r"suo yang|koro"),
    ("/glosario-de-psicologia-japonesa/", "hikikomori", r"hikikomori"),
    ("/glosario-de-psicologia-japonesa/", "taijin-kyofusho", r"taijin ky[oō]fush[oō]"),
    ("/glosario-de-psicologia-japonesa/", "karoshi", r"kar[oō]shi"),
    ("/glosario-de-psicologia-japonesa/", "honne-y-tatemae", r"honne"),
    ("/glosario-de-psicologia-japonesa/", "moai", r"moai"),
    ("/glosario-de-psicologia-japonesa/", "toraware", r"toraware"),
    ("/glosario-de-psicologia-japonesa/", "arugamama", r"arugamama"),
    ("/glosario-de-psicologia-japonesa/", "amae", r"amae"),
    ("/glosario-de-psicologia-japonesa/", "wabi-sabi", r"wabi-sabi"),
    ("/glosario-de-psicologia-japonesa/", "kintsugi", r"kintsugi"),
    ("/glosario-de-psicologia-japonesa/", "mono-no-aware", r"mono no aware"),
    ("/glosario-de-psicologia-japonesa/", "shoshin", r"shoshin"),
    ("/glosario-de-psicologia-japonesa/", "mushin", r"mushin"),
    ("/glosario-de-psicologia-japonesa/", "gaman", r"gaman"),
    ("/glosario-de-psicologia-japonesa/", "omoiyari", r"omoiyari"),
    ("/glosario-de-psicologia-japonesa/", "ichigo-ichie", r"ichigo ichie"),
    ("/glosario-clinico/", "exposicion-con-prevencion-de-respuesta", r"exposición con prevención de respuesta"),
    ("/glosario-clinico/", "intolerancia-a-la-incertidumbre", r"intolerancia a la incertidumbre"),
    ("/glosario-clinico/", "duelo-desautorizado", r"duelos? (?:desautorizados?|no reconocidos?)"),
    ("/glosario-clinico/", "fenomeno-del-impostor", r"(?:fenómeno|síndrome) del impostor"),
    ("/glosario-clinico/", "modos-prementalizadores", r"modos? prementalizadores?"),
    ("/glosario-clinico/", "modelo-biopsicosocial", r"modelo biopsicosocial"),
    ("/glosario-clinico/", "teoria-de-la-compuerta", r"teoría de la compuerta"),
    ("/glosario-clinico/", "modelo-de-miedo-evitacion", r"modelo de miedo[- ]evitación"),
    ("/glosario-clinico/", "estilos-de-apego-adulto", r"apego (?:ansioso|evitativo)"),
    ("/glosario-clinico/", "encuadre", r"encuadres?"),
    ("/glosario-clinico/", "alianza-terapeutica", r"alianza terapéutica"),
    ("/glosario-clinico/", "transferencia", r"transferencia"),
    ("/glosario-clinico/", "contratransferencia", r"contratransferencia"),
    ("/glosario-clinico/", "asociacion-libre", r"asociación libre"),
    ("/glosario-clinico/", "atencion-flotante", r"atención (?:parejamente )?flotante"),
    ("/glosario-clinico/", "compulsion-a-la-repeticion", r"compulsión a la repetición"),
    ("/glosario-clinico/", "relaciones-de-objeto", r"relaciones de objeto"),
    ("/glosario-clinico/", "objeto-transicional", r"objetos? transicional(?:es)?"),
    ("/glosario-clinico/", "sosten", r"holding"),
    ("/glosario-clinico/", "mentalizacion", r"mentalización"),
    ("/glosario-clinico/", "regulacion-emocional", r"regulación emocional"),
    ("/glosario-clinico/", "disociacion", r"disociación"),
    ("/glosario-clinico/", "somatizacion", r"somatizaci(?:ón|ones)"),
    ("/glosario-clinico/", "psicoeducacion", r"psicoeducación"),
    ("/glosario-clinico/", "pensamientos-automaticos", r"pensamientos automáticos"),
    ("/glosario-clinico/", "distorsiones-cognitivas", r"distorsi(?:ón|ones) cognitivas?"),
    ("/glosario-clinico/", "reestructuracion-cognitiva", r"reestructuración cognitiva"),
    ("/glosario-clinico/", "evitacion-experiencial", r"evitación experiencial"),
    ("/glosario-clinico/", "defusion-cognitiva", r"defusión(?: cognitiva)?"),
    ("/glosario-clinico/", "flexibilidad-psicologica", r"flexibilidad psicológica"),
    ("/glosario-clinico/", "esquemas-desadaptativos-tempranos", r"esquemas? desadaptativos? tempranos?"),
    ("/glosario-clinico/", "factores-comunes", r"factores comunes"),
    ("/glosario-clinico/", "comorbilidad", r"comorbilidad(?:es)?"),
    ("/glosario-clinico/", "insight", r"insight"),
    ("/glosario-de-psicologia-sufi/", "dhikr", r"\bdhikr\b"),
    ("/glosario-de-psicologia-sufi/", "muhasaba", r"\bmuhasaba\b"),
    ("/glosario-de-psicologia-sufi/", "muraqaba", r"\bmuraqaba\b"),
    ("/glosario-de-psicologia-sufi/", "qalb", r"\bqalb\b"),
    ("/glosario-de-psicologia-sufi/", "fana", r"\bfana\b"),
    ("/glosario-de-psicologia-sufi/", "maqam", r"\bmaqam(?:at)?\b"),
    ("/glosario-de-psicologia-sufi/", "tasawwuf", r"\btasawwuf\b"),
    ("/glosario-de-psicologia-sufi/", "wahdat-al-wujud", r"\bwahdat al-wujud\b"),
    ("/glosario-de-psicologia-sufi/", "nafs-al-ammara", r"\bnafs al-ammara\b"),
    ("/glosario-de-psicologia-sufi/", "siete-niveles-del-nafs", r"\bniveles del nafs\b"),
    ("/glosario-de-psicologia-latinoamericana/", "ataque-de-nervios", r"ataques? de nervios"),
    ("/glosario-de-psicologia-latinoamericana/", "familismo", r"familismo"),
    ("/glosario-de-psicologia-latinoamericana/", "psicologia-de-la-liberacion", r"psicolog[ií]a de la liberaci[oó]n"),
    ("/glosario-de-psicologia-latinoamericana/", "concientizacion", r"concientizaci[oó]n"),
    ("/glosario-de-psicologia-latinoamericana/", "trauma-psicosocial", r"trauma psicosocial"),
    ("/glosario-de-psicologia-latinoamericana/", "grupo-operativo", r"grupos? operativos?"),
    ("/glosario-de-psicologia-latinoamericana/", "ecro", r"\becro\b"),
    ("/glosario-de-psicologia-latinoamericana/", "plataforma-y-documento", r"plataforma y documento"),
    ("/glosario-de-psicologia-latinoamericana/", "neogenesis", r"neog[eé]nesis"),
    ("/glosario-de-psicologia-budista-tibetana/", "lojong", r"\blojong\b"),
    ("/glosario-de-psicologia-budista-tibetana/", "bodhichitta", r"\bbodhichitta\b"),
    ("/glosario-de-psicologia-budista-tibetana/", "rigpa", r"\brigpa\b"),
    ("/glosario-de-psicologia-budista-tibetana/", "dzogchen", r"\bdzogchen\b"),
    ("/glosario-de-psicologia-budista-tibetana/", "shamatha", r"\bshamatha\b"),
    ("/glosario-de-psicologia-budista-tibetana/", "vipashyana", r"\bvipashyana\b"),
    ("/glosario-de-psicologia-budista-tibetana/", "cinco-agregados", r"\bcinco agregados\b"),
    ("/glosario-de-psicologia-budista-tibetana/", "tres-venenos", r"\btres venenos\b"),
    ("/glosario-de-psicologia-budista-tibetana/", "sowa-rigpa", r"\bsowa rigpa\b"),
    ("/glosario-de-psicologia-judia/", "yetzer-hara-y-yetzer-hatov", r"yetzer ha(?:rá|ra)"),
    ("/glosario-de-psicologia-judia/", "teshuva", r"teshuvá"),
    ("/glosario-de-psicologia-judia/", "tikun", r"tikún"),
    ("/glosario-de-psicologia-judia/", "musar", r"\bmusar\b"),
    ("/glosario-de-psicologia-judia/", "jeshbon-hanefesh", r"jeshbon hanefesh"),
    ("/glosario-de-psicologia-judia/", "simja", r"simjá"),
    ("/glosario-de-psicologia-judia/", "posmemoria", r"posmemoria"),
    ("/glosario-de-psicologia-judia/", "jasidismo", r"jasidismo"),
    ("/glosario-de-psicologia-griega-antigua/", "eudaimonia", r"eudaimon[ií]a"),
    ("/glosario-de-psicologia-griega-antigua/", "ataraxia", r"ataraxia"),
    ("/glosario-de-psicologia-griega-antigua/", "apatheia", r"apatheia"),
    ("/glosario-de-psicologia-griega-antigua/", "prohairesis", r"prohairesis"),
    ("/glosario-de-psicologia-griega-antigua/", "phronesis", r"phr[oó]nesis"),
    ("/glosario-de-psicologia-griega-antigua/", "akrasia", r"akras[ií]a"),
    ("/glosario-de-psicologia-griega-antigua/", "premeditatio-malorum", r"premeditatio malorum"),
    ("/glosario-de-psicologia-griega-antigua/", "los-cuatro-humores", r"cuatro humores"),
    ("/glosario-de-psicologia-griega-antigua/", "tetrafarmaco-de-epicuro", r"tetraf[aá]rmaco"),
    ("/glosario-de-psicologia-griega-antigua/", "alma-tripartita-de-platon", r"alma tripartita"),
    ("/glosario-de-psicologia-de-los-pueblos-originarios/", "sumak-kawsay", r"\bsumak kawsay\b"),
    ("/glosario-de-psicologia-de-los-pueblos-originarios/", "suma-qamana", r"\bsuma qama(?:ñ|n)a\b"),
    ("/glosario-de-psicologia-de-los-pueblos-originarios/", "ayni", r"\bayni\b"),
    ("/glosario-de-psicologia-de-los-pueblos-originarios/", "kume-mongen", r"\bk(?:ü|u)me mongen\b"),
    ("/glosario-de-psicologia-de-los-pueblos-originarios/", "nande-reko", r"(?:ñ|n)ande reko\b"),
    ("/glosario-de-psicologia-de-los-pueblos-originarios/", "tonalli", r"\btonalli\b"),
    ("/glosario-de-psicologia-de-los-pueblos-originarios/", "trauma-historico", r"\btrauma hist(?:ó|o)rico\b"),
    ("/glosario-de-psicologia-de-los-pueblos-originarios/", "interculturalidad-en-salud", r"\binterculturalidad en salud\b"),
    ("/glosario-de-psicologia-africana/", "ubuntu", r"\bubuntu\b"),
    ("/glosario-de-psicologia-africana/", "ukama", r"\bukama\b"),
    ("/glosario-de-psicologia-africana/", "kufungisisa", r"kufungisisa"),
    ("/glosario-de-psicologia-africana/", "brain-fag-syndrome", r"brain fag(?: syndrome)?"),
    ("/glosario-de-psicologia-africana/", "ukuthwasa", r"ukuthwasa"),
    ("/glosario-de-psicologia-africana/", "friendship-bench", r"friendship bench"),
    ("/glosario-de-psicologia-africana/", "frantz-fanon", r"frantz fanon"),
    ("/glosario-de-psicologias-del-pacifico/", "kapwa", r"\bkapwa\b"),
    ("/glosario-de-psicologias-del-pacifico/", "utang-na-loob", r"utang na lo[oó]b"),
    ("/glosario-de-psicologias-del-pacifico/", "pakikiramdam", r"pakikiramdam"),
    ("/glosario-de-psicologias-del-pacifico/", "sikolohiyang-pilipino", r"sikolohiyang pilipino"),
    ("/glosario-de-psicologias-del-pacifico/", "hooponopono-tradicional", r"ho[ʻ']?oponopono"),
    ("/glosario-de-psicologias-del-pacifico/", "te-whare-tapa-wha", r"te whare tapa wh[aā]"),
    ("/glosario-de-psicologias-del-pacifico/", "whakapapa", r"whakapapa"),
    ("/glosario-de-psicologias-del-pacifico/", "kaupapa-maori", r"kaupapa m[aā]ori"),
    ("/glosario-de-psicologias-del-pacifico/", "fonofale", r"fonofale"),
    ("/glosario-de-psicologia-persa/", "narahati-e-qalb", r"narahati-e qalb"),
    ("/glosario-de-psicologia-persa/", "ta-arof", r"ta['’]arof"),
    ("/glosario-de-psicologia-persa/", "aberu", r"\baberu\b"),
    ("/glosario-de-psicologia-persa/", "fal-e-hafez", r"fal-e hafez"),
    ("/glosario-de-psicologia-persa/", "del-gereftegi", r"del gereftegi"),
    ("/glosario-de-psicologia-persa/", "mulla-sadra", r"mulla sadra"),
    ("/glosario-de-psicologia-persa/", "nossrat-peseschkian", r"nossrat peseschkian"),
    ("/glosario-de-psicologia-aborigen-australiana/", "sorry-business", r"sorry business"),
    ("/glosario-de-psicologia-aborigen-australiana/", "generaciones-robadas", r"generaciones robadas"),
    ("/glosario-de-psicologia-aborigen-australiana/", "dadirri", r"dadirri"),
    ("/glosario-de-psicologia-aborigen-australiana/", "yarning", r"\byarning\b"),
    ("/glosario-de-psicologia-aborigen-australiana/", "ngangkari", r"ngangkari"),
    ("/glosario-de-psicologia-aborigen-australiana/", "tjukurpa-y-jukurrpa", r"tjukurpa|jukurrpa"),
    ("/glosario-de-psicologia-aborigen-australiana/", "songlines", r"songlines"),
    ("/glosario-de-psicologias-del-sudeste-asiatico/", "khyal-cap", r"khy[âa]l cap"),
    ("/glosario-de-psicologias-del-sudeste-asiatico/", "baksbat", r"baksbat"),
    ("/glosario-de-psicologias-del-sudeste-asiatico/", "latah", r"\blatah\b"),
    ("/glosario-de-psicologias-del-sudeste-asiatico/", "pasung", r"\bpasung\b"),
    ("/glosario-de-psicologias-del-sudeste-asiatico/", "kreng-jai", r"kreng jai"),
    ("/glosario-de-psicologias-del-sudeste-asiatico/", "jai-yen", r"jai yen"),
    ("/glosario-de-psicologias-del-sudeste-asiatico/", "gotong-royong", r"gotong royong"),
    ("/glosario-de-psicologias-del-sudeste-asiatico/", "interser", r"\binterser\b"),
    ("/glosario-de-psicologias-del-sudeste-asiatico/", "metodo-mahasi", r"método mahasi"),
    ("/glosario-de-psicologias-del-artico/", "piblokto", r"pibloktoq?"),
    ("/glosario-de-psicologias-del-artico/", "inuit-qaujimajatuqangit", r"inuit qaujimajatuqangit"),
    ("/glosario-de-psicologias-del-artico/", "isuma", r"\bisuma\b"),
    ("/glosario-de-psicologias-del-artico/", "joik", r"\bjoik\b"),
    ("/glosario-de-psicologias-del-artico/", "birget", r"\bbirget\b"),
    ("/glosario-de-psicologias-del-artico/", "siida", r"\bsiida\b"),
    ("/glosario-de-psicologias-del-artico/", "qungasvik", r"qungasvik"),
    ("/glosario-de-psicologias-del-artico/", "noruegizacion", r"noruegizaci[oó]n"),
    ("/glosario-de-psicologias-del-caribe-y-brasil/", "saudade", r"\bsaudade\b"),
    ("/glosario-de-psicologias-del-caribe-y-brasil/", "jeitinho", r"\bjeitinho\b"),
    ("/glosario-de-psicologias-del-caribe-y-brasil/", "regla-de-ocha", r"\bregla de ocha\b"),
    ("/glosario-de-psicologias-del-caribe-y-brasil/", "candomble", r"\bcandombl[eé]\b"),
    ("/glosario-de-psicologias-del-caribe-y-brasil/", "umbanda", r"\bumbanda\b"),
    ("/glosario-de-psicologias-del-caribe-y-brasil/", "homem-cordial", r"\bhomem cordial\b"),
    ("/glosario-de-psicologias-del-caribe-y-brasil/", "terapia-comunitaria-integrativa", r"terapia comunitaria integrativa"),
    ("/glosario-de-psicologias-del-caribe-y-brasil/", "nise-da-silveira", r"nise da silveira"),
    ("/glosario-de-la-psicologia-occidental/", "psicofisica", r"psicofísica"),
    ("/glosario-de-la-psicologia-occidental/", "introspeccion-experimental", r"introspección experimental"),
    ("/glosario-de-la-psicologia-occidental/", "figura-y-fondo", r"figura y fondo"),
    ("/glosario-de-la-psicologia-occidental/", "pregnancia", r"pregnancia"),
    ("/glosario-de-la-psicologia-occidental/", "reflejo-condicionado", r"reflejos? condicionados?"),
    ("/glosario-de-la-psicologia-occidental/", "condicionamiento-operante", r"condicionamiento operante"),
    ("/glosario-de-la-psicologia-occidental/", "epistemologia-genetica", r"epistemolog[ií]a gen[eé]tica"),
    ("/glosario-de-la-psicologia-occidental/", "desinstitucionalizacion", r"desinstitucionalizaci(?:ón|ones)"),
    ("/glosario-de-psicologia-del-antiguo-egipto/", "akh", r"\bakh\b"),
    ("/glosario-de-psicologia-del-antiguo-egipto/", "sheut", r"\bsheut\b"),
    ("/glosario-de-psicologia-del-antiguo-egipto/", "pesaje-del-corazon", r"pesaje del coraz[oó]n"),
    ("/glosario-de-psicologia-del-antiguo-egipto/", "libro-de-los-muertos", r"libro de los muertos"),
    ("/glosario-de-psicologia-del-antiguo-egipto/", "textos-de-las-piramides", r"textos de las pir[aá]mides"),
    ("/glosario-de-psicologia-del-antiguo-egipto/", "papiro-ebers", r"papiro ebers"),
    ("/glosario-de-psicologia-del-antiguo-egipto/", "papiro-edwin-smith", r"papiro edwin smith"),
    ("/glosario-de-psicologia-mesoamericana/", "tonalli", r"\btonalli\b"),
    ("/glosario-de-psicologia-mesoamericana/", "teyolia", r"\bteyol[ií]a\b"),
    ("/glosario-de-psicologia-mesoamericana/", "ihiyotl", r"\bih[ií]yotl\b"),
    ("/glosario-de-psicologia-mesoamericana/", "ixtli-yollotl", r"ixtli,? in yollotl|ixtli yollotl"),
    ("/glosario-de-psicologia-mesoamericana/", "tonalpohualli", r"\btonalpohualli\b"),
    ("/glosario-de-psicologia-mesoamericana/", "ch-ulel", r"ch['’]ulel"),
    ("/glosario-de-psicologia-mesoamericana/", "wayjel", r"\bwayjel\b"),
    ("/glosario-de-psicologia-mesoamericana/", "codice-florentino", r"c(?:ó|o)dice florentino"),
]


def enlazar_glosario(htm):
    """Enlaza la primera aparición de cada término del glosario dentro de párrafos, sin tocar enlaces existentes."""
    usados = {(r, t) for r, t, _ in TERMINOS_GLOSARIO if f"{r}#{t}" in htm}

    def en_parrafo(mp):
        p = mp.group(0)
        for ruta_g, ancla, patron in TERMINOS_GLOSARIO:
            if (ruta_g, ancla) in usados:
                continue
            partes = re.split(r"(<a\b.*?</a>)", p, flags=re.S)
            hecho = False
            for i, parte in enumerate(partes):
                if parte.startswith("<a") or hecho:
                    continue
                rx = re.compile(r"(?<![\w-])(" + patron + r")(?![\w-])", re.I)
                # no reemplazar dentro de etiquetas
                trozos = re.split(r"(<[^>]+>)", parte)
                for j, tr in enumerate(trozos):
                    if tr.startswith("<"):
                        continue
                    mm = rx.search(tr)
                    if mm:
                        trozos[j] = tr[:mm.start()] + f'<a class="enlace-glosario" href="{ruta_g}#{ancla}">{mm.group(1)}</a>' + tr[mm.end():]
                        hecho = True
                        break
                partes[i] = "".join(trozos)
            if hecho:
                usados.add((ruta_g, ancla))
                p = "".join(partes)
        return p

    return re.sub(r"<(p|li)>.*?</\1>", en_parrafo, htm, flags=re.S)


def prueba_social(clave):
    cortas = [c for c in RESENAS.get("todas", []) if len(c["texto"]) <= 120]
    if not cortas:
        return ""
    c = cortas[int(hashlib.md5(clave.encode()).hexdigest(), 16) % len(cortas)]
    return (f'<p class="cta__prueba"><span class="cta__comilla">«{esc(c["texto"])}»</span>'
            f'<span class="cta__fuente">Paciente en Google · <a href="/opiniones/">+100 opiniones</a></span></p>')


def bloque_asistente(nivel=2):
    # (texto visible, frase para el mensaje). Se pueden elegir varios: casi nadie consulta por un solo tema.
    motivos = [("Ansiedad o ataques de pánico", "ansiedad o ataques de pánico"), ("Estrés o agotamiento", "estrés o agotamiento"),
               ("Tristeza o desgano", "tristeza o desgano"), ("Un duelo o una pérdida", "un duelo o una pérdida"),
               ("Mis vínculos o mi pareja", "cosas de mis vínculos o de mi pareja"), ("Mi familia", "temas familiares"),
               ("Autoestima o inseguridad", "autoestima o inseguridad"), ("Algo que se repite en mi vida", "algo que se repite en mi vida"),
               ("Una crisis o un cambio de etapa", "una crisis o un cambio de etapa"), ("Conocerme más", "conocerme más"),
               ("Todavía no lo sé", "")]
    opciones_motivo = "".join(f'<label class="opcion"><input type="checkbox" name="motivo" value="{esc(v)}" data-frase="{esc(f)}"><span>{esc(v)}</span></label>' for v, f in motivos)
    def opciones(nombre, lista):
        return "".join(f'<label class="opcion"><input type="radio" name="{nombre}" value="{esc(v)}"><span>{esc(v)}</span></label>' for v in lista)
    return f'''<section class="asistente revelar" id="empezar" aria-labelledby="titulo-asistente">
  <p class="antetitulo">Empezar en 3 pasos</p>
  <h{nivel} id="titulo-asistente">No hace falta saber <em>qué escribir</em></h{nivel}>
  <p class="asistente__intro">Respondé tres preguntas y te armo el mensaje para que lo envíes por WhatsApp. No es un test ni un diagnóstico, y no se guarda ningún dato.</p>
  <form class="asistente__form" id="asistente" novalidate>
    <fieldset class="asistente__paso" data-paso="1"><legend><span>1</span> ¿Qué te trae?</legend><p class="asistente__subpaso asistente__subpaso--ayuda">Podés marcar varias: casi nunca es una sola cosa.</p><div class="opciones">{opciones_motivo}</div></fieldset>
    <fieldset class="asistente__paso" data-paso="2"><legend><span>2</span> ¿Cómo preferís?</legend><div class="opciones">{opciones("modalidad", ["Presencial en Alta Gracia", "Online", "Me da igual"])}</div></fieldset>
    <fieldset class="asistente__paso" data-paso="3"><legend><span>3</span> ¿Qué horario te queda mejor?</legend><p class="asistente__nota" data-asistente-nota hidden></p><div class="opciones">{opciones("horario", ["Mañana", "Tarde", "Noche", "Cualquiera"])}</div><p class="asistente__subpaso" id="asistente-dias">¿Qué días? <span>(podés elegir varios)</span></p><div class="opciones" role="group" aria-labelledby="asistente-dias">{"".join(f'<label class="opcion"><input type="checkbox" name="dias" value="{d}"><span>{d}</span></label>' for d in ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"])}</div></fieldset>
    <div class="asistente__vista" aria-live="polite"><p class="asistente__vista-titulo">Tu mensaje</p><p class="asistente__texto">Hola, Nicolás. Te escribo desde tu web para consultar por un turno.</p></div>
    <a class="boton boton--whatsapp asistente__enviar" href="{wa()}" target="_blank" rel="noopener" data-ubicacion="asistente">{ICON["whatsapp"]} Enviar por WhatsApp</a>
  </form>
</section>'''


def bloque_compartir(titulo, ruta):
    from urllib.parse import quote
    url = f"{URL}{ruta}"
    wa_txt = quote(f"{titulo} — {url}")
    return f'''<div class="compartir" aria-label="Compartir este artículo">
  <p class="compartir__titulo">¿Te sirvió? Compartilo con alguien a quien pueda ayudarle</p>
  <div class="compartir__acciones">
    <a class="compartir__boton" href="https://wa.me/?text={wa_txt}" target="_blank" rel="noopener" data-ubicacion="compartir">{ICON["whatsapp"]}<span>WhatsApp</span></a>
    <button class="compartir__boton" type="button" data-copiar="{url}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg><span>Copiar enlace</span></button>
    <button class="compartir__boton compartir__nativo" type="button" data-compartir="{url}" data-titulo="{esc(titulo)}" hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="m8.2 10.8 7.6-4.4M8.2 13.2l7.6 4.4"/></svg><span>Más opciones</span></button>
  </div>
  <p class="compartir__estado" role="status" aria-live="polite"></p>
</div>'''


def indice_articulo(html_md):
    hs = [(i, t) for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', html_md) if i not in ("para-seguir-leyendo", "preguntas-frecuentes")]
    if len(hs) < 4:
        return ""
    items = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in hs)
    return f'<details class="indice-articulo" open><summary class="indice-articulo__titulo">En este artículo</summary><ol>{items}</ol></details>'


MOTIVOS_HUB = ["/ansiedad-y-ataques-de-panico/", "/depresion/", "/estres-y-agotamiento/", "/duelo-y-perdidas/",
               "/crisis-vitales/", "/autoestima/", "/dificultades-vinculares/", "/trauma/"]


def bloque_hub(ruta, ya):
    """Página de motivo como centro temático: más lecturas, laboratorios y tests afines."""
    nl = _nombre_lab()
    labs, tests, slugs = [], [], []
    for g in GUIA:
        if g[2] != ruta:
            continue
        labs += [l for l in g[4] if l in nl and l not in labs]
        tests += [t for t in GUIA_TESTS.get(g[0], []) if t not in tests]
        slugs += [x for x in g[3] if x not in slugs]
    slugs += [a["archivo"][:-3] for a in ARTICULOS if a["publicado"] and (destino_consulta(a) or ("",))[0] == ruta]
    por_slug = {a["archivo"][:-3]: a for a in ARTICULOS if a["publicado"]}
    arts = []
    for x in slugs:
        if x in por_slug and x not in ya and por_slug[x] not in arts:
            arts.append(por_slug[x])
    arts = arts[:6]
    col = lambda t, items: (f'<div><h3>{t}</h3><ul>' + "".join(f'<li><a href="{r}">{esc(n)}</a></li>' for n, r in items) + "</ul></div>") if items else ""
    cols = (col("Más lecturas", [(a["titulo"], a["ruta"]) for a in arts])
            + col("Laboratorios para practicar", [(nl[l], l) for l in labs[:5]])
            + col("Tests orientativos", tests[:3]))
    if not cols:
        return ""
    return f'''<section class="seccion hub-motivo" aria-labelledby="titulo-hub"><div class="contenedor">
  <div class="encabezado-seccion revelar"><p class="antetitulo">Entre sesiones</p><h2 id="titulo-hub">Para leer y <em>practicar</em></h2>
  <p>Recursos del sitio sobre este tema. Sirven para pensar y ejercitar por tu cuenta; no reemplazan una consulta ni sirven para diagnosticar.</p></div>
  <div class="hub-motivo__cols">{cols}</div>
</div></section>'''


def leer_mas(slugs):
    arts = [a for s_ in slugs for a in ARTICULOS if a["archivo"][:-3] == s_ and (a["publicado"] or BORRADORES)]
    if not arts:
        return ""
    items = "".join(f'''<article class="articulo-tarjeta">{miniatura(a)}
  <a class="articulo-tarjeta__cat" href="{ruta_categoria(a["categoria"])}">{esc(a["categoria"])}</a>
  <h3><a href="{a["ruta"]}">{esc(a["titulo"])}</a></h3>
  <p>{esc(a["resumen"])}</p>
</article>''' for a in arts)
    return f'''<section class="seccion seccion--papel leer-mas" aria-labelledby="titulo-leer-mas"><div class="contenedor">
  <div class="encabezado-seccion revelar"><p class="antetitulo">Recursos</p><h2 id="titulo-leer-mas">Para seguir <em>pensándolo</em></h2></div>
  <div class="articulos">{items}</div>
</div></section>'''


def minificar_css(css):
    partes = re.split(r"(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')", css)
    for i in range(0, len(partes), 2):
        p = re.sub(r"/\*.*?\*/", "", partes[i], flags=re.S)
        p = re.sub(r"\s+", " ", p)
        p = re.sub(r"\s*([{};,>])\s*", r"\1", p)
        p = p.replace(";}", "}")
        partes[i] = p
    return "".join(partes).strip()


def barra_movil():
    return (f'<aside class="barra-movil" aria-label="Contacto rápido">'
            f'<a class="barra-movil__turno" href="/contacto/#empezar">Pedir turno</a>'
            f'<a class="barra-movil__wa" href="{wa()}" target="_blank" rel="noopener" data-ubicacion="barra-movil">{ICON["whatsapp"]} WhatsApp</a></aside>')


def bloque_cta(titulo="¿Querés empezar a <em>conversarlo</em>?", texto=None, ubicacion="cta", suave=False):
    texto = texto or ("Escribime y coordinamos una primera entrevista, en Alta Gracia u online. "
                      "No hace falta traer nada resuelto: alcanza con las ganas de empezar a mirar.")
    return f'''<div class="cta{" cta--suave" if suave else ""} revelar">
  <div class="cta__deco">{DECO_ENSO}</div>
  <p class="antetitulo">Primer paso</p>
  <h2>{titulo}</h2>
  <p>{texto}</p>
  <p class="cta__nota">La primera entrevista es para conocernos, sin compromiso de continuar.</p>
  {prueba_social(titulo)}
  <div class="acciones" style="margin-top:1.5rem">
    <a class="boton boton--claro" href="/contacto/">Pedir una primera entrevista {ICON["flecha"]}</a>
    <a class="boton boton--secundario boton--whatsapp" href="{wa()}" target="_blank" rel="noopener" data-ubicacion="{ubicacion}">{ICON["whatsapp"]} Escribirme por WhatsApp</a>
  </div>
</div>'''


def retrato(clase="retrato", cual="foto"):
    extras = {
        "foto_lectura": (f"{NOMBRE_COMPLETO} leyendo en un sillón, junto a una ventana", 682, 852),
        "foto_sobre_mi": (f"{NOMBRE_COMPLETO}, psicólogo clínico integrativo, sentado en un sillón con gesto pensativo", 552, 691),
        "foto_biblioteca": (f"{NOMBRE_COMPLETO} sentado en un sillón frente a una biblioteca", 768, 960),
    }
    if cual in extras and C.get(cual):
        alt, w, h = extras[cual]
        return (f'<div class="{clase}"><img src="/{C[cual]}" alt="{esc(alt)}" '
                f'width="{w}" height="{h}" loading="lazy" decoding="async"></div>')
    if C.get("foto"):
        srcset = f' srcset="/{C["foto_chica"]} 480w, /{C["foto"]} 682w" sizes="(max-width: 860px) 340px, 480px"' if C.get("foto_chica") else ""
        return (f'<div class="{clase}"><img src="/{C["foto"]}"{srcset} alt="Retrato del {esc(NOMBRE_COMPLETO)}, psicólogo clínico integrativo" '
                f'width="682" height="852" loading="lazy" decoding="async"></div>')
    return (f'<div class="{clase} retrato--monograma" role="img" aria-label="Símbolo de marca: un círculo abierto que contiene una semilla">'
            '<svg viewBox="0 0 200 200" aria-hidden="true"><path d="M172 70A80 80 0 1 0 178 118" fill="none" stroke="#4A5A3C" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M160 52A82 82 0 0 0 40 50" fill="none" stroke="#A3B18A" stroke-width="2.5" stroke-linecap="round"/>'
            '<circle cx="112" cy="110" r="15" fill="#F4A261"/></svg>'
            '<p class="retrato__nota"><strong>Un círculo abierto</strong>Un proceso que no se cierra sobre sí mismo, y algo propio que lo habita.</p></div>')


def umbral():
    srcset = f' srcset="/{C["foto_chica"]} 480w, /{C["foto"]} 682w" sizes="(max-width: 520px) 270px, (max-width: 900px) 340px, 480px"' if C.get("foto_chica") else ""
    interior = (f'<img src="/{C["foto"]}"{srcset} alt="Retrato del {esc(NOMBRE_COMPLETO)}, psicólogo clínico integrativo" width="682" height="852" fetchpriority="high">'
                if C.get("foto") else ARTE_HERO)
    return f'''<div class="umbral entra" style="--retraso:.35s">
  <div class="umbral__aro" aria-hidden="true" data-parallax="-0.04"></div>
  <div class="umbral__marco">{interior}</div>
</div>'''


def articulos_lista(publicados_solo=False, limite=None, categoria=None):
    out = []
    lista = [a for a in ARTICULOS if not categoria or a["categoria"] == categoria]
    for a in (lista[:limite] if limite else lista):
        if publicados_solo and not a["publicado"]:
            continue
        enlace = a["publicado"] or BORRADORES
        titulo = f'<a href="{a["ruta"]}">{esc(a["titulo"])}</a>' if enlace else esc(a["titulo"])
        vt = f' style="view-transition-name: t-{a["archivo"][:-3]}"' if enlace else ""
        estado = "" if a["publicado"] else '<span class="articulo-tarjeta__estado">En preparación</span>'
        texto = esc(re.sub(r"\s+", " ", (a["titulo"] + " " + a["resumen"] + " " + a.get("palabras_clave", "")).lower()))
        out.append(f'''<article class="articulo-tarjeta revelar" data-terr="{" ".join(a.get("territorios", []))}" data-saber="{saber_de(a)}" data-texto="{texto}">{miniatura(a)}
  <a class="articulo-tarjeta__cat" href="{ruta_categoria(a["categoria"])}">{esc(a["categoria"])}</a>{sello_saber(a)}
  <h3{vt}>{titulo}</h3>
  <p>{esc(a["resumen"])}</p>
  {estado}
</article>''')
    return f'<div class="articulos">{"".join(out)}</div>'


# --------------------------------------------------------------------------- datos estructurados
def persona_schema():
    p = {
        "@type": "Person",
        "@id": f"{URL}/#nicolas-bongiorno",
        "name": NOMBRE_COMPLETO.replace("Lic. ", ""),
        "honorificPrefix": C["prefijo"],
        "alternateName": ["Nicolás Bongiorno", "Lic. Nicolás Bongiorno", "Psicólogo Bongiorno"],
        "jobTitle": C["profesion"],
        "description": ("Psicólogo clínico integrativo (M.P. 8209, Córdoba) con más de 15 años de práctica. Orientación junguiana (psicología analítica) "
                        "con base psicoanalítica y perspectiva integrativa. Atiende adolescentes, adultos y adultos mayores en Alta Gracia "
                        "(Córdoba, Argentina) y online en español."),
        "url": f"{URL}/sobre-mi/",
        "alumniOf": {"@type": "CollegeOrUniversity", "name": C["universidad"], "department": C["facultad"], "sameAs": "https://www.unc.edu.ar/"},
        "hasCredential": {
            "@type": "EducationalOccupationalCredential", "credentialCategory": "Matrícula profesional",
            "name": f'Matrícula profesional de psicólogo {C["matricula"]}', "identifier": C["matricula"],
            "recognizedBy": {"@type": "Organization", "name": C["matricula_entidad"]}
        },
        "knowsAbout": ["Psicología analítica de Carl Gustav Jung", "Psicoterapia junguiana", "Psicoanálisis", "Psicoterapia psicodinámica", "Psicoterapia breve focalizada",
                       "Psicoterapia integrativa", "Ansiedad", "Depresión", "Ataques de pánico", "Duelo",
                       "Dificultades vinculares", "Autoconocimiento"],
        "knowsLanguage": "es",
        "workLocation": {"@id": f"{URL}/#consultorio"},
        "memberOf": {"@type": "MedicalOrganization", "name": "Centro Sinapsis", "url": "https://sinapsiscentro.com.ar/"},
        "sameAs": [R["instagram"], R["facebook"], R["linkedin"], R["doctoralia"], C["centro_sinapsis"]],
        "address": {"@id": f"{URL}/#direccion"},
    }
    if C.get("foto"):
        p["image"] = [{"@type": "ImageObject", "url": f'{URL}/{C[k]}', "caption": NOMBRE_COMPLETO}
                      for k in ("foto", "foto_lectura", "foto_sobre_mi", "foto_biblioteca") if C.get(k)]
    if C.get("email"):
        p["email"] = C["email"]
    return p


def consultorio_schema():
    c = {
        "@type": ["MedicalBusiness", "ProfessionalService"],
        "@id": f"{URL}/#consultorio",
        "name": f'{NOMBRE_COMPLETO} — Psicólogo clínico integrativo',
        "description": "Consultorio de psicología clínica y psicoterapia en Alta Gracia, Córdoba. Atención presencial y online para adolescentes, adultos y adultos mayores.",
        "url": f"{URL}/",
        "telephone": C["telefono_e164"],
        "image": f"{URL}/assets/img/og-inicio.jpg",
        "logo": f"{URL}/assets/img/simbolo-512.png",
        "address": {"@type": "PostalAddress", "@id": f"{URL}/#direccion", "streetAddress": D["calle"], "addressLocality": D["localidad"],
                    "addressRegion": D["provincia"], "postalCode": D["codigo_postal"], "addressCountry": D["pais"]},
        "hasMap": D["maps_url"],
        "areaServed": [
            {"@type": "City", "name": "Alta Gracia"},
            {"@type": "AdministrativeArea", "name": "Provincia de Córdoba"},
            {"@type": "Country", "name": "Argentina"},
        ],
        "availableLanguage": "es",
        "founder": {"@id": f"{URL}/#nicolas-bongiorno"},
        "employee": {"@id": f"{URL}/#nicolas-bongiorno"},
        "contactPoint": {"@type": "ContactPoint", "contactType": "Turnos y consultas", "telephone": C["telefono_e164"],
                         "availableLanguage": "es", "url": wa()},
        "sameAs": [R["instagram"], R["facebook"], R["doctoralia"]],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": f"{URL}{r}", "provider": {"@id": f"{URL}/#nicolas-bongiorno"}}} for n, r in [
            ("Psicoterapia individual presencial en Alta Gracia", "/psicologo-alta-gracia/"),
            ("Psicoterapia online en español", "/terapia-online/"),
            ("Terapia junguiana (psicología analítica)", "/terapia-junguiana/"),
            ("Psicoterapia para adultos", "/psicoterapia-para-adultos/"),
            ("Psicoterapia para adolescentes", "/psicologo-para-adolescentes/"),
            ("Psicoterapia para adultos mayores", "/terapia-para-adultos-mayores/"),
            ("Tratamiento psicológico de la ansiedad y los ataques de pánico", "/ansiedad-y-ataques-de-panico/"),
            ("Tratamiento psicológico de la depresión", "/depresion/"),
            ("Acompañamiento en duelos y pérdidas", "/duelo-y-perdidas/"),
            ("Psicoterapia para crisis vitales", "/crisis-vitales/"),
            ("Psicoterapia para el estrés y el agotamiento", "/estres-y-agotamiento/"),
            ("Psicoterapia del trauma y regulación emocional", "/trauma/"),
            ("Psicoterapia para la autoestima", "/autoestima/"),
            ("Psicoterapia para dificultades vinculares", "/dificultades-vinculares/"),
            ("Apto psicológico para la licencia de conducir", "/recursos/apto-psicologico-licencia-de-conducir/"),
        ]],
        "paymentAccepted": "Atención particular, con factura para reintegro de obra social o prepaga. Desde el exterior: Remitly, Western Union, Global66 u otras plataformas de pago internacional",
    }
    if C.get("email"):
        c["email"] = C["email"]
    return c


def sitio_schema():
    return {"@type": "WebSite", "@id": f"{URL}/#sitio", "url": f"{URL}/", "name": "Nicolás Bongiorno · Psicólogo clínico integrativo",
            "alternateName": "Lo que te habita", "inLanguage": C["idioma"], "publisher": {"@id": f"{URL}/#nicolas-bongiorno"}}


def migas_schema(migas):
    elems = [{"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{URL}/"}]
    for i, (t, h) in enumerate(migas, start=2):
        elems.append({"@type": "ListItem", "position": i, "name": t, "item": f"{URL}{h}"})
    return {"@type": "BreadcrumbList", "itemListElement": elems}


# --------------------------------------------------------------------------- plantilla
def csp():
    script = ["'self'", f"'sha256-{JS_INLINE_HASH}'", "'inline-speculation-rules'"]
    connect = ["'self'"]
    img = ["'self'", "data:"]
    if C.get("ga4_id"):
        script.append("https://www.googletagmanager.com")
        connect += ["https://www.google-analytics.com", "https://*.google-analytics.com", "https://*.analytics.google.com"]
        img += ["https://www.google-analytics.com", "https://www.googletagmanager.com"]
    if C.get("formulario_endpoint"):
        from urllib.parse import urlparse
        u = urlparse(C["formulario_endpoint"])
        connect.append(f"{u.scheme}://{u.netloc}")
    return ("default-src 'self'; " f"script-src {' '.join(script)}; " "style-src 'self' 'unsafe-inline'; "
            f"img-src {' '.join(img)}; " "font-src 'self'; " f"connect-src {' '.join(connect)}; "
            "frame-ancestors 'none'; base-uri 'self'; form-action 'self'; object-src 'none'; upgrade-insecure-requests")


def pagina(meta, cuerpo, ruta):
    titulo = meta["titulo"]
    desc = meta["descripcion"]
    canon = f"{URL}{ruta}"
    og = meta.get("og", "og-inicio.jpg")
    grafo = [sitio_schema(), persona_schema()]
    if meta.get("con_consultorio", True):
        grafo.append(consultorio_schema())
    if meta.get("migas"):
        grafo.append(migas_schema(meta["migas"]))
    grafo += meta.get("schema_extra", [])
    if meta.get("faq_items"):
        grafo.append(faq_schema_items(meta["faq_items"]))
    if meta.get("glosario_schema"):
        grafo.append(glosario_schema(meta["ruta"]))
    if meta.get("faq_schema"):
        grafo.append(faq_schema(meta["faq_schema"] if isinstance(meta["faq_schema"], list) else None))
    pag_tipo = meta.get("tipo_pagina", "WebPage")
    pagina_schema = {"@type": pag_tipo, "@id": f"{canon}#pagina", "url": canon, "name": titulo, "description": desc,
                     "inLanguage": C["idioma"], "isPartOf": {"@id": f"{URL}/#sitio"}, "dateModified": meta.get("modificado", HOY)}
    if meta.get("revisado"):
        pagina_schema["reviewedBy"] = {"@id": f"{URL}/#nicolas-bongiorno"}
        pagina_schema["lastReviewed"] = meta["revisado"]
    if pag_tipo == "ProfilePage":
        pagina_schema["mainEntity"] = {"@id": f"{URL}/#nicolas-bongiorno"}
    else:
        pagina_schema["about"] = {"@id": f"{URL}/#nicolas-bongiorno"}
    if meta.get("migas"):
        pagina_schema["breadcrumb"] = {"@type": "BreadcrumbList", "@id": None}
        del pagina_schema["breadcrumb"]
    grafo.insert(1, pagina_schema)
    jsonld = json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False, separators=(",", ":"))
    robots = "noindex, follow" if meta.get("noindex") else "index, follow, max-image-preview:large"
    verif = ""
    if C.get("search_console_token"):
        verif += f'<meta name="google-site-verification" content="{esc(C["search_console_token"])}">\n'
    if C.get("bing_token"):
        verif += f'<meta name="msvalidate.01" content="{esc(C["bing_token"])}">\n'
    config_js = json.dumps({"whatsapp": C["whatsapp_numero"], "ga4": C.get("ga4_id", ""), "formEndpoint": C.get("formulario_endpoint", "")})
    og_tipo = "article" if meta.get("articulo") else ("profile" if pag_tipo == "ProfilePage" else "website")
    art_meta = ""
    if meta.get("articulo"):
        art_meta = (f'<meta property="article:published_time" content="{meta["articulo"]["fecha"]}">\n'
                    f'<meta property="article:author" content="{URL}/sobre-mi/">\n')
    return f'''<!doctype html>
<html lang="{C["idioma"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
{"" if meta.get("articulo") else f'<meta name="author" content="{esc(NOMBRE_COMPLETO)}">'}
<meta name="theme-color" content="#F6F1EB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1B1A17" media="(prefers-color-scheme: dark)">
<meta name="format-detection" content="telephone=no">
<meta name="geo.region" content="AR-X">
<meta name="geo.placename" content="Alta Gracia, Córdoba">
{verif}<meta property="og:type" content="{og_tipo}">
<meta property="og:locale" content="es_AR">
<meta property="og:site_name" content="Nicolás Bongiorno · Psicólogo clínico integrativo">
<meta property="og:title" content="{esc(meta.get("og_titulo", titulo))}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{URL}/assets/img/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(meta.get("og_alt", "Lic. Nicolás Raúl Bongiorno, psicólogo clínico integrativo en Alta Gracia y online"))}">
{art_meta}<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="alternate" type="application/rss+xml" title="Recursos · Nicolás Bongiorno" href="/recursos/feed.xml">
<link rel="preload" href="/assets/fonts/playfair-display-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/lora-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/playfair-display-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/montserrat-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/estilos.css?v={VERSION}">{f'<link rel="stylesheet" href="/assets/css/interactivo.css?v={VERSION}">' if meta.get("scripts") else ""}{f'<link rel="stylesheet" href="/assets/css/figuras.css?v={VERSION}">' if meta.get("figuras") else ""}
<script>{JS_INLINE}</script>
<script type="application/ld+json">
{jsonld}
</script>
<script type="speculationrules">{REGLAS_ESPECULACION}</script>
<script type="application/json" id="config-sitio">{config_js}</script>
<script src="/assets/js/sitio.js?v={VERSION}" defer></script>
{"".join(f'<script src="/assets/js/{x}?v={VERSION}" defer></script>' for x in meta.get("scripts", []))}
{'<script src="/_vercel/insights/script.js" defer></script>' if C.get("vercel_analytics") else ""}
</head>
<body>
{ICON["whatsapp_simbolo"]}
{cabecera(ruta)}
<main id="contenido">
{cuerpo}
</main>
{pie()}
{wa_flotante()}
{barra_movil()}
<a class="volver-arriba" href="#contenido" aria-label="Volver arriba"><svg class="volver-arriba__anillo" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="22" pathLength="1"/></svg>{ICON["arriba"]}</a>
{consentimiento()}
</body>
</html>
'''


def portada(meta, extra=""):
    return f'''<section class="portada">
  <div class="portada__deco">{DECO_ENSO}</div>
  <div class="contenedor">
    {migas_html(meta.get("migas"))}
    <p class="antetitulo">{esc(meta.get("antetitulo", ""))}</p>
    <h1>{meta["h1"]}</h1>
    {f'<p class="bajada">{meta["bajada"]}</p>' if meta.get("bajada") else ""}
    {respuesta_breve(meta.get("respuesta"))}
    {extra}
  </div>
</section>'''


# --------------------------------------------------------------------------- artículos
def leer_articulos():
    arts = []
    for f in sorted((CONTENIDO / "blog").glob("*.md")):
        txt = f.read_text(encoding="utf-8")
        cab, cuerpo = txt.split("\n---\n", 1)
        meta = {}
        for l in cab.strip().strip("-").strip().splitlines():
            if ":" in l:
                k, v = l.split(":", 1)
                meta[k.strip()] = v.strip()
        meta["publicado"] = meta.get("estado") == "publicado"
        palabras = len(re.findall(r"\w+", re.sub(r"^## Para seguir leyendo.*", "", cuerpo, flags=re.S | re.M)))
        meta["lectura"] = str(max(3, round(palabras / 200)))
        meta["ruta"] = f'/recursos/{f.stem}/'
        meta["md"] = cuerpo
        meta["archivo"] = f.name
        meta["modificado"] = max(meta.get("revision", meta.get("fecha", HOY)), fecha_git(f))
        arts.append(meta)
    arts.sort(key=lambda a: int(a.get("orden", 99)))
    return arts


ARTICULOS = leer_articulos()
IL.asignar(ARTICULOS)


# --------------------------------------------------------------------------- ilustraciones (ver ilustraciones.py y docs/08-SISTEMA-VISUAL.md)
def miniatura(a):
    """Miniatura 3:2 para tarjetas. Decorativa (alt vacío): el título de la tarjeta ya nombra el artículo."""
    slug = a["archivo"][:-3]
    if not IL.perfil(slug):
        return ""
    return (f'<div class="articulo-tarjeta__img" aria-hidden="true"><img src="/assets/img/ilus/{slug}.svg" alt="" '
            f'width="600" height="400" loading="lazy" decoding="async"></div>')


def figura_ilus(p, svg_inline, clase="ilus--portada"):
    nombre, nota = IL.leyenda(p)
    disc = f' · {esc(p["disciplina"])}' if p.get("disciplina") else ""
    return (f'<figure class="ilus {clase}{" ilus--oscura" if p["oscuro"] else ""}">{svg_inline}'
            f'<figcaption class="ilus__tipo"><strong>{nombre}</strong>{disc}<span> · {nota}</span></figcaption></figure>')


def portada_ilus(a):
    slug = a["archivo"][:-3]
    p = IL.perfil(slug)
    return figura_ilus(p, IL.svg(slug, "portada", inline=True)) if p else ""


def ilus_internas(html_):
    """Código corto {{ilustracion:motivo}} o {{ilustracion:motivo|disciplina}} → figura cuadrada interna."""
    def sub(m):
        if m.group(1) not in IL.MOTIVOS:
            return m.group(0)
        p, svg_ = IL.svg_motivo(m.group(0), m.group(1), m.group(2) or "psicologia")
        return figura_ilus(p, svg_, "ilus--interna")
    return re.sub(r"<p>\{\{ilustracion:(\w+)(?:\|(\w+))?\}\}</p>", sub, html_)


# --------------------------------------------------------------------------- territorios y mandala (/explorar/)
TERR = json.loads((CONTENIDO / "territorios.json").read_text(encoding="utf-8")) if (CONTENIDO / "territorios.json").exists() else None
TERRITORIOS = TERR["territorios"] if TERR else []


def _puntaje_territorios(campos):
    """campos: [(texto, peso)]. Devuelve {id: puntaje} según las palabras clave de cada territorio."""
    pts = {}
    for t in TERRITORIOS:
        s = 0
        for texto, peso in campos:
            tl = " " + texto.lower() + " "
            s += peso * sum(1 for k in t["claves"] if k in tl)
        if s:
            pts[t["id"]] = s
    return pts


def territorios_de(a):
    """Territorios de un artículo: el campo «territorios:» del frontmatter manda; si no, se infieren por palabras clave."""
    if a.get("territorios"):
        return [x.strip() for x in a["territorios"].split(",") if x.strip()]
    pts = _puntaje_territorios([(a["titulo"], 3), (a.get("palabras_clave", ""), 2), (a.get("resumen", ""), 1)])
    orden = sorted(pts.items(), key=lambda kv: -kv[1])
    if not orden or orden[0][1] < 4:
        return []
    return [k for k, v in orden[:3] if v >= max(4, orden[0][1] * 0.5)]


def territorios_lab(l):
    pts = _puntaje_territorios([(l["titulo"], 3), (l.get("tipo", ""), 2), (l.get("descripcion", ""), 1)])
    orden = sorted(pts.items(), key=lambda kv: -kv[1])
    if not orden or orden[0][1] < 3:
        return []
    return [k for k, v in orden[:2] if v >= max(3, orden[0][1] * 0.6)]


# Orden de los pétalos (desde arriba, en sentido horario): cada dimensión «pura» queda entre dos intersecciones.
_PETALOS = ["mundo-interior", "arte-de-vivir", "sentido", "ciclos", "cuerpo", "vinculos"]
_CORTO = {"mundo-interior": "Mundo interior", "arte-de-vivir": "Arte de vivir", "sentido": "Sentido",
          "ciclos": "Ciclos de la vida", "cuerpo": "Cuerpo", "vinculos": "Vínculos"}


def mandala_svg(conteos):
    """Flor de seis pétalos y tres arcos (Psique, Sentido, Cuerpo). Cada pétalo es un enlace real y enfocable."""
    import math
    R = 150
    r = 0.62 * R  # radio del arco: más chico = pétalo más ancho
    tmap = {t["id"]: t for t in TERRITORIOS}
    petalos, etiquetas = [], []
    for i, tid in enumerate(_PETALOS):
        t = tmap[tid]
        ang = math.radians(-90 + 60 * i)
        tx, ty = R * math.cos(ang), R * math.sin(ang)
        lx, ly = 0.6 * R * math.cos(ang), 0.6 * R * math.sin(ang)
        n = conteos.get(tid, 0)
        petalos.append(
            f'<a class="mandala__petalo mandala__petalo--{tid}" href="/explorar/{tid}/" data-desc="{esc(t["bajada"])}" '
            f'data-nombre="{esc(t["nombre"])}" aria-label="{esc(t["nombre"])}: {n} contenidos. {esc(t["bajada"])}">'
            f'<path d="M0,0 A{r},{r} 0 0 1 {tx:.1f},{ty:.1f} A{r},{r} 0 0 1 0,0Z"/>'
            f'<text x="{lx:.1f}" y="{ly:.1f}" aria-hidden="true">{esc(_CORTO[tid])}</text>'
            f'<text class="mandala__n" x="{lx:.1f}" y="{ly + 15:.1f}" aria-hidden="true">{n}</text></a>')
    # Arcos de las dimensiones: Psique (vínculos → arte de vivir), Sentido (arte de vivir → ciclos), Cuerpo (ciclos → vínculos)
    arcos = ""
    RA = 172
    for nombre, clase, a0, a1 in (("Psique", "psique", -150, -30), ("Sentido", "sentido", -30, 90), ("Cuerpo", "cuerpo", 90, 210)):
        p0 = (RA * math.cos(math.radians(a0 + 4)), RA * math.sin(math.radians(a0 + 4)))
        p1 = (RA * math.cos(math.radians(a1 - 4)), RA * math.sin(math.radians(a1 - 4)))
        am = math.radians((a0 + a1) / 2)
        lx, ly = (RA + 18) * math.cos(am), (RA + 18) * math.sin(am)
        arcos += (f'<path class="mandala__arco mandala__arco--{clase}" d="M{p0[0]:.1f},{p0[1]:.1f} A{RA},{RA} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}"/>'
                  f'<text class="mandala__dim" x="{lx:.1f}" y="{ly + 4:.1f}">{nombre}</text>')
    centro = ('<a class="mandala__centro" href="#preguntas" aria-label="Lo que te habita: empezar por una pregunta">'
              '<circle r="38"/><text y="-4" aria-hidden="true">Lo que</text><text y="12" aria-hidden="true">te habita</text></a>')
    return (f'<svg class="mandala__svg" viewBox="-215 -215 430 430" role="group" aria-label="Mandala de los seis territorios">'
            f'<g class="mandala__arcos" aria-hidden="true">{arcos}</g><g class="mandala__flor">{"".join(petalos)}</g>{centro}</svg>')


def _items_territorio(tid):
    arts = [a for a in ARTICULOS if a["publicado"] and tid in a["territorios"]]
    labs = [l for l in LABORATORIOS if tid in l["territorios"]]
    return arts, labs


def pagina_explorar():
    conteos = {}
    for t in TERRITORIOS:
        arts, labs = _items_territorio(t["id"])
        conteos[t["id"]] = len(arts) + len(labs)
    dims = TERR["dimensiones"]
    tarjetas = "".join(
        f'<li class="terr-tarjeta terr-tarjeta--{t["id"]}"><a href="/explorar/{t["id"]}/"><strong>{esc(t["nombre"])}</strong>'
        f'<span>{esc(t["bajada"])}</span><small>{conteos[t["id"]]} contenidos · {" · ".join(dims[d]["nombre"] for d in t["dims"])}</small></a></li>'
        for t in TERRITORIOS)
    preguntas = "".join(f'<li><a href="{u}">{esc(q)}</a> <span>{esc(t["nombre"])}</span></li>' for t in TERRITORIOS for q, u in t["preguntas"])
    dimtxt = "".join(f'<li><strong>{esc(v["nombre"])}.</strong> {esc(v["desc"])}</li>' for v in dims.values())
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor">
<div class="mandala" data-mandala>
  <div class="mandala__lienzo">{mandala_svg(conteos)}</div>
  <div class="mandala__info" aria-live="polite"><p class="antetitulo">Seis territorios</p><h2 data-mandala-titulo>Elegí por dónde entrar</h2>
  <p data-mandala-desc>Pasá por un pétalo para ver de qué trata, o elegí una pregunta. Los tres arcos son las dimensiones que se cruzan en cada territorio: cuerpo, psique y sentido.</p></div>
</div>
<ul class="terr-tarjetas">{tarjetas}</ul>
</div></section>
<section class="seccion seccion--suave" id="preguntas"><div class="contenedor contenedor--texto">
<h2>Empezá por una <em>pregunta</em></h2>
<p>No hace falta saber si lo tuyo se llama apego, sombra o regulación emocional. Elegí la pregunta que más se parece a la tuya.</p>
<ul class="preguntas-lista">{preguntas}</ul>
<p style="margin-top:1.5rem"><a class="enlace-flecha" href="/por-donde-empezar/">¿No está tu pregunta? Te ayudo a elegir {{{{icono_flecha}}}}</a></p>
<p><a class="enlace-flecha" href="/psicologia-y-otras-disciplinas/">O recorré la psicología y sus cruces con otras disciplinas {{{{icono_flecha}}}}</a></p>
</div></section>
<section class="seccion"><div class="contenedor contenedor--texto"><div class="prosa">
<h2>Cómo leer el mandala</h2>
<p>El mandala no es una teoría científica: es un mapa para orientarse. Parte de una idea simple, que la experiencia humana se teje entre tres dimensiones que nunca funcionan del todo por separado:</p>
<ul>{dimtxt}</ul>
<p>Tres pétalos corresponden a una dimensión casi pura (mundo interior, cuerpo, sentido) y tres a sus cruces: los vínculos, entre el cuerpo y la psique; el arte de vivir, entre la psique y el sentido; los ciclos de la vida, entre el cuerpo y el sentido. Un mismo artículo puede estar en varios territorios, como pasa con un duelo, que es a la vez emoción, cuerpo, vínculo y pregunta por el sentido.</p>
<p>Los territorios dicen <em>de qué</em> trata algo. <em>Desde dónde</em> se lo mira (una escuela psicológica, una filosofía, una tradición cultural o espiritual, la investigación científica) lo encontrás en <a href="/psicologias-del-mundo/">Psicologías del mundo</a>, la <a href="/linea-de-tiempo-de-la-psicologia/">línea de tiempo</a> y las <a href="/rutas/">rutas de aprendizaje</a>. No todos esos saberes tienen el mismo estatus: la evidencia científica, las teorías clínicas, las filosofías y las tradiciones espirituales responden preguntas distintas, y en cada artículo intento decir cuál es cuál.</p>
</div></div></section>'''


def _cult_territorio(tid):
    obras = [o for o in CULTURA if tid in o.get("terr", [])][:3] if "CULTURA" in globals() else []
    if not obras:
        return ""
    return (f'<section class="seccion"><div class="contenedor"><h2>Para verlo en la <em>cultura</em></h2><div class="cult-lista cult-lista--3">'
            f'{"".join(cult_tarjeta(o) for o in obras)}</div><p><a class="enlace-flecha" href="/en-la-cultura/">Ver todas las obras {{{{icono_flecha}}}}</a></p></div></section>')


def pagina_territorio(t, nombres):
    arts, labs = _items_territorio(t["id"])
    rmap = {r["clave"]: r for r in RUTAS}
    rutas = "".join(f'<li class="recorrido__paso"><span class="recorrido__num" aria-hidden="true">7</span><div><a href="/rutas/{c}/"><strong>{esc(rmap[c]["titulo"])}</strong></a><p>{esc(rmap[c]["bajada"])}</p></div></li>'
                    for c in t["rutas"] if c in rmap)
    preguntas = "".join(f'<li><a href="{u}">{esc(q)}</a></li>' for q, u in t["preguntas"])
    labs_html = "".join(f'<li><a href="{l["ruta"]}">{esc(l["titulo"])}</a> <span>{esc(l["descripcion"])}</span></li>' for l in labs)
    otros = "".join(f'<li><a href="/explorar/{o["id"]}/">{esc(o["nombre"])}</a></li>' for o in TERRITORIOS if o["id"] != t["id"])
    tarjetas = []
    for a in arts:
        tarjetas.append(f'<article class="articulo-tarjeta revelar" data-cat="{esc(a["categoria"])}">{miniatura(a)}<a class="articulo-tarjeta__cat" href="{ruta_categoria(a["categoria"])}">{esc(a["categoria"])}</a>'
                        f'<h3><a href="{a["ruta"]}">{esc(a["titulo"])}</a></h3><p>{esc(a["resumen"])}</p></article>')
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor contenedor--texto">
<div class="prosa"><p>{inline_md(t["desc"])}</p></div>
<h2>Preguntas para <em>empezar</em></h2><ul class="preguntas-lista">{preguntas}</ul>
{f'<h2 style="margin-top:2.5rem">Rutas de aprendizaje</h2><ol class="recorrido__pasos">{rutas}</ol>' if rutas else ""}
{f'<h2 style="margin-top:2.5rem">Laboratorios para practicar</h2><ul class="terr-labs">{labs_html}</ul>' if labs_html else ""}
</div></section>
{_cult_territorio(t["id"])}
<section class="seccion seccion--suave"><div class="contenedor">
<h2>Artículos de este territorio <small>({len(arts)})</small></h2>
<div class="articulos">{"".join(tarjetas)}</div>
</div></section>
<section class="seccion"><div class="contenedor contenedor--texto">
<h2>Otros territorios</h2><ul class="terr-otros">{otros}</ul>
<p><a class="enlace-flecha" href="/explorar/">Volver al mandala {{{{icono_flecha}}}}</a></p>
</div></section>'''


for _a in ARTICULOS:
    _a["territorios"] = territorios_de(_a)


# --------------------------------------------------------------------------- Atlas del Cerebro y la Mente (/atlas/cerebro-y-mente/)
CZ_DIR = CONTENIDO / "cerebro"
CZ_RUTA = "/atlas/cerebro-y-mente/"
CZ_NIVEL = {"establecido": "Establecido", "respaldado": "Con buena evidencia", "hipotesis": "Hipótesis", "debatido": "En debate"}
CZ_SISTEMAS = [("lobulos", "Lóbulos"), ("frontal", "Lóbulo frontal"), ("parietal", "Lóbulo parietal"), ("temporal", "Lóbulo temporal"),
               ("occipital", "Lóbulo occipital"), ("cortical", "Ínsula, cíngulo y cuerpo calloso"), ("limbico", "Sistema límbico y estructuras relacionadas"),
               ("ganglios", "Ganglios basales"), ("diencefalo", "Diencéfalo"), ("cerebelo", "Cerebelo"), ("tronco", "Tronco encefálico"),
               ("sistema-nervioso", "Médula y sistema nervioso periférico")]


def _cz_cargar():
    if not (CZ_DIR / "vistas.json").exists():
        return None
    leer = lambda n: json.loads((CZ_DIR / n).read_text(encoding="utf-8")) if (CZ_DIR / n).exists() else {}
    refs = leer("referencias.json")
    est = []
    for n in ("estructuras-corteza.json", "estructuras-subcortical.json"):
        d = leer(n)
        est += d.get("estructuras", [])
        refs.update(d.get("refs_extra", {}))
    fen, nq = leer("fenomenos.json"), leer("neuroquimica.json")
    refs.update(fen.get("refs_extra", {}))
    refs.update(nq.get("refs_extra", {}))
    vistas = leer("vistas.json")
    E = {e["id"]: e for e in est}
    en_vistas = {}
    for v in vistas:
        for r in v["regiones"]:
            en_vistas.setdefault(r["id"], [])
            if v["id"] not in en_vistas[r["id"]]:
                en_vistas[r["id"]].append(v["id"])
    # Relaciones inversas: estructura → fenómenos, redes, neurotransmisores que la mencionan.
    inv = {k: {"fen": [], "red": [], "nt": []} for k in E}
    for f in fen.get("fenomenos", []):
        for s in f["estructuras"]:
            inv.get(s, {}).get("fen", []).append(f["id"])
    for r in nq.get("redes", []):
        for s in r["estructuras"]:
            inv.get(s, {}).get("red", []).append(r["id"])
    for t in nq.get("neurotransmisores", []):
        for s in t["estructuras"]:
            inv.get(s, {}).get("nt", []).append(t["id"])
    return {"E": E, "est": est, "fen": fen.get("fenomenos", []), "capas": fen.get("capas", []), "nt": nq.get("neurotransmisores", []),
            "redes": nq.get("redes", []), "desarrollo": nq.get("desarrollo", []), "autores": nq.get("autores", []), "glosario": nq.get("glosario", []),
            "refs": refs, "vistas": vistas, "en_vistas": en_vistas, "inv": inv,
            "recorridos": leer("recorridos.json").get("recorridos", []), "modelo3d": leer("modelo3d.json") or None}


CZ = _cz_cargar()
_ART_POR_SLUG = {a["archivo"][:-3]: a for a in ARTICULOS}


CZ_CORTO = {"cpf-dorsolateral": "CPF dorsolateral", "cpf-ventromedial": "CPF ventromedial", "orbitofrontal": "Orbitofrontal", "motora-primaria": "M1",
            "premotora": "Premotora", "motora-suplementaria": "AMS", "somatosensorial-primaria": "S1", "parietal-posterior": "Parietal posterior",
            "giro-supramarginal": "Supramarginal", "giro-angular": "Angular", "corteza-auditiva": "Auditiva", "temporal-superior": "Temporal superior",
            "wernicke": "Wernicke", "polo-temporal": "Polo temporal", "union-temporoparietal": "TPJ", "visual-asociativa": "Visual asociativa", "v1": "V1",
            "cingulada-anterior": "Cíngulo anterior", "cingulada-posterior": "Cíngulo posterior", "cuerpo-calloso": "Cuerpo calloso", "insula": "Ínsula",
            "hipocampo": "Hipocampo", "amigdala": "Amígdala", "parahipocampal": "Parahipocampal", "fornix": "Fórnix", "cuerpos-mamilares": "C. mamilares",
            "septum": "Septum", "caudado": "Caudado", "putamen": "Putamen", "globo-palido": "Globo pálido", "accumbens": "Accumbens",
            "sustancia-negra": "S. negra", "subtalamico": "Subtalámico", "talamo": "Tálamo", "hipotalamo": "Hipotálamo", "pineal": "Pineal",
            "hipofisis": "Hipófisis", "cerebelo": "Cerebelo", "vermis": "Vermis", "mesencefalo": "Mesencéfalo", "sgp": "SGP", "puente": "Puente",
            "bulbo": "Bulbo", "formacion-reticular": "F. reticular", "locus-coeruleus": "LC", "nucleos-rafe": "Rafe", "broca": "Broca", "precuneo": "Precúneo",
            "fusiforme": "Fusiforme"}


CZ_SOBRE = {"cerebelo", "puente", "bulbo", "mesencefalo"}


def cz_svg(v, marcar=(), interactivo=True, color=None):
    """Una vista del encéfalo. marcar: ids a resaltar de entrada (para las fichas estáticas)."""
    cid = f'cz-c-{v["id"]}' + ("" if interactivo else "-" + "-".join(marcar)[:40])
    regs = sorted(v["regiones"], key=lambda r: r["capa"])
    partes = []
    for r in regs:
        nombre = CZ["E"].get(r["id"], {}).get("nombre", r["id"])
        cls = ("cz-reg" + (" cz-reg--lobulo" if r["capa"] == 0 else "") + (" cz-reg--sup" if r["recorte"] else "")
               + (" cz-reg--trazo" if r["trazo"] else "") + (" cz-reg--proy" if r["proyeccion"] else "") + (" sel" if r["id"] in marcar else ""))
        cp = f' clip-path="url(#{cid})"' if r["recorte"] else ""
        attrs = f' tabindex="0" role="button" aria-label="{esc(nombre)}"' if interactivo else ""
        partes.append(f'<g class="{cls}" data-id="{r["id"]}"{attrs}{cp}><title>{esc(nombre)}</title><path d="{r["d"]}"/></g>')
    if any(p.get("sobre") for p in v.get("piezas", [])):
        partes_base = "".join(x for x, r in zip(partes, regs) if r["id"] not in CZ_SOBRE)
    else:
        partes_base = "".join(partes)
    clips = {"contorno": v["contorno"], **v.get("clips", {})}
    defs = "".join(f'<clipPath id="{cid}{"" if k == "contorno" else "-" + k}"><path d="{d}"/></clipPath>' for k, d in clips.items())
    defs += (f'<radialGradient id="{cid}-g" cx="45%" cy="38%" r="70%"><stop offset="0" class="cz-g0"/><stop offset=".75" class="cz-g1"/><stop offset="1" class="cz-g2"/></radialGradient>')
    piezas = "".join(f'<path class="cz-pieza cz-pieza--{p["c"]}" d="{p["d"]}"/>' for p in v.get("piezas", []) if not p.get("sobre"))
    # Piezas que van por encima del contorno de los hemisferios (cerebelo y tronco en la vista inferior), con sus regiones y texturas.
    sobre = [p for p in v.get("piezas", []) if p.get("sobre")]
    tex = "".join((f'<path class="cz-t cz-t--sombra" d="{t["d"]}" clip-path="url(#{cid}{"" if t.get("clip", "contorno") == "contorno" else "-" + t["clip"]})"/>' if t["c"] in ("surco", "surco-fino") and not v["id"] in ("coronal", "axial") else "") + f'<path class="cz-t cz-t--{t["c"]}" d="{t["d"]}" clip-path="url(#{cid}{"" if t.get("clip", "contorno") == "contorno" else "-" + t["clip"]})"/>' for t in v.get("textura", []))
    vent = "".join(f'<path class="cz-vent" d="{d}"/>' for d in v.get("ventriculos", []))
    surcos = "".join(f'<path class="cz-surco" d="{d}"/>' for d in v.get("surcos", []))
    etq = "".join(f'<text class="cz-etq{" cz-etq--lobulo" if r["capa"] == 0 else ""}" data-for="{r["id"]}" x="{r["etq"][0]}" y="{r["etq"][1]}">{esc(CZ_CORTO.get(r["id"], CZ["E"].get(r["id"], {}).get("nombre", r["id"])))}</text>'
                  for r in regs if interactivo or r["id"] in marcar)
    o1, o2 = v["orientacion"]
    vb = [float(x) for x in v["viewBox"].split()]
    return (f'<svg class="cz-svg" viewBox="{v["viewBox"]}" data-vista="{v["id"]}" role="img" aria-label="Vista {esc(v["nombre"].lower())} del encéfalo (esquema)">'
            f'<defs>{defs}</defs>'
            f'<g class="cz-mundo"><path class="cz-base" d="{v["contorno"]}" fill="url(#{cid}-g)"/>{piezas}{partes_base}{vent}'
            f'<g class="cz-tex" aria-hidden="true">{tex}{surcos}</g><path class="cz-borde" d="{v["contorno"]}"/>'
            + ("".join(f'<path class="cz-pieza cz-pieza--{p["c"]}" d="{p["d"]}"/>' for p in sobre)
               + "".join(x for x, r in zip(partes, regs) if r["id"] in CZ_SOBRE)
               + '<g class="cz-tex" aria-hidden="true">' + "".join(f'<path class="cz-t cz-t--{t["c"]}" d="{t["d"]}" clip-path="url(#{cid}-{t["clip"]})"/>' for t in v.get("textura", []) if t.get("clip") == "cerebelo") + "</g>" if sobre else "")
            + f'<g class="cz-etqs" aria-hidden="true">{etq}</g></g>'
            + (f'<text class="cz-orient" x="{vb[0] + 10}" y="{vb[1] + 20}" aria-hidden="true">↑ {o1}</text>'
               f'<text class="cz-orient" x="{vb[0] + 10}" y="{vb[1] + vb[3] - 10}" aria-hidden="true">↓ {o2}</text>' if v.get("vertical") else
               f'<text class="cz-orient" x="{vb[0] + 10}" y="{vb[1] + vb[3] - 10}" aria-hidden="true">← {o1}</text>'
               f'<text class="cz-orient" x="{vb[0] + vb[2] - 10}" y="{vb[1] + vb[3] - 10}" text-anchor="end" aria-hidden="true">{o2} →</text>') + '</svg>')


def _cz_refs_html(ids):
    lis = "".join(f'<li>{inline_md(CZ["refs"][i])}</li>' for i in ids if i in CZ["refs"])
    return f'<ol class="cz-refs">{lis}</ol>' if lis else ""


def _cz_evidencia(ev):
    return "".join(f'<li><span class="cz-nivel cz-nivel--{n}">{CZ_NIVEL.get(n, n)}</span> {inline_md(t)}</li>' for n, t in ev)


def _cz_articulos(slugs):
    out = []
    for s in slugs:
        a = _ART_POR_SLUG.get(s)
        if a and a["publicado"]:
            out.append(f'<li><a href="{a["ruta"]}">{esc(a["titulo"])}</a></li>')
    return "".join(out)


def _cz_enlaces_est(ids):
    return " · ".join(f'<a href="{CZ_RUTA}{i}/">{esc(CZ["E"][i]["nombre"])}</a>' for i in ids if i in CZ["E"])


def _cz_titulo(n, plantillas):
    for p in plantillas:
        t = p.format(n=n)
        if 30 <= len(t) <= 65:
            return t
    return (plantillas[-1].format(n=n))[:65]


def _cz_desc(t, cola=" Atlas del cerebro y la mente."):
    t = re.sub(r"\s+", " ", t).strip()
    if len(t) > 158:
        t = t[:155].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    if len(t) < 70:
        t = (t + cola)[:158]
    return t


def cz_datos_json():
    """Datos livianos para el panel interactivo (se publican como JSON aparte)."""
    E = {}
    for e in CZ["est"]:
        E[e["id"]] = {"n": e["nombre"], "s": dict(CZ_SISTEMAS).get(e.get("sistema", ""), ""), "r": e.get("resumen", ""), "u": e.get("ubicacion", ""),
                      "f": e.get("funciones", [])[:5], "p": e.get("psicologia", ""),
                      "a": [[_ART_POR_SLUG[s]["titulo"], _ART_POR_SLUG[s]["ruta"]] for s in e.get("articulos", []) if s in _ART_POR_SLUG and _ART_POR_SLUG[s]["publicado"]][:4],
                      "v": CZ["en_vistas"].get(e["id"], [])}
    capas = [{"id": c["id"], "n": c["nombre"], "d": c.get("desc", ""), "g": [{"id": g["id"], "n": g["nombre"], "c": g.get("color", "#A3B18A"), "e": g["estructuras"], "d": g.get("desc", "")} for g in c["grupos"]]} for c in CZ["capas"]]
    fen = {f["id"]: {"n": f["titulo"], "e": f["estructuras"]} for f in CZ["fen"]}
    m3 = []
    if CZ.get("modelo3d"):
        mp = CZ["modelo3d"]["mapa"]
        for k, e in E.items():
            if k not in mp:
                e["m3"] = "no está segmentada en el modelo; mirala en los esquemas."
            elif mp[k]["aprox"]:
                e["m3"] = "se muestra de forma aproximada, dentro de una región más amplia."
            else:
                m3.append(k)
    rec = [{"id": r["id"], "titulo": r["titulo"], "pasos": r["pasos"]} for r in CZ.get("recorridos", [])]
    return json.dumps({"E": E, "capas": capas, "fen": fen, "m3": m3, "rec": rec}, ensure_ascii=False, separators=(",", ":"))


def cz_pagina_principal():
    vistas = CZ["vistas"]
    tabs = "".join(f'<button type="button" role="tab" data-cz-vista="{v["id"]}" aria-selected="{"true" if i == 0 else "false"}">{esc(v["nombre"])}</button>' for i, v in enumerate(vistas))
    # Solo la primera vista va en la página; las demás se descargan al elegirlas (fragmentos en /atlas/cerebro-y-mente/vistas/).
    svgs = "".join((f'<div class="cz-vista" data-cz-panel="{v["id"]}">{cz_svg(v)}<p class="cz-nota">{esc(v["nota"])}</p></div>' if i == 0 else
                    f'<div class="cz-vista" data-cz-panel="{v["id"]}" data-cz-src="{CZ_RUTA}vistas/{v["id"]}.txt?v={VERSION}" hidden><p class="cz3d-cargando">Cargando la vista…</p></div>')
                   for i, v in enumerate(vistas))
    if CZ.get("modelo3d"):
        tabs += '<button type="button" role="tab" data-cz-vista="3d" aria-selected="false" class="cz-tab3d">Ver en 3D</button>'
        svgs += (f'<div class="cz-vista" data-cz-panel="3d" hidden><div class="cz3d" data-cz-3d data-modulo="/assets/js/cerebro-3d.js?v={VERSION}" '
                 f'data-glb="/assets/modelos/cerebro.glb?v={VERSION}" data-mapa="{CZ_RUTA}modelo3d.json"><p class="cz3d-cargando">Cargando el modelo 3D…</p></div>'
                 f'<p class="cz-nota">Modelo anatómico de <a href="https://dbarchive.biosciencedbc.jp/en/bodyparts3d/" rel="noopener">BodyParts3D</a> (© DBCLS, licencia CC BY-SA 2.1 Japón), simplificado para la web. '
                 f'Arrastrá para rotar, pellizcá o usá la rueda para acercar, y desmarcá «Corteza» para ver las estructuras profundas. Algunas regiones, como el núcleo accumbens o los núcleos del tronco, no están segmentadas en el modelo.</p></div>')
    recs = "".join(f'<li><button type="button" data-cz-tour="{r["id"]}"><strong>{esc(r["titulo"])}</strong><span>{esc(r.get("bajada", ""))}</span><small>{len(r["pasos"])} pasos</small></button></li>'
                   for r in CZ.get("recorridos", []))
    nombres_dl = "".join(f'<option value="{esc(e["nombre"])}">' for e in sorted(CZ["est"], key=lambda e: e["nombre"]))
    capas = '<button type="button" data-cz-capa="" aria-pressed="true">Ninguna</button>' + "".join(f'<button type="button" data-cz-capa="{c["id"]}" aria-pressed="false">{esc(c["nombre"])}</button>' for c in CZ["capas"])
    lista = ""
    for sid, snom in CZ_SISTEMAS:
        es = [e for e in CZ["est"] if e.get("sistema") == sid]
        if es:
            lista += f'<details class="cz-sistema"><summary>{esc(snom)} <span>({len(es)})</span></summary><ul>' + "".join(
                f'<li><button type="button" data-cz-sel="{e["id"]}">{esc(e["nombre"])}</button></li>' for e in es) + "</ul></details>"
    preguntas = "".join(f'<li><button type="button" data-cz-fen="{f["id"]}">{esc(f["pregunta"])}</button></li>' for f in CZ["fen"])
    fen_art = ""
    for f in CZ["fen"]:
        fen_art += (f'<article class="cz-fen" id="fen-{f["id"]}" data-cz-fen-panel="{f["id"]}" hidden><h3>{esc(f["titulo"])}</h3>'
                    f'<p>{inline_md(f["explicacion"])}</p><p class="cz-fen__est"><strong>Participan:</strong> {_cz_enlaces_est(f["estructuras"])}</p>'
                    f'<p><a class="enlace-flecha" href="{CZ_RUTA}fenomenos/{f["id"]}/">Leer completo: {esc(f["titulo"].lower())} y el cerebro {{{{icono_flecha}}}}</a></p></article>')
    redes = "".join(f'<li class="cz-tarjeta"><h3>{esc(r["nombre"])}</h3><p>{inline_md(r["funcion"])}</p><p class="cz-fen__est">{_cz_enlaces_est(r["estructuras"])}</p>'
                    f'<button type="button" class="boton boton--secundario cz-ver" data-cz-capa-grupo="redes:{r["id"]}">Ver en el cerebro</button></li>' for r in CZ["redes"])
    nts = "".join(f'<details class="cz-nt"><summary><strong>{esc(t["nombre"])}</strong> <span>{esc(t["resumen"])}</span></summary>'
                  f'<p><strong>Dónde:</strong> {inline_md(t["origen"])}</p><p><strong>Receptores:</strong> {inline_md(t["receptores"])}</p>'
                  f'<p><strong>Vías y sistemas:</strong> {esc("; ".join(t["vias"]))}.</p><p>{inline_md(t["experiencia"])}</p>'
                  f'<div class="cz-dos"><div><h4>Qué se sabe</h4><ul>{"".join(f"<li>{inline_md(x)}</li>" for x in t["se_sabe"])}</ul></div>'
                  f'<div><h4>Qué no se sabe</h4><ul>{"".join(f"<li>{inline_md(x)}</li>" for x in t["no_se_sabe"])}</ul></div></div>'
                  f'<p class="cz-mito"><strong>Mito:</strong> {inline_md(t["mito"][0])} <strong>En realidad:</strong> {inline_md(t["mito"][1])}</p>'
                  f'<p class="cz-fen__est"><strong>Estructuras:</strong> {_cz_enlaces_est(t["estructuras"])}</p></details>' for t in CZ["nt"])
    des = "".join(f'<li class="cz-tarjeta"><p class="antetitulo">{esc(d["edad"])}</p><h3>{esc(d["nombre"])}</h3><p>{inline_md(d["texto"])}</p></li>' for d in CZ["desarrollo"])
    autores = "".join(f'<li><strong>{(f"<a href=\"/recursos/{a["articulo"]}/\">{esc(a["nombre"])}</a>" if a.get("articulo") and a["articulo"] in _ART_POR_SLUG else esc(a["nombre"]))}</strong> {esc(a["fechas"])}. {inline_md(a["aporte"])}</li>' for a in CZ["autores"])
    glos = "".join(f'<div><dt>{esc(g["termino"])}</dt><dd>{inline_md(g["definicion"])}</dd></div>' for g in CZ["glosario"])
    todas = sorted({r for e in CZ["est"] for r in e.get("refs", [])} | {r for f in CZ["fen"] for r in f.get("refs", [])} | {r for t in CZ["nt"] for r in t.get("refs", [])}
                   | {r for t in CZ["redes"] for r in t.get("refs", [])} | {r for t in CZ["desarrollo"] for r in t.get("refs", [])}, key=lambda i: CZ["refs"].get(i, i))
    arts = sorted({s for e in CZ["est"] for s in e.get("articulos", [])} | {s for f in CZ["fen"] for s in f.get("articulos", [])})
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor">
{f'<div class="cz-recorridos"><h2>Recorridos <em>guiados</em></h2><p>Si no sabés por dónde empezar, seguí una historia paso a paso: el atlas cambia de vista y va iluminando lo que se cuenta.</p><ul>{recs}</ul></div>' if recs else ""}
<div class="cz" data-cz data-cz-datos="{CZ_RUTA}datos.json">
  <div class="cz-barra">
    <div class="cz-tabs" role="tablist" aria-label="Vistas anatómicas">{tabs}</div>
    <div class="cz-herr"><label class="cz-buscar"><span class="visualmente-oculto">Buscar una estructura</span><input type="search" list="cz-nombres" placeholder="Buscar: tálamo, ínsula…" data-cz-buscar></label><datalist id="cz-nombres">{nombres_dl}</datalist>
    <button type="button" data-cz-zoom="1" aria-label="Acercar">+</button><button type="button" data-cz-zoom="-1" aria-label="Alejar">−</button><button type="button" data-cz-zoom="0">Centrar</button>
    <label><input type="checkbox" data-cz-etq checked> Etiquetas</label><button type="button" data-cz-quiz>Repasá</button><button type="button" data-cz-comparar>Comparar</button><button type="button" data-cz-pc aria-label="Pantalla completa">⛶</button></div>
  </div>
  <div class="cz-capas" role="group" aria-label="Capas"><span>Capa:</span>{capas}</div>
  <label class="cz-capas-sel">Capa: <select data-cz-capa-sel><option value="">Ninguna</option>{"".join(f'<option value="{c["id"]}">{esc(c["nombre"])}</option>' for c in CZ["capas"])}</select></label>
  <p class="cz-ayuda">Tocá una región para ver qué hace. Para acercar: botones, Ctrl + rueda, doble clic o pellizco; con zoom, arrastrá para moverte.</p>
  <div class="cz-leyenda" data-cz-leyenda hidden></div>
  <div class="cz-cuerpo">
    <div class="cz-lienzo">{svgs}</div>
    <aside class="cz-panel" data-cz-ficha aria-live="polite">
      <p class="antetitulo">Explorá</p><h2>Tocá una región</h2>
      <p>Elegí una vista, tocá una estructura o activá una capa: anatomía, funciones, emociones, memoria, redes, neuroquímica o desarrollo. También podés empezar por una pregunta, más abajo.</p>
      <p class="cz-aviso">Los dibujos son esquemas didácticos, no a escala: muestran dónde está cada estructura en relación con las demás. Las funciones psicológicas no viven en una sola zona: surgen de redes que trabajan juntas.</p>
    </aside>
  </div>
  <div class="cz-indice"><h2 class="cz-indice__t">Todas las estructuras</h2>{lista}</div>
</div></div></section>
<section class="seccion" id="segui"><div class="contenedor"><h2>Seguí <em>explorando</em></h2>
<ul class="cz-tarjetas">
<li class="cz-tarjeta"><p class="antetitulo">Juego</p><h3><a href="/ilusiones-visuales-y-cerebro/">Ilusiones visuales</a></h3><p>Siete experimentos para tus propios ojos: el cerebro no fotografía, predice.</p></li>
<li class="cz-tarjeta"><p class="antetitulo">Juego</p><h3><a href="/juego-mito-o-verdad-del-cerebro/">¿Mito o verdad?</a></h3><p>Tres rondas de afirmaciones sobre el cerebro, con la explicación de cada respuesta.</p></li>
<li class="cz-tarjeta"><p class="antetitulo">Atlas</p><h3><a href="/atlas/emociones/">Atlas de las emociones</a></h3><p>84 emociones en una rueda, dónde se sienten en el cuerpo y palabras de otras culturas.</p></li>
<li class="cz-tarjeta"><p class="antetitulo">Docentes</p><h3><a href="/atlas/cerebro-y-mente/docentes/">El Atlas en el aula</a></h3><p>Secuencias didácticas, fichas para imprimir y cuidados al trabajar estos temas.</p></li>
<li class="cz-tarjeta"><p class="antetitulo">Juego</p><h3><a href="/juegos-del-cerebro/">Juegos del cerebro</a></h3><p>Armá el cerebro, el homúnculo, tu tiempo de reacción y tu memoria de trabajo.</p></li>
<li class="cz-tarjeta"><p class="antetitulo">Laboratorio</p><h3><a href="/laboratorio-de-interocepcion/">Interocepción</a></h3><p>Percibir el cuerpo desde adentro: escaneo, latidos y señales que acompañan a las emociones.</p></li>
<li class="cz-tarjeta"><p class="antetitulo">Serie · 6 artículos</p><h3><a href="/recursos/neuromito-usamos-el-10-por-ciento-del-cerebro/">Neuromitos</a></h3><p>El 10 %, los hemisferios, el cerebro reptiliano, la dopamina, los estilos de aprendizaje y los 25 años.</p></li>
<li class="cz-tarjeta"><p class="antetitulo">Serie · 6 artículos</p><h3><a href="/recursos/phineas-gage/">Casos que cambiaron la neurociencia</a></h3><p>Phineas Gage, Tan, H. M., los pacientes de cerebro dividido, Clive Wearing y S. M.</p></li>
</ul></div></section>
<section class="seccion seccion--suave" id="comprender"><div class="contenedor">
<h2>¿Qué querés <em>comprender</em>?</h2>
<p>Elegí una pregunta: se iluminan en el cerebro las regiones que participan y aparece una explicación que une cerebro, cuerpo y experiencia.</p>
<ul class="cz-preguntas">{preguntas}</ul>
<div class="cz-fenes">{fen_art}</div>
</div></section>
<section class="seccion" id="redes"><div class="contenedor"><h2>Redes <em>neuronales</em></h2>
<p>Más que zonas aisladas, el cerebro funciona en redes: conjuntos de regiones alejadas que se activan juntas. Estas seis son las más estudiadas con neuroimagen en reposo y en tareas.</p>
<ul class="cz-tarjetas">{redes}</ul></div></section>
<section class="seccion seccion--suave" id="neurotransmisores"><div class="contenedor contenedor--texto"><h2>Neurotransmisores y <em>neuromoduladores</em></h2>
<p>Ninguna de estas sustancias es «la molécula de» una emoción. Cada una participa en muchos procesos según dónde actúa y sobre qué receptor.</p>
<figure class="sn" data-sinapsis><div class="sn-controles"><button type="button" class="boton" data-sn-disparar>Disparar la señal</button>
<span role="group" aria-label="Qué mostrar"><button type="button" data-sn-modo="normal">Normal</button><button type="button" data-sn-modo="isrs">Con un ISRS</button><button type="button" data-sn-modo="antag">Con un antagonista (cafeína)</button></span></div>
<figcaption data-sn-info aria-live="polite"></figcaption><p class="cz-aviso">Esquema genérico con fines educativos: no muestra un neurotransmisor ni un fármaco en particular con precisión, y no reemplaza la indicación de un profesional.</p></figure>
{nts}</div></section>
<section class="seccion" id="desarrollo"><div class="contenedor"><h2>El cerebro a lo largo de la <em>vida</em></h2><ul class="cz-tarjetas">{des}</ul></div></section>
<section class="seccion seccion--suave"><div class="contenedor contenedor--texto">
<h2>Para seguir leyendo en el sitio</h2><ul class="cz-arts">{_cz_articulos(arts)}</ul>
<h2 style="margin-top:2.5rem">Autores</h2><ul class="cz-autores">{autores}</ul>
<p>Desde qué escuelas se piensa esto: la <a href="/recursos/neuropsicologia/">neuropsicología</a>, la psicología cognitiva, la <a href="/recursos/psicologia-evolucionista/">psicología evolucionista</a>, la neurociencia afectiva y social, y la psicología del desarrollo.</p>
</div></section>
<section class="seccion" id="glosario"><div class="contenedor contenedor--texto"><h2>Glosario</h2><dl class="cz-glosario">{glos}</dl>
<h2 style="margin-top:2.5rem">Bibliografía</h2><p>Manuales, revisiones y artículos revisados por pares citados en el Atlas.</p>{_cz_refs_html(todas)}
<p class="cz-aviso">Modelo 3D: BodyParts3D, © The Database Center for Life Science (DBCLS), licencia <a href="https://creativecommons.org/licenses/by-sa/2.1/jp/deed.es" rel="noopener">CC BY-SA 2.1 Japón</a>; mallas simplificadas y reagrupadas para este atlas. Visor: three.js (licencia MIT).</p>
<p class="cz-aviso">Este atlas es divulgación: no sirve para diagnosticar ni reemplaza una consulta. Si algo de lo que leés te preocupa, hablalo con un profesional de la salud.</p>
</div></section>'''


def cz_ficha(e):
    vistas = [v for v in CZ["vistas"] if e["id"] in [r["id"] for r in v["regiones"]]]
    figs = "".join(f'<figure class="cz-mini">{cz_svg(v, marcar=(e["id"],), interactivo=False)}<figcaption>{esc(v["nombre"])}</figcaption></figure>' for v in vistas[:2])
    inv = CZ["inv"].get(e["id"], {})
    fen = " · ".join(f'<a href="{CZ_RUTA}fenomenos/{f["id"]}/">{esc(f["titulo"])}</a>' for f in CZ["fen"] if f["id"] in inv.get("fen", []))
    redes = ", ".join(r["nombre"] for r in CZ["redes"] if r["id"] in inv.get("red", []))
    nts = ", ".join(t["nombre"] for t in CZ["nt"] if t["id"] in inv.get("nt", []))
    lis = lambda xs: "".join(f"<li>{inline_md(x)}</li>" for x in xs)
    mitos = "".join(f'<li><strong>{inline_md(m[0])}</strong> {inline_md(m[1])}</li>' for m in e.get("mitos", []))
    autores = " · ".join(f'<a href="/recursos/{s}/">{esc(_ART_POR_SLUG[s]["titulo"].split(":")[0])}</a>' for s in e.get("autores", []) if s in _ART_POR_SLUG)
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor"><div class="cz-ficha">
<div class="cz-ficha__fig">{figs or '<p class="cz-aviso">Esta estructura no aparece en los esquemas del encéfalo: es parte del sistema nervioso fuera del cráneo o está en la profundidad.</p>'}</div>
<div class="cz-ficha__txt prosa">
<p class="cz-imprimir"><button type="button" class="boton boton--secundario" data-imprimir>Imprimir o guardar en PDF</button> <a href="{CZ_RUTA}docentes/">Guía para docentes</a></p>
<p><strong>Dónde está.</strong> {inline_md(e.get("ubicacion", ""))}</p>
<h2>Qué funciones cumple</h2><ul>{lis(e.get("funciones", []))}</ul>
<h2>Con qué se conecta</h2><ul>{lis(e.get("conexiones", []))}</ul>
<h2>Procesos en los que participa</h2><ul>{lis(e.get("procesos", []))}</ul>
<h2>Y en la experiencia psicológica</h2><p>{inline_md(e.get("psicologia", ""))}</p>
<p><strong>En la vida diaria.</strong> {inline_md(e.get("cotidiano", ""))}</p>
<p><strong>Un dato.</strong> {inline_md(e.get("curiosidad", ""))}</p>
{f'<h2>Mitos y aclaraciones</h2><ul>{mitos}</ul>' if mitos else ""}
<h2>Qué tan sólido es lo que sabemos</h2><ul class="cz-ev">{_cz_evidencia(e.get("evidencia", []))}</ul>
{f'<p><strong>Aparece en:</strong> {fen}</p>' if fen else ""}
{f'<p><strong>Redes:</strong> {esc(redes)}.</p>' if redes else ""}
{f'<p><strong>Neuroquímica:</strong> {esc(nts)}.</p>' if nts else ""}
{f'<p><strong>Conceptos:</strong> {esc(", ".join(e.get("conceptos", [])))}.</p>' if e.get("conceptos") else ""}
{f'<h2>Artículos relacionados</h2><ul>{_cz_articulos(e.get("articulos", []))}</ul>' if _cz_articulos(e.get("articulos", [])) else ""}
{f'<p><strong>Autores:</strong> {autores}</p>' if autores else ""}
{bloque_cultura(f"{CZ_RUTA}{e['id']}/")}
<h2>Referencias</h2>{_cz_refs_html(e.get("refs", []))}
<p><a class="enlace-flecha" href="{CZ_RUTA}">Volver al atlas {{{{icono_flecha}}}}</a></p>
</div></div></div></section>'''


def cz_fenomeno(f):
    v = max(CZ["vistas"], key=lambda v: len(set(f["estructuras"]) & {r["id"] for r in v["regiones"]}))
    redes = ", ".join(r["nombre"] for r in CZ["redes"] if r["id"] in f.get("redes", []))
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor"><div class="cz-ficha">
<div class="cz-ficha__fig"><figure class="cz-mini">{cz_svg(v, marcar=tuple(f["estructuras"]), interactivo=False)}<figcaption>{esc(v["nombre"])}: regiones que participan</figcaption></figure></div>
<div class="cz-ficha__txt prosa">
<p class="cz-imprimir"><button type="button" class="boton boton--secundario" data-imprimir>Imprimir o guardar en PDF</button> <a href="{CZ_RUTA}docentes/">Guía para docentes</a></p>
<p>{inline_md(f["explicacion"])}</p>
<h2>Qué procesos intervienen</h2><ul>{"".join(f"<li>{inline_md(x)}</li>" for x in f["procesos"])}</ul>
<p><strong>Estructuras:</strong> {_cz_enlaces_est(f["estructuras"])}</p>
{f'<p><strong>Redes:</strong> {esc(redes)}.</p>' if redes else ""}
<h2>La mirada psicológica</h2><p>{inline_md(f["psicologia"])}</p>
<h2>Qué tan sólido es lo que sabemos</h2><ul class="cz-ev">{_cz_evidencia(f.get("evidencia", []))}</ul>
{f'<p><strong>Conceptos para profundizar:</strong> {esc(", ".join(f.get("conceptos", [])))}.</p>' if f.get("conceptos") else ""}
{f'<h2>Para seguir leyendo</h2><ul>{_cz_articulos(f.get("articulos", []))}</ul>' if _cz_articulos(f.get("articulos", [])) else ""}
{'<p class="destacado"><a href="/atlas/emociones/">Explorá las 84 emociones en el Atlas de las emociones</a>: qué son, dónde se sienten y cómo acompañarlas.</p>' if f["id"] in ("emociones", "miedo", "ansiedad", "empatia", "enamoramiento") else ""}
{bloque_cultura(f"{CZ_RUTA}fenomenos/{f['id']}/")}
<h2>Referencias</h2>{_cz_refs_html(f.get("refs", []))}
<p><a class="enlace-flecha" href="{CZ_RUTA}#comprender">Otras preguntas {{{{icono_flecha}}}}</a></p>
</div></div></div></section>'''


def cz_construir(mapa, nombres):
    if not CZ or not CZ["est"]:
        return
    ruta = CZ_RUTA
    meta = {"titulo": "Atlas del cerebro y la mente: anatomía y psicología", "descripcion": "Atlas interactivo del cerebro: vistas anatómicas, funciones, emociones, redes, neurotransmisores y qué pasa con el miedo, la memoria o el amor.",
            "migas": [("Atlas del cerebro y la mente", ruta)], "tipo_pagina": "CollectionPage", "antetitulo": "Atlas", "scripts": ["sinapsis.js"],
            "schema_extra": [{"@type": "LearningResource", "name": "Atlas del cerebro y la mente", "url": f"{URL}{CZ_RUTA}", "inLanguage": "es",
                              "learningResourceType": ["atlas interactivo", "modelo 3D", "recorridos guiados"], "educationalLevel": "público general",
                              "about": [{"@type": "Thing", "name": n} for n in ("Neuroanatomía", "Neurociencia cognitiva", "Neurociencia afectiva", "Psicología")],
                              "isAccessibleForFree": True, "author": {"@id": f"{URL}/#nicolas-bongiorno"}}],
            "h1": "Atlas del cerebro y la <em>mente</em>", "bajada": "El cerebro como estructura biológica, la mente como experiencia y la psicología como una forma de entender lo que nos pasa. Explorá sin apuro."}
    escribir(ruta, pagina(meta, reemplazos(portada(meta) + cz_pagina_principal(), ruta), ruta))
    (SALIDA / ruta.strip("/") / "datos.json").write_text(cz_datos_json(), encoding="utf-8")
    (SALIDA / ruta.strip("/") / "vistas").mkdir(parents=True, exist_ok=True)
    for v in CZ["vistas"]:
        (SALIDA / ruta.strip("/") / "vistas" / f'{v["id"]}.txt').write_text(cz_svg(v) + f'<p class="cz-nota">{esc(v["nota"])}</p>', encoding="utf-8")
    if CZ.get("modelo3d"):
        (SALIDA / ruta.strip("/") / "modelo3d.json").write_text(json.dumps({"corteza": CZ["modelo3d"]["corteza"], "mapa": CZ["modelo3d"]["mapa"]}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    mapa.append((ruta, 0.8, "monthly"))
    nombres[ruta] = "Atlas del cerebro y la mente"
    for e in CZ["est"]:
        r = f'{ruta}{e["id"]}/'
        meta = {"titulo": _cz_titulo(e["nombre"], ["{n}: qué es y qué hace en el cerebro", "{n}: funciones y psicología", "{n}: qué es y qué hace", "{n} en el atlas del cerebro y la mente"]),
                "descripcion": _cz_desc(e.get("resumen", "")), "migas": [("Atlas del cerebro y la mente", ruta), (e["nombre"], r)],
                "tipo_pagina": "WebPage", "antetitulo": "Atlas del cerebro · " + dict(CZ_SISTEMAS).get(e.get("sistema"), ""), "h1": esc(e["nombre"]),
                "bajada": esc(e.get("resumen", "")),
                "schema_extra": [{"@type": "DefinedTerm", "name": e["nombre"], "description": e.get("resumen", ""), "url": f"{URL}{r}",
                                  "inDefinedTermSet": f"{URL}{ruta}"}]}
        escribir(r, pagina(meta, reemplazos(portada(meta) + cz_ficha(e), r), r))
        mapa.append((r, 0.5, "yearly"))
        nombres[r] = e["nombre"]
    for f in CZ["fen"]:
        r = f'{ruta}fenomenos/{f["id"]}/'
        nombres_e = [CZ["E"][i]["nombre"] for i in f["estructuras"] if i in CZ["E"]]
        oraciones = re.split(r"(?<=[.!?])\s+", f["explicacion"])
        faq = [{"pregunta": f"¿Qué pasa en el cerebro con {f['titulo'][0].lower() + f['titulo'][1:]}?", "respuesta": [" ".join(oraciones[:2])]},
               {"pregunta": f"¿Hay una sola zona del cerebro para {f['titulo'][0].lower() + f['titulo'][1:]}?",
                "respuesta": [f"No. Participa una red de regiones que trabajan juntas, entre ellas: {', '.join(nombres_e[:-1]) + ' y ' + nombres_e[-1] if len(nombres_e) > 1 else ''.join(nombres_e)}. Ninguna lo explica por sí sola."]},
               {"pregunta": "¿Qué aporta la mirada psicológica?", "respuesta": [f["psicologia"]]}]
        meta_faq = faq
        meta = {"faq_items": meta_faq, "titulo": _cz_titulo(f["titulo"], ["{n} en el cerebro: qué pasa y qué podemos hacer", "{n} en el cerebro: redes y experiencia", "{n} en el cerebro y en la experiencia"]),
                "descripcion": _cz_desc(f["explicacion"]), "migas": [("Atlas del cerebro y la mente", ruta), (f["titulo"], r)],
                "tipo_pagina": "WebPage", "antetitulo": "Atlas del cerebro · ¿Qué querés comprender?", "h1": esc(f["titulo"]), "bajada": esc(f["pregunta"]) + "."}
        escribir(r, pagina(meta, reemplazos(portada(meta) + cz_fenomeno(f) + f'<section class="seccion"><div class="contenedor contenedor--texto">{faq_html(meta_faq, "Preguntas frecuentes")}</div></section>', r), r))
        mapa.append((r, 0.6, "yearly"))
        nombres[r] = f["titulo"]


# --------------------------------------------------------------------------- práctica del día
PRACTICAS = json.loads((CONTENIDO / "practicas.json").read_text(encoding="utf-8")) if (CONTENIDO / "practicas.json").exists() else []
PRACT_TEMAS = {"calmarte": "Para calmarte", "entenderte": "Para entenderte", "vincularte": "Para vincularte", "cuerpo": "Para el cuerpo", "sentido": "Para el sentido", "foco": "Para enfocarte"}


def _practica_html(pr, h="h3"):
    return (f'<p class="antetitulo">{esc(PRACT_TEMAS.get(pr["tema"], ""))} · {esc(pr.get("duracion", ""))}</p><{h}>{esc(pr["titulo"])}</{h}>'
            f'<p>{inline_md(pr["texto"])}</p><p class="practica__origen">Sale del <a href="{pr["origen"]}">{esc(pr["origen_t"])}</a>.</p>')


def bloque_practica_del_dia():
    if not PRACTICAS:
        return ""
    pr = PRACTICAS[__import__("datetime").date.today().timetuple().tm_yday % len(PRACTICAS)]
    return (f'<section class="seccion seccion--papel" aria-labelledby="titulo-practica"><div class="contenedor contenedor--texto">'
            f'<div class="practica" data-practica-dia data-src="/practica-del-dia/practicas.json"><p class="practica__cab" id="titulo-practica">Práctica del día</p>'
            f'<div data-practica-cuerpo>{_practica_html(pr)}</div>'
            f'<p class="practica__pie"><a class="enlace-flecha" href="/practica-del-dia/">Ver todas las prácticas {{{{icono_flecha}}}}</a></p></div></div></section>')


def pagina_practicas():
    grupos = ""
    for k, n in PRACT_TEMAS.items():
        ps = [p for p in PRACTICAS if p["tema"] == k]
        if ps:
            grupos += f'<h2 id="{k}">{esc(n)}</h2><div class="practicas-grilla">' + "".join(f'<article class="practica practica--chica" id="p-{p["id"]}">{_practica_html(p)}</article>' for p in ps) + "</div>"
    return (f'<section class="seccion" style="padding-top:0"><div class="contenedor contenedor--texto">'
            f'<div class="practica" data-practica-dia data-src="/practica-del-dia/practicas.json"><p class="practica__cab">Hoy</p><div data-practica-cuerpo>{_practica_html(PRACTICAS[0], "h2")}</div></div>'
            f'<div class="prosa"><p>Cada día aparece una práctica distinta en la portada. Son ejercicios breves, de 2 a 10 minutos, que salen de los laboratorios del sitio. Si alguno te incomoda, dejalo: no hace falta forzar nada. Si estás atravesando un momento difícil, también podés <a href="/contacto/">consultarme</a>.</p></div>'
            f'</div></section><section class="seccion seccion--suave"><div class="contenedor">{grupos}</div></section>')


# --------------------------------------------------------------------------- tipos de saber
SABERES = json.loads((CONTENIDO / "saberes.json").read_text(encoding="utf-8")) if (CONTENIDO / "saberes.json").exists() else {}
SABER_NOMBRE = {"ciencia": "Investigación científica", "clinica": "Teoría y escuela clínica", "historia": "Historia y autores",
                "filosofia": "Filosofía", "tradicion": "Tradición cultural o espiritual"}


def saber_de(a):
    return SABERES.get(a["archivo"][:-3], "")


def sello_saber(a):
    t = saber_de(a)
    return f'<a class="saber saber--{t}" href="/tipos-de-saber/#{t}" title="Qué significa este tipo de saber">{esc(SABER_NOMBRE[t])}</a>' if t in SABER_NOMBRE else ""


def bloque_filtros_recursos():
    chips_t = '<button type="button" data-rf-terr="" aria-pressed="true">Todos</button>' + "".join(
        f'<button type="button" data-rf-terr="{t["id"]}" aria-pressed="false">{esc(t["nombre"])}</button>' for t in TERRITORIOS)
    chips_s = '<button type="button" data-rf-saber="" aria-pressed="true">Todos</button>' + "".join(
        f'<button type="button" data-rf-saber="{k}" aria-pressed="false">{esc(v)}</button>' for k, v in SABER_NOMBRE.items())
    return (f'<div class="rf" data-rf><label class="rf-buscar"><span class="visualmente-oculto">Buscar en los artículos</span>'
            f'<input type="search" placeholder="Buscar en los artículos: duelo, Jung, ansiedad…" data-rf-q></label>'
            f'<div class="rf-grupo" role="group" aria-label="Tema"><span>Tema:</span>{chips_t}</div>'
            f'<div class="rf-grupo" role="group" aria-label="Tipo de saber"><span>Tipo de saber:</span>{chips_s}</div>'
            f'<p class="rf-cuenta" aria-live="polite" data-rf-cuenta></p></div>')


def bloque_mandala_portada():
    if not TERRITORIOS:
        return ""
    conteos = {t["id"]: len(_items_territorio(t["id"])[0]) + len(_items_territorio(t["id"])[1]) for t in TERRITORIOS}
    preguntas = [q for t in TERRITORIOS for q in t["preguntas"][:1]][:6]
    pl = "".join(f'<li><a href="{u}">{esc(q)}</a></li>' for q, u in preguntas)
    return f'''<section class="seccion" aria-labelledby="titulo-explorar">
  <div class="contenedor"><div class="mandala mandala--portada" data-mandala>
    <div class="mandala__lienzo">{mandala_svg(conteos)}</div>
    <div class="mandala__info" aria-live="polite"><p class="antetitulo">Explorar</p><h2 id="titulo-explorar" data-mandala-titulo>¿Por dónde querés <em>entrar</em>?</h2>
      <p data-mandala-desc>Seis territorios de la experiencia humana, entre el cuerpo, la psique y el sentido. Tocá un pétalo o empezá por una pregunta.</p>
      <ul class="preguntas-lista preguntas-lista--portada" id="preguntas">{pl}</ul>
      <p><a class="enlace-flecha" href="/explorar/">Explorar todos los territorios {{{{icono_flecha}}}}</a></p></div>
  </div></div>
</section>'''


def pagina_tipos_saber():
    from collections import Counter
    c = Counter(SABERES.values())
    TXT = {
        "ciencia": "Artículos que se apoyan sobre todo en investigación empírica: estudios, revisiones, ensayos clínicos o neurociencia. La pregunta que guía es «¿qué muestran los datos?», y eso incluye decir qué no se sabe.",
        "clinica": "Teorías y escuelas de psicoterapia: el psicoanálisis, la psicología analítica de Jung, la Gestalt, la sistémica, el humanismo o las terapias contextuales. Son marcos para comprender y acompañar el sufrimiento; algunos tienen investigación que los respalda y otros se sostienen sobre todo en la experiencia clínica.",
        "historia": "Cómo se fue armando la psicología: autores, casos, escuelas y épocas. Sirve para entender de dónde vienen las ideas que usamos hoy, con sus aciertos y sus errores.",
        "filosofia": "Preguntas sobre el sentido, la libertad, la ética o el conocimiento, desde los griegos hasta la filosofía contemporánea. La filosofía no se valida con experimentos: se piensa, se discute y se pone a prueba en la vida.",
        "tradicion": "Psicologías de otras culturas, tradiciones espirituales y prácticas contemplativas: el budismo, el sufismo, las cosmovisiones originarias. Se presentan con respeto y en su contexto, sin confundirlas con ciencia ni reducirlas a técnicas."}
    items = "".join(f'<li id="{k}"><span class="saber saber--{k}">{esc(v)}</span> <small>({c.get(k, 0)} artículos)</small><p>{TXT[k]}</p>'
                    f'<p><a href="/recursos/?saber={k}">Ver los artículos de este tipo</a></p></li>' for k, v in SABER_NOMBRE.items())
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor contenedor--texto"><div class="prosa">
<p>En Lo Que Te Habita conviven saberes muy distintos: investigación científica, teorías clínicas, filosofía, historia y tradiciones de todo el mundo. Todos pueden ayudar a pensar lo que nos pasa, pero <strong>no son equivalentes</strong>: responden preguntas diferentes y se validan de maneras diferentes. Por eso cada artículo lleva un sello que indica cuál predomina.</p>
<ul class="saberes-lista">{items}</ul>
<p>El sello es orientativo: muchos artículos mezclan miradas, y elegí la que predomina. Si algo te genera dudas, lo mejor es leer las fuentes que cada artículo cita al final.</p>
</div></div></section>'''


# --------------------------------------------------------------------------- «En la cultura»: películas, series, libros y música vinculados a los contenidos
CULT_TIPOS = [("película", "Cine"), ("serie", "Series"), ("documental", "Documentales"), ("libro", "Libros"), ("canción", "Música"), ("disco", "Música"),
              ("historieta", "Historieta"), ("teatro", "Teatro"), ("pintura", "Pintura")]
CULT_ICONO = {"película": "🎬", "serie": "📺", "documental": "🎥", "libro": "📖", "canción": "🎵", "disco": "🎵", "historieta": "💬", "teatro": "🎭", "pintura": "🎨"}


def _cult_urls_validas():
    urls = {a["ruta"] for a in ARTICULOS if a["publicado"]} | {l["ruta"] for l in LABORATORIOS}
    for f in (CONTENIDO / "paginas").glob("*.html"):
        try:
            urls.add(leer_pagina(f)[0]["ruta"])
        except Exception:
            pass
    if CZ:
        urls |= {f'{CZ_RUTA}{e["id"]}/' for e in CZ["est"]} | {f'{CZ_RUTA}fenomenos/{f["id"]}/' for f in CZ["fen"]} | {CZ_RUTA}
    return urls


def _cult_cargar():
    f = CONTENIDO / "cultura.json"
    if not f.exists():
        return [], {}
    obras = json.loads(f.read_text(encoding="utf-8"))
    validas = _cult_urls_validas()
    por_ruta = {}
    art_terr = {a["ruta"]: a.get("territorios", []) for a in ARTICULOS}
    lab_terr = {l["ruta"]: territorios_lab(l) for l in LABORATORIOS}
    for o in obras:
        malas = [u for u in o.get("temas", []) if u not in validas]
        if malas:
            print(f"  aviso cultura: {o['id']} enlaza a URL inexistente: {', '.join(malas)}")
        o["temas"] = [u for u in o.get("temas", []) if u in validas]
        o["terr"] = sorted({t for u in o["temas"] for t in art_terr.get(u, []) + lab_terr.get(u, [])})
        for u in o["temas"]:
            por_ruta.setdefault(u, []).append(o)
    return obras, por_ruta


CULTURA, CULTURA_POR_RUTA = _cult_cargar()


def _cult_titulo(o):
    return f'<em>{esc(o["titulo"])}</em>' if o["tipo"] not in ("canción",) else f'«{esc(o["titulo"])}»'


def _cult_anio(a):
    return f"c. {-a} a. C." if isinstance(a, int) and a < 0 else str(a)


def cult_tarjeta(o, nombres=None, completa=False):
    extra = ""
    if o.get("mirada"):
        extra += f'<p class="cult-mirada"><strong>Mirada crítica:</strong> {inline_md(o["mirada"])}</p>'
    if o.get("aviso"):
        extra += f'<p class="cult-aviso"><strong>Aviso:</strong> {esc(o["aviso"])}</p>'
    temas = ""
    if completa and nombres is not None:
        ts = [f'<a href="{u}">{esc(nombres.get(u, u))}</a>' for u in o["temas"][:4]]
        temas = f'<p class="cult-temas">Para pensarlo con: {" · ".join(ts)}</p>' if ts else ""
    orig = f' <span class="cult-orig">({esc(o["original"])})</span>' if o.get("original") else ""
    return (f'<article class="cult-tarjeta" data-tipo="{esc(o["tipo"])}" data-terr="{" ".join(o.get("terr", []))}">'
            f'<p class="cult-tipo"><span aria-hidden="true">{CULT_ICONO.get(o["tipo"], "•")}</span> {esc(o["tipo"].capitalize())} · {esc(_cult_anio(o.get("anio", "")))} · {esc(o.get("pais", ""))}</p>'
            f'<h3>{_cult_titulo(o)}{orig}</h3><p class="cult-autor">{esc(o.get("autor", ""))}</p><p>{inline_md(o["nota"])}</p>{extra}{temas}</article>')


def bloque_cultura(ruta, n=4):
    obras = CULTURA_POR_RUTA.get(ruta, [])
    if not obras:
        return ""
    # Variedad de tipos primero, después el resto.
    vistos, orden = set(), []
    for o in obras:
        if o["tipo"] not in vistos:
            orden.append(o); vistos.add(o["tipo"])
    orden += [o for o in obras if o not in orden]
    return (f'<aside class="cult-caja" aria-label="Para verlo en la cultura"><p class="cult-caja__t">Para verlo en la cultura</p>'
            f'<div class="cult-lista">{"".join(cult_tarjeta(o) for o in orden[:n])}</div>'
            f'<p class="cult-mas"><a class="enlace-flecha" href="/en-la-cultura/">Más películas, series, libros y música {{{{icono_flecha}}}}</a></p></aside>')


def pagina_cultura(nombres):
    tipos = []
    for t, n in CULT_TIPOS:
        if any(o["tipo"] == t for o in CULTURA) and n not in [x[1] for x in tipos]:
            tipos.append((t, n))
    grupo = {}
    for t, n in CULT_TIPOS:
        grupo.setdefault(n, []).append(t)
    chips_t = '<button type="button" data-cult-tipo="" aria-pressed="true">Todo</button>' + "".join(
        f'<button type="button" data-cult-tipo="{" ".join(grupo[n])}" aria-pressed="false">{esc(n)}</button>' for _, n in tipos)
    chips_r = '<button type="button" data-cult-terr="" aria-pressed="true">Todos los temas</button>' + "".join(
        f'<button type="button" data-cult-terr="{t["id"]}" aria-pressed="false">{esc(t["nombre"])}</button>' for t in TERRITORIOS)
    obras = sorted(CULTURA, key=lambda o: (o["titulo"].lower()))
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor contenedor--texto"><div class="prosa">
<p>Lo que leemos sobre la mente se entiende de otra manera cuando lo vemos en una película, lo escuchamos en una canción o lo encontramos en una novela. Esta es una selección de obras para pensar con lo que trabajamos en el sitio: la memoria, el miedo, el duelo, los vínculos, la sombra, el sentido.</p>
<p>No son ilustraciones clínicas ni recomendaciones terapéuticas: el arte no diagnostica y muchas veces exagera o se equivoca. Cuando una obra transmite una idea errónea o estigmatizante, lo señalo en la <strong>mirada crítica</strong>; cuando trata temas sensibles, hay un <strong>aviso</strong>. Si algo te moviliza, hablalo con alguien de confianza.</p>
</div></div></section>
<section class="seccion" style="padding-top:0"><div class="contenedor">
<div class="cult-filtros" data-cult-filtros><div role="group" aria-label="Tipo de obra">{chips_t}</div><div role="group" aria-label="Tema">{chips_r}</div>
<p class="cult-cuenta" aria-live="polite" data-cult-cuenta>{len(obras)} obras</p></div>
<div class="cult-grilla" data-cult-grilla>{"".join(cult_tarjeta(o, nombres, completa=True) for o in obras)}</div>
</div></section>'''


# --------------------------------------------------------------------------- La psicología y otras disciplinas
DC_RUTA = "/psicologia-y-otras-disciplinas/"
DISC = json.loads((CONTENIDO / "disciplinas.json").read_text(encoding="utf-8")) if (CONTENIDO / "disciplinas.json").exists() else None
DC_ESTADO = {"consolidado": ("Consolidado", "Campo con trayectoria, formación específica e investigación sostenida."),
             "emergente": ("Emergente", "Campo joven o en crecimiento: resultados prometedores, evidencia todavía limitada."),
             "debate": ("En debate", "Mezcla investigación con filosofía, arte o activismo, o tiene controversias abiertas.")}


def _dc_existe(slug):
    return (CONTENIDO / "blog" / f"{slug}.md").exists()


def dc_svg():
    import math
    areas = DISC["areas"]
    n = len(areas)
    out = ""
    for i, a in enumerate(areas):
        t = -math.pi / 2 + 2 * math.pi * i / n
        x, y = 165 * math.cos(t), 145 * math.sin(t)
        campos = [c for c in DISC["campos"] if c["area"] == a["id"]]
        puntos = ""
        for j, c in enumerate(campos):
            paso = min(.075, 2 * math.pi / n * .8 / max(len(campos) - 1, 1))
            u = t + (j - (len(campos) - 1) / 2) * paso
            px, py = 250 * math.cos(u), 228 * math.sin(u)
            puntos += f'<circle class="dc-punto{"" if _dc_existe(c["articulo"]) else " dc-punto--prox"}" cx="{px:.1f}" cy="{py:.1f}" r="4"><title>{esc(c["nombre"])}</title></circle>'
        out += (f'<g class="dc-area" data-dc-area-svg="{a["id"]}" tabindex="0" role="button" aria-pressed="false" aria-label="{esc(a["nombre"])}: {len(campos)} campos" style="--c:{a["color"]}">'
                f'<line x1="0" y1="0" x2="{x:.1f}" y2="{y:.1f}"/>{puntos}<circle class="dc-nodo" cx="{x:.1f}" cy="{y:.1f}" r="30"/>'
                f'<text class="dc-num" x="{x:.1f}" y="{y + 6:.1f}" text-anchor="middle">{len(campos)}</text>'
                f'<text class="dc-etq" x="{x:.1f}" y="{y + 50:.1f}" text-anchor="middle">{esc(a.get("corto", a["nombre"]))}</text></g>')
    return (f'<svg class="dc-mapa" viewBox="-275 -250 550 510" role="group" aria-label="Mapa: la psicología en el centro y sus cruces con otras disciplinas">{out}'
            f'<circle class="dc-centro" r="52"/><text class="dc-centro-t" y="5" text-anchor="middle">Psicología</text></svg>')


def _dc_tarjeta(c, area):
    nom, ayuda = DC_ESTADO[c["estado"]]
    existe = _dc_existe(c["articulo"])
    titulo = f'<a href="/recursos/{c["articulo"]}/">{esc(c["nombre"])}</a>' if existe else esc(c["nombre"])
    cr = _dc_cruces(c["id"])
    enlaces = ", ".join(f'<a href="/recursos/{x["articulo"]}/">{esc(x["nombre"])}</a>' for x in cr[:3])
    cr_html = f'<p class="dc-tarjeta__cruces">Se cruza con: {enlaces}</p>' if cr else ""
    img = (f'<img class="dc-tarjeta__img" src="/assets/img/ilus/{c["articulo"]}.svg" alt="" width="600" height="400" loading="lazy" decoding="async">'
           if existe and IL.perfil(c["articulo"]) else "")
    return (f'<article class="dc-tarjeta{"" if existe else " dc-tarjeta--prox"}" data-dc-area="{c["area"]}" data-dc-estado="{c["estado"]}" data-dc-texto="{esc((c["nombre"] + " " + c["desc"] + " " + area["nombre"]).lower())}" style="--c:{area["color"]}">'
            f'{img}'
            f'<p class="dc-tarjeta__area">{esc(area["nombre"])}</p><h3>{titulo}</h3><p>{esc(c["desc"])}</p>{cr_html}'
            f'<p class="dc-tarjeta__pie"><span class="dc-estado dc-estado--{c["estado"]}" title="{esc(ayuda)}">{nom}</span>'
            f'{"" if existe else "<span class=dc-prox>Próximamente</span>"}</p></article>')


def _dc_cruces(cid):
    out = []
    for a, b in DISC.get("cruces", []):
        if cid in (a, b):
            otro = b if a == cid else a
            c = next((x for x in DISC["campos"] if x["id"] == otro), None)
            if c and _dc_existe(c["articulo"]) and c not in out:
                out.append(c)
    return out


DC_JUEGO = [
    ("Una persona con colon irritable mejora con hipnosis dirigida al intestino.", "psicogastroenterologia-eje-intestino-cerebro", ["psiconutricion", "psicoendocrinologia"]),
    ("Pacientes que ven árboles por la ventana piden menos analgésicos después de una cirugía.", "neuroarquitectura", ["psicologia-ambiental", "psicologia-del-color"]),
    ("Las papas fritas parecen más crujientes si el sonido del mordisco se amplifica.", "neurogastronomia", ["psicologia-de-la-musica", "neuromarketing"]),
    ("Alguien escribe en un foro cosas que jamás diría cara a cara.", "ciberpsicologia", ["psicologia-de-la-persuasion-y-la-desinformacion", "psicologia-politica"]),
    ("Preferimos evitar perder 100 pesos a ganar 100 pesos.", "psicologia-economica-y-economia-conductual", ["psicologia-del-consumo-y-la-publicidad", "psicologia-educacional"]),
    ("Un equipo enfrenta a una persona con fobia a volar a un avión simulado con un casco.", "realidad-virtual-en-psicoterapia", ["psicologia-del-turismo-y-los-viajes", "neuroergonomia"]),
    ("Un grupo pinta para elaborar lo que no puede poner en palabras.", "arteterapia", ["neuroestetica", "psicologia-de-la-creatividad"]),
    ("Se estudia por qué los adolescentes rinden peor en la escuela a primera hora.", "cronobiologia", ["psicologia-educacional", "psicoendocrinologia"]),
    ("Gemelos criados en hogares distintos se parecen en algunos rasgos y en otros no.", "genetica-conductual-y-epigenetica", ["psicologia-evolucionista", "psicologia-de-la-familia"]),
    ("Una campaña cambia el cartel de un hotel y más gente reutiliza las toallas.", "psicologia-de-la-conservacion", ["psicologia-del-consumo-y-la-publicidad", "psicologia-ambiental"]),
    ("Tras una inundación, un equipo ofrece escucha, información y ayuda práctica sin forzar a nadie a contar lo vivido.", "psicologia-de-emergencias-y-desastres", ["psicologia-comunitaria", "psicologia-militar"]),
    ("Un mensaje urgente del «banco» te pide confirmar la clave ya mismo.", "psicologia-de-la-ciberseguridad", ["psicologia-ux-e-interaccion-humano-computadora", "ciberpsicologia"]),
    ("Seis personas viven 520 días encerradas simulando un viaje a Marte.", "psicologia-de-ambientes-extremos", ["psicologia-del-sueno", "neuroergonomia"]),
    ("Un niño internado prepara su cirugía jugando con muñecos y un estetoscopio.", "psicologia-hospitalaria-y-pediatrica", ["psicologia-del-juego", "psicologia-odontologica"]),
    ("Se investiga si leer ficción ayuda a entender lo que sienten los demás.", "literatura-y-psicologia", ["biblioterapia", "psicolinguistica"]),
]


def _dc_juego():
    idx = {c["id"]: c for c in DISC["campos"]}
    preg = []
    for txt, ok, otros in DC_JUEGO:
        otros = [o.replace("psicologia-comunitaria", "maritza-montero-y-la-psicologia-comunitaria") for o in otros]
        if ok not in idx or not _dc_existe(idx[ok]["articulo"]) or any(o not in idx for o in otros):
            continue
        preg.append({"t": txt, "ok": idx[ok]["nombre"], "url": f'/recursos/{idx[ok]["articulo"]}/', "op": [idx[ok]["nombre"]] + [idx[o]["nombre"] for o in otros], "d": idx[ok]["desc"]})
    return preg


DC_FAQ = [
    {"pregunta": "¿Qué es la psicología interdisciplinaria?", "respuesta": ["Es el trabajo de la psicología junto con otras disciplinas para estudiar un mismo problema desde varios ángulos. De esos cruces nacen campos propios, como la psiconeuroinmunología (psicología, neurología e inmunología) o la neuroarquitectura (neurociencia y diseño)."]},
    {"pregunta": "¿Todos estos campos tienen la misma solidez científica?", "respuesta": ["No. Algunos tienen décadas de investigación y formación específica, como la psicooncología o la psicología del trabajo. Otros son emergentes, con resultados prometedores pero todavía limitados, y otros combinan investigación con arte, filosofía o activismo. Por eso cada campo lleva un sello: consolidado, emergente o en debate."]},
    {"pregunta": "¿Puedo consultar a un psicólogo por un problema que también es médico?", "respuesta": ["Sí, y muchas veces es lo indicado: el dolor crónico, el colon irritable, el insomnio, una enfermedad oncológica o cardíaca se abordan mejor con un equipo que incluya atención psicológica. La psicología no reemplaza el tratamiento médico: lo complementa."]},
    {"pregunta": "¿Cómo se forma alguien en uno de estos campos?", "respuesta": ["En general, después de la carrera de grado en Psicología, con posgrados, especializaciones o residencias en el área (por ejemplo, psicooncología, psicología del deporte o neuropsicología) y trabajo en equipos interdisciplinarios. Algunos campos emergentes todavía no tienen formación formal propia."]},
]


def pagina_disciplinas():
    areas = {a["id"]: a for a in DISC["areas"]}
    chips_a = '<button type="button" data-dc-area="" aria-pressed="true">Todas</button>' + "".join(
        f'<button type="button" data-dc-area="{a["id"]}" aria-pressed="false">{esc(a["nombre"])}</button>' for a in DISC["areas"])
    buscar = ('<label class="rf-buscar dc-buscar"><span class="visualmente-oculto">Buscar un campo</span>'
              '<input type="search" placeholder="Buscar: sueño, música, ciudad, inteligencia artificial…" data-dc-q></label>')
    chips_e = '<button type="button" data-dc-estado="" aria-pressed="true">Todos</button>' + "".join(
        f'<button type="button" data-dc-estado="{k}" aria-pressed="false">{v[0]}</button>' for k, v in DC_ESTADO.items())
    grupos = ""
    for a in DISC["areas"]:
        cs = [c for c in DISC["campos"] if c["area"] == a["id"]]
        cs.sort(key=lambda c: (not _dc_existe(c["articulo"]), c["nombre"].lower()))
        grupos += (f'<section class="dc-grupo" id="{a["id"]}" data-dc-grupo="{a["id"]}" style="--c:{a["color"]}"><h2>{esc(a["nombre"])}</h2><p class="dc-grupo__desc">{esc(a["desc"])}</p>'
                   f'<div class="dc-grilla">{"".join(_dc_tarjeta(c, a) for c in cs)}</div></section>')
    leyenda = "".join(f'<li><span class="dc-estado dc-estado--{k}">{v[0]}</span> {esc(v[1])}</li>' for k, v in DC_ESTADO.items())
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor contenedor--texto"><div class="prosa">
<p>La psicología nunca estuvo sola. Nació entre la filosofía y la fisiología, y hoy trabaja codo a codo con la medicina, la arquitectura, la gastronomía, la informática, la economía, el arte o la ecología. De esos cruces salen campos con nombres a veces raros, como psicogastroenterología o neuroestética, que estudian algo muy concreto: cómo la mente se enlaza con el cuerpo, con los lugares que habitamos, con lo que comemos, con las máquinas y con los demás.</p>
<p>No todos tienen la misma solidez. Por eso cada campo lleva un sello:</p>
<ul class="dc-leyenda">{leyenda}</ul>
<p>En el mapa, cada punto es un campo: los llenos ya tienen artículo y los huecos están en preparación. Tocá un área o usá los filtros para recorrerlos.</p>
<p>Si preferís un recorrido guiado, empezá por la ruta <a href="/rutas/mente-y-cuerpo/">Mente y cuerpo</a>: siete pasos por la salud, la biología y la alimentación.</p>
</div></div></section>
<section class="seccion" style="padding-top:0"><div class="contenedor"><div class="dc" data-dc>
<div class="dc-lienzo">{dc_svg()}</div>
<div class="cult-filtros dc-filtros">{buscar}<div role="group" aria-label="Área">{chips_a}</div><div role="group" aria-label="Solidez del campo">{chips_e}</div>
<p class="cult-cuenta" aria-live="polite" data-dc-cuenta>{len(DISC["campos"])} campos</p></div>
{grupos}
<p class="dc-vacio" data-dc-vacio hidden>No encontré campos con esa búsqueda. Probá con otra palabra o <a href="/recursos/">buscá en todos los artículos</a>.</p>
</div></div></section>
<section class="seccion seccion--suave" id="juego"><div class="contenedor contenedor--texto">
<h2>Juego: ¿qué cruce es?</h2>
<p>Te cuento una situación real o un hallazgo de investigación. Elegí qué campo lo estudia.</p>
<div class="dc-juego" data-dc-juego><p class="dc-juego__cuenta" data-dc-j-cuenta aria-live="polite"></p><p class="dc-juego__t" data-dc-j-t></p><div class="dc-juego__op" data-dc-j-op role="group" aria-label="Opciones"></div><p class="dc-juego__res" data-dc-j-res aria-live="polite"></p>
<p><button type="button" class="boton boton--secundario" data-dc-j-sig hidden>Siguiente</button></p>
<script type="application/json" data-dc-j-datos>{json.dumps(_dc_juego(), ensure_ascii=False)}</script><noscript><p>El juego necesita JavaScript.</p></noscript></div>
</div></section>
<section class="seccion"><div class="contenedor contenedor--texto">{faq_html(DC_FAQ, "Preguntas frecuentes")}</div></section>'''


def bloque_disciplina(slug_art):
    """Recuadro «Este campo es parte de…» con anterior y siguiente dentro del área."""
    if not DISC:
        return ""
    c = next((x for x in DISC["campos"] if x["articulo"] == slug_art), None)
    if not c:
        return ""
    area = next(a for a in DISC["areas"] if a["id"] == c["area"])
    orden = [x for x in DISC["campos"] if x["area"] == c["area"] and _dc_existe(x["articulo"])]
    i = orden.index(c)
    enl = lambda j, txt: (f'<a class="serie-nav__{txt}" href="/recursos/{orden[j]["articulo"]}/"><small>{"← Anterior" if txt == "ant" else "Siguiente →"}</small>{esc(orden[j]["nombre"])}</a>')
    return (f'<nav class="serie-nav dc-nav" aria-label="La psicología y otras disciplinas" style="--c:{area["color"]}">'
            f'<p class="serie-nav__titulo"><a href="{DC_RUTA}">La psicología y otras disciplinas</a> · <a href="{DC_RUTA}#{area["id"]}">{esc(area["nombre"])}</a> · {i + 1} de {len(orden)}'
            f' <span class="dc-estado dc-estado--{c["estado"]}" title="{esc(DC_ESTADO[c["estado"]][1])}">{DC_ESTADO[c["estado"]][0]}</span></p>'
            f'<div class="serie-nav__fila">{enl(i - 1, "ant") if i > 0 else "<span></span>"}{enl(i + 1, "sig") if i < len(orden) - 1 else ""}</div>'
            + (('<p class="dc-nav__cruces">Se cruza con: ' + " · ".join(f'<a href="/recursos/{x["articulo"]}/">{esc(x["nombre"])}</a>' for x in _dc_cruces(c["id"])) + '</p>') if _dc_cruces(c["id"]) else "")
            + '</nav>')


# --------------------------------------------------------------------------- Atlas de las emociones (/atlas/emociones/)
EM_RUTA = "/atlas/emociones/"
EM_DIR = CONTENIDO / "emociones"
EM = json.loads((EM_DIR / "emociones.json").read_text(encoding="utf-8")) if (EM_DIR / "emociones.json").exists() else None
EM_PAL = json.loads((EM_DIR / "palabras.json").read_text(encoding="utf-8")) if (EM_DIR / "palabras.json").exists() else []
EM_ZONAS = {"cabeza": "Cabeza", "cara": "Cara", "garganta": "Garganta", "pecho": "Pecho", "estomago": "Estómago", "brazos": "Brazos", "manos": "Manos", "piernas": "Piernas"}
EM_SITU = {"perdida": "Una pérdida", "amenaza": "Un peligro o amenaza", "logro": "Un logro", "injusticia": "Una injusticia", "rechazo": "Un rechazo",
           "cercania": "Cercanía con alguien", "novedad": "Algo nuevo o inesperado", "error-propio": "Un error propio", "contaminacion": "Algo desagradable o repulsivo",
           "incertidumbre": "Incertidumbre"}


def em_cuerpo_svg(zonas=(), color="#E08E4F", interactivo=False):
    """Silueta simple con zonas. «todo» ilumina todas."""
    if "todo" in zonas:
        zonas = tuple(EM_ZONAS)
    Z = {"cabeza": '<ellipse cx="100" cy="40" rx="30" ry="33"/>', "cara": '<ellipse cx="100" cy="52" rx="17" ry="19"/>',
         "garganta": '<rect x="88" y="78" width="24" height="24" rx="6"/>', "pecho": '<path d="M62,104 Q100,96 138,104 L134,178 L66,178Z"/>',
         "estomago": '<path d="M66,180 L134,180 L130,246 Q100,254 70,246Z"/>',
         "brazos": '<path d="M60,106 L46,110 L28,228 L42,232 L64,140Z M140,106 L154,110 L172,228 L158,232 L136,140Z"/>',
         "manos": '<ellipse cx="34" cy="246" rx="11" ry="15"/><ellipse cx="166" cy="246" rx="11" ry="15"/>',
         "piernas": '<path d="M72,250 L98,252 L96,388 L74,388Z M128,250 L102,252 L104,388 L126,388Z"/>'}
    partes = ""
    for z, d in Z.items():
        on = z in zonas
        attrs = f' data-zona="{z}" tabindex="0" role="button" aria-pressed="false" aria-label="{EM_ZONAS[z]}"' if interactivo else ""
        partes += f'<g class="em-zona{" on" if on else ""}"{attrs} style="--c:{color}"><title>{EM_ZONAS[z]}</title>{d}</g>'
    return f'<svg class="em-cuerpo" viewBox="0 0 200 400" role="{"group" if interactivo else "img"}" aria-label="Silueta del cuerpo{" con zonas resaltadas" if zonas and not interactivo else ""}">{partes}</svg>'


def em_rueda_svg():
    import math
    fams = EM["familias"]
    por = {f["id"]: [e for e in EM["emociones"] if e["familia"] == f["id"]] for f in fams}
    total = sum(len(v) for v in por.values())
    a0, out_f, out_e = -math.pi / 2, "", ""
    def arco(r1, r2, t1, t2):
        lg = 1 if t2 - t1 > math.pi else 0
        p = lambda r, t: f"{r * math.cos(t):.1f},{r * math.sin(t):.1f}"
        return f"M{p(r1, t1)} L{p(r2, t1)} A{r2},{r2} 0 {lg} 1 {p(r2, t2)} L{p(r1, t2)} A{r1},{r1} 0 {lg} 0 {p(r1, t1)}Z"
    for f in fams:
        es = por[f["id"]]
        span = 2 * math.pi * len(es) / total
        t1, t2 = a0, a0 + span
        tm = (t1 + t2) / 2
        rot = math.degrees(tm) + (180 if math.cos(tm) < 0 else 0)
        out_f += (f'<g class="em-fam" style="--c:{f["color"]}"><path d="{arco(46, 118, t1 + .004, t2 - .004)}"/>'
                  f'<text transform="translate({100 * 0 + 82 * math.cos(tm):.1f},{82 * math.sin(tm):.1f}) rotate({rot:.1f})">{esc(f["nombre"])}</text></g>')
        paso = span / len(es)
        for i, e in enumerate(es):
            u1, u2 = t1 + i * paso, t1 + (i + 1) * paso
            um = (u1 + u2) / 2
            rot2 = math.degrees(um) + (180 if math.cos(um) < 0 else 0)
            anchor = "start" if math.cos(um) >= 0 else "end"
            out_e += (f'<a class="em-emo" href="{EM_RUTA}{e["id"]}/" data-em="{e["id"]}" style="--c:{f["color"]}" aria-label="{esc(e["nombre"])}">'
                      f'<path d="{arco(122, 222 - (3 - e.get("intensidad", 2)) * 10, u1 + .003, u2 - .003)}"/>'
                      f'<text transform="translate({126 * math.cos(um):.1f},{126 * math.sin(um):.1f}) rotate({rot2:.1f})" text-anchor="{anchor}">{esc(e["nombre"])}</text></a>')
        a0 = t2
    return (f'<svg class="em-rueda" viewBox="-235 -235 470 470" role="group" aria-label="Rueda de las emociones">{out_f}{out_e}'
            f'<circle r="42" class="em-centro"/><text class="em-centro-t" y="-2">¿Qué</text><text class="em-centro-t" y="12">sentís?</text></svg>')


def _em_enlaces_cerebro(ids):
    out = []
    for i in ids:
        if i.startswith("f:") and CZ:
            f = next((x for x in CZ["fen"] if x["id"] == i[2:]), None)
            if f:
                out.append(f'<a href="{CZ_RUTA}fenomenos/{f["id"]}/">{esc(f["titulo"])}</a>')
        elif CZ and i in CZ["E"]:
            out.append(f'<a href="{CZ_RUTA}{i}/">{esc(CZ["E"][i]["nombre"])}</a>')
    return " · ".join(out)


def em_datos_json():
    fam = {f["id"]: f for f in EM["familias"]}
    E = {e["id"]: {"n": e["nombre"], "f": fam[e["familia"]]["nombre"], "c": fam[e["familia"]]["color"], "d": e["definicion"], "fn": e["funcion"],
                   "z": e["cuerpo"], "s": e["sensaciones"], "si": e["situaciones"], "r": e["regular"]} for e in EM["emociones"]}
    return json.dumps(E, ensure_ascii=False, separators=(",", ":"))


def em_pagina_principal():
    fams = EM["familias"]
    lista = ""
    for f in fams:
        es = [e for e in EM["emociones"] if e["familia"] == f["id"]]
        lista += (f'<div class="em-familia" style="--c:{f["color"]}"><h3>{esc(f["nombre"])}</h3><p>{esc(f["desc"])}</p><ul>'
                  + "".join(f'<li><a href="{EM_RUTA}{e["id"]}/">{esc(e["nombre"])}</a></li>' for e in es) + "</ul></div>")
    zonas_btn = "".join(f'<button type="button" data-q-zona="{k}" aria-pressed="false">{v}</button>' for k, v in EM_ZONAS.items())
    situ_btn = "".join(f'<button type="button" data-q-situ="{k}" aria-pressed="false">{v}</button>' for k, v in EM_SITU.items())
    pal = "".join(f'<li class="em-palabra"><p class="em-palabra__p">{esc(p["palabra"])}</p><p class="em-palabra__i">{esc(p["idioma"])} · {esc(p["pais_region"])}</p>'
                  f'<p>{esc(p["significado"])}</p>'
                  + (f'<p class="em-palabra__e">Cercana a: <a href="{EM_RUTA}{p["emocion"]}/">{esc(next((e["nombre"] for e in EM["emociones"] if e["id"] == p["emocion"]), p["emocion"]))}</a></p>' if p.get("emocion") else "")
                  + (f'<p class="em-palabra__e"><a href="{p["enlace"]}">Saber más</a></p>' if p.get("enlace") else "") + "</li>" for p in EM_PAL)
    refs = "".join(f"<li>{inline_md(v)}</li>" for v in EM["refs"].values())
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor">
<div class="em" data-em-atlas data-src="{EM_RUTA}datos.json">
  <div class="em-rueda-caja">{em_rueda_svg()}</div>
  <aside class="em-panel" aria-live="polite" data-em-panel>
    <div class="em-panel__txt" data-em-txt><p class="antetitulo">Rueda de las emociones</p><h2>Pasá por una emoción</h2>
    <p>La rueda agrupa {len(EM["emociones"])} emociones en {len(fams)} familias. Cuanto más afuera llega el sector, más intensa suele ser la emoción. A la derecha se ilumina dónde suele sentirse en el cuerpo.</p></div>
    <div class="em-panel__cuerpo" data-em-cuerpo>{em_cuerpo_svg()}</div>
  </aside>
</div>
<p class="cz-aviso">La rueda es un mapa didáctico, no una clasificación científica cerrada: hay distintos modelos de las emociones y siguen en debate. Las zonas del cuerpo resumen reportes promedio de investigaciones como la de Nummenmaa y colegas (2014); cada persona las vive a su manera.</p>
</div></section>
<section class="seccion seccion--suave" id="que-siento"><div class="contenedor"><h2>¿Qué estoy <em>sintiendo</em>?</h2>
<p>A veces la emoción llega primero como sensación. Marcá dónde la sentís y qué tipo de situación estás viviendo: te sugiero emociones posibles para que pruebes cuál se parece más a lo tuyo.</p>
<div class="em-q" data-em-q>
  <div class="em-q__cuerpo">{em_cuerpo_svg(interactivo=True)}<div class="em-q__chips" role="group" aria-label="Zonas del cuerpo">{zonas_btn}</div></div>
  <div class="em-q__situ"><h3>¿Qué está pasando?</h3><div class="em-q__chips" role="group" aria-label="Tipo de situación">{situ_btn}</div>
  <div class="em-q__res" aria-live="polite" data-q-res><p>Elegí al menos una zona o una situación.</p></div></div>
</div>
<p class="cz-aviso">Es una herramienta para ponerle palabras a lo que sentís, no un diagnóstico. Si lo que sentís es muy intenso o no se va, hablalo con alguien de confianza o con un profesional.</p>
</div></section>
<section class="seccion" id="familias"><div class="contenedor"><h2>Todas las <em>emociones</em></h2><div class="em-familias">{lista}</div></div></section>
<section class="seccion seccion--suave" id="palabras"><div class="contenedor"><h2>Palabras del <em>mundo</em></h2>
<p>Cada lengua recorta las emociones a su manera. Estas palabras nombran experiencias que en castellano necesitan una frase entera.</p><ul class="em-palabras">{pal}</ul></div></section>
<section class="seccion"><div class="contenedor contenedor--texto"><h2>Para seguir</h2>
<p>Las emociones también tienen su lado en el cerebro: mirá el fenómeno <a href="/atlas/cerebro-y-mente/fenomenos/emociones/">las emociones en el Atlas del cerebro</a>, practicá con la <a href="/laboratorio-rueda-de-las-emociones/">rueda de las emociones</a> o el <a href="/laboratorio-de-emociones/">laboratorio de emociones</a>, y leé sobre <a href="/recursos/interocepcion/">interocepción</a>.</p>
<h2>Referencias</h2><ol class="cz-refs">{refs}</ol></div></section>'''


def em_ficha(e):
    fam = next(f for f in EM["familias"] if f["id"] == e["familia"])
    lis = lambda xs: "".join(f"<li>{inline_md(x)}</li>" for x in xs)
    vecinas = " · ".join(f'<a href="{EM_RUTA}{v}/">{esc(x["nombre"])}</a>' for v in e.get("vecinas", []) for x in EM["emociones"] if x["id"] == v)
    arts = _cz_articulos(e.get("articulos", []))
    labs = "".join(f'<li><a href="{u}">{esc(next((l["titulo"] for l in LABORATORIOS if l["ruta"] == u), u))}</a></li>' for u in e.get("labs", []))
    obras = [o for o in CULTURA if o["id"] in e.get("cultura", [])]
    cult = (f'<aside class="cult-caja"><p class="cult-caja__t">Para verlo en la cultura</p><div class="cult-lista">{"".join(cult_tarjeta(o) for o in obras[:4])}</div></aside>') if obras else ""
    pals = [p for p in EM_PAL if p.get("emocion") == e["id"]]
    pal = ("<h2>En otras lenguas</h2><ul>" + "".join(f'<li><strong>{esc(p["palabra"])}</strong> ({esc(p["idioma"])}): {esc(p["significado"])}</li>' for p in pals) + "</ul>") if pals else ""
    cer = _em_enlaces_cerebro(e.get("cerebro", []))
    refs = "".join(f"<li>{inline_md(EM['refs'][r])}</li>" for r in e.get("refs", []) if r in EM["refs"])
    return f'''<section class="seccion" style="padding-top:0"><div class="contenedor"><div class="cz-ficha">
<div class="cz-ficha__fig"><figure class="cz-mini em-mini">{em_cuerpo_svg(tuple(e["cuerpo"]), fam["color"])}<figcaption>Dónde suele sentirse (reportes promedio)</figcaption></figure></div>
<div class="cz-ficha__txt prosa">
<p class="cz-imprimir"><button type="button" class="boton boton--secundario" data-imprimir>Imprimir o guardar en PDF</button></p>
<p><strong>Qué es.</strong> {inline_md(e["definicion"])}</p>
<p><strong>Para qué sirve.</strong> {inline_md(e["funcion"])}</p>
<h2>Cuándo ayuda y cuándo complica</h2><p><strong>Ayuda</strong> {inline_md(e["ayuda"][0].lower() + e["ayuda"][1:])}</p><p><strong>Complica</strong> {inline_md(e["complica"][0].lower() + e["complica"][1:])}</p>
<h2>Cómo suele sentirse</h2><ul>{lis(e["sensaciones"])}</ul>
<h2>Cómo acompañarla</h2><ul>{lis(e["regular"])}</ul>
{f'<p><strong>Emociones vecinas:</strong> {vecinas}</p>' if vecinas else ""}
{f'<p><strong>En el cerebro:</strong> {cer}</p>' if cer else ""}
{pal}
{f'<h2>Para practicar</h2><ul>{labs}</ul>' if labs else ""}
{f'<h2>Para leer</h2><ul>{arts}</ul>' if arts else ""}
{cult}
<p class="cz-aviso">Ninguna emoción es buena o mala en sí misma: todas tienen una función. Si una emoción te desborda seguido o dura mucho tiempo, vale la pena hablarlo con un profesional.</p>
{f'<h2>Referencias</h2><ol class="cz-refs">{refs}</ol>' if refs else ""}
<p><a class="enlace-flecha" href="{EM_RUTA}">Volver a la rueda de las emociones {{{{icono_flecha}}}}</a></p>
</div></div></div></section>'''


def em_construir(mapa, nombres):
    if not EM:
        return
    ruta = EM_RUTA
    meta = {"titulo": "Atlas de las emociones: rueda, cuerpo y palabras del mundo",
            "descripcion": "Más de 80 emociones en una rueda interactiva: qué son, para qué sirven, dónde se sienten en el cuerpo, cómo acompañarlas y palabras de otras culturas.",
            "migas": [("Atlas de las emociones", ruta)], "tipo_pagina": "CollectionPage", "antetitulo": "Atlas", "scripts": ["emociones.js"],
            "h1": "Atlas de las <em>emociones</em>", "bajada": "Ponerle nombre a lo que sentís ya es empezar a entenderlo. Explorá las emociones por familia, por el cuerpo o por lo que estás viviendo."}
    escribir(ruta, pagina(meta, reemplazos(portada(meta) + em_pagina_principal(), ruta), ruta))
    (SALIDA / ruta.strip("/") / "datos.json").write_text(em_datos_json(), encoding="utf-8")
    mapa.append((ruta, 0.8, "monthly"))
    nombres[ruta] = "Atlas de las emociones"
    fam = {f["id"]: f for f in EM["familias"]}
    for e in EM["emociones"]:
        r = f'{ruta}{e["id"]}/'
        meta = {"titulo": _cz_titulo(e["nombre"], ["{n}: qué es, para qué sirve y cómo acompañarla", "{n}: qué es y cómo se siente", "{n}: la emoción explicada", "{n} en el atlas de las emociones"]),
                "descripcion": _cz_desc(e["definicion"] + " " + e["funcion"]), "migas": [("Atlas de las emociones", ruta), (e["nombre"], r)],
                "tipo_pagina": "WebPage", "antetitulo": "Emoción · " + fam[e["familia"]]["nombre"], "h1": esc(e["nombre"]), "bajada": esc(e["definicion"]),
                "schema_extra": [{"@type": "DefinedTerm", "name": e["nombre"], "description": e["definicion"], "url": f"{URL}{r}", "inDefinedTermSet": f"{URL}{ruta}"}]}
        escribir(r, pagina(meta, reemplazos(portada(meta) + em_ficha(e), r), r))
        mapa.append((r, 0.5, "yearly"))
        nombres[r] = e["nombre"]


def cz_de_articulo(slug_art):
    """Estructuras y fenómenos del atlas que citan a un artículo (relación inversa)."""
    if not CZ:
        return [], []
    es = [e for e in CZ["est"] if slug_art in e.get("articulos", [])]
    fs = [f for f in CZ["fen"] if slug_art in f.get("articulos", [])]
    return es, fs
for _l in LABORATORIOS:
    _l["territorios"] = territorios_lab(_l)


def relacionados(a):
    otros = [x for x in ARTICULOS if x is not a and (x["publicado"] or BORRADORES)]
    otros.sort(key=lambda x: (x["categoria"] != a["categoria"], int(x.get("orden", 99))))
    if not otros:
        return ""
    items = "".join(f'<li><a href="{x["ruta"]}"><span>{esc(x["categoria"])}</span>{esc(x["titulo"])}</a></li>' for x in otros[:3])
    return f'<nav class="relacionados" aria-label="Artículos relacionados"><h2>Seguí leyendo</h2><ul>{items}</ul></nav>'


# Puente artículo → consulta: (patrón sobre slug, título y palabras clave, ruta, tema en minúscula).
# El primero que coincide gana; un campo «motivo: /ruta/» en el frontmatter lo fuerza («motivo: no» lo apaga).
CONSULTA_REGLAS = [
    (r"adolescen", "/psicologo-para-adolescentes/", "la terapia con adolescentes"),
    (r"vejez|jubila|envejec|adultos? mayores|tercera edad", "/terapia-para-adultos-mayores/", "la terapia con adultos mayores"),
    (r"exterior|migra|expatri|vivir afuera", "/terapia-online-por-pais/", "la terapia online desde otros países"),
    (r"separaci|divorci|separarse|ruptura", "/separaciones-complicadas/", "las separaciones"),
    (r"duelo|pérdida|perdida|psicotanatolog|morir|la muerte", "/duelo-y-perdidas/", "el duelo y las pérdidas"),
    (r"trauma|polivagal|disocia|ventana de tolerancia|somatic|el cuerpo lleva", "/trauma/", "el trauma"),
    (r"pánico|panico|ansiedad|fobia|miedo|hipocondr|preocupaci|obsesi|compulsi", "/ansiedad-y-ataques-de-panico/", "la ansiedad y los ataques de pánico"),
    (r"depresi|tristeza|ánimo|activación conductual|anhedon", "/depresion/", "la depresión"),
    (r"estrés|estres|burnout|agotamiento|insomnio|descanso|cansancio", "/estres-y-agotamiento/", "el estrés y el agotamiento"),
    (r"autoestima|vergüenza|verguenza|perfeccion|autoexigencia|autocompasi|autocrítica|narcis|mejor versión", "/autoestima/", "la autoestima"),
    (r"pareja|vínculo|vinculo|apego|amor|celos|dependencia emocional|violencia|familia|crianza|soledad|asertiv", "/dificultades-vinculares/", "los vínculos"),
    (r"crisis|mitad de la vida|transici|cambio de etapa|decisi|vocaci|ikigai|sentido de la vida|propósito", "/crisis-vitales/", "las crisis vitales y los cambios de etapa"),
]
CONSULTA_GENERAL = ("/psicoterapia-para-adultos/", "la psicoterapia con adultos")
# Asignaciones fijas donde el nombre no alcanza (None = sin bloque: temas que requieren otra derivación).
CONSULTA_FIJA = {
    "prevencion-del-suicidio": None, "primer-episodio-psicotico": None, "autolesiones": None,
    "trastornos-de-la-conducta-alimentaria": None, "mapa-de-la-psicologia-positiva": None,
    "como-saber-si-necesito-terapia": "/primera-consulta/", "terapia-con-psicodelicos": None,
    "insomnio": "/estres-y-agotamiento/", "pesadillas": "/trauma/", "dependencia-emocional": "/dificultades-vinculares/",
    "patrones-que-se-repiten-en-los-vinculos": "/dificultades-vinculares/", "la-culpa": "/autoestima/",
    "fauna-y-observacion": "/estres-y-agotamiento/", "flora-y-salud-mental": "/estres-y-agotamiento/",
    "cuidar-a-un-familiar": "/terapia-para-adultos-mayores/", "pantallas-y-redes-sociales": "/psicologo-para-adolescentes/", "la-resiliencia": "/duelo-y-perdidas/", "sindrome-del-impostor": "/autoestima/", "la-envidia": "/autoestima/", "nido-vacio": "/crisis-vitales/", "menopausia-y-salud-emocional": "/crisis-vitales/", "trastorno-obsesivo-compulsivo": "/ansiedad-y-ataques-de-panico/", "psicologo-o-psiquiatra": "/primera-consulta/", "como-elegir-psicologo": "/primera-consulta/", "cuanto-dura-una-terapia": "/primera-consulta/", "terapia-de-pareja": "/dificultades-vinculares/", "violencia-en-la-pareja": None, "apego-ansioso-y-evitativo": "/dificultades-vinculares/", "dolor-cronico-y-psicologia": "/estres-y-agotamiento/", "terapia-morita": "/ansiedad-y-ataques-de-panico/", "kaizen": "/crisis-vitales/", "wabi-sabi-y-kintsugi": "/autoestima/", "amae": "/dificultades-vinculares/", "shinrin-yoku": "/estres-y-agotamiento/", "naikan": "/psicoterapia-para-adultos/", "hikikomori": "/psicologo-para-adolescentes/", "taoismo-y-psicologia": "/ansiedad-y-ataques-de-panico/", "psicoterapia-taoista-cognitiva": "/ansiedad-y-ataques-de-panico/", "neurastenia-y-somatizacion": "/depresion/", "qigong-y-tai-chi": "/estres-y-agotamiento/", "confucio-y-la-psicologia": "/dificultades-vinculares/", "mianzi-y-guanxi": "/autoestima/", "chan-el-budismo-chino": "/psicoterapia-para-adultos/", "mapa-de-la-psicologia-china": "/psicoterapia-para-adultos/", "zhuangzi": None, "mencio-y-xunzi": None, "wang-yangming": None, "oriente-y-occidente-psicologia-cultural": "/psicoterapia-para-adultos/", "la-psicologia-en-china": None, "acupuntura-y-salud-mental": "/depresion/", "teoria-de-la-actividad": "/psicoterapia-para-adultos/", "bajtin-y-el-dialogo": "/psicoterapia-para-adultos/", "mapa-de-la-psicologia-coreana": "/psicoterapia-para-adultos/", "han-y-hwa-byung": "/depresion/", "jeong": "/dificultades-vinculares/", "nunchi": "/ansiedad-y-ataques-de-panico/", "seon-el-budismo-coreano": "/psicoterapia-para-adultos/", "salud-mental-en-corea": None, "confucianismo-coreano": "/dificultades-vinculares/", "musok-chamanismo-y-duelo": "/duelo-y-perdidas/", "presion-academica-en-corea": "/psicologo-para-adolescentes/", "cultura-de-la-imagen-en-corea": "/autoestima/", "psicoterapia-en-corea-hoy": "/primera-consulta/", "mapa-de-la-psicologia-india": "/psicoterapia-para-adultos/", "yoga-como-psicologia": "/ansiedad-y-ataques-de-panico/", "ayurveda-y-salud-mental": None, "sudhir-kakar": None, "dhat-y-sindromes-culturales-de-la-india": "/ansiedad-y-ataques-de-panico/", "ignacio-martin-baro": None, "paulo-freire-y-la-psicologia": None, "maritza-montero-y-la-psicologia-comunitaria": None, "mapa-de-la-psicologia-japonesa": "/psicoterapia-para-adultos/", "acoso-escolar-y-laboral": "/trauma/",
    "apuestas-online": "/psicoterapia-para-adultos/", "trastorno-bipolar": "/depresion/",
}
CONSULTA_CATEGORIAS = {"Salud mental", "Ansiedad y emociones", "Vínculos y relaciones", "Desarrollo personal",
                       "Psicología contemporánea", "Meditación y respiración", "Psicología básica"}


def destino_consulta(a):
    forzado = (a.get("motivo") or "").strip()
    if forzado.lower() == "no":
        return None
    if forzado:
        return next(((r, t) for _, r, t in CONSULTA_REGLAS if r == forzado), (forzado, "este tema"))
    if a["categoria"] == "Jung y psicología analítica":
        return ("/terapia-junguiana/", "la terapia junguiana")
    if a["categoria"] not in CONSULTA_CATEGORIAS:
        return None
    s = a["archivo"][:-3]
    if s in CONSULTA_FIJA:
        r = CONSULTA_FIJA[s]
        return None if r is None else next(((x, t) for _, x, t in CONSULTA_REGLAS if x == r), (r, CONSULTA_GENERAL[1]))
    clave = (s.replace("-", " ") + " " + a["titulo"]).lower()
    return next(((r, t) for patron, r, t in CONSULTA_REGLAS if re.search(patron, clave)), CONSULTA_GENERAL)


def bloque_consulta(a):
    d = destino_consulta(a)
    if not d:
        return ""
    ruta, tema = d
    return (f'<div class="destacado destacado--consulta"><p><strong>Si esto es parte de lo que estás atravesando:</strong> '
            f'te cuento <a href="{ruta}">cómo trabajo {esc(tema)} en consulta</a>, presencial en Alta Gracia u online, '
            f'y <a href="/primera-consulta/">qué esperar de una primera entrevista</a>.</p></div>')


def render_articulo(a):
    migas = [("Recursos", "/recursos/"), (a["categoria"], ruta_categoria(a["categoria"])), (a["titulo"], a["ruta"])]
    md_sin_faq, faq_items = extraer_faq(a["md"])
    html_md = ilus_internas(markdown(md_sin_faq))
    corte = html_md.find('<h2 id="para-seguir-leyendo">')
    cuerpo_md = enlazar_glosario(html_md) if corte < 0 else enlazar_glosario(html_md[:corte]) + html_md[corte:]
    caja_mapa = bloque_mapa(a["archivo"][:-3])
    if caja_mapa:
        i_corte = cuerpo_md.find('<h2 id="para-seguir-leyendo">')
        cuerpo_md = cuerpo_md + caja_mapa if i_corte < 0 else cuerpo_md[:i_corte] + caja_mapa + cuerpo_md[i_corte:]
    caja_labs = bloque_labs_articulo(a["archivo"][:-3], cuerpo_md)
    if caja_labs:
        i_corte = cuerpo_md.find('<h2 id="para-seguir-leyendo">')
        cuerpo_md = cuerpo_md + caja_labs if i_corte < 0 else cuerpo_md[:i_corte] + caja_labs + cuerpo_md[i_corte:]
    caja_ubicar = bloque_ubicar_articulo(a["archivo"][:-3]) + bloque_cultura(a["ruta"])
    if caja_ubicar:
        i_corte = cuerpo_md.find('<h2 id="para-seguir-leyendo">')
        cuerpo_md = cuerpo_md + caja_ubicar if i_corte < 0 else cuerpo_md[:i_corte] + caja_ubicar + cuerpo_md[i_corte:]
    fuentes = ""
    i_f = cuerpo_md.find('<h2 id="para-seguir-leyendo">')
    if i_f >= 0:
        fuentes = cuerpo_md[i_f:].replace('<h2 id="para-seguir-leyendo">Para seguir leyendo</h2>', '<h2 id="para-seguir-leyendo">Fuentes y lecturas</h2>', 1)
        fuentes = f'<section class="fuentes">{fuentes}</section>'
        cuerpo_md = cuerpo_md[:i_f]
    caja_voces = voces_sitio.caja_articulo(sys.modules[__name__], VOCES, a["archivo"][:-3])
    if caja_voces:
        i_corte = cuerpo_md.find('<h2 id="para-seguir-leyendo">')
        cuerpo_md = cuerpo_md + caja_voces if i_corte < 0 else cuerpo_md[:i_corte] + caja_voces + cuerpo_md[i_corte:]
    og = f'og/{a["archivo"][:-3]}.jpg'
    og = og if (RAIZ / "assets/img" / og).exists() else "og-inicio.jpg"
    menciones = [{"@type": "Thing", "name": WIKI[k][0], "sameAs": WIKI[k][1]}
                 for k in [x.strip() for x in a.get("menciona", "").split(",")] if k in WIKI]
    aviso = "" if a["publicado"] else (
        '<p class="articulo__aviso" role="note"><strong>Borrador en revisión.</strong> Este texto todavía no fue revisado ni publicado por el Lic. Bongiorno. '
        'No está indexado en buscadores.</p>')
    cuerpo = f'''<div class="progreso-lectura" aria-hidden="true"><span></span></div>
<article>
<section class="portada portada--ilustrada">
  <div class="contenedor--texto">
    {migas_html(migas)}
    <p class="antetitulo"><a href="{ruta_categoria(a["categoria"])}">{esc(a["categoria"])}</a></p>
    {f'<p class="saber-linea">Tipo de saber: {sello_saber(a)}</p>' if sello_saber(a) else ""}
    <h1 style="view-transition-name: t-{a["archivo"][:-3]}">{esc(a["titulo"])}</h1>
    <p class="bajada">{esc(a["resumen"])}</p>
    <p class="articulo__meta"><span>Lectura de {esc(a.get("lectura", "6"))} minutos</span><span>Publicado en <time datetime="{a.get("revision", a.get("fecha", HOY))}">{esc(a.get("fecha_visible", a.get("fecha", HOY)))}</time></span>{f'<span>Revisado el <time datetime="{a["modificado"]}">{fecha_larga(a["modificado"])}</time></span>' if a["modificado"] > a.get("fecha", HOY) else ""}</p>
    <div class="escuchar" data-escuchar hidden><button type="button" class="boton boton--secundario" data-esc-play>Escuchar este artículo</button><button type="button" class="boton boton--secundario" data-esc-stop hidden>Detener</button><span class="escuchar__estado" aria-live="polite" data-esc-estado></span></div>
  </div>
  <div class="contenedor portada__ilus">{portada_ilus(a)}</div>
</section>
<div class="contenedor--texto prosa prosa--articulo" style="padding-bottom:var(--sec)">
  {aviso}
  {respuesta_breve(a.get("respuesta"))}
  {bloque_ruta_de(a["ruta"])}
  {bloque_disparador(a["archivo"][:-3], cuerpo_md, plegado=True)}
  {indice_articulo(cuerpo_md)}
  {cuerpo_md}
  {bloque_serie(a["archivo"][:-3])}
  {bloque_experimentos(a["archivo"][:-3])}
  {bloque_disciplina(a["archivo"][:-3])}
  {bloque_disparador_cierre(a["archivo"][:-3])}
  {faq_html(faq_items, "Preguntas frecuentes") if faq_items else ""}
  {bloque_consulta(a)}
  <div class="destacado destacado--aviso"><p>Este artículo tiene fines de divulgación y no reemplaza una consulta profesional. Si estás atravesando una situación de riesgo, comunicate con el 911 o con el Centro de Asistencia al Suicida (135 desde CABA y GBA; 0800-345-1435 desde todo el país).</p></div>
  {bloque_compartir(a["titulo"], a["ruta"])}
  {relacionados(a)}
  {fuentes}
  <div class="autor-caja">{SIMBOLO.replace('class="marca__simbolo"', '')}<p><strong>{esc(NOMBRE_COMPLETO)}</strong><br>Psicólogo clínico integrativo, {esc(C["matricula"])}. Más de 15 años de práctica, con orientación junguiana, base psicoanalítica y perspectiva integrativa. <a href="/sobre-mi/">Conocé más sobre mí</a>.</p></div>
  <div style="margin-top:3rem">{bloque_cta("Si este texto te resonó, <em>podemos conversarlo</em>", ubicacion="articulo")}</div>
</div>
</article>'''
    meta = {
        "titulo": a.get("titulo_seo", a["titulo"]) , "descripcion": a["descripcion"], "migas": migas,
        "noindex": not a["publicado"], "con_consultorio": False, "og": og, "faq_items": faq_items,
        **({"og_alt": f'{a["titulo"]}. {IL.perfil(a["archivo"][:-3])["alt"]}'} if og != "og-inicio.jpg" and IL.perfil(a["archivo"][:-3]) else {}),
        "figuras": "figura-articulo" in cuerpo_md,
        "articulo": {"fecha": a.get("fecha", HOY)}, "modificado": a["modificado"],
        "schema_extra": [{
            "@type": "Article", "@id": f'{URL}{a["ruta"]}#articulo', "headline": a["titulo"], "description": a["descripcion"],
            "inLanguage": C["idioma"], "datePublished": a.get("fecha", HOY), "dateModified": a["modificado"],
            "publisher": {"@id": f"{URL}/#nicolas-bongiorno"},
            "mainEntityOfPage": f'{URL}{a["ruta"]}', "articleSection": a["categoria"],
            "image": f"{URL}/assets/img/{og}", "keywords": a.get("palabras_clave", ""),
            **({"mentions": menciones, "about": menciones[0]} if menciones else {}),
            "isPartOf": {"@id": f'{URL}{ruta_categoria(a["categoria"])}#pagina'},
        }],
    }
    return meta, cuerpo


# --------------------------------------------------------------------------- render de páginas

# --------------------------------------------------------------------------- experimentos famosos
EXP_RUTA = "/experimentos-de-psicologia/"
_exp_f = CONTENIDO / "experimentos.json"
EXP = json.loads(_exp_f.read_text(encoding="utf-8")) if _exp_f.exists() else None


def _exp_art_existe(s):
    return (CONTENIDO / "blog" / f"{s}.md").exists()


def exp_construir(mapa, nombres):
    if not EXP:
        return
    ruta = EXP_RUTA
    cats = EXP["categorias"]
    exps = EXP["experimentos"]
    porcat = {c["id"]: [e for e in exps if e["cat"] == c["id"]] for c in cats}
    for c in cats:
        porcat[c["id"]].sort(key=lambda e: e["anio"])
    nomcat = {c["id"]: c["nombre"] for c in cats}
    n = len(exps)
    # Portada de la sección
    nav = " · ".join(f'<a href="#{c["id"]}">{esc(c["nombre"])}</a>' for c in cats)
    bloques = []
    for c in cats:
        tarj = "".join(f'''<article class="cult-tarjeta">
  <p class="cult-tipo">{esc(e["fecha"])}</p>
  <h3><a href="{ruta}{e["id"]}/">{esc(e["titulo"])}</a></h3>
  <p class="cult-autor">{esc(e["autores"])}</p>
  <p>{esc(e["pregunta"])}</p>
</article>''' for e in porcat[c["id"]])
        bloques.append(f'''<h2 id="{c["id"]}">{esc(c["nombre"])}</h2>
<p>{esc(c["desc"])}</p>
<div class="cult-lista">{tarj}</div>''')
    intro = f'''<section class="seccion"><div class="contenedor">
<div class="contenedor--texto">
<p>La psicología aprendió mucho de lo que somos poniendo a prueba ideas con experimentos. Acá reunimos {n} experimentos famosos, organizados en {len(cats)} áreas. Cada uno explica qué se preguntaron, qué hicieron, qué encontraron, qué nos dice del comportamiento humano y cómo se ve en la vida cotidiana.</p>
<p>Leelos con espíritu crítico. Varios de estos estudios no se pudieron repetir con los mismos resultados (lo que se conoce como <strong>crisis de replicación</strong>), otros se hicieron con muestras pequeñas, y algunos hoy serían inaceptables por razones éticas. En cada ficha hay una sección de <strong>límites, críticas y ética</strong> que conviene no saltear. Para entender por qué algunos resultados no se sostienen, leé <a href="/recursos/la-crisis-de-replicacion-en-psicologia/">la crisis de replicación en psicología</a>.</p>
<p>Para ponerlos en práctica, probá el <a href="/laboratorio-de-que-harias-vos/">laboratorio de qué harías vos</a>, el <a href="/laboratorio-de-las-trampas-de-la-mente/">laboratorio de las trampas de la mente</a> y el <a href="/laboratorio-de-los-experimentos-cotidianos/">laboratorio de los experimentos cotidianos</a>.</p>
<p>¿Querés probarlos vos? Mirá los <a href="/experimentos-de-psicologia/en-casa/">100 experimentos de psicología para hacer en casa</a>.</p>
<p class="nota">Ir a: {nav}</p>
</div>
{"".join(bloques)}
</div></section>'''
    faq = [{"pregunta": "¿Estos experimentos siguen siendo válidos?", "respuesta": ["Algunos se replicaron cientos de veces, como el efecto Stroop o el anclaje. Otros no se pudieron repetir o fueron muy criticados, como la prisión de Stanford, el estudio de Rosenhan o el agotamiento del yo. Cada ficha indica sus límites."]},
           {"pregunta": "¿Por qué hoy no se harían algunos de estos experimentos?", "respuesta": ["Desde los años setenta existen comités de ética que exigen consentimiento informado, evitar daños y permitir abandonar el estudio. Experimentos como el del pequeño Albert, los monos de Harlow o el «estudio monstruo» no cumplirían esas reglas."]},
           {"pregunta": "¿Un experimento alcanza para explicar cómo somos?", "respuesta": ["No. Un experimento muestra lo que pasó con ciertas personas, en cierta situación y en cierta época. La confianza aumenta cuando muchos estudios, con distintos métodos y en distintas culturas, apuntan en la misma dirección."]}]
    meta = {"titulo": f"Experimentos famosos de la psicología: {n} estudios clave",
            "descripcion": f"{n} experimentos famosos de la psicología explicados: qué hicieron, qué encontraron, qué dicen del comportamiento humano y sus críticas.",
            "migas": [("Experimentos famosos de la psicología", ruta)], "tipo_pagina": "CollectionPage", "antetitulo": "Aprender",
            "h1": "Experimentos famosos de la <em>psicología</em>", "faq_items": faq,
            "bajada": f"{n} experimentos que ayudan a entender por qué pensamos, sentimos y actuamos como lo hacemos. Con sus hallazgos, sus límites y sus dilemas éticos."}
    escribir(ruta, pagina(meta, reemplazos(portada(meta) + intro + f'<section class="seccion"><div class="contenedor contenedor--texto">{faq_html(faq, "Preguntas frecuentes")}</div></section>', ruta), ruta))
    mapa.append((ruta, 0.8, "monthly"))
    nombres[ruta] = "Experimentos famosos de la psicología"
    # Fichas
    for c in cats:
        lista = porcat[c["id"]]
        for i, e in enumerate(lista):
            r = f'{ruta}{e["id"]}/'
            arts = [a for a in e.get("art", []) if _exp_art_existe(a)]
            leer = ""
            if arts:
                leer = "<h2 id=\"para-seguir-leyendo\">Para seguir leyendo</h2><ul>" + "".join(f'<li><a href="/recursos/{a}/">{esc(nombres.get(f"/recursos/{a}/", a.replace("-", " ").capitalize()))}</a></li>' for a in arts) + "</ul>"
            _cx = casa_por_ref(e["id"])
            casa_html = ("<h2 id=\"probalo-en-casa\">Probalo en casa</h2><ul>" + "".join(f'<li><a href="{CASA_RUTA}{x["id"]}/">{esc(x["titulo"])}</a></li>' for x in _cx) + "</ul>") if _cx else ""
            refs = "<h2 id=\"referencias\">Referencias</h2><ul class=\"referencias\">" + "".join(f"<li>{inline_md(x)}</li>" for x in e["refs"]) + "</ul>"
            vec = []
            if i > 0:
                vec.append(f'<a href="{ruta}{lista[i-1]["id"]}/">← {esc(lista[i-1]["titulo"])}</a>')
            if i < len(lista) - 1:
                vec.append(f'<a href="{ruta}{lista[i+1]["id"]}/">{esc(lista[i+1]["titulo"])} →</a>')
            nav_vec = f'<p class="nota">Más en {esc(c["nombre"])}: {" · ".join(vec)}</p>' if vec else ""
            cuerpo = f'''<section class="seccion"><div class="contenedor contenedor--texto">
<ul class="nota">
<li><strong>Año:</strong> {esc(e["fecha"])}</li>
<li><strong>Quiénes:</strong> {esc(e["autores"])}</li>
<li><strong>Área:</strong> <a href="{ruta}#{c["id"]}">{esc(c["nombre"])}</a></li>
</ul>
<h2 id="la-pregunta">La pregunta</h2>
<p>{inline_md(e["pregunta"])}</p>
<h2 id="que-hicieron">Qué hicieron</h2>
<p>{inline_md(e["hicieron"])}</p>
<h2 id="que-encontraron">Qué encontraron</h2>
<p>{inline_md(e["encontraron"])}</p>
<h2 id="que-nos-dice">Qué nos dice del comportamiento humano</h2>
<p>{inline_md(e["explica"])}</p>
<h2 id="en-la-vida-cotidiana">En la vida cotidiana</h2>
<p>{inline_md(e["vida"])}</p>
<h2 id="limites">Límites, críticas y ética</h2>
<p>{inline_md(e["limites"])}</p>
{casa_html}
{leer}
{refs}
{nav_vec}
<p><a href="{ruta}">Ver los {n} experimentos famosos de la psicología</a></p>
</div></section>'''
            oracion1 = re.split(r"(?<=[.!?])\s+", e["encontraron"])[0]
            faqe = [{"pregunta": f"¿Qué demostró {e['titulo'][0].lower() + e['titulo'][1:]}?", "respuesta": [e["explica"]]},
                    {"pregunta": "¿Qué críticas o límites tiene?", "respuesta": [e["limites"]]}]
            meta = {"titulo": _cz_titulo(e["titulo"], ["{n}: qué mostró y qué nos enseña", "{n}: qué mostró", "{n} (" + e["fecha"] + ")", "{n}: experimento de psicología", "{n}"]),
                    "descripcion": _cz_desc(e["pregunta"] + " " + oracion1, cola=" Experimentos famosos de la psicología."),
                    "migas": [("Experimentos famosos de la psicología", ruta), (e["titulo"], r)], "tipo_pagina": "WebPage",
                    "antetitulo": "Experimentos de psicología · " + nomcat[e["cat"]], "h1": esc(e["titulo"]), "bajada": esc(e["pregunta"]), "faq_items": faqe}
            escribir(r, pagina(meta, reemplazos(portada(meta) + cuerpo + f'<section class="seccion"><div class="contenedor contenedor--texto">{faq_html(faqe, "Preguntas frecuentes")}</div></section>', r), r))
            mapa.append((r, 0.6, "yearly"))
            nombres[r] = e["titulo"]



# --------------------------------------------------------------------------- experimentos para hacer en casa
CASA_RUTA = EXP_RUTA + "en-casa/"
_casa_f = CONTENIDO / "experimentos-casa.json"
CASA = json.loads(_casa_f.read_text(encoding="utf-8")) if _casa_f.exists() else None


def casa_por_ref(exp_id):
    if not CASA:
        return []
    return [x for x in CASA["experimentos"] if x.get("ref") == exp_id]


def casa_construir(mapa, nombres):
    if not CASA:
        return
    ruta = CASA_RUTA
    cats = CASA["categorias"]
    xs = CASA["experimentos"]
    n = len(xs)
    porcat = {c["id"]: [x for x in xs if x["cat"] == c["id"]] for c in cats}
    nav = " · ".join(f'<a href="#{c["id"]}">{esc(c["nombre"])}</a>' for c in cats)
    bloques = []
    for c in cats:
        tarj = "".join(f'''<article class="cult-tarjeta">
  <h3><a href="{ruta}{x["id"]}/">{esc(x["titulo"])}</a></h3>
  <p class="cult-autor">Necesitás: {esc(x["necesitas"])}</p>
</article>''' for x in porcat[c["id"]])
        bloques.append(f'''<h2 id="{c["id"]}">{esc(c["nombre"])}</h2>
<p>{esc(c["desc"])}</p>
<div class="cult-lista">{tarj}</div>''')
    intro = f'''<section class="seccion"><div class="contenedor">
<div class="contenedor--texto">
<p>Muchos experimentos famosos de la psicología se pueden repetir en casa, con materiales simples, solo o con amigos y familia. Acá reunimos {n}, organizados en {len(cats)} áreas. Cada uno explica qué necesitás, cómo se hace, qué suele pasar y por qué.</p>
<p>No son experimentos científicos: con pocas personas y sin controles, los resultados pueden variar. Sirven para ver con tus propios ojos cómo funciona la mente. Si querés conocer los estudios originales, mirá los <a href="{EXP_RUTA}">experimentos famosos de la psicología</a>.</p>
<p><strong>Cuidados:</strong> hacelos con personas que estén de acuerdo, explicá el experimento al final si hubo alguna sorpresa, y con chicos y bebés, hacelo siempre como un juego, sin presionarlos ni juzgar sus respuestas.</p>
<p class="nota">Ir a: {nav}</p>
</div>
{"".join(bloques)}
</div></section>'''
    faq = [{"pregunta": "¿Estos experimentos son científicos?", "respuesta": ["No del todo. Repiten la idea de estudios científicos, pero con pocas personas y sin controles. Sirven para entender y observar, no para sacar conclusiones firmes."]},
           {"pregunta": "¿Se pueden hacer con chicos?", "respuesta": ["Algunos sí, como un juego y con el acuerdo de sus padres. Nunca hay que presionarlos, engañarlos de forma que los angustie ni juzgar lo que responden."]},
           {"pregunta": "¿Y si a mí no me sale el efecto?", "respuesta": ["Es posible. Muchos efectos aparecen en promedio, no en todas las personas. Y algunos, como la lapicera en la boca, no se replicaron bien en estudios grandes."]}]
    meta = {"titulo": f"{n} experimentos de psicología para hacer en casa",
            "descripcion": f"{n} experimentos de psicología para probar en casa: ilusiones, memoria, atención, decisiones, emociones y desarrollo, con su explicación.",
            "migas": [("Experimentos famosos de la psicología", EXP_RUTA), ("Para hacer en casa", ruta)], "tipo_pagina": "CollectionPage", "antetitulo": "Aprender",
            "h1": f"{n} experimentos de psicología <em>para hacer en casa</em>", "faq_items": faq,
            "bajada": "Ilusiones, trucos de memoria, sesgos y pequeños experimentos para hacer solo, con amigos o en familia, y entender cómo funciona la mente."}
    escribir(ruta, pagina(meta, reemplazos(portada(meta) + intro + f'<section class="seccion"><div class="contenedor contenedor--texto">{faq_html(faq, "Preguntas frecuentes")}</div></section>', ruta), ruta))
    mapa.append((ruta, 0.8, "monthly"))
    nombres[ruta] = "Experimentos de psicología para hacer en casa"
    expid = {e["id"]: e for e in (EXP["experimentos"] if EXP else [])}
    nomcat = {c["id"]: c["nombre"] for c in cats}
    for c in cats:
        lista = porcat[c["id"]]
        for i, x in enumerate(lista):
            r = f'{ruta}{x["id"]}/'
            pasos = "<ol>" + "".join(f"<li>{inline_md(p)}</li>" for p in x["pasos"]) + "</ol>"
            orig = ""
            if x.get("ref") in expid:
                e = expid[x["ref"]]
                orig = f'<h2 id="el-experimento-original">El experimento original</h2><p>Este experimento se basa en <a href="{EXP_RUTA}{e["id"]}/">{esc(e["titulo"])}</a> ({esc(e["fecha"])}), de {esc(e["autores"])}.</p>'
            leer = ""
            if x.get("art") and _exp_art_existe(x["art"]):
                a = x["art"]
                leer = f'<p>Para saber más, leé <a href="/recursos/{a}/">{esc(nombres.get(f"/recursos/{a}/", a.replace("-", " ").capitalize()))}</a>.</p>'
            cuid = f'<aside class="destacado"><p><strong>Un cuidado.</strong> {inline_md(x["cuidado"])}</p></aside>' if x.get("cuidado") else ""
            vec = []
            if i > 0:
                vec.append(f'<a href="{ruta}{lista[i-1]["id"]}/">← {esc(lista[i-1]["titulo"])}</a>')
            if i < len(lista) - 1:
                vec.append(f'<a href="{ruta}{lista[i+1]["id"]}/">{esc(lista[i+1]["titulo"])} →</a>')
            nav_vec = f'<p class="nota">Más en {esc(c["nombre"])}: {" · ".join(vec)}</p>' if vec else ""
            cuerpo = f'''<section class="seccion"><div class="contenedor contenedor--texto">
<h2 id="que-necesitas">Qué necesitás</h2>
<p>{inline_md(x["necesitas"])}</p>
{cuid}
<h2 id="como-se-hace">Cómo se hace</h2>
{pasos}
<h2 id="que-suele-pasar">Qué suele pasar</h2>
<p>{inline_md(x["pasa"])}</p>
<h2 id="por-que-pasa">Por qué pasa</h2>
<p>{inline_md(x["porque"])}</p>
{orig}
{leer}
<h2 id="referencia">Referencia</h2>
<ul class="referencias"><li>{inline_md(x["fuente"])}</li></ul>
{nav_vec}
<p><a href="{ruta}">Ver los {n} experimentos para hacer en casa</a></p>
</div></section>'''
            faqe = [{"pregunta": "¿Qué muestra este experimento?", "respuesta": [x["porque"]]}]
            meta = {"titulo": _cz_titulo(x["titulo"], ["{n}: experimento para hacer en casa", "{n}: probalo en casa", "{n}: experimento casero", "{n}"]),
                    "descripcion": _cz_desc(x["pasa"] + " " + x["porque"], cola=" Experimentos de psicología para hacer en casa."),
                    "migas": [("Experimentos famosos de la psicología", EXP_RUTA), ("Para hacer en casa", ruta), (x["titulo"], r)], "tipo_pagina": "WebPage",
                    "antetitulo": "Experimentos para hacer en casa · " + nomcat[x["cat"]], "h1": esc(x["titulo"]), "bajada": "Necesitás: " + esc(x["necesitas"]), "faq_items": faqe}
            escribir(r, pagina(meta, reemplazos(portada(meta) + cuerpo + f'<section class="seccion"><div class="contenedor contenedor--texto">{faq_html(faqe, "Preguntas frecuentes")}</div></section>', r), r))
            mapa.append((r, 0.5, "yearly"))
            nombres[r] = x["titulo"]


def reemplazos(cuerpo, ruta):
    parciales = {
        "motivos": lambda: bloque_motivos(),
        "motivos_6": lambda: bloque_motivos(6),
        "faq": lambda: bloque_faq(),
        "faq_inicio": lambda: bloque_faq(["necesito-terapia", "primera-sesion", "obra-social", "terapia-online", "otro-pais", "como-solicitar"]),
        "faq_online": lambda: bloque_faq(["terapia-online", "otro-pais", "pago-exterior", "online-vs-presencial"]),
        "faq_jung": lambda: bloque_faq(["que-es-terapia-junguiana", "suenos", "psicoanalisis-diferencia", "terapia-online"]),
        "faq_primera": lambda: bloque_faq(["nunca-hice-terapia", "primera-sesion", "obra-social", "como-solicitar", "confidencialidad"]),
        "faq_alta_gracia": lambda: bloque_faq(["primera-sesion", "duracion", "obra-social", "adolescentes", "como-solicitar"]),
        "faq_adultos": lambda: bloque_faq(["necesito-terapia", "nunca-hice-terapia", "primera-sesion", "online-vs-presencial", "confidencialidad"]),
        "resenas": bloque_resenas,
        "filtros_recursos": bloque_filtros_recursos,
        "mandala_portada": bloque_mandala_portada,
        "practica_del_dia": bloque_practica_del_dia,
        "cta": lambda: bloque_cta(),
        "cta_motivos": lambda: bloque_cta("Si te reconocés en alguno de estos temas, <em>no tenés que esperar</em> a que empeore", ubicacion="motivos", suave=True),
        "cta_modalidades": lambda: bloque_cta("Elegí la modalidad que <em>mejor se adapte</em> a tu vida", ubicacion="modalidades", suave=True),
        "umbral": umbral,
        "retrato": retrato,
        "retrato_lectura": lambda: retrato(cual="foto_lectura"),
        "retrato_sobre_mi": lambda: retrato(cual="foto_sobre_mi"),
        "retrato_biblioteca": lambda: retrato(cual="foto_biblioteca"),
        "orbitas": orbitas_svg,
        "mapa_autores": mapa_autores_svg,
        "indice_autores": indice_autores_html,
        "arte_hero": lambda: ARTE_HERO,
        "deco_enso": lambda: DECO_ENSO,
        "simbolo": lambda: SIMBOLO,
        "telon": lambda: telon_html(),
        "articulos": lambda: articulos_lista(),
        "articulos_3": lambda: articulos_lista(limite=3),
        "opiniones": bloque_opiniones,
        "categorias": lambda: '<ul class="categorias categorias--enlaces" aria-label="Categorías">' + "".join(
            f'<li><a href="{ruta_categoria(c)}">{esc(c)}</a></li>' for c in CATEGORIAS
            if any(x["categoria"] == c and (x["publicado"] or BORRADORES) for x in ARTICULOS)) + "</ul>",
        "asistente": bloque_asistente,
        "asistente_h3": lambda: bloque_asistente(3),
        "laboratorios": bloque_laboratorios,
        "filtros_laboratorios": bloque_filtros_laboratorios,
        "recorridos": bloque_recorridos,
        "mapa_laboratorios": bloque_mapa_laboratorios,
        "guia": bloque_guia,
        "zona_horaria": lambda: ('<aside class="zona-horaria" data-zona hidden aria-label="Tu zona horaria">'
            f'<span class="zona-horaria__icono">{ICON["globo"]}</span><p>Parece que estás en <strong data-zona-lugar></strong>. '
            'Allá son las <strong data-zona-local></strong> y en Argentina, las <strong data-zona-ar></strong> '
            '(<span data-zona-dif></span>). Cuando me escribas, coordinamos el turno teniendo en cuenta tu horario.</p></aside>'),
        "conversor": lambda: ('<div class="conversor" data-conversor hidden><p class="conversor__titulo">Conversor de horarios</p>'
            '<label for="conversor-hora">Si te propongo un turno a las</label><select id="conversor-hora">'
            + "".join(f'<option value="{h}"{" selected" if h == 18 else ""}>{h:02d}:00 h</option>' for h in range(8, 22))
            + '</select><span> de Argentina, en <strong data-conversor-lugar></strong> sería:</span>'
            '<p class="conversor__resultado" data-conversor-resultado aria-live="polite"></p></div>'),
        "disponibilidad": lambda: ('<p class="disponibilidad entra"><span class="disponibilidad__punto" aria-hidden="true"></span>Recibiendo nuevas consultas · presencial y online</p>' if C.get("recibiendo_consultas") else ""),
        "glosario": bloque_glosario,
        "glosario_fiorini": lambda: bloque_glosario(GLOSARIO_FIORINI),
        "glosario_clinico": lambda: bloque_glosario(GLOSARIO_CLINICO),
        **{p: (lambda l=l: bloque_glosario(l)) for l, _, _, _, p in GLOSARIOS_CULTURALES},
        "mapa_mundi": lambda: ('<div class="mm" id="mapa" data-mapa-mundi><div><div class="mm-lienzo">'
            + (CONTENIDO / "mapa-mundi.svg").read_text(encoding="utf-8")
            + '</div><div class="mm-leyenda" data-mm-leyenda hidden aria-label="Resaltar una tradición en el mapa"></div></div>'
            '<div class="mm-panel" data-mm-panel tabindex="-1" aria-live="polite"><h2 class="mm-titulo">Elegí un lugar</h2>'
            '<p class="mm-intro">Tocá un país en verde para ver qué psicologías y tradiciones del sitio se relacionan con él, '
            'o elegí una tradición abajo del mapa para ver dónde nació.</p></div></div>'
            '<script type="application/json" id="mapa-mundi-datos">'
            + json.dumps(datos_mapa_mundi(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + '</script>'),
        "linea_de_tiempo": bloque_linea_de_tiempo,
        "datos_clave": bloque_datos_clave,
        "avatar": lambda: (f'<img class="hero__avatar" src="/assets/img/nicolas-bongiorno-112.webp" alt="" width="56" height="70" decoding="async">' if C.get("foto_chica") else ""),
        "redes": redes_html,
    }
    cuerpo = re.sub(r"\{\{>\s*(\w+)\s*\}\}", lambda m: parciales[m.group(1)](), cuerpo)
    valores = {
        "wa_url": wa(), "wa_visible": C["whatsapp_visible"], "matricula": C["matricula"], "universidad": C["universidad"],
        "facultad": C["facultad"], "calle": D["calle"], "localidad": D["localidad"], "provincia": D["provincia"],
        "maps_url": D["maps_url"], "instagram": R["instagram"], "instagram_usuario": R["instagram_usuario"],
        "facebook": R["facebook"], "linkedin": R["linkedin"], "doctoralia": R["doctoralia"], "nombre": NOMBRE_COMPLETO,
        "centro_sinapsis": C["centro_sinapsis"], "url": URL, "email": C.get("email", ""),
        "wa_online": wa("Hola, Nicolás. Te escribo desde tu web: me interesa la terapia online."),
        "wa_presencial": wa("Hola, Nicolás. Te escribo desde tu web: me interesa la atención presencial en Alta Gracia."),
        "wa_exterior": wa("Hola, Nicolás. Te escribo desde tu web. Vivo fuera de Argentina y me interesa la terapia online."),
    }
    for icono, svg in ICON.items():
        valores[f"icono_{icono.replace('-', '_')}"] = svg
    return re.sub(r"\{\{\s*(\w+)\s*\}\}", lambda m: str(valores[m.group(1)]), cuerpo)


def leer_pagina(f):
    txt = f.read_text(encoding="utf-8")
    m = re.match(r"\s*<!--(\{.*?\})-->\s*", txt, re.S)
    meta = json.loads(m.group(1))
    return meta, txt[m.end():]


VERSION = hashlib.md5((RAIZ / "assets/css/estilos.css").read_bytes() + (RAIZ / "assets/css/interactivo.css").read_bytes() + (RAIZ / "assets/css/figuras.css").read_bytes() + (RAIZ / "assets/css/oscuro.plantilla.css").read_bytes() + b"".join(f.read_bytes() for f in sorted((RAIZ / "assets/js").glob("*.js"))) + (RAIZ / "contenido/psicoquiz.json").read_bytes() + b"".join(f.read_bytes() for f in sorted((RAIZ / "contenido/voces").rglob("*.json")))).hexdigest()[:8]


def escribir(ruta, contenido):
    destino = SALIDA / ruta.strip("/") / "index.html" if ruta.endswith("/") and ruta != "/" else (
        SALIDA / "index.html" if ruta == "/" else SALIDA / ruta.strip("/"))
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(contenido, encoding="utf-8")


def construir():
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    SALIDA.mkdir()
    shutil.copytree(RAIZ / "assets", SALIDA / "assets")
    css_pub = SALIDA / "assets/css/estilos.css"
    plantilla = (RAIZ / "assets/css/oscuro.plantilla.css").read_text(encoding="utf-8")
    plantilla = re.sub(r"/\*.*?\*/", "", plantilla, flags=re.S)
    oscuro = ("@media (prefers-color-scheme: dark) {" + plantilla.replace("TEMA", ':root:not([data-tema="claro"])') + "}\n"
              + plantilla.replace("TEMA", ':root[data-tema="oscuro"]'))
    css_pub.write_text(minificar_css(css_pub.read_text(encoding="utf-8") + "\n" + oscuro), encoding="utf-8")
    inter_pub = SALIDA / "assets/css/interactivo.css"
    inter_pub.write_text(minificar_css(inter_pub.read_text(encoding="utf-8")), encoding="utf-8")
    fig_pub = SALIDA / "assets/css/figuras.css"
    fig_pub.write_text(minificar_css(fig_pub.read_text(encoding="utf-8")), encoding="utf-8")
    (SALIDA / "assets/css/oscuro.plantilla.css").unlink()
    ilus_dir = SALIDA / "assets/img/ilus"
    ilus_dir.mkdir(parents=True, exist_ok=True)
    for s_ilus in IL.PERFILES:
        (ilus_dir / f"{s_ilus}.svg").write_text(IL.svg(s_ilus, "mini"), encoding="utf-8")
    # PsicoQuiz: el banco de preguntas vive en contenido/psicoquiz.json y se publica como script versionado.
    banco = json.loads((RAIZ / "contenido/psicoquiz.json").read_text(encoding="utf-8"))
    (SALIDA / "assets/js/psicoquiz-banco.js").write_text(
        "window.PSICOQUIZ=" + json.dumps(banco, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";\n", encoding="utf-8")
    # Archivos de verificación de webmasters (Yandex, etc.): van tal cual a la raíz del sitio.
    for archivo in sorted((RAIZ / "verificacion").glob("*")) if (RAIZ / "verificacion").is_dir() else []:
        shutil.copy(archivo, SALIDA / archivo.name)
    for extra in ("favicon.svg", "favicon.ico", "apple-touch-icon.png"):
        origen = RAIZ / "assets/img" / extra
        if origen.exists():
            shutil.copy(origen, SALIDA / extra)

    mapa = []  # (ruta, prioridad, frecuencia)
    nombres = {}  # ruta -> nombre legible (mapa del sitio para personas)
    fechas = {}   # ruta -> última modificación
    imagenes = {}  # ruta -> imagen principal
    for f in sorted((CONTENIDO / "paginas").glob("*.html")):
        meta, cuerpo = leer_pagina(f)
        ruta = meta["ruta"]
        og_pag = f'og/pagina-{ruta.strip("/").replace("/", "-")}.jpg'
        if "og" not in meta and (RAIZ / "assets/img" / og_pag).exists():
            meta["og"] = og_pag
        cult = bloque_cultura(ruta)
        if cult:
            cuerpo += f'<section class="seccion"><div class="contenedor contenedor--texto">{cult}</div></section>'
        if meta.get("articulos"):
            cuerpo += leer_mas(meta["articulos"])
        if ruta in MOTIVOS_HUB:
            cuerpo += bloque_hub(ruta, set(meta.get("articulos", [])))
        nombres[ruta] = re.sub(r"<[^>]+>", "", meta.get("h1", meta["titulo"]))
        meta.setdefault("modificado", fecha_git(f))
        fechas[ruta] = meta["modificado"]
        imagenes[ruta] = meta.get("og", "og-inicio.jpg")
        disp = bloque_ruta_de(ruta) + bloque_disparador(f.stem, "")
        if disp:
            cuerpo = f'<div class="contenedor--texto" style="padding-top:.5rem">{disp}</div>' + cuerpo
        if meta.get("portada", True) and "h1" in meta:
            cuerpo = portada(meta, meta.get("portada_extra", "")) + cuerpo
        html_final = pagina(meta, reemplazos(cuerpo, ruta), ruta)
        if meta.get("wa_tema"):
            html_final = html_final.replace(wa(), wa(f'Hola, Nicolás. Te escribo desde tu web por {meta["wa_tema"]}. Quería consultarte por un turno.'))
        if ruta == "/404.html":
            (SALIDA / "404.html").write_text(html_final, encoding="utf-8")
            continue
        escribir(ruta, html_final)
        if not meta.get("noindex"):
            mapa.append((ruta, meta.get("prioridad", 0.7), meta.get("frecuencia", "monthly")))
        # Rutas viejas: la misma página sigue respondiendo en su dirección anterior (por enlaces ya compartidos),
        # con noindex, fuera del sitemap y del buscador. El sitio no las enlaza.
        for vieja in meta.get("rutas_viejas", []):
            escribir(vieja, pagina(dict(meta, noindex=True), reemplazos(cuerpo, vieja), vieja))

    for a in ARTICULOS:
        if not a["publicado"] and not BORRADORES:
            continue
        meta, cuerpo = render_articulo(a)
        html_a = pagina(meta, reemplazos(cuerpo, a["ruta"]), a["ruta"])
        html_a = html_a.replace(wa(), wa(f'Hola, Nicolás. Leí tu artículo «{a["titulo"]}» y quería consultarte por un turno.'))
        escribir(a["ruta"], html_a)
        # Rutas viejas de artículos (por ejemplo, un duplicado ya publicado que se unificó): responden con noindex.
        for vieja in [x.strip() for x in a.get("rutas_viejas", "").split(",") if x.strip()]:
            escribir(vieja, pagina(dict(meta, noindex=True), reemplazos(cuerpo, vieja), vieja))
        if a["publicado"]:
            mapa.append((a["ruta"], 0.6, "yearly"))
            nombres[a["ruta"]] = a["titulo"]
            fechas[a["ruta"]] = a["modificado"]
            imagenes[a["ruta"]] = meta["og"]

    # Atlas del cerebro y la mente.
    cz_construir(mapa, nombres)
    # Atlas de las emociones.
    em_construir(mapa, nombres)
    # Experimentos famosos de la psicología.
    exp_construir(mapa, nombres)
    casa_construir(mapa, nombres)

    # Mi recorrido (todo en el navegador de cada persona).
    ruta = "/mi-recorrido/"
    datos_rutas = json.dumps([{"u": f'/rutas/{r["clave"]}/', "t": r["titulo"], "p": [x[0] for x in r["pasos"]]} for r in RUTAS], ensure_ascii=False).replace("</", "<\\/")
    meta = {"titulo": "Mi recorrido: guardados, avance y diario privado",
            "descripcion": "Tus artículos y laboratorios guardados, lo que leíste, el avance en las rutas y un diario privado. Todo queda solo en tu dispositivo.",
            "migas": [("Mi recorrido", ruta)], "tipo_pagina": "WebPage", "antetitulo": "Tu espacio", "h1": "Mi <em>recorrido</em>",
            "bajada": "Lo que guardaste, lo que leíste y lo que vas escribiendo. Sin cuentas ni registros: queda solo en este dispositivo."}
    cuerpo_mr = f'''<section class="seccion" style="padding-top:0"><div class="contenedor contenedor--texto mr" data-mi-recorrido>
<p class="cz-aviso">Privacidad: todo lo de esta página se guarda en el almacenamiento local de tu navegador. No se envía a ningún servidor, no lo veo yo ni nadie más, y se pierde si borrás los datos del navegador o usás otro dispositivo.</p>
<h2>Guardados</h2><div data-mr-guardados></div>
<h2>Rutas en curso</h2><div data-mr-rutas></div>
<h2>Leídos recientemente</h2><div data-mr-leidos></div>
<h2 id="diario">Diario privado</h2>
<p>Un lugar para anotar lo que te quedó de una lectura, de una práctica o del día. Escribí con libertad: nadie más lo va a leer.</p>
<form data-mr-form class="mr-form"><label class="visualmente-oculto" for="mr-texto">Nueva entrada</label><textarea id="mr-texto" rows="5" placeholder="Hoy noté que…"></textarea><button type="submit" class="boton">Guardar entrada</button></form>
<div data-mr-entradas></div>
<p class="mr-acciones"><button type="button" class="boton boton--secundario" data-mr-exportar>Descargar mi diario (.txt)</button> <button type="button" class="boton boton--secundario" data-mr-borrar-todo>Borrar todo</button></p>
<script type="application/json" data-mr-rutas-datos>{datos_rutas}</script>
<noscript><p>Esta página necesita JavaScript para mostrar lo que guardaste en tu dispositivo.</p></noscript>
</div></section>'''
    escribir(ruta, pagina(meta, reemplazos(portada(meta) + cuerpo_mr, ruta), ruta))
    mapa.append((ruta, 0.3, "yearly"))
    nombres[ruta] = "Mi recorrido"

    # Práctica del día.
    if PRACTICAS:
        ruta = "/practica-del-dia/"
        meta = {"titulo": "Práctica del día: ejercicios breves de bienestar",
                "descripcion": "Setenta prácticas de 2 a 10 minutos para calmarte, entenderte, vincularte, habitar el cuerpo y encontrar sentido. Una distinta cada día.",
                "migas": [("Practicar", "/laboratorios/"), ("Práctica del día", ruta)], "tipo_pagina": "CollectionPage", "antetitulo": "Practicar",
                "h1": "Práctica del <em>día</em>", "bajada": "Un ejercicio breve para hoy, y todos los demás para cuando los necesites."}
        escribir(ruta, pagina(meta, reemplazos(portada(meta) + pagina_practicas(), ruta), ruta))
        (SALIDA / "practica-del-dia" / "practicas.json").write_text(json.dumps([{k: p[k] for k in ("id", "titulo", "tema", "texto", "duracion", "origen", "origen_t")} for p in PRACTICAS], ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        mapa.append((ruta, 0.6, "daily"))
        nombres[ruta] = "Práctica del día"

    # Tipos de saber.
    if SABERES:
        ruta = "/tipos-de-saber/"
        meta = {"titulo": "Tipos de saber: ciencia, clínica, filosofía y tradiciones",
                "descripcion": "Qué significa el sello de cada artículo: investigación científica, teoría clínica, historia, filosofía o tradición cultural, y por qué no son equivalentes.",
                "migas": [("Recursos", "/recursos/"), ("Tipos de saber", ruta)], "tipo_pagina": "WebPage", "antetitulo": "Cómo leer este sitio",
                "h1": "Tipos de <em>saber</em>", "bajada": "Ciencia, clínica, historia, filosofía y tradiciones: cinco maneras de pensar lo que nos pasa, que conviene no confundir."}
        escribir(ruta, pagina(meta, reemplazos(portada(meta) + pagina_tipos_saber(), ruta), ruta))
        mapa.append((ruta, 0.5, "yearly"))
        nombres[ruta] = "Tipos de saber"

    # En la cultura: obras vinculadas a los contenidos.
    if CULTURA:
        ruta = "/en-la-cultura/"
        meta = {"titulo": "Psicología en el cine, las series, los libros y la música",
                "descripcion": "Películas, series, documentales, libros y canciones para pensar la memoria, el miedo, el duelo, los vínculos y el sentido, con mirada crítica.",
                "migas": [("En la cultura", ruta)], "tipo_pagina": "CollectionPage", "antetitulo": "En la cultura",
                "h1": "Para verlo en la <em>cultura</em>", "bajada": "Películas, series, libros y música para articular lo que leés y practicás en el sitio con lo que ya viste, escuchaste o te falta descubrir.",
                "schema_extra": [{"@type": "ItemList", "name": "Obras para pensar la psicología", "numberOfItems": len(CULTURA),
                                  "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "CreativeWork", "name": o["titulo"], "creator": o.get("autor", ""), "dateCreated": _cult_anio(o.get("anio", ""))}}
                                                      for i, o in enumerate(sorted(CULTURA, key=lambda o: o["titulo"].lower())[:100])]}]}
        escribir(ruta, pagina(meta, reemplazos(portada(meta) + pagina_cultura(nombres), ruta), ruta))
        mapa.append((ruta, 0.7, "monthly"))
        nombres[ruta] = "En la cultura"

    # La psicología y otras disciplinas.
    if DISC:
        ruta = DC_RUTA
        con_art = [c for c in DISC["campos"] if _dc_existe(c["articulo"])]
        meta = {"titulo": "La psicología y otras disciplinas: mapa de cruces",
                "descripcion": "Psicogastroenterología, neuroarquitectura, ciberpsicología, neuroestética y más: cómo se cruza la psicología con la salud, el arte y la tecnología.",
                "migas": [("Aprender", "/recursos/"), ("Psicología y otras disciplinas", ruta)], "tipo_pagina": "CollectionPage", "antetitulo": "Aprender",
                "h1": "La psicología y otras <em>disciplinas</em>", "bajada": "Un mapa de los campos donde la psicología se encuentra con la medicina, la arquitectura, la comida, la tecnología, las ciencias sociales, el arte y la naturaleza.",
                "respuesta": "La psicología se cruza con muchas disciplinas y de esos cruces nacen campos propios: la psiconeuroinmunología con la medicina, la neuroarquitectura con el diseño, la ciberpsicología con la tecnología, la neuroestética con el arte o la ecopsicología con el ambiente. Algunos están consolidados y otros son emergentes o están en debate.",
                "schema_extra": [{"@type": "ItemList", "name": "La psicología y otras disciplinas", "numberOfItems": len(con_art),
                                  "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c["nombre"], "url": f"{URL}/recursos/{c['articulo']}/"} for i, c in enumerate(con_art)]}]}
        escribir(ruta, pagina(meta, reemplazos(portada(meta) + pagina_disciplinas(), ruta), ruta))
        mapa.append((ruta, 0.7, "monthly"))
        nombres[ruta] = "La psicología y otras disciplinas"

    # Explorar: mandala de territorios y una página por territorio.
    if TERRITORIOS:
        ruta = "/explorar/"
        meta = {"titulo": "Explorar Lo Que Te Habita: seis territorios humanos",
                "descripcion": "Un mandala para explorar la experiencia humana: mundo interior, cuerpo, vínculos, ciclos de la vida, arte de vivir y sentido, o empezar por una pregunta.",
                "migas": [("Explorar", ruta)], "tipo_pagina": "CollectionPage", "antetitulo": "Explorar",
                "h1": "¿Por dónde querés <em>entrar</em>?",
                "bajada": "Seis territorios de la experiencia humana, tejidos entre el cuerpo, la psique y el sentido. Elegí uno, o empezá por una pregunta."}
        escribir(ruta, pagina(meta, reemplazos(portada(meta) + pagina_explorar(), ruta), ruta))
        mapa.append((ruta, 0.8, "weekly"))
        nombres[ruta] = "Explorar"
        for t in TERRITORIOS:
            ruta = f'/explorar/{t["id"]}/'
            meta = {"titulo": f'{t["nombre"]}: artículos, rutas y laboratorios'[:65], "descripcion": t["bajada"][:160],
                    "migas": [("Explorar", "/explorar/"), (t["nombre"], ruta)], "tipo_pagina": "CollectionPage",
                    "antetitulo": "Territorio", "h1": esc(t["nombre"]), "bajada": esc(t["bajada"])}
            escribir(ruta, pagina(meta, reemplazos(portada(meta) + pagina_territorio(t, nombres), ruta), ruta))
            mapa.append((ruta, 0.7, "weekly"))
            nombres[ruta] = t["nombre"]

    # Rutas de aprendizaje: artículo, escala y laboratorios en orden, con una pregunta inicial y un cierre.
    if RUTAS:
        tarjetas = ""
        for r in RUTAS:
            ruta = f'/rutas/{r["clave"]}/'
            meta = {"titulo": f'{r["titulo"]}: ruta de aprendizaje en 7 pasos'[:65], "descripcion": r["descripcion"],
                    "migas": [("Recursos", "/recursos/"), ("Rutas", "/rutas/"), (r["titulo"], ruta)], "tipo_pagina": "WebPage",
                    "antetitulo": "Ruta de aprendizaje", "h1": esc(r["titulo"]), "bajada": esc(r["bajada"])}
            cuerpo = portada(meta) + pagina_ruta(r, nombres)
            escribir(ruta, pagina(meta, reemplazos(cuerpo, ruta), ruta))
            mapa.append((ruta, 0.6, "monthly"))
            nombres[ruta] = r["titulo"]
            tarjetas += (f'<li class="recorrido__paso"><span class="recorrido__num" aria-hidden="true">7</span><div>'
                         f'<a href="{ruta}"><strong>{esc(r["titulo"])}</strong></a><p>{esc(r["bajada"])}</p></div></li>')
        ruta = "/rutas/"
        meta = {"titulo": "Rutas de aprendizaje en psicología, paso a paso", "descripcion": "Treinta rutas de siete pasos sobre ansiedad, ánimo, duelo, vínculos, emociones, Jung y más: una pregunta, lecturas, escalas y laboratorios.",
                "migas": [("Recursos", "/recursos/"), ("Rutas", ruta)], "tipo_pagina": "CollectionPage", "antetitulo": "Recursos",
                "h1": "Rutas de <em>aprendizaje</em>", "bajada": "Siete pasos para entender un tema de punta a punta: empezás con una pregunta, leés, te mirás, practicás y volvés a tu respuesta."}
        cuerpo = portada(meta) + f'''<section class="seccion" style="padding-top:0"><div class="contenedor contenedor--texto">
<div class="prosa"><p>Cada ruta junta piezas que ya están en la web en un orden pensado: una pregunta para que te juegues por una idea, un artículo para entender, una escala para mirarte cuando existe una, laboratorios para practicar y un cierre para volver a tu respuesta. Aprender así, con una pregunta propia, deja más que leer de corrido.</p></div>
<ol class="recorrido__pasos">{tarjetas}</ol>
<p style="margin-top:2rem"><a class="enlace-flecha" href="/recorridos-de-laboratorios/">Ver también los recorridos de laboratorios {{{{icono_flecha}}}}</a></p>
<aside class="lab-cuidado"><p><strong>Un cuidado.</strong> Las rutas son un complemento y no reemplazan una consulta. Si lo que te pasa es intenso o aparecen ideas de hacerte daño, mirá <a href="/ayuda-urgente/">ayuda urgente</a>.</p></aside>
<div style="margin-top:var(--sec)">{bloque_cta()}</div></div></section>'''
        escribir(ruta, pagina(meta, reemplazos(cuerpo, ruta), ruta))
        mapa.append((ruta, 0.7, "monthly"))
        nombres[ruta] = "Rutas de aprendizaje"

    # Voces que nos habitan: biblioteca de citas verificadas (voces_sitio.py)
    rutas_voces = voces_sitio.construir(sys.modules[__name__], VOCES, mapa, nombres, fechas, imagenes) if VOCES else []

    # Páginas por categoría de artículos
    visibles = [a for a in ARTICULOS if a["publicado"] or BORRADORES]
    cats_con = [c for c in CATEGORIAS if any(a["categoria"] == c for a in visibles)]
    for cat in cats_con:
        ruta = ruta_categoria(cat)
        meta = {"titulo": f"{cat} | Recursos de Nicolás Bongiorno"[:65], "descripcion": CATEGORIAS[cat],
                "migas": [("Recursos", "/recursos/"), (cat, ruta)], "tipo_pagina": "CollectionPage", "con_consultorio": False,
                "antetitulo": "Recursos", "h1": esc(cat), "bajada": esc(CATEGORIAS[cat])}
        otras = "".join(f'<li><a href="{ruta_categoria(c)}">{esc(c)}</a></li>' for c in cats_con if c != cat)
        intro = "".join(f"<p>{esc(x)}</p>" for x in CATEGORIAS_INTRO.get(cat, []))
        intro = f'<div class="prosa contenedor--texto" style="margin:0 0 2.5rem;padding:0">{intro}</div>' if intro else ""
        cuerpo = portada(meta) + f'''<section class="seccion" style="padding-top:0"><div class="contenedor">
{intro}<h2 class="visualmente-oculto">Artículos</h2>
{('<div class="descarga descarga--lab revelar" style="margin-bottom:2rem"><p><strong>El mapa de la psicología.</strong>Los autores de la serie ubicados por escuela y por época, con sus influencias, formaciones, rupturas y diálogos.</p><a class="boton boton--chico" href="' + MAPA_RUTA + '">Ver el mapa</a></div>') if cat == "Historia de la psicología" and MAPA else ""}
{articulos_lista(categoria=cat)}
<p style="margin-top:3rem;font-family:var(--f-sans);font-size:.9rem">Otras categorías:</p><ul class="indice-enfoques">{otras}<li><a href="/recursos/">Todos los artículos</a></li></ul>
<div style="margin-top:var(--sec)">{bloque_cta()}</div></div></section>'''
        escribir(ruta, pagina(meta, reemplazos(cuerpo, ruta), ruta))
        mapa.append((ruta, 0.5, "monthly"))
        nombres[ruta] = cat

    # IndexNow (Bing y otros): archivo de verificación de la clave
    if C.get("indexnow_key"):
        (SALIDA / f'{C["indexnow_key"]}.txt').write_text(C["indexnow_key"], encoding="utf-8")

    # Mapa del sitio para personas
    grupos = [
        ("El espacio", ["/", "/sobre-mi/", "/terapia-junguiana/", "/enfoque/", "/glosario-junguiano/", "/opiniones/"]),
        ("Empezar", ["/primera-consulta/", "/preguntas-frecuentes/", "/contacto/", "/ayuda-urgente/"]),
        ("Modalidades", ["/psicologo-alta-gracia/", "/psicologo-valle-de-paravachasca/", "/terapia-online/", "/terapia-online-por-pais/"]),
        ("Para quién", ["/psicoterapia-para-adultos/", "/psicologo-para-adolescentes/", "/terapia-para-adultos-mayores/"]),
        ("Motivos de consulta", ["/motivos-de-consulta/"] + [r for r, _, _ in mapa if r in (
            "/ansiedad-y-ataques-de-panico/", "/depresion/", "/estres-y-agotamiento/", "/duelo-y-perdidas/", "/crisis-vitales/",
            "/autoestima/", "/dificultades-vinculares/", "/trauma/")]),
        ("Recursos", ["/recursos/", "/por-donde-empezar/", "/tests/", "/test-de-eneagrama/", "/test-de-tipos-psicologicos/", "/test-de-estilos-de-apego/", "/test-de-mecanismos-de-defensa/", "/test-de-afrontamiento-del-estres/", "/test-de-fortalezas/", "/test-de-conciencia-corporal/", "/test-de-sentido-y-espiritualidad/", "/escala-de-ansiedad-gad-7/", "/escala-de-animo-phq-9/", "/indice-de-bienestar-who-5/", "/escala-de-autoestima-rosenberg/", "/escala-de-estres-percibido/", "/escala-de-burnout-de-copenhague/", "/escala-de-autocompasion/", "/escala-de-alcohol-audit/", "/escala-de-depresion-perinatal-edimburgo/", "/ejercicio-desiderativo/", "/ejercicio-persona-bajo-la-lluvia/", "/ejercicio-frases-incompletas/", "/laboratorios/", "/separaciones-complicadas/"] + [l["ruta"] for l in LABORATORIOS] + [ruta_categoria(c) for c in cats_con] + rutas_voces[:2]),
        ("Voces que nos habitan", rutas_voces[2:]),
        ("Artículos", [a["ruta"] for a in ARTICULOS if a["publicado"] or BORRADORES]),
    ]
    bloques_mapa = "".join(
        f'<section class="mapa-grupo"><h2>{esc(t)}</h2><ul>' + "".join(
            f'<li><a href="{r}">{esc(nombres.get(r, "Inicio" if r == "/" else r))}</a></li>' for r in rs if r in nombres or r == "/") + "</ul></section>"
        for t, rs in grupos)
    nombres["/"] = "Inicio"
    meta_mapa = {"titulo": "Mapa del sitio | Lic. Nicolás Bongiorno, psicólogo", "descripcion": "Todas las páginas del sitio del Lic. Nicolás Raúl Bongiorno: enfoque, motivos de consulta, modalidades, recursos y artículos.",
                 "migas": [("Mapa del sitio", "/mapa-del-sitio/")], "con_consultorio": False, "antetitulo": "Navegación", "h1": "Mapa del <em>sitio</em>",
                 "bajada": "Todas las páginas, ordenadas por tema."}
    cuerpo_mapa = portada(meta_mapa) + f'<section class="seccion" style="padding-top:0"><div class="contenedor mapa-sitio">{bloques_mapa}</div></section>'
    escribir("/mapa-del-sitio/", pagina(meta_mapa, reemplazos(cuerpo_mapa, "/mapa-del-sitio/"), "/mapa-del-sitio/"))
    mapa.append(("/mapa-del-sitio/", 0.3, "monthly"))

    # sitemap.xml (con fecha de modificación por página e imagen principal)
    urls = "\n".join(
        f"  <url><loc>{URL}{r}</loc><lastmod>{fechas.get(r, HOY)}</lastmod><changefreq>{fr}</changefreq><priority>{p}</priority>"
        f"<image:image><image:loc>{URL}/assets/img/{imagenes.get(r, 'og-inicio.jpg')}</image:loc></image:image></url>"
        for r, p, fr in mapa)
    (SALIDA / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        f'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n{{urls}}\n</urlset>\n'.replace("{urls}", urls), encoding="utf-8")

    # robots.txt (se permite explícitamente a buscadores y asistentes de IA)
    (SALIDA / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\n"
        "# Asistentes y motores de respuesta: bienvenidos a leer este sitio público.\n"
        "User-agent: GPTBot\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: ClaudeBot\nAllow: /\n\n"
        "User-agent: PerplexityBot\nAllow: /\n\nUser-agent: Google-Extended\nAllow: /\n\n"
        f"Sitemap: {URL}/sitemap.xml\n", encoding="utf-8")

    # llms.txt (GEO): resumen factual y verificable para motores de respuesta
    publicados = [a for a in ARTICULOS if a["publicado"]]
    lineas_art = "\n".join(f'- [{a["titulo"]}]({URL}{a["ruta"]}): {a["resumen"]}' for a in publicados) or "- (Artículos en preparación.)"
    motivos_txt = ", ".join(m["titulo"].lower() for m in MOTIVOS)
    lineas_lab = "\n".join(f'- [{l["titulo"]}]({URL}{l["ruta"]}): {l["descripcion"]}' for l in LABORATORIOS)
    lineas_test = "\n".join(f'- [{nombres[r]}]({URL}{r})' for r in sorted(nombres)
                             if re.match(r"/(test-|escala-|indice-|ejercicio-)", r))
    lineas_glos = "\n".join(f'- [{t}]({URL}{r}): términos definidos con sus autores y obras de referencia.' for g, r, t in GLOSARIOS)
    (SALIDA / "llms.txt").write_text(f"""# {NOMBRE_COMPLETO} — Psicólogo clínico integrativo ({C["matricula"]})

> Psicólogo clínico integrativo, egresado de la {C["facultad"]} de la {C["universidad"]}, con {C["anios_experiencia"]} de práctica clínica. Orientación junguiana (psicología analítica de C. G. Jung) con base psicoanalítica y perspectiva integrativa. Atiende adolescentes, adultos y adultos mayores, de forma presencial en {D["localidad"]} ({D["provincia"]}, Argentina) y online por videollamada, en español.

## Datos verificables
- Nombre: {C["nombre"]} (también: Nicolás Bongiorno, Lic. Nicolás Bongiorno).
- Profesión: {C["profesion"]}. Matrícula profesional {C["matricula"]}, {C["matricula_entidad"]}.
- Formación de grado: Licenciatura en Psicología, {C["facultad"]}, {C["universidad"]}.
- Consultorio presencial: {D["calle"]}, {D["localidad"]}, {D["provincia"]}, Argentina. Mapa: {D["maps_url"]}
- Modalidad online: videollamada, para personas de otras localidades, provincias o países que puedan sostener un proceso en español.
- Población: adolescentes, adultos y adultos mayores.
- Pagos desde el exterior: Remitly, Western Union, Global66 u otras plataformas de pago internacional, a acordar al comienzo.
- Obras sociales: no atiende a través de obras sociales ni prepagas; trabaja con reintegro (el paciente abona la sesión y recibe una factura con los datos que pide su cobertura para solicitar el reintegro).
- Contacto: WhatsApp {C["whatsapp_visible"]} ({WA_BASE}). Formulario: {URL}/contacto/
- Redes: Instagram {R["instagram"]} · Facebook {R["facebook"]} · LinkedIn {R["linkedin"]}
- Opiniones de pacientes: más de 100 reseñas en Google y 80 en Doctoralia ({R["doctoralia"]}). Selección: {URL}/opiniones/
- También integra el equipo de Centro Sinapsis (Berazategui), con atención online: {C["centro_sinapsis"]}

## Enfoque
El eje de su trabajo es la psicología analítica de C. G. Jung (terapia de orientación junguiana: sueños, símbolos, sombra, proceso de individuación), sobre una base psicoanalítica y psicodinámica. Desde una perspectiva integrativa, dialoga con la terapia sistémica, la Gestalt, la terapia narrativa y la terapia cognitivo-conductual, y toma recursos de otros marcos cuando son pertinentes. Estas corrientes son marcos teóricos de referencia: no se presentan como especializaciones ni certificaciones.

## Motivos de consulta que aborda
{motivos_txt}.

## Páginas principales
- [Inicio]({URL}/)
- [Sobre mí]({URL}/sobre-mi/)
- [Terapia junguiana]({URL}/terapia-junguiana/)
- [Enfoque terapéutico]({URL}/enfoque/)
- [Glosario junguiano]({URL}/glosario-junguiano/)
- [Ansiedad y ataques de pánico]({URL}/ansiedad-y-ataques-de-panico/)
- [Duelo y pérdidas]({URL}/duelo-y-perdidas/)
- [Crisis vitales y de la mitad de la vida]({URL}/crisis-vitales/)
- [Autoestima]({URL}/autoestima/)
- [Dificultades vinculares]({URL}/dificultades-vinculares/)
- [Depresión]({URL}/depresion/)
- [Estrés y agotamiento]({URL}/estres-y-agotamiento/)
- [Trauma y regulación emocional]({URL}/trauma/)
- [Psicoterapia para adultos]({URL}/psicoterapia-para-adultos/)
- [Psicólogo para adolescentes]({URL}/psicologo-para-adolescentes/)
- [Terapia para adultos mayores]({URL}/terapia-para-adultos-mayores/)
- [Valle de Paravachasca]({URL}/psicologo-valle-de-paravachasca/)
- [Terapia online por país]({URL}/terapia-online-por-pais/)
- [Tu primera consulta]({URL}/primera-consulta/)
- [Opiniones de pacientes]({URL}/opiniones/)
- [Motivos de consulta]({URL}/motivos-de-consulta/)
- [Psicólogo en Alta Gracia]({URL}/psicologo-alta-gracia/)
- [Terapia online en español]({URL}/terapia-online/)
- [Preguntas frecuentes]({URL}/preguntas-frecuentes/)
- [Contacto]({URL}/contacto/)

## Por dónde empezar
- [¿Por dónde empiezo?]({URL}/por-donde-empezar/): guía que orienta, según lo que te pasa, hacia artículos, tests y laboratorios.
- [Mapa de lo que me habita]({URL}/el-mapa-de-lo-que-me-habita/)

## Tests, escalas y ejercicios (orientativos, no diagnósticos)
{lineas_test}

## Laboratorios (ejercicios guiados interactivos)
{lineas_lab}

## Glosarios
{lineas_glos}

## Artículos
{lineas_art}

## Texto completo
- {URL}/recursos/feed.xml (RSS de artículos)

## Límites
No atiende urgencias ni emergencias. En Argentina: 911, o Centro de Asistencia al Suicida 135 (CABA y GBA) / 0800-345-1435 (todo el país).
Última actualización: {HOY}.
""", encoding="utf-8")

    # RSS de artículos publicados
    from email.utils import format_datetime
    from datetime import datetime, timezone
    def fecha_rss(f):
        y, m, d = (int(x) for x in f.split("-"))
        return format_datetime(datetime(y, m, d, 12, tzinfo=timezone.utc))
    items = "".join(
        f"<item><title>{esc(a['titulo'])}</title><link>{URL}{a['ruta']}</link><guid>{URL}{a['ruta']}</guid>"
        f"<pubDate>{fecha_rss(a.get('fecha', HOY))}</pubDate><category>{esc(a['categoria'])}</category>"
        f"<description>{esc(a['descripcion'])}</description></item>" for a in publicados)
    (SALIDA / "recursos").mkdir(exist_ok=True)
    (SALIDA / "recursos" / "feed.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        f'<title>Recursos · Lic. Nicolás Bongiorno</title><link>{URL}/recursos/</link>'
        f'<atom:link href="{URL}/recursos/feed.xml" rel="self" type="application/rss+xml"/>'
        '<description>Divulgación sobre psicología analítica, emociones, vínculos y autoconocimiento.</description>'
        f'<language>es-ar</language><lastBuildDate>{fecha_rss(HOY)}</lastBuildDate>{items}</channel></rss>\n', encoding="utf-8")

    # Tipo de cada página para los filtros del buscador (/buscar/).
    def tipo_de_ruta(ruta, rutas_lab):
        if ruta in rutas_lab:
            return "Laboratorio"
        if ruta.startswith("/recursos/psicoquiz") or ruta.startswith("/escala-") or ruta.startswith("/indice-de-bienestar") or "/test" in ruta or ruta.startswith("/psicoquiz"):
            return "Test"
        if ruta.startswith("/ejercicio-") or ruta.startswith("/recursos/ejercicio"):
            return "Ejercicio"
        if ruta.startswith("/recursos/voces-que-nos-habitan"):
            return "Voces"
        return "Página"
    # buscar.json: índice para el buscador del sitio (/buscar/)
    rutas_lab = {l["ruta"] for l in LABORATORIOS}
    arts = {a["ruta"]: a for a in ARTICULOS if a["publicado"]}
    rutas_cat = {ruta_categoria(c) for c in CATEGORIAS}
    indice = []
    for ruta, _, _ in mapa:
        if ruta in ("/mapa-del-sitio/", "/privacidad/", "/buscar/"):
            continue
        f = SALIDA / ("index.html" if ruta == "/" else ruta.strip("/") + "/index.html")
        h = f.read_text(encoding="utf-8")
        desc = re.search(r'<meta name="description" content="([^"]*)"', h)
        if ruta in rutas_cat:  # categorías: solo título y descripción (su texto es la lista de artículos)
            indice.append({"t": html.unescape(nombres.get(ruta, ruta)), "k": "Página", "u": ruta,
                           "d": html.unescape(desc.group(1)) if desc else "", "c": "", "x": ""})
            continue
        cuerpo = re.search(r'<main id="contenido">(.*?)</main>', h, re.S).group(1)
        cuerpo = re.sub(r"<(svg|script|style|nav|button|form|aside)\b.*?</\1>", " ", cuerpo, flags=re.S)
        texto = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", cuerpo))).strip()
        if ruta in arts:
            a = arts[ruta]
            indice.append({"t": a["titulo"], "k": "Artículo", "u": ruta, "d": a.get("resumen", ""),
                           "c": a.get("palabras_clave", "") + ", " + a["categoria"], "x": texto[:1000]})
        else:
            indice.append({"t": html.unescape(nombres.get(ruta, ruta)), "k": tipo_de_ruta(ruta, rutas_lab), "u": ruta,
                           "d": html.unescape(desc.group(1)) if desc else "", "c": "", "x": texto[:900 if ruta in rutas_lab else 500]})
    for t, ruta_g in [(t, g[1]) for g in GLOSARIOS for t in g[0]]:
        indice.append({"t": t["termino"], "k": "Glosario", "u": f"{ruta_g}#{slug(t['termino'])}",
                       "d": re.sub(r"\[(.+?)\]\(.+?\)", r"\1", " ".join(t["definicion"])).replace("*", "")[:300], "c": "", "x": ""})
    for q in FAQ:
        r = q["respuesta"] if isinstance(q["respuesta"], str) else " ".join(q["respuesta"])
        indice.append({"t": q["pregunta"], "k": "Pregunta", "u": f"/preguntas-frecuentes/#{q['id']}",
                       "d": re.sub(r"<[^>]+>", "", html.unescape(r))[:300], "c": "", "x": ""})
    # recorridos.json: los laboratorios en orden para cada motivo de consulta (barra «paso n de 5»).
    nombres_lab = {l["ruta"]: l["titulo"] for l in LABORATORIOS}
    todos_rec = {r["clave"]: {"t": r["titulo"], "p": [[x[0], nombres_lab[x[0]]] for x in r["pasos"]]} for r in RECORRIDOS}
    todos_rec.update({f'ruta-{r["clave"]}': {"t": r["titulo"], "u": f'/rutas/{r["clave"]}/', "p": [[x[0], nombres.get(x[0], x[0])] for x in r["pasos"]]} for r in RUTAS})
    (SALIDA / "recorridos.json").write_text(json.dumps(todos_rec,
                                                      ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (SALIDA / "buscar.json").write_text(json.dumps(indice, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # Manifest
    (SALIDA / "manifest.webmanifest").write_text(json.dumps({
        "name": "Nicolás Bongiorno · Psicólogo clínico integrativo", "short_name": "N. Bongiorno", "lang": C["idioma"], "start_url": "/",
        "display": "browser", "background_color": "#F6F1EB", "theme_color": "#F6F1EB",
        "icons": [{"src": "/assets/img/simbolo-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/assets/img/simbolo-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False, indent=1), encoding="utf-8")

    # Cabeceras de seguridad y caché: Vercel (vercel.json) y Netlify / Cloudflare Pages (_headers)
    seguridad = {
        "Content-Security-Policy": csp(),
        "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "Permissions-Policy": "camera=(), microphone=(), geolocation=(), interest-cohort=()",
        "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
        "X-Frame-Options": "DENY",
        "Cross-Origin-Opener-Policy": "same-origin",
    }
    # Una sola versión canónica: el dominio de Vercel y el dominio sin www redirigen (301) al dominio principal.
    from urllib.parse import urlparse
    host = urlparse(URL).netloc
    otros = [h for h in ("licbongiorno5.vercel.app", host[4:] if host.startswith("www.") else "") if h and h != host]
    vercel = {
        "cleanUrls": True, "trailingSlash": True,
        # Las ramas de trabajo no generan publicaciones en Vercel (ahorra el cupo diario); solo main publica.
        "git": {"deploymentEnabled": {"claude/animaciones": False}},
        "redirects": [{"source": "/:path*", "has": [{"type": "host", "value": h}], "destination": f"{URL}/:path*", "permanent": True} for h in otros]
        # Rutas viejas (campo rutas_viejas de páginas y artículos): redirección 301 a la ruta actual.
        + [{"source": vieja.rstrip("/"), "destination": nueva, "permanent": True} for vieja, nueva in rutas_viejas_todas()]
        + [{"source": vieja, "destination": nueva, "permanent": True} for vieja, nueva in rutas_viejas_todas()],
        "headers": [
            {"source": "/(.*)", "headers": [{"key": k, "value": v} for k, v in seguridad.items()]},
            {"source": "/assets/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
        ],
    }
    (SALIDA / "vercel.json").write_text(json.dumps(vercel, ensure_ascii=False, indent=2), encoding="utf-8")
    # Copia en la raíz del proyecto: si en Vercel el "Root Directory" quedó en la raíz del repositorio,
    # esta configuración le indica que publique la carpeta public/ sin compilar nada.
    raiz_vercel = {"framework": None, "buildCommand": "", "installCommand": "", "outputDirectory": "public", **vercel}
    (RAIZ / "vercel.json").write_text(json.dumps(raiz_vercel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (SALIDA / "_headers").write_text(
        "/*\n" + "".join(f"  {k}: {v}\n" for k, v in seguridad.items()) +
        "\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n", encoding="utf-8")

    print(f"Listo: {len(mapa)} URL indexables en {SALIDA.relative_to(RAIZ.parent)}/ "
          f"({'con' if BORRADORES else 'sin'} borradores, versión de assets {VERSION}).")


if __name__ == "__main__":
    construir()
