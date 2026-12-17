"""Reemplaza el «Plan de 7 días» de un laboratorio por un recorrido por momentos (componente data-lab-recorrido).

Uso desde otro script:
    from herramientas.recorridos import aplicar
    aplicar("gestalt-contacto", {"bajada": "...", "fases": [ {...}, ... ]})

Cada fase: m (nombre del momento), t (título), c (cuerpo en HTML), s (si se traba), a (cuándo pasar al siguiente;
en la última fase, qué sigue), e (texto guía del cuadro de notas).
"""
import html
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PAGINAS = RAIZ / "contenido" / "paginas"


def _fase(clave, n, total, f):
    ultima = n == total
    rotulo = "Y después:" if ultima else "Cuándo pasar al siguiente:"
    cuerpo = "\n".join("              " + linea for linea in f["c"].strip().splitlines())
    e = html.escape(f["e"], quote=True)
    traba = f'              <details><summary>Si se traba</summary><p>{f["s"]}</p></details>\n' if f.get("s") else ""
    return f'''          <li class="lab-fase" data-fase>
            <p class="lab-fase__momento">Momento {n} · {f["m"]}</p>
            <h3>{f["t"]}</h3>
            <div class="lab-fase__cuerpo">
{cuerpo}
{traba}            </div>
            <label class="visualmente-oculto" for="rc-{clave}-{n}">{e}</label>
            <textarea class="lab-texto" id="rc-{clave}-{n}" rows="3" placeholder="{e}" data-fase-nota></textarea>
            <p class="lab-fase__senal"><strong>{rotulo}</strong> {f["a"]}</p>
            <label class="lab-fase__hecha"><input type="checkbox" data-fase-hecha> Ya lo transité (podés volver cuando quieras)</label>
          </li>
'''


def seccion(clave, num, datos):
    fases = datos["fases"]
    total = len(fases)
    titulo = datos.get("titulo", "Un recorrido propio")
    return f'''    <section class="lab-estacion revelar" id="recorrido" aria-labelledby="t-recorrido">
      <p class="lab-estacion__num">{num}</p>
      <h2 id="t-recorrido">{titulo}</h2>
      <p class="lab-estacion__bajada">{datos["bajada"]} Lo que escribas queda solo en este navegador.</p>
      <div class="lab-tarjeta" data-lab-recorrido="{clave}" data-recorrido-titulo="{html.escape(datos.get("nombre", "Recorrido"), quote=True)}">
        <ol class="lab-recorrido">
{"".join(_fase(clave, i + 1, total, f) for i, f in enumerate(fases))}        </ol>
        <p class="lab-recorrido__progreso" data-recorrido-progreso aria-live="polite">Estás en el momento 1 de {total}.</p>
        <div class="lab-acciones"><button class="boton boton--chico" type="button" data-recorrido-bajar>Descargar mis notas</button><button class="boton boton--secundario boton--chico" type="button" data-recorrido-reiniciar>Empezar de nuevo</button></div>
      </div>
    </section>
'''


def aplicar(slug, datos):
    ruta = PAGINAS / f"laboratorio-{slug}.html"
    s = ruta.read_text(encoding="utf-8")
    # El plan es la sección id="siete-dias"; si no existe, el último data-lab-plan que no sea una lista de casillas
    # (las listas llevan data-lab-plan-unidad="").
    sd = s.find('id="siete-dias"')
    rec = s.find('<section class="lab-estacion revelar" id="recorrido"')
    if rec >= 0:
        # Ya tiene recorrido: se reescribe en el mismo lugar.
        m = s.find("data-lab-recorrido=", rec)
    elif sd >= 0:
        m = s.find("data-lab-plan=", sd)
    else:
        candidatos = [x.start() for x in re.finditer(r"data-lab-plan=", s)
                      if 'data-lab-plan-unidad=""' not in s[x.start():s.find(">", x.start())]]
        m = candidatos[-1] if candidatos else -1
    if m < 0:
        raise SystemExit(f"{slug}: no tiene plan de 7 días")
    ini = s.rfind("<section", 0, m)
    ini = s.rfind("\n", 0, ini) + 1
    fin = s.find("</section>", m) + len("</section>")
    fin = s.find("\n", fin) + 1
    viejo = s[ini:fin]
    idm = re.search(r'id="([^"]+)"', viejo)
    num = re.search(r'lab-estacion__num">([^<]*)<', viejo)
    clave = slug
    s = s[:ini] + seccion(clave, num.group(1) if num else "", datos) + s[fin:]
    if idm:
        s = re.sub(r'<a href="#' + re.escape(idm.group(1)) + r'">[^<]*</a>',
                   f'<a href="#recorrido">{datos.get("titulo", "Un recorrido propio")}</a>', s)
    s = re.sub(r"(?i)\bun plan de (5|7|cinco|siete) días\b", "un recorrido propio", s)
    s = re.sub(r"(?i)\bplan de (5|7|cinco|siete) días\b", "recorrido propio", s)
    # Si la descripción supera 160 caracteres, «un recorrido propio» pasa a «un recorrido».
    d = re.search(r'"descripcion": "([^"]*)"', s)
    if d and len(d.group(1)) > 160:
        s = s[:d.start(1)] + d.group(1).replace("un recorrido propio", "un recorrido") + s[d.end(1):]
    ruta.write_text(s, encoding="utf-8")
    # Descripción del índice de laboratorios en build.py.
    b = RAIZ / "build.py"
    t = b.read_text(encoding="utf-8")
    patron = re.compile(r'("ruta": "/laboratorio-' + re.escape(slug) + r'/"[^{}]*?"descripcion": ")([^"]*)(")', re.S)
    mm = patron.search(t)
    if mm and re.search(r"(?i)plan de (5|7|cinco|siete) días", mm.group(2)):
        nueva = re.sub(r"(?i)\bun plan de (5|7|cinco|siete) días\b", "un recorrido propio", mm.group(2))
        nueva = re.sub(r"(?i)\bplan de (5|7|cinco|siete) días\b", "recorrido propio", nueva)
        t = t[:mm.start(2)] + nueva + t[mm.end(2):]
        b.write_text(t, encoding="utf-8")
