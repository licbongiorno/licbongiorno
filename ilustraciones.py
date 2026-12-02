"""Sistema de ilustración editorial de Lo Que Te Habita.

Cada artículo recibe una ilustración vectorial propia, generada a partir de:
  - su DISCIPLINA (paleta, textura de fondo, personalidad visual), y
  - su MOTIVO conceptual (la forma protagonista: apego, sinapsis, microbiota…),
  - una SEMILLA derivada del slug, que varía composición, cantidades y acentos.

Reglas (ver docs/08-SISTEMA-VISUAL.md): una sola forma protagonista, un acento terracota,
mucho aire; nada de cerebros flotantes, personas meditando ni iconografía médica genérica.
Cada imagen declara su TIPO (ilustración conceptual / esquema simplificado / figura
perceptiva / figura simbólica) para no hacer pasar una metáfora por anatomía.

Uso desde build.py:   import ilustraciones as IL; IL.asignar(ARTICULOS); IL.svg(slug, "portada")
Uso para redes:       python3 ilustraciones.py og > lista.json   (lo usa herramientas/generar_og_articulos.js)
"""
import hashlib
import json
import math
import random
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent

# --------------------------------------------------------------------------- formatos
FORMATOS = {
    "portada": (1600, 800),   # cabecera del artículo (2:1; en móvil se recorta a 3:2)
    "mini": (600, 400),       # tarjetas de listados y búsqueda (3:2)
    "og": (600, 630),         # panel ilustrado de la imagen para redes (1200×630)
    "cuadro": (800, 800),     # ilustración interna {{ilustracion:motivo}}
}
GROSOR = {"portada": 1.0, "mini": 2.0, "og": 1.35, "cuadro": 1.1}

# --------------------------------------------------------------------------- disciplinas
# fondo, tinta (línea), pri (forma protagonista), sec (textura / velos), acc (acento), extra (segundo color)
DISCIPLINAS = {
    "psicologia":    dict(nombre="Psicología", textura="curvas", fondo="#F6F1EB", tinta="#3B3F35", pri="#A3B18A", sec="#E3D8C8", acc="#F4A261", extra="#C9B79C"),
    "neuro":         dict(nombre="Neurociencias", textura="puntos", fondo="#EEF0EB", tinta="#2F3B3A", pri="#6F8F8A", sec="#CBD5D0", acc="#F4A261", extra="#A3B18A"),
    "biologia":      dict(nombre="Biología y evolución", textura="estipulado", fondo="#F1F1E4", tinta="#353A26", pri="#7A8F3C", sec="#DCDDC2", acc="#E07A5F", extra="#B9C48A"),
    "filosofia":     dict(nombre="Filosofía y humanidades", textura="trama", fondo="#F3EFE8", tinta="#33302B", pri="#8C8578", sec="#DDD6CA", acc="#D9734E", extra="#AFAFAF"),
    "sociales":      dict(nombre="Ciencias sociales", textura="red", fondo="#F4EEE7", tinta="#3A3438", pri="#8E7C8C", sec="#E2D7D4", acc="#F4A261", extra="#A3B18A"),
    "antropologia":  dict(nombre="Antropología y culturas", textura="patron", fondo="#F5ECE0", tinta="#3D3127", pri="#B07D4F", sec="#E8D9C4", acc="#6F8F6A", extra="#D9A86C"),
    "arquitectura":  dict(nombre="Arquitectura y espacios", textura="perspectiva", fondo="#EFEDE8", tinta="#2F3436", pri="#7D8C93", sec="#D7D8D4", acc="#F4A261", extra="#C9C2B4"),
    "alimentacion":  dict(nombre="Alimentación y digestión", textura="estipulado", fondo="#F6EFE4", tinta="#3E3226", pri="#C98B5A", sec="#EBDDC9", acc="#7A9A6B", extra="#E3B987"),
    "arte":          dict(nombre="Arte y creatividad", textura="manchas", fondo="#F7F0E8", tinta="#362F2B", pri="#D07A5C", sec="#EBDCCF", acc="#5B7F95", extra="#E9B872"),
    "espiritualidad": dict(nombre="Espiritualidad y contemplación", textura="estrellas", fondo="#1F2522", tinta="#ECE6DA", pri="#A3B18A", sec="#36413B", acc="#F4B97F", extra="#7E8F86", oscuro=True),
    "historia":      dict(nombre="Historia de la psicología", textura="lamina", fondo="#F1E8DA", tinta="#3E3123", pri="#8A6F4E", sec="#E2D4BE", acc="#B5543A", extra="#B8A07E"),
    "evaluacion":    dict(nombre="Evaluación y medición", textura="milimetrado", fondo="#F4F3EE", tinta="#2E3538", pri="#6E7F8C", sec="#DADDD8", acc="#F4A261", extra="#A3B18A"),
    "salud":         dict(nombre="Salud y cuerpo", textura="ondas", fondo="#F2F1EA", tinta="#2F3A36", pri="#7FA39A", sec="#D5DED8", acc="#E76F51", extra="#A3B18A"),
    "tecnologia":    dict(nombre="Tecnología y vida digital", textura="pixeles", fondo="#ECEEEF", tinta="#2A3238", pri="#5F7480", sec="#D3D8DB", acc="#F4A261", extra="#A3B18A"),
    "naturaleza":    dict(nombre="Naturaleza y ambiente", textura="curvas", fondo="#EEF1E6", tinta="#2F3A2A", pri="#6B8F5E", sec="#D3DCC6", acc="#F4A261", extra="#B9C48A"),
    "comunicacion":  dict(nombre="Comunicación y lenguaje", textura="ondas", fondo="#F3EEE9", tinta="#352F38", pri="#8D7B9E", sec="#DFD7DF", acc="#F4A261", extra="#A3B18A"),
}
OSCURO = dict(fondo="#1E2421", tinta="#E9E4DA", sec="#343E39")

# áreas de contenido/disciplinas.json → disciplina visual
AREA_A_DISC = {"salud": "salud", "espacios": "arquitectura", "alimentacion": "alimentacion", "tecnologia": "tecnologia",
               "sociales": "sociales", "comunicacion": "comunicacion", "arte": "arte", "naturaleza": "naturaleza",
               "vida": "biologia", "humanidades": "filosofia"}
CATEGORIA_A_DISC = {"Historia de la psicología": "historia", "Meditación y respiración": "espiritualidad",
                    "Evaluación psicológica": "evaluacion", "Eneagrama": "espiritualidad"}
CLAVES_DISC = {
    "neuro": "neuro cerebr sinap neurona dopamin serotonin cortex corteza amigdala hipocamp neurotransm plasticidad",
    "biologia": "evoluci darwin genet genoma adn epigen especie primate etolog animal biolog celula",
    "filosofia": "filosof etica estoic existencial socrat platon aristotel nietzsche kierkegaard spinoza moral fenomenolog",
    "sociales": "sociedad sociolog colectivos instituc grupo masas politic trabajo organizac comunidad clase",
    "antropologia": "antropolog cultura ritual rito mito indigena tribu chaman filipin japones persa africa andin oriental pueblos",
    "arquitectura": "arquitect espacio urban ciudad vivienda hogar casa neuroarquitect diseno",
    "alimentacion": "aliment comer comida dieta nutric hambre intestin microbiot digest gastro sabor",
    "arte": "arte artist pintura musica danza teatro poesia literatura cine creativ escritura",
    "espiritualidad": "espiritual medita contempla zen budis tao sufi yoga mistic oracion alma sagrad mindfulness",
    "evaluacion": "test evaluaci psicometr escala medicion cociente diagnost entrevista inventario",
    "salud": "salud medic enfermedad dolor cronic inmun hormona cardi cancer psicosomat cuerpo",
    "tecnologia": "digital tecnolog pantalla internet redes_sociales inteligencia_artificial videojueg algoritmo app celular",
    "naturaleza": "naturaleza bosque ecolog clima ambiental planta jardin verde",
    "comunicacion": "lenguaje comunicaci palabra narrat conversa voz lectura",
}

# --------------------------------------------------------------------------- motivos
# id: (disparadores, tipo, descripción para el texto alternativo, oscuro)
TIPOS = {
    "conceptual": ("Ilustración conceptual", "Metáfora visual: no representa anatomía ni datos."),
    "esquema": ("Esquema simplificado", "Representación simplificada, no está a escala."),
    "percepcion": ("Figura perceptiva", "Figura clásica de la psicología de la percepción."),
    "simbolo": ("Figura simbólica", "Símbolo tradicional, no un modelo científico."),
}
MOTIVOS = {
    "eje": ("eje intestino-cerebro|eje intestino cerebro|psicogastro|nervio vago|vagal", "conceptual",
            "dos centros unidos por una vía ondulante con señales que viajan en ambos sentidos, como imagen de la comunicación entre intestino y cerebro", False),
    "eneagrama": ("eneagrama|eneatipo", "simbolo",
                  "la figura del eneagrama: un círculo con nueve puntos, un triángulo y una figura de seis puntas", False),
    "kanizsa": ("percepci|ilusion optica|ilusiones opticas|ilusiones visuales|percepcion visual", "percepcion",
                "un triángulo de Kanizsa: tres círculos recortados que hacen ver un triángulo que no está dibujado", False),
    "helice": ("genetic|genetica|genoma| adn|heredab|gemelos", "esquema",
               "una doble hélice de ADN con sus pares de bases, en esquema simplificado", False),
    "microbiota": ("microbio|microbiota|bacteria|intestin|digest|gastro", "conceptual",
                   "un ecosistema de microorganismos diversos sobre un borde ondulado, como imagen de la microbiota", False),
    "sinapsis": ("sinapsis|sinaptic|neurotransm|dopamin|serotonin|circuito de recompensa|psicofarmac|antidepresiv", "esquema",
                 "una sinapsis: una terminal con vesículas que liberan mensajeros hacia la membrana de otra neurona", False),
    "plasticidad": ("plasticidad|neuroplast|aprendizaje|neurogenesis", "esquema",
                    "una neurona con sus dendritas y su axón, y una conexión nueva que se forma", False),
    "neurona": ("neurona|neuro|cerebr|cortex|corteza|amigdala|hipocamp|cognitiva social", "esquema",
                "una red de neuronas simplificadas, con sus cuerpos celulares y prolongaciones", False),
    "evolucion": ("evoluci|darwin|especie|seleccion natural|primate|ancestr|etolog|homo sapiens", "esquema",
                  "un árbol filogenético ilustrativo que se ramifica desde un ancestro común", False),
    "celulas": ("celula|inmun|inflama|hormona|endocrin|psicosomat|cancer|dolor|cardi|corazon|enfermedad|piel|odontolog", "conceptual",
                "células vecinas con sus núcleos, como imagen del cuerpo que también participa de la vida psíquica", False),
    "psicometria": ("psicometr|test |tests|htp|proyectiv|rorschach|escala|medicion|cociente|inteligencia|evaluaci|baremo|estadistic|inventario", "esquema",
                    "una curva normal teórica con sus desvíos marcados", False),
    "familia": ("familia|genograma|hermano|padres|sistemic|constelaciones|herencia familiar|transgeneracional", "esquema",
                "un genograma simple: una pareja y sus hijos en notación estándar", False),
    "pareja": ("pareja|amor |enamor|celos|infidel|sexualidad|erotic|romant", "conceptual",
               "dos círculos que se superponen y comparten una zona en común", False),
    "apego": ("apego|vincul|bebe|madre|crianza|materna|sosten|winnicott|bowlby|holding", "conceptual",
              "una forma orgánica que sostiene a otra más pequeña, rodeada de contornos que la protegen", False),
    "kintsugi": ("trauma|abuso|violencia|postraum|resilien|herida|maltrato|reparaci", "conceptual",
                 "una forma quebrada cuyas grietas están unidas con un trazo luminoso, como en el kintsugi", False),
    "duelo": ("duelo|perdida|muerte|morir|luto|viudez|mascota", "conceptual",
              "un círculo incompleto y el fragmento que se separa, con la huella tenue de lo que falta", False),
    "ansiedad": ("ansiedad|panico|angustia|fobia|miedo|preocupa|estres|burnout|agotamiento|obsesi|toc", "conceptual",
                 "un núcleo rodeado de líneas tensas y apretadas, y una línea más amplia y serena por fuera", False),
    "respiracion": ("respira|relaja|calma|regulaci|vagal|coherencia", "conceptual",
                    "ondas lentas y amplias que se suceden como un ritmo de respiración", False),
    "sueno": ("sueno|suenos|dormir|insomnio|pesadilla|onir|nocturn", "conceptual",
              "una luna creciente sobre ondas lentas, en un fondo nocturno", True),
    "inconsciente": ("inconsciente|psicoanal|freud|lacan|represi|defensa|pulsion|latente|klein|transferencia", "conceptual",
                     "una pequeña forma sobre una línea de agua y una forma mucho mayor, en capas, debajo", True),
    "arquetipos": ("arquetip|jung|mandala|simbolo|sombra|anima|individuaci|mito|alquimi|sincronic", "conceptual",
                   "un patrón concéntrico de pétalos repetidos alrededor de un centro, como imagen de formas compartidas", True),
    "memoria": ("memoria|recuerd|olvid|alzheimer|demencia|nostalgia|autobiograf", "conceptual",
                "huellas superpuestas de una misma forma que se van desvaneciendo", False),
    "depresion": ("depresi|animo|melancol|desesperanz|tristeza|distimia", "conceptual",
                  "una forma pesada en la parte baja y una pequeña luz que asciende sobre ella", False),
    "emocion": ("emoci|afect|sentimiento|enojo|ira|alegria|verguenza|culpa|envidia|asco|sorpresa", "conceptual",
                "formas translúcidas de distintos colores que se superponen y mezclan", False),
    "identidad": ("identidad|autoestima|personalidad|rasgo|caracter|narcis|self|autoconcepto|yo ", "conceptual",
                  "contornos concéntricos irregulares, como una huella digital única", False),
    "cognicion": ("cognitiv|pensamiento|sesgo|creencia|razonam|decisi|heurist|atencion|metacogni|distorsion", "conceptual",
                  "una trama de puntos atravesada por un recorrido elegido entre varios caminos posibles", False),
    "conducta": ("conduct|habito|refuerzo|condicion|skinner|pavlov|watson|exposicion|activacion", "conceptual",
                 "un ciclo de nodos unidos por flechas curvas", False),
    "lenguaje": ("lenguaje|comunicaci|palabra|narrat|escritura|lectura|voz|conversa|dialogo|asertiv", "conceptual",
                 "dos fuentes de ondas que se encuentran y se superponen en el medio", False),
    "escucha": ("terapia|psicoterap|terapeut|consulta|escucha|clinic|encuadre|alianza", "conceptual",
                "dos arcos enfrentados cuyas ondas se encuentran en un espacio compartido", False),
    "ciclo": ("infancia|adolesc|vejez|envejec|ciclo vital|desarrollo|edad|adultez|transicion|crisis vital|jubila", "conceptual",
              "una espiral que se abre con marcas a lo largo de su recorrido, como imagen del ciclo vital", False),
    "juego": ("juego|ludic|nino|ninos|ninez|jugar", "conceptual",
              "formas geométricas simples apiladas en equilibrio, como piezas de un juego", False),
    "adiccion": ("adicci|consumo|alcohol|droga|apuesta|ludopat|compulsi|dependencia", "conceptual",
                 "una espiral que se cierra sobre sí misma y una línea que encuentra la salida", False),
    "grupo": ("grupo|social|sociedad|comunidad|colectiv|instituc|masas|organizac|trabajo|politic|lewin|clase", "conceptual",
              "una red de nodos de distintos tamaños unidos entre sí", False),
    "ritual": ("ritual|rito|antropolog|tribu|chaman|cultura|indigena|pueblos|ancestral|ceremoni", "conceptual",
               "un círculo de marcas alrededor de un centro encendido, con una guarda de motivos repetidos", False),
    "oriente": ("zen|tao|budis|sufi|yoga|hindu|vedant|confuci|zhuang|japon|china|india|persa|filipin|naikan|morita", "conceptual",
                "cordones de montañas superpuestos entre la niebla y un sol bajo", False),
    "meditacion": ("medita|contempla|mindfulness|atencion plena|silencio|ecuanimidad|compasion", "conceptual",
                   "un ensō, el círculo de un solo trazo, con un punto de luz en su interior", True),
    "espacio": ("arquitect|espacio|ciudad|urban|casa|hogar|vivienda|habitacion|ambiente construido|luz natural", "conceptual",
                "un recinto en perspectiva con una abertura por la que entra la luz", False),
    "naturaleza": ("naturaleza|bosque|ecolog|clima|planta|jardin|verde|ecoansiedad|paisaje", "conceptual",
                   "una hoja con sus nervaduras sobre curvas de nivel de un paisaje", False),
    "alimento": ("aliment|comer|comida|dieta|nutric|hambre|apetito|sabor|cocina|gastronom", "conceptual",
                 "semillas y granos dispuestos en anillos alrededor de un centro", False),
    "musica": ("musica|sonido|ruido|canto|musicoterap|ritmo", "conceptual",
               "ondas sonoras que se ensanchan y se cruzan", False),
    "arte": ("arte|artist|pintura|danza|teatro|poesia|literatura|cine|creativ|arteterap|fotograf", "conceptual",
             "trazos gestuales de pincel y manchas de color", False),
    "digital": ("digital|tecnolog|pantalla|internet|redes sociales|inteligencia artificial|videojueg|algoritmo|app|celular|virtual", "conceptual",
                "una grilla de píxeles que se disuelve en formas orgánicas", False),
    "diversidad": ("genero|diversidad|lgbt|trans|queer|orientacion sexual|migra|intercultural", "conceptual",
                   "bandas ondulantes de distintos colores que se entrelazan", False),
    "movimiento": ("deporte|ejercicio|movimiento|corporal|caminar|actividad fisica", "conceptual",
                   "estelas de movimiento en arco con un punto que avanza", False),
    "dualidad": ("dualidad|mente y cuerpo|conflicto|ambivalen|contradic|opuestos|polaridad", "conceptual",
                 "un círculo dividido por una curva en dos mitades que se complementan", False),
    "sentido": ("sentido|existenc|libertad|filosof|etica|moral|verdad|alma|espiritual|suicid|esperanza|vocacion|proposito", "conceptual",
                "un horizonte con un sol bajo y un camino que se abre hacia él", True),
    "mundo": ("", "conceptual", "capas orgánicas superpuestas con una pequeña forma luminosa en su interior, como imagen del mundo interno", False),
}


# Ajustes editoriales: prefijo de slug → motivo, cuando las palabras clave engañan (p. ej. «Gestalt» terapia ≠ percepción).
AJUSTES = {
    "stanislav-grof": "arquetipos",
    "wilhelm-wundt": "cognicion",
    "crisis-espiritual": "sentido",
    "bypass-espiritual": "meditacion",
    "fernando-ulloa": "grupo",
    "neurastenia-y-somatiza": "celulas",
    "abraham-maslow": "sentido",
    "albert-bandura": "conducta",
    "alfred-adler": "grupo",
    "bioetica-y-psicologia": "sentido",
    "ortega-y-unamuno": "sentido",
    "psicologia-criminologi": "grupo",
    "terapias-asistidas-con": "naturaleza",
    "psicologia-del-color": "arte",
    "immanuel-kant": "cognicion",
    "margaret-mahler": "apego",
    "etica-contemporanea": "sentido",
    "psicologo-o-psiquiatra": "escucha",
    "maurice-merleau-ponty": "kanizsa",
    "wittgenstein-popper": "cognicion",
    "hikikomori": "espacio",
    "bluma-zeigarnik": "memoria",
    "cultura-de-la-imagen": "digital",
    "michael-balint": "escucha",
    "psicologia-de-ambiente": "naturaleza",
    "mejor-version-posible": "sentido",
    "qigong-y-tai-chi": "movimiento",
    "acupuntura-y-salud": "celulas",
    "nunchi": "grupo",
    "maat-orden": "dualidad",
    "s-m-la-mujer": "neurona",
    "psicologia-odontologic": "celulas",
    "psicologia-del-humor": "emocion",
    "acoso-escolar": "grupo",
    "ujamaa": "grupo",
    "psicologia-de-los-medi": "digital",
    "joik-y-la": "musica",
    "alexander-lowen": "movimiento",
    "hygge-lagom": "espacio",
    "hakomi": "meditacion",
    "yin-y-yang": "dualidad",
    "etapas-de-la-fe": "ciclo",
    "fortalezas-humanidad": "grupo",
    "experiencia-mistica": "sentido",
    "gregory-bateson": "lenguaje",
    "andre-green": "inconsciente",
    "psicologia-ambiental": "naturaleza",
    "tonglen": "meditacion",
    "silvia-bleichmar": "inconsciente",
    "el-alma-en-el-antiguo": "sentido",
    "hesicasmo": "meditacion",
    "rostro-y-corazon": "ritual",
    "william-james": "cognicion",
    "aristoteles": "sentido",
    "john-locke": "cognicion",
    "psicologia-economica": "cognicion",
    "mencio-y-xunzi": "oriente",
    "el-cinismo-de-diogenes": "sentido",
    "martin-heidegger": "sentido",
    "al-razi": "celulas",
    "friendship-bench": "escucha",
    "hipocrates-galeno": "celulas",
    "mistica-cristiana": "sentido",
    "cronobiologia": "sueno",
    "rene-spitz": "apego",
    "rene-descartes": "dualidad",
    "huarte-de-san-juan": "identidad",
    "hermeneutica-y": "lenguaje",
    "filosofia-de-la-mente": "dualidad",
    "marion-woodman": "arquetipos",
    "eric-berne": "lenguaje",
    "psicologia-hospitalari": "celulas",
    "mohismo-y-legalismo": "oriente",
    "yo-tu-y-yo-ello": "lenguaje",
    "la-soledad": "mundo",
    "kazimierz-dabrowski": "kintsugi",
    "ibuanyidanda": "grupo",
    "yanantin": "dualidad",
    "hannah-arendt": "grupo",
    "martin-seligman": "conducta",
    "butan-y-la": "sentido",
    "mentalidad-de-crecimie": "plasticidad",
    "estructuralismo-y-func": "cognicion",
    "ken-wilber": "arquetipos",
    "psicologia-transperson": "sentido",
    "transiciones-vitales": "ciclo",
    "pragmatismo-comunitari": "grupo",
    "psicologia-del-transit": "espacio",
    "psicologia-de-la-paz": "grupo",
    "la-motivacion": "movimiento",
    "la-cabala": "arquetipos",
    "procrastinacion": "conducta",
    "epicuro": "sentido",
    "fortalezas-justicia": "grupo",
    "cosmopolitismo-estoico": "grupo",
    "simplicidad-voluntaria": "naturaleza",
    "jose-ingenieros": "evolucion",
    "interocepcion": "respiracion",
    "emdr": "kintsugi",
    "el-cuerpo-lleva": "kintsugi",
    "trastorno-limite": "emocion",
    "danza-movimiento": "movimiento",
    "musicoterapia": "musica",
    "dramaterapia": "arte",
    "psicodrama": "arte",
    "terapia-horticola": "naturaleza",
    "cocina-terapeutica": "alimento",
    "fotografia-terapeutica": "arte",
    "realidad-virtual": "digital",
    "terapia-con-psicodelic": "sinapsis",
    "lojong": "meditacion",
    "sowa-rigpa": "oriente",
    "psicoterapia-taoista": "oriente",
    "dadirri": "naturaleza",
    "el-noble-camino": "oriente",
    "terapia-de-esquemas": "cognicion",
    "hipnosis-clinica": "inconsciente",
    "psicoterapia-sensoriom": "movimiento",
    "frantz-fanon": "grupo",
    "teoria-de-la-actividad": "conducta",
    "rubinstein-y": "cognicion",
    "avicena": "celulas",
    "maimonides": "celulas",
    "botho-hunhu": "grupo",
    "impermanencia": "oriente",
    "teosofia": "arquetipos",
    "kohlberg": "ciclo",
    "simone-de-beauvoir": "identidad",
    "jacob-levy-moreno": "arte",
    "psicologia-de-la-ferti": "ciclo",
}


def _norm(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    return " " + "".join(c for c in t if unicodedata.category(c) != "Mn") + " "


_REX = {k: [x for x in v[0].split("|") if x] for k, v in MOTIVOS.items()}


def _puntajes(campos, claves):
    pts = {}
    for k, lista in claves.items():
        s = 0
        for texto, peso in campos:
            s += peso * sum(1 for x in lista if x in texto)
        if s:
            pts[k] = s
    return pts


# --------------------------------------------------------------------------- asignación
PERFILES = {}
TOPE_MOTIVO = 34


def _areas_de_campos():
    p = RAIZ / "contenido/disciplinas.json"
    if not p.exists():
        return {}
    d = json.loads(p.read_text(encoding="utf-8"))
    return {c["articulo"]: c["area"] for c in d.get("campos", []) if c.get("articulo")}


def asignar(articulos):
    """Asigna disciplina, motivo, tipo y texto alternativo a cada artículo (en orden, determinista)."""
    PERFILES.clear()
    areas = _areas_de_campos()
    claves_disc = {k: [x.replace("_", " ") for x in v.split()] for k, v in CLAVES_DISC.items()}
    usados = {}
    for a in articulos:
        slug = a["archivo"][:-3]
        campos = [(_norm(a.get("titulo")), 3), (_norm(a.get("palabras_clave")), 2), (_norm(a.get("resumen")), 1)]
        # disciplina
        disc = a.get("disciplina", "").strip()
        if disc not in DISCIPLINAS:
            disc = AREA_A_DISC.get(areas.get(slug, ""), "")
        if not disc:
            disc = CATEGORIA_A_DISC.get(a.get("categoria", ""), "")
        if not disc:
            pts = _puntajes(campos, claves_disc)
            mejor = max(pts.items(), key=lambda kv: kv[1], default=(None, 0))
            disc = mejor[0] if mejor[1] >= 4 else "psicologia"
        # motivo
        mot = a.get("motivo", "").strip()
        if mot not in MOTIVOS:
            mot = next((v for k, v in AJUSTES.items() if slug.startswith(k)), "")
        if mot not in MOTIVOS:
            pts = _puntajes(campos, _REX)
            orden = sorted(pts.items(), key=lambda kv: (-kv[1], list(MOTIVOS).index(kv[0])))
            mot = "mundo"
            for k, v in orden:
                if usados.get(k, 0) < TOPE_MOTIVO or v >= 6 or k == orden[0][0] and len(orden) == 1:
                    mot = k
                    break
        usados[mot] = usados.get(mot, 0) + 1
        _, tipo, desc, oscuro = MOTIVOS[mot]
        oscuro = oscuro or DISCIPLINAS[disc].get("oscuro", False)
        nombre_tipo = TIPOS[tipo][0]
        alt = a.get("ilustracion_alt") or f"{nombre_tipo}: {desc}."
        PERFILES[slug] = dict(slug=slug, disc=disc, motivo=mot, tipo=tipo, oscuro=oscuro, alt=alt,
                              disciplina=DISCIPLINAS[disc]["nombre"])
    return PERFILES


def perfil(slug):
    return PERFILES.get(slug)


def leyenda(p):
    nombre, nota = TIPOS[p["tipo"]]
    return nombre, nota


# --------------------------------------------------------------------------- primitivas
def _f(x):
    r = round(x)
    return str(int(r)) if abs(x - r) < .05 else f"{x:.1f}"


def _pts(pts):
    return " ".join(f"{_f(x)} {_f(y)}" for x, y in pts)


def _cerrada(pts):
    n = len(pts)
    d = f"M{_f(pts[0][0])} {_f(pts[0][1])}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{_pts([c1, c2, p2])}"
    return d + "Z"


def _abierta(pts):
    if len(pts) < 3:
        return f"M{_pts(pts[:1])}L{_pts(pts[1:])}"
    d = f"M{_f(pts[0][0])} {_f(pts[0][1])}"
    n = len(pts)
    for i in range(n - 1):
        p0, p1, p2 = pts[max(i - 1, 0)], pts[i], pts[i + 1]
        p3 = pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{_pts([c1, c2, p2])}"
    return d


class Lienzo:
    def __init__(self, slug, formato, p):
        self.W, self.H = FORMATOS[formato]
        self.formato = formato
        self.detalle = formato != "mini"
        semilla = int(hashlib.md5(slug.encode()).hexdigest()[:12], 16)
        self.R = random.Random(semilla)
        self.slug = slug
        self.id = "i" + hashlib.md5(slug.encode()).hexdigest()[:6]
        pal = dict(DISCIPLINAS[p["disc"]])
        if p["oscuro"] and not pal.get("oscuro"):
            pal.update(OSCURO)
        self.P = pal
        m = min(self.W, self.H)
        self.u = m * (.36 if formato != "portada" else .38)
        self.k = GROSOR[formato] * m / 800
        desplaz = {"portada": self.R.choice([-.1, -.05, .05, .1]), "og": 0, "mini": 0, "cuadro": 0}[formato]
        self.cx = self.W * (.5 + desplaz)
        self.cy = self.H * .5
        self.partes = []
        self.defs = []

    def sw(self, x=1.0):
        return _f(max(.6, 2.2 * self.k * x))

    def add(self, s):
        self.partes.append(s)

    def path(self, d, stroke=None, fill="none", w=1.0, op=None, extra=""):
        st = f' stroke="{stroke}" stroke-width="{self.sw(w)}"' if stroke else ""
        o = f' opacity="{op}"' if op is not None else ""
        self.add(f'<path d="{d}" fill="{fill}"{st}{o}{extra}/>')

    def circ(self, x, y, r, stroke=None, fill="none", w=1.0, op=None, extra=""):
        st = f' stroke="{stroke}" stroke-width="{self.sw(w)}"' if stroke else ""
        o = f' opacity="{op}"' if op is not None else ""
        self.add(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r)}" fill="{fill}"{st}{o}{extra}/>')

    def linea(self, x1, y1, x2, y2, stroke, w=1.0, op=None, extra=""):
        self.path(f"M{_f(x1)} {_f(y1)}L{_f(x2)} {_f(y2)}", stroke=stroke, w=w, op=op, extra=extra)

    def blob_pts(self, cx, cy, r, irr=.16, n=9, rot=None, sy=1.0):
        rot = self.R.uniform(0, 6.28) if rot is None else rot
        return [(cx + math.cos(rot + i * 6.283 / n) * r * (1 + self.R.uniform(-irr, irr)),
                 cy + math.sin(rot + i * 6.283 / n) * r * sy * (1 + self.R.uniform(-irr, irr))) for i in range(n)]

    def svg(self, alt=None, inline=False):
        cuerpo = "".join(self.partes)
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        fondo = f'<rect width="{self.W}" height="{self.H}" fill="{self.P["fondo"]}"/>'
        if inline:
            return (f'<svg class="ilus__svg" viewBox="0 0 {self.W} {self.H}" preserveAspectRatio="xMidYMid slice" role="img" '
                    f'aria-label="{alt}" stroke-linecap="round" stroke-linejoin="round">{defs}{fondo}{cuerpo}</svg>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" width="{self.W}" height="{self.H}" '
                f'stroke-linecap="round" stroke-linejoin="round">{defs}{fondo}{cuerpo}</svg>')


def _escalar(pts, cx, cy, f):
    return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]


# --------------------------------------------------------------------------- texturas por disciplina
def _textura(L):
    R, P, W, H = L.R, L.P, L.W, L.H
    t = P["textura"]
    dens = 1 if L.detalle else .45
    c = P["sec"]
    if t == "puntos":
        paso = max(W, H) / (40 if L.detalle else 22)
        d = "".join(f"M{_f(x * paso + R.uniform(-2, 2))} {_f(y * paso + R.uniform(-2, 2))}h0"
                    for x in range(int(W / paso) + 1) for y in range(int(H / paso) + 1) if R.random() < .8)
        L.path(d, stroke=c, w=1.6 / max(L.k, .5) * L.k * 1.4)
    elif t == "estipulado":
        n = int(W * H / 2600 * dens)
        d = "".join(f"M{_f(R.uniform(0, W))} {_f(R.uniform(0, H))}h0" for _ in range(n))
        L.path(d, stroke=c, w=1.5)
    elif t == "milimetrado":
        paso = max(W, H) / (64 if L.detalle else 32)
        d = "".join(f"M{_f(i * paso)} 0V{H}" for i in range(int(W / paso) + 1)) + "".join(f"M0 {_f(i * paso)}H{W}" for i in range(int(H / paso) + 1))
        L.path(d, stroke=c, w=.35, op=".9")
        d = "".join(f"M{_f(i * paso)} 0V{H}" for i in range(0, int(W / paso) + 1, 5)) + "".join(f"M0 {_f(i * paso)}H{W}" for i in range(0, int(H / paso) + 1, 5))
        L.path(d, stroke=c, w=.8)
    elif t == "trama":
        paso = max(W, H) / (70 if L.detalle else 36)
        ang = R.choice([1, -1])
        d = "".join(f"M{_f(i * paso)} 0l{_f(-ang * H)} {H}" for i in range(-int(H / paso), int((W + H) / paso)))
        L.path(d, stroke=c, w=.45, op=".7")
    elif t == "curvas":
        for j in range(3):
            cx, cy = R.uniform(0, W), R.uniform(0, H)
            base = L.blob_pts(cx, cy, max(W, H) * R.uniform(.25, .45), irr=.2, n=8)
            for f in (1, .82, .64, .46)[: 4 if L.detalle else 2]:
                L.path(_cerrada(_escalar(base, cx, cy, f)), stroke=c, w=.7)
    elif t == "perspectiva":
        fx, fy = L.cx + R.uniform(-W * .15, W * .15), H * R.uniform(.35, .5)
        n = 18 if L.detalle else 10
        d = "".join(f"M{_f(fx)} {_f(fy)}L{_f(fx + math.cos(a) * W)} {_f(fy + math.sin(a) * W)}" for a in [i * 6.283 / n for i in range(n)])
        L.path(d, stroke=c, w=.6)
    elif t == "red":
        pts = [(R.uniform(0, W), R.uniform(0, H)) for _ in range(int(40 * dens))]
        d = ""
        for i, (x, y) in enumerate(pts):
            j = min((k for k in range(len(pts)) if k != i), key=lambda k: (pts[k][0] - x) ** 2 + (pts[k][1] - y) ** 2)
            d += f"M{_f(x)} {_f(y)}L{_f(pts[j][0])} {_f(pts[j][1])}"
        L.path(d, stroke=c, w=.7)
        for x, y in pts:
            L.circ(x, y, 3 * L.k + 1, fill=c)
    elif t == "patron":
        for y0 in (H * .08, H * .92):
            paso = W / (36 if L.detalle else 18)
            h = paso * .5
            d = "M0 " + _f(y0) + "".join(f"L{_f(i * paso + paso / 2)} {_f(y0 - h)}L{_f((i + 1) * paso)} {_f(y0)}" for i in range(int(W / paso) + 1))
            L.path(d, stroke=c, w=1.1)
    elif t == "manchas":
        for _ in range(4):
            x, y = R.uniform(0, W), R.uniform(0, H)
            L.path(_cerrada(L.blob_pts(x, y, max(W, H) * R.uniform(.1, .22), irr=.35, n=7)), fill=c, op=".6")
    elif t == "estrellas":
        n = int(W * H / 5000 * dens)
        for _ in range(n):
            L.circ(R.uniform(0, W), R.uniform(0, H), R.uniform(.6, 2.2) * max(L.k, .5), fill=P["tinta"], op=_f(R.uniform(.15, .6) * 10 / 10) if False else f"{R.uniform(.12, .5):.2f}")
    elif t == "lamina":
        m = min(W, H) * .045
        L.add(f'<rect x="{_f(m)}" y="{_f(m)}" width="{_f(W - 2 * m)}" height="{_f(H - 2 * m)}" fill="none" stroke="{P["pri"]}" stroke-width="{L.sw(.8)}" opacity=".7"/>')
        m2 = m * 1.35
        L.add(f'<rect x="{_f(m2)}" y="{_f(m2)}" width="{_f(W - 2 * m2)}" height="{_f(H - 2 * m2)}" fill="none" stroke="{P["pri"]}" stroke-width="{L.sw(.4)}" opacity=".6"/>')
        n = int(W * H / 9000 * dens)
        d = "".join(f"M{_f(R.uniform(0, W))} {_f(R.uniform(0, H))}h0" for _ in range(n))
        L.path(d, stroke=c, w=1.4)
    elif t == "ondas":
        n = 9 if L.detalle else 5
        for i in range(n):
            y = H * (i + .5) / n
            amp, fr, fa = H * .015, R.uniform(2, 4), R.uniform(0, 6)
            pts = [(x, y + math.sin(x / W * fr * 6.28 + fa) * amp) for x in [W * j / 24 for j in range(25)]]
            L.path(_abierta(pts), stroke=c, w=.8)
    elif t == "pixeles":
        paso = max(W, H) / (48 if L.detalle else 26)
        for _ in range(int(70 * dens)):
            x, y = int(R.uniform(0, W) / paso) * paso, int(R.uniform(0, H) / paso) * paso
            L.add(f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(paso * .8)}" height="{_f(paso * .8)}" fill="{c}"/>')


# --------------------------------------------------------------------------- motivos
def m_mundo(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    base = L.blob_pts(cx, cy, u, irr=.2, n=8)
    cols = [P["sec"], P["extra"], P["pri"]]
    for i, f in enumerate((1.0, .74, .5)):
        ox, oy = R.uniform(-.08, .08) * u * i, R.uniform(-.08, .08) * u * i
        L.path(_cerrada(_escalar([(x + ox, y + oy) for x, y in base], cx, cy, f)), fill=cols[i], op=".55" if i < 2 else ".8", stroke=P["tinta"], w=.7)
    a = R.uniform(0, 6.28)
    L.circ(cx + math.cos(a) * u * .18, cy + math.sin(a) * u * .18, u * .08, fill=P["acc"])


def m_apego(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    base = L.blob_pts(cx, cy, u * .82, irr=.12, n=8)
    for i, f in enumerate((1.42, 1.24)):
        L.path(_cerrada(_escalar(base, cx, cy, f)), stroke=P["pri"], w=.7, op=".5" if i == 0 else ".8", extra=' stroke-dasharray="2 9"' if i == 0 else "")
    L.path(_cerrada(base), fill=P["pri"], op=".35", stroke=P["tinta"], w=1.1)
    ix, iy = cx + R.uniform(-.15, .15) * u, cy + u * R.uniform(.1, .25)
    L.path(_cerrada(L.blob_pts(ix, iy, u * .3, irr=.1, n=7)), fill=P["acc"], stroke=P["tinta"], w=.8)
    # la «mano» que sostiene: un arco debajo de la forma pequeña
    L.path(_abierta([(ix - u * .5, iy - u * .05), (ix - u * .3, iy + u * .38), (ix + u * .3, iy + u * .38), (ix + u * .5, iy - u * .05)]), stroke=P["tinta"], w=1.4)


def m_pareja(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    a = R.uniform(-.4, .4)
    d = u * R.uniform(.34, .46)
    r = u * .66
    x1, y1, x2, y2 = cx - math.cos(a) * d, cy - math.sin(a) * d, cx + math.cos(a) * d, cy + math.sin(a) * d
    L.defs.append(f'<clipPath id="{L.id}c"><circle cx="{_f(x1)}" cy="{_f(y1)}" r="{_f(r)}"/></clipPath>')
    L.circ(x1, y1, r, fill=P["pri"], op=".3")
    L.circ(x2, y2, r, fill=P["extra"], op=".35")
    L.circ(x2, y2, r, fill=P["acc"], op=".85", extra=f' clip-path="url(#{L.id}c)"')
    L.circ(x1, y1, r, stroke=P["tinta"], w=1.1)
    L.circ(x2, y2, r, stroke=P["tinta"], w=1.1)
    for i in range(3 if L.detalle else 1):
        L.circ(x1, y1, r * (1.12 + i * .1), stroke=P["pri"], w=.5, op=".5")
        L.circ(x2, y2, r * (1.12 + i * .1), stroke=P["extra"], w=.5, op=".5")


def m_familia(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    s = u * .2
    y1, y2 = cy - u * .42, cy + u * .42
    xa, xb = cx - u * .55, cx + u * .55

    def persona(x, y, varon, color, w=1.2, indice=False):
        if varon:
            L.add(f'<rect x="{_f(x - s / 2)}" y="{_f(y - s / 2)}" width="{_f(s)}" height="{_f(s)}" fill="{color}" stroke="{P["tinta"]}" stroke-width="{L.sw(w)}"/>')
            if indice:
                L.add(f'<rect x="{_f(x - s * .7)}" y="{_f(y - s * .7)}" width="{_f(s * 1.4)}" height="{_f(s * 1.4)}" fill="none" stroke="{P["tinta"]}" stroke-width="{L.sw(.7)}"/>')
        else:
            L.circ(x, y, s / 2, fill=color, stroke=P["tinta"], w=w)
            if indice:
                L.circ(x, y, s * .72, stroke=P["tinta"], w=.7)
    # unión de la pareja (línea horizontal que baja desde ambos)
    L.path(f"M{_f(xa)} {_f(y1 + s / 2)}V{_f(cy - u * .05)}H{_f(xb)}V{_f(y1 + s / 2)}", stroke=P["tinta"], w=1.1)
    persona(xa, y1, True, P["sec"])
    persona(xb, y1, False, P["sec"])
    n = R.randint(2, 4)
    xs = [cx - u * .9 + i * (u * 1.8 / (n - 1)) for i in range(n)]
    L.path(f"M{_f(cx)} {_f(cy - u * .05)}V{_f(cy + u * .12)}M{_f(xs[0])} {_f(cy + u * .12)}H{_f(xs[-1])}", stroke=P["tinta"], w=1.1)
    idx = R.randrange(n)
    for i, x in enumerate(xs):
        L.linea(x, cy + u * .12, x, y2 - s / 2, P["tinta"], w=1.1)
        persona(x, y2, R.random() < .5, P["acc"] if i == idx else P["pri"], indice=i == idx)
    if L.detalle:
        for x in (xa, xb):  # generación anterior, apenas sugerida
            L.linea(x, y1 - s / 2, x, y1 - u * .32, P["tinta"], w=.6, op=".4", extra=' stroke-dasharray="3 6"')


def m_grupo(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    n = R.randint(14, 22) if L.detalle else 11
    pts = [(cx + math.cos(a) * u * r * 1.35, cy + math.sin(a) * u * r) for a, r in
           [(R.uniform(0, 6.28), R.uniform(.15, 1.0) ** .7) for _ in range(n)]]
    d = ""
    for i, (x, y) in enumerate(pts):
        cerc = sorted(range(n), key=lambda k: (pts[k][0] - x) ** 2 + (pts[k][1] - y) ** 2)[1:3]
        for j in cerc:
            d += f"M{_f(x)} {_f(y)}L{_f(pts[j][0])} {_f(pts[j][1])}"
    L.path(_cerrada(L.blob_pts(cx, cy, u * 1.2, irr=.12, n=9, sy=.85)), fill=P["sec"], op=".5")
    L.path(d, stroke=P["tinta"], w=.8, op=".7")
    acentos = set(R.sample(range(n), 2))
    for i, (x, y) in enumerate(pts):
        r = u * R.uniform(.035, .09)
        L.circ(x, y, r, fill=P["acc"] if i in acentos else P["pri"], stroke=P["tinta"], w=.7)


def m_inconsciente(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    agua = cy - u * .42
    pts = [(x, agua + math.sin(x / 60) * u * .02) for x in [L.W * j / 30 for j in range(31)]]
    L.path(_abierta(pts), stroke=P["tinta"], w=.9, op=".8")
    base = L.blob_pts(cx, cy + u * .25, u * .9, irr=.15, n=9, sy=.75)
    for i, f in enumerate((1, .78, .56, .34)):
        L.path(_cerrada(_escalar(base, cx, cy + u * .25, f)), fill=P["pri"], op=f"{.16 + i * .12:.2f}", stroke=P["pri"], w=.6)
    L.path(_cerrada(L.blob_pts(cx + R.uniform(-.1, .1) * u, agua - u * .1, u * .2, irr=.15, n=6, sy=.6)), fill=P["pri"], stroke=P["tinta"], w=.8)
    L.circ(cx + R.uniform(-.25, .25) * u, cy + u * .4, u * .05, fill=P["acc"])


def m_arquetipos(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    n = R.choice([6, 8, 12])
    rot = R.uniform(0, 6.28)
    for anillo, (rr, lg, col) in enumerate(((u * .95, u * .32, P["pri"]), (u * .6, u * .26, P["extra"]), (u * .3, u * .14, P["acc"]))):
        if not L.detalle and anillo == 1:
            continue
        L.circ(cx, cy, rr, stroke=P["tinta"], w=.5, op=".5")
        for i in range(n):
            a = rot + i * 6.283 / n + (anillo % 2) * 3.1416 / n
            x, y = cx + math.cos(a) * (rr - lg * .5), cy + math.sin(a) * (rr - lg * .5)
            ang = math.degrees(a)
            L.add(f'<ellipse cx="{_f(x)}" cy="{_f(y)}" rx="{_f(lg * .5)}" ry="{_f(lg * .18)}" transform="rotate({_f(ang)} {_f(x)} {_f(y)})" '
                  f'fill="{col}" fill-opacity=".55" stroke="{P["tinta"]}" stroke-width="{L.sw(.5)}"/>')
    L.circ(cx, cy, u * .07, fill=P["acc"])


def m_sueno(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    r = u * .42
    mx, my = cx + u * R.uniform(-.2, .2), cy - u * .3
    L.defs.append(f'<mask id="{L.id}m"><rect width="{L.W}" height="{L.H}" fill="#fff"/><circle cx="{_f(mx + r * .45)}" cy="{_f(my - r * .2)}" r="{_f(r * .9)}" fill="#000"/></mask>')
    L.circ(mx, my, r * 1.6, fill=P["acc"], op=".07")
    L.circ(mx, my, r, fill=P["acc"], extra=f' mask="url(#{L.id}m)"')
    for i in range(5 if L.detalle else 3):
        y = cy + u * (.35 + i * .16)
        fr = 1.5 + i * .6
        pts = [(x, y + math.sin(x / L.W * fr * 6.28 + i) * u * .07 * (1 - i * .12)) for x in [L.W * j / 30 for j in range(31)]]
        L.path(_abierta(pts), stroke=P["pri"], w=1.1 - i * .12, op=f"{.9 - i * .14:.2f}")


def m_memoria(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    base = L.blob_pts(0, 0, u * .55, irr=.18, n=8)
    n = 6 if L.detalle else 4
    for i in range(n):
        dx, dy = (i - n / 2) * u * .22, (i - n / 2) * u * R.uniform(-.06, .06)
        pts = [(cx + x + dx, cy + y + dy) for x, y in base]
        ult = i == n - 1
        L.path(_cerrada(pts), fill=P["pri"] if not ult else "none", op=f"{.08 + i * .07:.2f}" if not ult else None,
               stroke=P["acc"] if ult else P["tinta"], w=1.4 if ult else .5, extra="" if ult else ' stroke-dasharray="1 5"')


def _neurona(L, x, y, esc, rot, color, terminales=True):
    R, P = L.R, L.P
    s = L.u * esc
    L.path(_cerrada(L.blob_pts(x, y, s * .2, irr=.18, n=6)), fill=color, stroke=P["tinta"], w=.9)
    L.circ(x, y, s * .07, fill=P["fondo"], stroke=P["tinta"], w=.5)

    def rama(x0, y0, a, lg, nivel):
        x1, y1 = x0 + math.cos(a) * lg, y0 + math.sin(a) * lg
        mx, my = (x0 + x1) / 2 + R.uniform(-.1, .1) * lg, (y0 + y1) / 2 + R.uniform(-.1, .1) * lg
        L.path(f"M{_f(x0)} {_f(y0)}Q{_f(mx)} {_f(my)} {_f(x1)} {_f(y1)}", stroke=P["tinta"], w=1.3 - nivel * .35)
        if nivel < (2 if L.detalle else 1):
            for da in (-.45, .4):
                rama(x1, y1, a + da + R.uniform(-.15, .15), lg * .62, nivel + 1)
    nd = R.randint(5, 7)
    for i in range(nd):
        a = rot + 3.1416 + (i - (nd - 1) / 2) * (4.2 / nd) + R.uniform(-.15, .15)
        rama(x + math.cos(a) * s * .18, y + math.sin(a) * s * .18, a, s * .38, 0)
    # axón con vainas de mielina
    ax = [(x + math.cos(rot) * s * t + math.sin(rot) * math.sin(t * 5) * s * .05,
           y + math.sin(rot) * s * t - math.cos(rot) * math.sin(t * 5) * s * .05) for t in [.18 + i * .1 for i in range(13)]]
    L.path(_abierta(ax), stroke=P["tinta"], w=1.1)
    if L.detalle:
        for i in range(1, len(ax) - 3, 2):
            (x0, y0), (x1, y1) = ax[i], ax[i + 1]
            L.linea(x0 + (x1 - x0) * .15, y0 + (y1 - y0) * .15, x1 - (x1 - x0) * .15, y1 - (y1 - y0) * .15, P["sec"] if not P.get("oscuro") else P["extra"], w=4.2)
    ex, ey = ax[-1]
    puntas = []
    if terminales:
        for da in (-.6, 0, .6):
            tx, ty = ex + math.cos(rot + da) * s * .2, ey + math.sin(rot + da) * s * .2
            L.linea(ex, ey, tx, ty, P["tinta"], w=.8)
            L.circ(tx, ty, s * .03, fill=P["acc"])
            puntas.append((tx, ty))
    return puntas


def m_plasticidad(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    rot = R.uniform(-.35, .35)
    puntas = _neurona(L, cx - math.cos(rot) * u * .7, cy - math.sin(rot) * u * .7, 1.25, rot, P["pri"])
    # segunda neurona apenas sugerida, y una conexión nueva en formación
    x2, y2 = cx + math.cos(rot) * u * 1.25, cy + math.sin(rot) * u * 1.25 + u * .25
    L.path(_cerrada(L.blob_pts(x2, y2, u * .16, irr=.18, n=6)), fill=P["extra"], stroke=P["tinta"], w=.7, op=".9")
    for tx, ty in puntas[:2]:
        L.path(f"M{_f(tx)} {_f(ty)}Q{_f((tx + x2) / 2)} {_f(ty + u * .25)} {_f(x2)} {_f(y2)}", stroke=P["acc"], w=1.2, extra=' stroke-dasharray="4 7"')


def m_neurona(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    n = R.randint(3, 5) if L.detalle else 3
    centros = []
    for i in range(n):
        a = i * 6.283 / n + R.uniform(-.3, .3)
        centros.append((cx + math.cos(a) * u * .75, cy + math.sin(a) * u * .55))
    for i, (x, y) in enumerate(centros):
        nx, ny = centros[(i + 1) % n]
        rot = math.atan2(ny - y, nx - x)
        _neurona(L, x, y, .55, rot, P["acc"] if i == 0 else P["pri"], terminales=True)


def m_sinapsis(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    # terminal presináptica (arriba) y membrana postsináptica (abajo)
    top = cy - u * .1
    L.path(f"M{_f(cx - u * .45)} {_f(cy - u * 1.2)}C{_f(cx - u * .45)} {_f(cy - u * .6)} {_f(cx - u * .9)} {_f(top)} {_f(cx - u * .5)} {_f(top)}"
           f"H{_f(cx + u * .5)}C{_f(cx + u * .9)} {_f(top)} {_f(cx + u * .45)} {_f(cy - u * .6)} {_f(cx + u * .45)} {_f(cy - u * 1.2)}",
           fill=P["pri"], op=".9", stroke=P["tinta"], w=1.1)
    bot = cy + u * .22
    L.path(f"M{_f(cx - u * 1.2)} {_f(bot + u * .1)}Q{_f(cx)} {_f(bot - u * .08)} {_f(cx + u * 1.2)} {_f(bot + u * .1)}V{_f(cy + u * 1.2)}H{_f(cx - u * 1.2)}Z",
           fill=P["extra"], op=".7", stroke=P["tinta"], w=1.1)
    # vesículas
    for _ in range(9 if L.detalle else 5):
        vx, vy = cx + R.uniform(-.35, .35) * u, cy + R.uniform(-.85, -.3) * u
        L.circ(vx, vy, u * .075, fill=P["fondo"], stroke=P["tinta"], w=.6)
        for __ in range(3):
            L.circ(vx + R.uniform(-.03, .03) * u, vy + R.uniform(-.03, .03) * u, u * .012, fill=P["acc"])
    # mensajeros en la hendidura y receptores
    for _ in range(14 if L.detalle else 8):
        L.circ(cx + R.uniform(-.45, .45) * u, R.uniform(top + u * .04, bot - u * .02), u * .018, fill=P["acc"])
    for i in range(7):
        rx = cx + (i - 3) * u * .14
        L.add(f'<rect x="{_f(rx - u * .02)}" y="{_f(bot - u * .03)}" width="{_f(u * .04)}" height="{_f(u * .07)}" rx="{_f(u * .01)}" fill="{P["tinta"]}"/>')


def m_evolucion(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    n = R.randint(6, 9) if L.detalle else 6
    hojas = [cx - u * 1.3 + i * u * 2.6 / (n - 1) for i in range(n)]
    tope, base = cy - u * .8, cy + u * .9
    nodos = [(x, tope) for x in hojas]
    resaltar = R.randrange(n)
    ruta = {resaltar}
    grupos = [[i] for i in range(n)]
    y = tope
    paso = (base - tope) / n
    while len(nodos) > 1:
        i = R.randrange(len(nodos) - 1)
        y = max(nodos[i][1], nodos[i + 1][1]) + paso * R.uniform(.7, 1.2)
        x = (nodos[i][0] + nodos[i + 1][0]) / 2
        g = grupos[i] + grupos[i + 1]
        en_ruta = resaltar in g
        for (nx, ny), gg in ((nodos[i], grupos[i]), (nodos[i + 1], grupos[i + 1])):
            col = P["acc"] if resaltar in gg else P["tinta"]
            L.path(f"M{_f(nx)} {_f(ny)}V{_f(y)}H{_f(x)}", stroke=col, w=1.3 if resaltar in gg else .9)
        nodos[i:i + 2] = [(x, y)]
        grupos[i:i + 2] = [g]
        if en_ruta:
            ruta.add(-1)
    L.linea(nodos[0][0], nodos[0][1], nodos[0][0], nodos[0][1] + paso * .6, P["acc"], w=1.3)
    L.circ(nodos[0][0], nodos[0][1] + paso * .6, u * .04, fill=P["acc"])
    for i, x in enumerate(hojas):
        L.circ(x, tope, u * .06, fill=P["acc"] if i == resaltar else P["pri"], stroke=P["tinta"], w=.7)


def m_helice(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    alto = u * 2.1
    r = u * .34
    giros = 2.2
    rot = R.uniform(-.5, .5)
    desf = 2.3  # surcos mayor y menor: las hebras no están opuestas a 180°
    ca, sa = math.cos(rot), math.sin(rot)

    def P2(x, y):
        return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    N = 90
    hebras = []
    for k, f0 in enumerate((0, desf)):
        pts = []
        for i in range(N + 1):
            t = i / N
            ang = t * giros * 6.283 + f0
            # hélice dextrógira: al subir (y menor en pantalla) gira en sentido antihorario visto desde arriba
            pts.append((P2(r * math.cos(ang), alto / 2 - t * alto), math.sin(ang)))
        hebras.append(pts)
    # peldaños (pares de bases)
    cols = [P["acc"], P["pri"], P["extra"], P["tinta"]]
    for i in range(0, N + 1, 3 if L.detalle else 5):
        (a, za), (b, zb) = hebras[0][i], hebras[1][i]
        L.linea(a[0], a[1], b[0], b[1], cols[(i // 3) % 4], w=1.4, op=".8")
    # hebras: atrás finas, adelante gruesas
    for capa in (False, True):
        for h in hebras:
            seg = []
            for (pt, z) in h:
                if (z > 0) == capa:
                    seg.append(pt)
                elif seg:
                    if len(seg) > 1:
                        L.path(_abierta(seg), stroke=P["tinta"] if capa else P["pri"], w=2.2 if capa else 1.2, op=None if capa else ".7")
                    seg = []
            if len(seg) > 1:
                L.path(_abierta(seg), stroke=P["tinta"] if capa else P["pri"], w=2.2 if capa else 1.2, op=None if capa else ".7")


def m_celulas(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    n = R.randint(7, 11) if L.detalle else 6
    centros = []
    for _ in range(400):
        if len(centros) >= n:
            break
        a, rr = R.uniform(0, 6.28), u * R.uniform(0, 1.05) ** .8
        x, y = cx + math.cos(a) * rr * 1.3, cy + math.sin(a) * rr * .85
        if all((x - x2) ** 2 + (y - y2) ** 2 > (u * .5) ** 2 for x2, y2 in centros):
            centros.append((x, y))
    for i, (x, y) in enumerate(centros):
        r = u * R.uniform(.22, .3)
        pts = L.blob_pts(x, y, r, irr=.12, n=8)
        L.path(_cerrada(pts), fill=P["pri"], op=".28", stroke=P["tinta"], w=.9)
        if L.detalle:
            L.path(_cerrada(_escalar(pts, x, y, .9)), stroke=P["pri"], w=.5, op=".7")
        nx, ny = x + R.uniform(-.2, .2) * r, y + R.uniform(-.2, .2) * r
        L.circ(nx, ny, r * .3, fill=P["acc"] if i == 0 else P["extra"], stroke=P["tinta"], w=.6)
        if L.detalle:
            for _ in range(3):
                a = R.uniform(0, 6.28)
                L.add(f'<ellipse cx="{_f(x + math.cos(a) * r * .6)}" cy="{_f(y + math.sin(a) * r * .6)}" rx="{_f(r * .12)}" ry="{_f(r * .05)}" '
                      f'transform="rotate({_f(math.degrees(a))} {_f(x + math.cos(a) * r * .6)} {_f(y + math.sin(a) * r * .6)})" fill="{P["tinta"]}" opacity=".4"/>')


def m_microbiota(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    W, H = L.W, L.H
    base = cy + u * .75
    # borde con vellosidades
    n = 14 if L.detalle else 8
    d = f"M0 {_f(H)}V{_f(base)}"
    paso = W / n
    for i in range(n):
        x0 = i * paso
        alto = u * R.uniform(.25, .45)
        d += f"C{_f(x0 + paso * .1)} {_f(base)} {_f(x0 + paso * .15)} {_f(base - alto)} {_f(x0 + paso * .5)} {_f(base - alto)}" \
             f"C{_f(x0 + paso * .85)} {_f(base - alto)} {_f(x0 + paso * .9)} {_f(base)} {_f(x0 + paso)} {_f(base)}"
    d += f"V{_f(H)}Z"
    L.path(d, fill=P["extra"], op=".55", stroke=P["tinta"], w=.9)
    cols = [P["pri"], P["acc"], P["tinta"], P["extra"]]
    for _ in range(26 if L.detalle else 12):
        x, y = cx + R.uniform(-1.6, 1.6) * u, cy + R.uniform(-.9, .45) * u
        u = L.u * R.uniform(1.3, 1.9)
        tipo = R.random()
        col = R.choice(cols)
        a = R.uniform(0, 180)
        if tipo < .4:  # bacilos
            L.add(f'<rect x="{_f(x - u * .09)}" y="{_f(y - u * .03)}" width="{_f(u * .18)}" height="{_f(u * .06)}" rx="{_f(u * .03)}" '
                  f'transform="rotate({_f(a)} {_f(x)} {_f(y)})" fill="{col}" fill-opacity=".75"/>')
        elif tipo < .75:  # cocos en cadena
            for k in range(R.randint(1, 4)):
                L.circ(x + k * u * .065 * math.cos(math.radians(a)), y + k * u * .065 * math.sin(math.radians(a)), u * .03, fill=col, op=".8")
        else:  # espirilos
            pts = [(x + t * u * .05 * math.cos(math.radians(a)) - math.sin(t * 1.6) * u * .03 * math.sin(math.radians(a)),
                    y + t * u * .05 * math.sin(math.radians(a)) + math.sin(t * 1.6) * u * .03 * math.cos(math.radians(a))) for t in range(7)]
            L.path(_abierta(pts), stroke=col, w=1.3)


def m_eje(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    ax, ay = cx + R.uniform(-.15, .15) * u, cy - u * .85
    bx, by = cx + R.uniform(-.15, .15) * u, cy + u * .75
    # centro superior: un núcleo de puntos (no un cerebro dibujado)
    L.circ(ax, ay, u * .32, fill=P["pri"], op=".35", stroke=P["tinta"], w=.9)
    for i in range(14 if L.detalle else 8):
        a, rr = i * 2.4, u * .25 * math.sqrt((i + .5) / 14)
        L.circ(ax + math.cos(a) * rr, ay + math.sin(a) * rr, u * .022, fill=P["tinta"])
    # centro inferior: un trazo plegado
    pts = [(bx - u * .55 + i * u * .11, by + math.sin(i * 1.3) * u * .16 + (i % 2) * u * .04) for i in range(11)]
    L.path(_abierta(pts), stroke=P["extra"], w=7, op=".6")
    L.path(_abierta(pts), stroke=P["tinta"], w=1)
    via = [(ax + math.sin(t * 9) * u * .06, ay + u * .32 + t * (by - ay - u * .5)) for t in [i / 20 for i in range(21)]]
    L.path(_abierta(via), stroke=P["tinta"], w=1.2)
    for t in (.25, .55):
        x, y = via[int(t * 20)]
        L.path(f"M{_f(x - u * .05)} {_f(y + u * .04)}L{_f(x)} {_f(y - u * .03)}L{_f(x + u * .05)} {_f(y + u * .04)}", stroke=P["acc"], w=1.4)
    for t in (.4, .8):
        x, y = via[int(t * 20)]
        L.path(f"M{_f(x - u * .05)} {_f(y - u * .04)}L{_f(x)} {_f(y + u * .03)}L{_f(x + u * .05)} {_f(y - u * .04)}", stroke=P["pri"], w=1.4)


def m_kintsugi(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    pts = L.blob_pts(cx, cy, u * .85, irr=.1, n=10)
    L.path(_cerrada(pts), fill=P["pri"], op=".4", stroke=P["tinta"], w=1)
    # grietas que atraviesan la forma de borde a borde, reparadas con un trazo luminoso
    for _ in range(3 if L.detalle else 2):
        a = R.uniform(0, 6.28)
        b = a + 3.1416 + R.uniform(-.7, .7)
        x0, y0 = cx + math.cos(a) * u * .88, cy + math.sin(a) * u * .88
        x1, y1 = cx + math.cos(b) * u * .88, cy + math.sin(b) * u * .88
        nx, ny = -(y1 - y0), x1 - x0
        n = R.randint(5, 8)
        pts = [(x0 + (x1 - x0) * t / n + nx * R.uniform(-.06, .06), y0 + (y1 - y0) * t / n + ny * R.uniform(-.06, .06)) for t in range(n + 1)]
        L.path("M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in pts), stroke=P["acc"], w=2.4)


def m_duelo(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    r = u * .8
    a0 = R.uniform(0, 6.28)
    hueco = R.uniform(.7, 1.0)
    L.circ(cx, cy, r, stroke=P["tinta"], w=.6, op=".35", extra=' stroke-dasharray="2 8"')
    x1, y1 = cx + math.cos(a0 + hueco / 2) * r, cy + math.sin(a0 + hueco / 2) * r
    x2, y2 = cx + math.cos(a0 - hueco / 2) * r, cy + math.sin(a0 - hueco / 2) * r
    L.path(f"M{_f(x1)} {_f(y1)}A{_f(r)} {_f(r)} 0 1 1 {_f(x2)} {_f(y2)}", stroke=P["pri"], w=6)
    # el fragmento que se separa
    dx, dy = math.cos(a0) * u * .45, math.sin(a0) * u * .45
    xa, ya = cx + math.cos(a0 - hueco * .35) * r + dx, cy + math.sin(a0 - hueco * .35) * r + dy
    xb, yb = cx + math.cos(a0 + hueco * .35) * r + dx, cy + math.sin(a0 + hueco * .35) * r + dy
    L.path(f"M{_f(xa)} {_f(ya)}A{_f(r)} {_f(r)} 0 0 1 {_f(xb)} {_f(yb)}", stroke=P["acc"], w=6)
    L.circ(cx, cy, u * .06, fill=P["extra"])


def _anillo_ruidoso(L, cx, cy, r, amp, n=72, fr=None):
    R = L.R
    fr = fr or R.randint(9, 17)
    fa = R.uniform(0, 6.28)
    return [(cx + math.cos(t) * r * (1 + amp * (math.sin(t * fr + fa) * .6 + R.uniform(-.4, .4))),
             cy + math.sin(t) * r * (1 + amp * (math.sin(t * fr + fa) * .6 + R.uniform(-.4, .4)))) for t in [i * 6.283 / n for i in range(n)]]


def m_ansiedad(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    n = 9 if L.detalle else 5
    for i in range(n):
        r = u * (.2 + i * .07)
        L.path(_cerrada(_anillo_ruidoso(L, cx, cy, r, .1 - i * .006)), stroke=P["tinta"], w=.8, op=f"{.9 - i * .05:.2f}")
    L.circ(cx, cy, u * .12, fill=P["acc"])
    L.path(_cerrada(L.blob_pts(cx, cy, u * 1.15, irr=.04, n=10)), stroke=P["pri"], w=1.6)


def m_respiracion(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    W = L.W
    for i in range(5 if L.detalle else 3):
        amp = u * (.45 - i * .07)
        fa = i * .5
        pts = [(x, cy + math.sin(x / W * 6.283 * 1.2 + fa) * amp) for x in [W * j / 40 for j in range(41)]]
        L.path(_abierta(pts), stroke=P["pri"] if i else P["tinta"], w=1.6 - i * .2, op=f"{1 - i * .15:.2f}")
    x = cx + u * R.uniform(-.4, .4)
    L.circ(x, cy + math.sin(x / W * 6.283 * 1.2) * u * .45, u * .09, fill=P["acc"])


def m_meditacion(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    r = u * .78
    a0 = R.uniform(-1, 0)
    L.path(f"M{_f(cx + math.cos(a0) * r)} {_f(cy + math.sin(a0) * r)}A{_f(r)} {_f(r)} 0 1 1 {_f(cx + math.cos(a0 - .45) * r)} {_f(cy + math.sin(a0 - .45) * r)}",
           stroke=P["pri"], w=11)
    L.path(f"M{_f(cx + math.cos(a0 + .4) * r * 1.04)} {_f(cy + math.sin(a0 + .4) * r * 1.04)}A{_f(r * 1.04)} {_f(r * 1.04)} 0 0 1 {_f(cx + math.cos(a0 + 2.2) * r * 1.04)} {_f(cy + math.sin(a0 + 2.2) * r * 1.04)}",
           stroke=P["pri"], w=2.5, op=".6")
    L.circ(cx + R.uniform(-.1, .1) * u, cy + R.uniform(-.05, .15) * u, u * .07, fill=P["acc"])


def m_oriente(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    W = L.W
    L.circ(cx + R.uniform(-.5, .5) * u, cy - u * .35, u * .2, fill=P["acc"], op=".9")
    for i in range(4 if L.detalle else 3):
        y0 = cy - u * .1 + i * u * .28
        pts = [(x, y0 - abs(math.sin(x / W * 3.1 * R.uniform(1.5, 2.4) + i * 1.7)) * u * .45 * (1 - i * .15)) for x in [W * j / 24 for j in range(25)]]
        L.path(_abierta(pts) + f"L{W} {L.H}L0 {L.H}Z", fill=[P["extra"], P["pri"], P["sec"], P["tinta"]][i % 4], op=f"{.35 + i * .15:.2f}", stroke=P["tinta"], w=.6)


def m_emocion(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    cols = [P["pri"], P["acc"], P["extra"], P["sec"], P["tinta"]]
    n = 5 if L.detalle else 4
    for i in range(n):
        a = i * 6.283 / n + R.uniform(-.3, .3)
        x, y = cx + math.cos(a) * u * .38, cy + math.sin(a) * u * .3
        L.path(_cerrada(L.blob_pts(x, y, u * R.uniform(.42, .55), irr=.15, n=7)), fill=cols[i % len(cols)], op=".42" if i != 4 else ".18")


def m_depresion(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    L.path(_cerrada(L.blob_pts(cx, cy + u * .55, u * .85, irr=.08, n=9, sy=.42)), fill=P["tinta"], op=".55")
    lx, ly = cx + R.uniform(-.3, .3) * u, cy - u * .65
    for i in range(1, 6 if L.detalle else 4):
        L.circ(lx + R.uniform(-.06, .06) * u, ly + i * u * .16, u * .012, fill=P["acc"], op=f"{1 - i * .15:.2f}")
    L.circ(lx, ly, u * .11, fill=P["acc"])
    L.circ(lx, ly, u * .2, stroke=P["acc"], w=.6, op=".5")


def m_identidad(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    n = 14 if L.detalle else 8
    ox, oy = R.uniform(-.12, .12) * u, R.uniform(-.2, 0) * u
    acc = R.randrange(3, n - 2)
    for i in range(n):
        r = u * (.08 + i * .065)
        pts = [(cx + ox * (1 - i / n) + math.cos(t) * r * .8, cy + oy * (1 - i / n) + math.sin(t) * r * (1.05 + .1 * math.sin(t * 2 + i))) for t in [k * 6.283 / 40 for k in range(40)]]
        corte = R.randint(0, 39)
        seg = pts[corte + 3:] + pts[:corte] if i % 3 else pts
        L.path(_abierta(seg) if i % 3 else _cerrada(pts), stroke=P["acc"] if i == acc else P["tinta"], w=1.4 if i == acc else .75, op=None if i == acc else ".8")


def m_cognicion(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    cols, filas = (8, 5) if L.detalle else (6, 4)
    pts = {(i, j): (cx - u * 1.3 + i * u * 2.6 / (cols - 1) + R.uniform(-.05, .05) * u,
                    cy - u * .75 + j * u * 1.5 / (filas - 1) + R.uniform(-.05, .05) * u) for i in range(cols) for j in range(filas)}
    for _ in range(3):
        j = R.randrange(filas)
        camino = []
        for i in range(cols - R.randint(1, 3)):
            camino.append(pts[(i, j)])
            j = max(0, min(filas - 1, j + R.choice([-1, 0, 1])))
        L.path(_abierta(camino), stroke=P["tinta"], w=.7, op=".45", extra=' stroke-dasharray="3 7"')
    j = R.randrange(filas)
    camino = []
    for i in range(cols):
        camino.append(pts[(i, j)])
        j = max(0, min(filas - 1, j + R.choice([-1, 0, 1])))
    for (x, y) in pts.values():
        L.circ(x, y, u * .035, fill=P["pri"])
    L.path(_abierta(camino), stroke=P["acc"], w=2)
    for x, y in camino:
        L.circ(x, y, u * .05, fill=P["acc"])


def m_conducta(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    n = R.choice([3, 4])
    r = u * .78
    rot = R.uniform(0, 6.28)
    acc = R.randrange(n)
    for i in range(n):
        a1, a2 = rot + i * 6.283 / n + .32, rot + (i + 1) * 6.283 / n - .32
        x1, y1, x2, y2 = cx + math.cos(a1) * r, cy + math.sin(a1) * r, cx + math.cos(a2) * r, cy + math.sin(a2) * r
        L.path(f"M{_f(x1)} {_f(y1)}A{_f(r)} {_f(r)} 0 0 1 {_f(x2)} {_f(y2)}", stroke=P["tinta"], w=1.2)
        t = a2 + 1.5708
        L.path(f"M{_f(x2 - math.cos(t - .5) * u * .1)} {_f(y2 - math.sin(t - .5) * u * .1)}L{_f(x2)} {_f(y2)}L{_f(x2 - math.cos(t + .5) * u * .1)} {_f(y2 - math.sin(t + .5) * u * .1)}", stroke=P["tinta"], w=1.2)
    for i in range(n):
        a = rot + i * 6.283 / n
        L.circ(cx + math.cos(a) * r, cy + math.sin(a) * r, u * .17, fill=P["acc"] if i == acc else P["pri"], stroke=P["tinta"], w=.9)


def m_kanizsa(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    rot = R.choice([-90, 90])
    R_ = u * .78
    rc = u * .24
    for k in range(3):
        a = math.radians(rot + k * 120)
        x, y = cx + math.cos(a) * R_, cy + math.sin(a) * R_
        hacia = math.atan2(cy - y, cx - x)
        p1 = (x + math.cos(hacia + .5236) * rc, y + math.sin(hacia + .5236) * rc)
        p2 = (x + math.cos(hacia - .5236) * rc, y + math.sin(hacia - .5236) * rc)
        L.path(f"M{_f(x)} {_f(y)}L{_f(p1[0])} {_f(p1[1])}A{_f(rc)} {_f(rc)} 0 1 1 {_f(p2[0])} {_f(p2[1])}Z", fill=P["tinta"] if k else P["acc"])
    if L.detalle:  # el triángulo invertido en contorno, interrumpido
        for k in range(3):
            a = math.radians(rot + 60 + k * 120)
            x, y = cx + math.cos(a) * R_ * .95, cy + math.sin(a) * R_ * .95
            for kk in (k - 1, k + 1):
                b = math.radians(rot + 60 + kk * 120)
                x2, y2 = cx + math.cos(b) * R_ * .95, cy + math.sin(b) * R_ * .95
                L.linea(x, y, x + (x2 - x) * .28, y + (y2 - y) * .28, P["tinta"], w=1.4)


def m_lenguaje(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    d = u * 1.05
    for s, col in ((-1, P["pri"]), (1, P["extra"])):
        x = cx + s * d
        L.circ(x, cy, u * .1, fill=col, stroke=P["tinta"], w=.8)
        for i in range(1, 8 if L.detalle else 5):
            r = u * .2 * i
            L.path(f"M{_f(x + s * math.cos(.8) * r * -1 * -1)} {_f(cy - math.sin(.8) * r)}A{_f(r)} {_f(r)} 0 0 {1 if s < 0 else 0} {_f(x + s * math.cos(.8) * r)} {_f(cy + math.sin(.8) * r)}",
                   stroke=col, w=1.1, op=f"{1 - i * .1:.2f}")
    L.circ(cx, cy, u * .07, fill=P["acc"])


def m_escucha(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    sep, alto, curva = u * R.uniform(.85, 1.25), u * R.uniform(.5, .85), u * R.uniform(.2, .45)
    mx = cx + R.uniform(-.25, .25) * u  # el espacio compartido no siempre está en el medio exacto
    for s in (-1, 1):
        x = cx + s * sep
        L.path(f"M{_f(x)} {_f(cy - alto)}Q{_f(x - s * curva)} {_f(cy)} {_f(x)} {_f(cy + alto)}", stroke=P["tinta"], w=1.6)
        if R.random() < .5:
            L.path(f"M{_f(x + s * u * .08)} {_f(cy - alto * .7)}Q{_f(x + s * u * .08 - s * curva * .7)} {_f(cy)} {_f(x + s * u * .08)} {_f(cy + alto * .7)}", stroke=P["pri"], w=.8)
    estilo = R.randrange(3)
    for i in range(1, 7 if L.detalle else 4):
        r = u * .12 * i
        if estilo == 0:
            L.circ(mx, cy, r, stroke=P["pri"], w=.8, op=f"{1 - i * .12:.2f}")
        elif estilo == 1:
            L.add(f'<ellipse cx="{_f(mx)}" cy="{_f(cy)}" rx="{_f(r * 1.35)}" ry="{_f(r * .7)}" fill="none" stroke="{P["pri"]}" stroke-width="{L.sw(.8)}" opacity="{1 - i * .12:.2f}"/>')
        else:  # ondas que salen de cada lado y se encuentran
            for s in (-1, 1):
                L.path(f"M{_f(mx + s * r * .3)} {_f(cy - r)}A{_f(r)} {_f(r)} 0 0 {1 if s > 0 else 0} {_f(mx + s * r * .3)} {_f(cy + r)}", stroke=P["pri"] if s < 0 else P["extra"], w=.8, op=f"{1 - i * .12:.2f}")
    L.circ(mx, cy, u * .07, fill=P["acc"])


def m_ciclo(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    b = .17
    rot = R.uniform(0, 6.28)
    pts = [(cx + math.cos(t + rot) * u * .05 * math.exp(b * t), cy + math.sin(t + rot) * u * .05 * math.exp(b * t)) for t in [i * .2 for i in range(96)]]
    pts = [p for p in pts if abs(p[0] - cx) < u * 1.5 and abs(p[1] - cy) < u * 1.2]
    L.path(_abierta(pts), stroke=P["tinta"], w=1.2)
    acc = R.randrange(3, 7)
    for k, i in enumerate(range(8, len(pts), 9)):
        x, y = pts[i]
        L.circ(x, y, u * (.025 + k * .009), fill=P["acc"] if k == acc else P["pri"], stroke=P["tinta"], w=.5)


def m_juego(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    y = cy + u * .8
    L.linea(cx - u * 1.3, y, cx + u * 1.3, y, P["tinta"], w=1)
    cols = [P["pri"], P["acc"], P["extra"], P["sec"]]
    x = cx + R.uniform(-.2, .2) * u
    for i in range(R.randint(3, 5) if L.detalle else 3):
        forma = R.choice(["c", "q", "t"])
        s = u * R.uniform(.22, .36) * (1 - i * .1)
        col = cols[i % 4]
        x += R.uniform(-.08, .08) * u
        if forma == "q":
            L.add(f'<rect x="{_f(x - s)}" y="{_f(y - 2 * s)}" width="{_f(2 * s)}" height="{_f(2 * s)}" fill="{col}" stroke="{P["tinta"]}" stroke-width="{L.sw(.9)}" transform="rotate({_f(R.uniform(-6, 6))} {_f(x)} {_f(y - s)})"/>')
            y -= 2 * s
        elif forma == "c":
            L.circ(x, y - s, s, fill=col, stroke=P["tinta"], w=.9)
            y -= 2 * s
        else:
            L.path(f"M{_f(x - s)} {_f(y)}L{_f(x + s)} {_f(y)}L{_f(x)} {_f(y - 1.7 * s)}Z", fill=col, stroke=P["tinta"], w=.9)
            y -= 1.7 * s


def m_adiccion(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    pts = [(cx + math.cos(t) * u * (.95 - t * .028), cy + math.sin(t) * u * (.95 - t * .028) * .85) for t in [i * .15 for i in range(200) if .95 - i * .15 * .028 > .05]]
    L.path(_abierta(pts), stroke=P["tinta"], w=1.1)
    x, y = pts[len(pts) // 3]
    L.path(f"M{_f(x)} {_f(y)}Q{_f(x + u * .5)} {_f(y - u * .2)} {_f(x + u * 1.3)} {_f(y - u * .9)}", stroke=P["acc"], w=2.2)
    L.circ(x + u * 1.3, y - u * .9, u * .05, fill=P["acc"])


def m_ritual(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    n = R.randint(9, 15) if L.detalle else R.randint(7, 11)
    a0 = R.uniform(0, 6.28)
    for i in range(n):
        a = a0 + i * 6.283 / n
        x, y = cx + math.cos(a) * u * .85, cy + math.sin(a) * u * .6
        L.path(f"M{_f(x - u * .05)} {_f(y + u * .1)}L{_f(x)} {_f(y - u * .05)}L{_f(x + u * .05)} {_f(y + u * .1)}Z", fill=P["pri"], stroke=P["tinta"], w=.6)
        L.circ(x, y - u * .1, u * .035, fill=P["tinta"])
    for i in range(3):
        L.circ(cx, cy, u * (.08 + i * .07), fill=P["acc"], op=f"{.9 - i * .3:.2f}")
    pts = [(cx + math.cos(t) * u * (1.18 + (.05 if k % 2 else -.05)), cy + math.sin(t) * u * (.86 + (.05 if k % 2 else -.05))) for k, t in enumerate([i * 6.283 / 48 for i in range(49)])]
    L.path("M" + "L".join(f"{_f(x)} {_f(y)}" for x, y in pts), stroke=P["extra"], w=1)


def m_espacio(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    w, h = u * 1.1, u * .8
    fx, fy = cx + R.uniform(-.2, .2) * u, cy - u * .05
    # pared del fondo y fugas hacia las esquinas
    x0, y0, x1, y1 = fx - w / 2, fy - h / 2, fx + w / 2, fy + h / 2
    X0, Y0, X1, Y1 = cx - u * 1.9, cy - u * 1.25, cx + u * 1.9, cy + u * 1.25
    L.path(f"M{_f(x0)} {_f(y0)}H{_f(x1)}V{_f(y1)}H{_f(x0)}Z", fill=P["sec"], stroke=P["tinta"], w=1)
    for (a, b), (c, d) in (((x0, y0), (X0, Y0)), ((x1, y0), (X1, Y0)), ((x1, y1), (X1, Y1)), ((x0, y1), (X0, Y1))):
        L.linea(a, b, c, d, P["tinta"], w=.9)
    # abertura en la pared lateral y la luz que entra en el piso
    arco = R.random() < .5
    ax0, ax1 = x1 + (X1 - x1) * .25, x1 + (X1 - x1) * .55
    t0, t1 = .25, .55
    top0, top1 = y0 + (Y0 - y0) * t0 + h * .25, y0 + (Y0 - y0) * t1 + h * .2
    bot0, bot1 = y1 + (Y1 - y1) * t0 - h * .15, y1 + (Y1 - y1) * t1 - h * .1
    vent = f"M{_f(ax0)} {_f(bot0)}L{_f(ax0)} {_f(top0)}" + (f"Q{_f((ax0 + ax1) / 2)} {_f(min(top0, top1) - h * .3)} {_f(ax1)} {_f(top1)}" if arco else f"L{_f(ax1)} {_f(top1)}") + f"L{_f(ax1)} {_f(bot1)}Z"
    L.path(vent, fill=P["acc"], op=".35", stroke=P["tinta"], w=.9)
    L.path(f"M{_f(ax0)} {_f(bot0)}L{_f(ax1)} {_f(bot1)}L{_f(fx - u * .2)} {_f(cy + u * 1.1)}L{_f(fx - u * .6)} {_f(y1 + u * .25)}Z", fill=P["acc"], op=".28")


def m_naturaleza(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    rot = R.uniform(-.9, -.3)
    lg = u * 1.1
    ca, sa = math.cos(rot), math.sin(rot)

    def T(x, y):
        return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    ancho = u * .42
    borde = [T(x, ancho * max(0.0, math.sin(math.pi * (x + lg) / (2 * lg))) ** 1.2) for x in [-lg + i * 2 * lg / 20 for i in range(21)]]
    borde2 = [T(x, -ancho * max(0.0, math.sin(math.pi * (x + lg) / (2 * lg))) ** 1.2) for x in [lg - i * 2 * lg / 20 for i in range(21)]]
    L.path(_abierta(borde + borde2) + "Z", fill=P["pri"], op=".5", stroke=P["tinta"], w=1)
    a, b = T(-lg * 1.25, 0), T(lg, 0)
    L.linea(a[0], a[1], b[0], b[1], P["tinta"], w=1.2)
    for i in range(1, 8 if L.detalle else 5):
        x = -lg + i * 2 * lg / (8 if L.detalle else 5)
        for s in (1, -1):
            w = ancho * max(0.0, math.sin(math.pi * (x + lg) / (2 * lg))) ** 1.2 * .85
            p0, p1 = T(x, 0), T(x + w * .9, s * w)
            L.path(f"M{_f(p0[0])} {_f(p0[1])}Q{_f(T(x + w * .3, s * w * .6)[0])} {_f(T(x + w * .3, s * w * .6)[1])} {_f(p1[0])} {_f(p1[1])}", stroke=P["tinta"], w=.6, op=".7")
    L.circ(cx + u * R.choice([-1, 1]) * .9, cy - u * .6, u * .1, fill=P["acc"])


def m_alimento(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    L.circ(cx, cy, u * 1.02, stroke=P["tinta"], w=.8)
    L.circ(cx, cy, u * .96, fill=P["sec"], op=".6")
    for anillo, (rr, n) in enumerate(((u * .78, 18), (u * .55, 12), (u * .32, 7))):
        if not L.detalle and anillo == 1:
            continue
        for i in range(n):
            a = i * 6.283 / n + anillo * .2
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            col = P["acc"] if R.random() < .15 else [P["pri"], P["extra"], P["tinta"]][anillo]
            L.add(f'<ellipse cx="{_f(x)}" cy="{_f(y)}" rx="{_f(u * .07)}" ry="{_f(u * .035)}" transform="rotate({_f(math.degrees(a) + 90 * (anillo % 2))} {_f(x)} {_f(y)})" fill="{col}"/>')
    L.circ(cx, cy, u * .1, fill=P["acc"])


def m_musica(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    W = L.W
    for i in range(6 if L.detalle else 4):
        fr = R.uniform(3, 7)
        amp = u * R.uniform(.15, .5)
        pts = [(x, cy + math.sin(x / W * fr * 6.283 + i) * amp * math.exp(-((x - cx) / (u * 1.4)) ** 2)) for x in [W * j / 60 for j in range(61)]]
        L.path(_abierta(pts), stroke=[P["tinta"], P["pri"], P["acc"], P["extra"]][i % 4], w=1.2 if i == 0 else .9, op=None if i < 3 else ".7")


def m_arte(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    cols = [P["pri"], P["acc"], P["extra"]]
    for i in range(3 if L.detalle else 2):
        x0, y0 = cx + R.uniform(-1.2, -.4) * u, cy + R.uniform(-.7, .7) * u
        pts = [(x0 + k * u * .3, y0 + math.sin(k * .8 + i) * u * R.uniform(.1, .3)) for k in range(7)]
        L.path(_abierta(pts), stroke=cols[i], w=R.uniform(14, 24), op=".75")
    for _ in range(12 if L.detalle else 5):
        L.circ(cx + R.uniform(-1.3, 1.3) * u, cy + R.uniform(-.9, .9) * u, u * R.uniform(.01, .04), fill=R.choice(cols))
    pts = [(cx + R.uniform(-1.2, 1.2) * u, cy + R.uniform(-.8, .8) * u) for _ in range(5)]
    L.path(_abierta(sorted(pts)), stroke=P["tinta"], w=1.1)


def m_digital(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    paso = u * (.16 if L.detalle else .22)
    for i in range(int(2.8 * u / paso)):
        for j in range(int(1.8 * u / paso)):
            x, y = cx - u * 1.4 + i * paso, cy - u * .9 + j * paso
            t = i * paso / (2.8 * u)
            if R.random() > t * 1.05:
                if t < .45:
                    col = P["acc"] if R.random() < .06 else P["pri"]
                    L.add(f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(paso * .82)}" height="{_f(paso * .82)}" fill="{col}" fill-opacity="{1 - t:.2f}"/>')
                else:
                    L.circ(x + paso * .4, y + paso * .4, paso * .42 * (1.3 - t), fill=P["extra"], op=f"{1.1 - t:.2f}")


def m_diversidad(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    W = L.W
    cols = [P["pri"], P["acc"], P["extra"], P["sec"], P["tinta"]]
    for i in range(5):
        fa = R.uniform(0, 6.28)
        y0 = cy - u * .6 + i * u * .3
        pts = [(x, y0 + math.sin(x / W * 6.283 * 1.3 + fa) * u * .25) for x in [W * j / 40 for j in range(41)]]
        L.path(_abierta(pts), stroke=cols[i], w=11, op=".6" if i != 4 else ".3")


def m_movimiento(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    r = u * 1.3
    ocx, ocy = cx - u * .2, cy + u * 1.2
    for i in range(7 if L.detalle else 4):
        rr = r - i * u * .09
        a1, a2 = -2.6 + i * .08, -1.0 - i * .03
        L.path(f"M{_f(ocx + math.cos(a1) * rr)} {_f(ocy + math.sin(a1) * rr)}A{_f(rr)} {_f(rr)} 0 0 1 {_f(ocx + math.cos(a2) * rr)} {_f(ocy + math.sin(a2) * rr)}",
               stroke=P["pri"] if i else P["tinta"], w=1.4 - i * .12, op=f"{1 - i * .12:.2f}")
    L.circ(ocx + math.cos(-1.0) * r, ocy + math.sin(-1.0) * r, u * .09, fill=P["acc"])


def m_dualidad(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    r = u * .85
    rot = R.uniform(0, 360)
    k = R.uniform(.35, .6)
    d = (f"M{_f(cx)} {_f(cy - r)}A{_f(r)} {_f(r)} 0 0 1 {_f(cx)} {_f(cy + r)}"
         f"C{_f(cx - r * k)} {_f(cy + r * .5)} {_f(cx + r * k)} {_f(cy - r * .5)} {_f(cx)} {_f(cy - r)}Z")
    L.circ(cx, cy, r, fill=P["sec"], stroke=P["tinta"], w=1)
    L.path(d, fill=P["pri"], op=".85", extra=f' transform="rotate({_f(rot)} {_f(cx)} {_f(cy)})"')
    L.circ(cx, cy, r, stroke=P["tinta"], w=1)
    a = math.radians(rot)
    L.circ(cx + math.cos(a) * r * .45, cy + math.sin(a) * r * .45, u * .07, fill=P["acc"])


def m_sentido(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    W, H = L.W, L.H
    hy = cy + u * .1
    L.linea(0, hy, W, hy, P["tinta"], w=.9, op=".8")
    sx = cx + R.uniform(-.3, .3) * u
    L.defs.append(f'<clipPath id="{L.id}h"><rect width="{W}" height="{_f(hy)}"/></clipPath>')
    for i in range(3):
        L.circ(sx, hy, u * (.22 + i * .2), fill=P["acc"], op=f"{.9 - i * .35:.2f}", extra=f' clip-path="url(#{L.id}h)"')
    if R.random() < .5:  # camino que se abre hacia el horizonte
        L.path(f"M{_f(sx - u * .02)} {_f(hy)}L{_f(sx - u * .9)} {_f(H)}M{_f(sx + u * .02)} {_f(hy)}L{_f(sx + u * .9)} {_f(H)}", stroke=P["pri"], w=1.2)
        for i in range(1, 5):
            t = (i / 5) ** 1.8
            L.linea(sx, hy + (H - hy) * t, sx, hy + (H - hy) * (t + .05), P["pri"], w=1 + i * .5)
    else:  # una abertura en pie sobre el horizonte
        x = sx + u * R.choice([-1, 1]) * .8
        L.path(f"M{_f(x - u * .18)} {_f(hy)}V{_f(hy - u * .7)}H{_f(x + u * .18)}V{_f(hy)}", stroke=P["pri"], w=1.6)
    for i in range(1, 4):
        y = hy + (H - hy) * i / 4
        L.linea(0, y, W, y, P["sec"], w=.6)


def m_eneagrama(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    r = u * .85
    L.circ(cx, cy, r, stroke=P["tinta"], w=1)
    # punto 9 arriba; 1…8 en sentido horario, cada 40°
    pt = {k: (cx + math.sin(math.radians(k * 40)) * r, cy - math.cos(math.radians(k * 40)) * r) for k in range(1, 10)}
    L.path("M" + "L".join(f"{_f(pt[k][0])} {_f(pt[k][1])}" for k in (3, 6, 9)) + "Z", stroke=P["pri"], w=1.4, fill=P["pri"], op=".9", extra=' fill-opacity=".18"')
    L.path("M" + "L".join(f"{_f(pt[k][0])} {_f(pt[k][1])}" for k in (1, 4, 2, 8, 5, 7)) + "Z", stroke=P["tinta"], w=1)
    m = re.search(r"eneatipo-(\d)", L.slug)
    elegido = int(m.group(1)) if m else R.randint(1, 9)
    # las dos líneas que salen del punto elegido (sus «flechas» en la figura)
    for a_, b_ in ((3, 6), (6, 9), (9, 3), (1, 4), (4, 2), (2, 8), (8, 5), (5, 7), (7, 1)):
        if elegido in (a_, b_):
            L.linea(pt[a_][0], pt[a_][1], pt[b_][0], pt[b_][1], P["acc"], w=2)
    for k, (x, y) in pt.items():
        L.circ(x, y, u * (.075 if k == elegido else .045), fill=P["acc"] if k == elegido else P["fondo"], stroke=P["tinta"], w=.9)


def m_psicometria(L):
    R, P, cx, cy, u = L.R, L.P, L.cx, L.cy, L.u
    ancho, alto = u * 1.5, u * 1.15
    base = cy + u * .6

    def X(z):
        return cx + z / 3.2 * ancho

    def Y(z):
        return base - math.exp(-z * z / 2) * alto
    # barras a la altura exacta de la densidad teórica en el centro de cada intervalo (no son datos)
    n = R.choice([12, 16, 20]) if L.detalle else R.choice([8, 10, 12])
    paso = 6.4 / n
    for i in range(n):
        z = -3.2 + paso * (i + .5)
        L.add(f'<rect x="{_f(X(z - paso / 2) + 1)}" y="{_f(Y(z))}" width="{_f(X(paso) - cx - 2)}" height="{_f(base - Y(z))}" fill="{P["sec"]}" stroke="{P["tinta"]}" stroke-width="{L.sw(.4)}"/>')
    z0, z1 = R.choice([(-1, 1), (-2, 2), (-1, 1), (1, 3.2), (-3.2, -1)])
    zona = [(X(z), Y(z)) for z in [z0 + (z1 - z0) * i / 40 for i in range(41)]]
    L.path(f"M{_f(X(z0))} {_f(base)}L" + "L".join(f"{_f(x)} {_f(y)}" for x, y in zona) + f"L{_f(X(z1))} {_f(base)}Z", fill=P["pri"], op=".45")
    L.path(_abierta([(X(z), Y(z)) for z in [-3.2 + i * .2 for i in range(33)]]), stroke=P["tinta"], w=1.6)
    L.linea(X(-3.3), base, X(3.3), base, P["tinta"], w=1)
    for z in (-2, -1, 1, 2):
        L.linea(X(z), base, X(z), Y(z), P["tinta"], w=.6, op=".6", extra=' stroke-dasharray="3 5"')
    marca = R.choice([0, 0, -1, 1, 2, -2])
    L.linea(X(marca), base, X(marca), Y(marca), P["acc"], w=1.6)
    L.circ(X(marca), Y(marca), u * .035, fill=P["acc"])


MOTIVO_FN = {k: globals()[f"m_{k}"] for k in MOTIVOS}


# --------------------------------------------------------------------------- salida
def dibujar(slug, formato, p=None, motivo=None):
    p = dict(p or PERFILES[slug])
    if motivo:
        p["motivo"] = motivo
    L = Lienzo(slug + (motivo or ""), formato, p)
    _textura(L)
    # velo de profundidad detrás de la forma protagonista: varía por artículo para no repetir la misma silueta
    v = L.R.randrange(5)
    op = ".45" if not p["oscuro"] else ".6"
    if v == 0:
        L.path(_cerrada(L.blob_pts(L.cx, L.cy, L.u * 1.25, irr=.1, n=9)), fill=L.P["sec"], op=op)
    elif v == 1:
        L.circ(L.cx + L.u * L.R.uniform(-.3, .3), L.cy + L.u * L.R.uniform(-.2, .2), L.u * 1.15, fill=L.P["sec"], op=op)
    elif v == 2:  # banda horizontal, como un estrato
        y = L.cy + L.u * L.R.uniform(-.2, .3)
        L.add(f'<rect x="0" y="{_f(y - L.u * .55)}" width="{L.W}" height="{_f(L.u * 1.1)}" fill="{L.P["sec"]}" opacity="{op}"/>')
    elif v == 3:  # semicírculo apoyado en la base
        r = L.u * 1.35
        L.path(f"M{_f(L.cx - r)} {_f(L.H)}A{_f(r)} {_f(r)} 0 0 1 {_f(L.cx + r)} {_f(L.H)}Z", fill=L.P["sec"], op=op)
    else:  # dos velos desplazados
        for k in (-1, 1):
            L.circ(L.cx + k * L.u * .55, L.cy + k * L.u * .15, L.u * .85, fill=L.P["sec"], op=".35")
    MOTIVO_FN[p["motivo"]](L)
    return L


def svg(slug, formato="mini", inline=False):
    p = PERFILES[slug]
    return dibujar(slug, formato).svg(alt=p["alt"].replace('"', "&quot;"), inline=inline)


def svg_motivo(clave, motivo, disc="psicologia", formato="cuadro"):
    p = dict(slug=clave, disc=disc if disc in DISCIPLINAS else "psicologia", motivo=motivo, tipo=MOTIVOS[motivo][1],
             oscuro=MOTIVOS[motivo][3], alt=f"{TIPOS[MOTIVOS[motivo][1]][0]}: {MOTIVOS[motivo][2]}.")
    p["oscuro"] = p["oscuro"] or DISCIPLINAS[p["disc"]].get("oscuro", False)
    return p, dibujar(clave, formato, p).svg(alt=p["alt"], inline=True)


# --------------------------------------------------------------------------- CLI (imágenes para redes)
def _leer_blog():
    arts = []
    for f in sorted((RAIZ / "contenido/blog").glob("*.md")):
        cab = f.read_text(encoding="utf-8").split("\n---\n", 1)[0]
        meta = {}
        for l in cab.strip().strip("-").strip().splitlines():
            if ":" in l:
                k, v = l.split(":", 1)
                meta[k.strip()] = v.strip()
        meta["archivo"] = f.name
        arts.append(meta)
    arts.sort(key=lambda a: int(a.get("orden", 99)))
    return arts


if __name__ == "__main__":
    if sys.argv[1:2] == ["og"]:
        arts = _leer_blog()
        asignar(arts)
        out = [dict(slug=a["archivo"][:-3], titulo=a.get("titulo", ""), categoria=a.get("categoria", ""),
                    disciplina=PERFILES[a["archivo"][:-3]]["disciplina"], oscuro=PERFILES[a["archivo"][:-3]]["oscuro"],
                    fondo=DISCIPLINAS[PERFILES[a["archivo"][:-3]]["disc"]]["fondo"] if not PERFILES[a["archivo"][:-3]]["oscuro"] else OSCURO["fondo"],
                    svg=svg(a["archivo"][:-3], "og")) for a in arts]
        json.dump(out, sys.stdout, ensure_ascii=False)
    elif sys.argv[1:2] == ["stats"]:
        arts = _leer_blog()
        asignar(arts)
        from collections import Counter
        print(Counter(p["disc"] for p in PERFILES.values()).most_common())
        print(Counter(p["motivo"] for p in PERFILES.values()).most_common())
        hs = Counter(hashlib.md5(svg(s, "mini").encode()).hexdigest() for s in PERFILES)
        print("únicos:", len(hs), "de", len(PERFILES), "· peso medio mini:", sum(len(svg(s, "mini")) for s in PERFILES) // len(PERFILES),
              "· portada:", sum(len(svg(s, "portada")) for s in list(PERFILES)[:80]) // 80)
