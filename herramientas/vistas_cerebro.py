"""Genera contenido/cerebro/vistas.json: vistas esquemáticas (no a escala) del encéfalo para el Atlas del Cerebro y la Mente.
Cada región es un polígono suavizado (Catmull-Rom). Las coordenadas son didácticas: respetan la topografía relativa
(qué está delante, detrás, arriba, adentro), no medidas reales."""
import json
from pathlib import Path


def suave(pts, cerrado=True):
    n = len(pts)
    if n < 3:
        return "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    P = pts + pts[:2] if cerrado else pts
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    rng = range(n) if cerrado else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if cerrado or i > 0 else pts[0]
        p1, p2 = pts[i % n], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if cerrado or i + 2 < n else pts[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d + ("Z" if cerrado else "")


def poli(pts):
    return "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts) + "Z"


def elipse(cx, cy, rx, ry):
    return f"M{cx - rx},{cy} a{rx},{ry} 0 1,0 {2 * rx},0 a{rx},{ry} 0 1,0 {-2 * rx},0Z"


def espejo(pts, eje):
    return [(2 * eje - x, y) for x, y in pts]


def centro(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def reg(id_, d, etq, recorte=False, capa=1, trazo=False, proyeccion=False):
    return {"id": id_, "d": d, "etq": [round(etq[0]), round(etq[1])], "recorte": recorte, "capa": capa, "trazo": trazo, "proyeccion": proyeccion}


# ------------------------------------------------------------------ lateral izquierda (anterior a la izquierda)
LAT_CONTORNO = [(70, 215), (80, 160), (112, 110), (162, 74), (232, 52), (310, 44), (390, 50), (460, 68), (520, 100), (565, 145),
                (588, 198), (582, 248), (548, 276), (500, 290), (440, 302), (380, 318), (310, 330), (250, 324), (205, 306),
                (178, 284), (192, 262), (150, 262), (105, 252), (80, 236)]
lat = []
lat += [reg("cerebelo", suave([(430, 318), (500, 296), (560, 286), (600, 302), (606, 342), (572, 376), (502, 388), (446, 368), (424, 342)]), (520, 345)),
        reg("puente", suave([(378, 326), (424, 322), (434, 360), (404, 380), (380, 364)]), (405, 350)),
        reg("bulbo", suave([(392, 380), (426, 372), (422, 424), (400, 432)]), (410, 405))]
lat += [reg("lobulo-frontal", poli([(0, 0), (348, 0), (348, 40), (290, 216), (190, 258), (0, 258)]), (150, 150), True, 0),
        reg("lobulo-parietal", poli([(348, 0), (505, 0), (505, 218), (385, 206), (290, 216), (348, 40)]), (440, 110), True, 0),
        reg("lobulo-occipital", poli([(505, 0), (700, 0), (700, 440), (500, 300), (505, 218)]), (548, 200), True, 0),
        reg("lobulo-temporal", poli([(140, 258), (190, 258), (385, 206), (505, 218), (500, 300), (420, 440), (140, 440)]), (300, 290), True, 0)]
lat += [reg("cpf-dorsolateral", suave([(110, 132), (168, 96), (232, 94), (244, 148), (204, 184), (132, 190), (100, 166)]), (172, 142), True),
        reg("orbitofrontal", suave([(84, 236), (150, 228), (186, 250), (150, 264), (96, 254)]), (130, 246), True),
        reg("broca", suave([(176, 206), (224, 196), (250, 214), (236, 240), (196, 248), (170, 232)]), (210, 222), True),
        reg("premotora", poli([(252, 30), (302, 30), (262, 152), (210, 160)]), (252, 110), True),
        reg("motora-primaria", poli([(302, 30), (348, 30), (290, 216), (262, 218), (262, 152)]), (300, 120), True),
        reg("somatosensorial-primaria", poli([(348, 30), (394, 30), (338, 206), (290, 216)]), (345, 130), True),
        reg("parietal-posterior", poli([(394, 30), (505, 30), (505, 150), (372, 128)]), (445, 92), True),
        reg("giro-supramarginal", suave([(372, 130), (436, 142), (442, 202), (402, 214), (384, 206), (350, 190)]), (402, 170), True),
        reg("giro-angular", suave([(438, 142), (504, 152), (504, 232), (470, 246), (442, 204)]), (472, 192), True),
        reg("visual-asociativa", poli([(506, 60), (562, 110), (566, 252), (502, 290)]), (532, 188), True),
        reg("v1", suave([(566, 160), (600, 168), (600, 262), (568, 252)]), (582, 212), True),
        reg("temporal-superior", suave([(188, 264), (300, 232), (385, 208), (470, 214), (470, 250), (420, 242), (300, 268), (214, 294)]), (260, 268), True),
        reg("corteza-auditiva", suave([(300, 232), (352, 216), (362, 234), (310, 250)]), (330, 234), True),
        reg("wernicke", suave([(386, 214), (458, 216), (460, 246), (416, 242), (386, 234)]), (424, 230), True),
        reg("polo-temporal", suave([(174, 266), (206, 262), (216, 300), (186, 302)]), (194, 284), True),
        reg("union-temporoparietal", elipse(470, 238, 20, 16), (470, 238), True)]
LAT = {"id": "lateral-izquierda", "nombre": "Lateral izquierda", "viewBox": "0 0 640 440", "contorno": suave(LAT_CONTORNO),
       "surcos": [suave([(190, 258), (290, 232), (385, 206)], False), suave([(215, 292), (330, 262), (470, 248)], False)],
       "orientacion": ["Anterior", "Posterior"], "regiones": lat,
       "nota": "Hemisferio izquierdo visto desde afuera. La ínsula queda oculta bajo la cisura lateral: mirala en los cortes coronal y axial."}

# ------------------------------------------------------------------ lateral derecha: espejo
def espejar_vista(v, ancho, id_, nombre, nota):
    import re
    def esp_d(d):
        def f(m):
            x, y = float(m.group(1)), float(m.group(2))
            return f"{ancho - x:.1f},{y:.1f}"
        d = re.sub(r"(-?[\d.]+),(-?[\d.]+)", f, d)
        return d
    nv = json.loads(json.dumps(v))
    nv.update({"id": id_, "nombre": nombre, "nota": nota, "orientacion": ["Posterior", "Anterior"]})
    nv["contorno"] = esp_d(nv["contorno"])
    nv["surcos"] = [esp_d(s) for s in nv["surcos"]]
    for r in nv["regiones"]:
        if r["d"].startswith("M") and " a" in r["d"]:  # elipse: rehacer
            import re as _re
            cx = float(_re.match(r"M(-?[\d.]+),", r["d"]).group(1)) + float(_re.search(r" a(-?[\d.]+),", r["d"]).group(1))
            cy = float(_re.match(r"M-?[\d.]+,(-?[\d.]+)", r["d"]).group(1))
            rx = float(_re.search(r" a(-?[\d.]+),", r["d"]).group(1)); ry = float(_re.search(r" a-?[\d.]+,(-?[\d.]+)", r["d"]).group(1))
            r["d"] = elipse(ancho - cx, cy, rx, ry)
        else:
            r["d"] = esp_d(r["d"])
        r["etq"] = [ancho - r["etq"][0], r["etq"][1]]
    return nv

LATD = espejar_vista(LAT, 640, "lateral-derecha", "Lateral derecha",
                     "Hemisferio derecho visto desde afuera. Las mismas regiones existen en ambos hemisferios; algunas funciones, como buena parte del lenguaje, se lateralizan más en el izquierdo en la mayoría de las personas.")

# ------------------------------------------------------------------ medial (corte sagital medio, anterior a la izquierda)
MED_CONTORNO = [(70, 215), (80, 160), (112, 108), (165, 72), (235, 50), (315, 44), (395, 50), (465, 70), (525, 105), (568, 150),
                (588, 200), (582, 248), (555, 280), (505, 292), (450, 284), (420, 280), (380, 300), (320, 314), (262, 308),
                (226, 288), (204, 264), (170, 262), (110, 256), (80, 238)]
med = []
med += [reg("vermis", suave([(420, 300), (470, 286), (540, 290), (580, 320), (570, 366), (510, 386), (450, 376), (416, 346)]), (500, 340)),
        reg("mesencefalo", suave([(345, 232), (394, 228), (400, 266), (356, 272)]), (368, 262)),
        reg("puente", suave([(350, 272), (400, 268), (408, 300), (392, 320), (360, 322), (338, 300)]), (392, 304)),
        reg("bulbo", suave([(362, 322), (404, 318), (398, 384), (374, 386)]), (386, 374)),
        reg("formacion-reticular", suave([(372, 238), (386, 238), (390, 370), (380, 372)]), (381, 344), capa=2),
        reg("sgp", elipse(380, 246, 7, 6), (414, 240), capa=3),
        reg("locus-coeruleus", elipse(394, 282, 5, 5), (416, 284), capa=3),
        reg("nucleos-rafe", elipse(370, 300, 4, 15), (348, 296), capa=3)]
med += [reg("lobulo-frontal", poli([(0, 0), (300, 0), (300, 100), (210, 110), (180, 300), (0, 300)]), (130, 110), True, 0),
        reg("lobulo-parietal", poli([(300, 0), (470, 0), (470, 80), (448, 200), (330, 100), (300, 100)]), (400, 60), True, 0),
        reg("lobulo-occipital", poli([(470, 0), (700, 0), (700, 400), (470, 300), (448, 200), (470, 80)]), (540, 140), True, 0),
        reg("cpf-ventromedial", suave([(96, 200), (150, 166), (196, 180), (206, 226), (166, 250), (106, 246)]), (150, 212), True),
        reg("orbitofrontal", suave([(100, 252), (190, 242), (202, 262), (112, 260)]), (150, 256), True),
        reg("motora-suplementaria", poli([(238, 30), (300, 30), (300, 92), (246, 98)]), (268, 70), True),
        reg("motora-primaria", poli([(300, 30), (332, 30), (330, 92), (300, 92)]), (316, 66), True),
        reg("somatosensorial-primaria", poli([(332, 30), (366, 30), (362, 92), (330, 92)]), (348, 66), True),
        reg("precuneo", suave([(366, 50), (468, 74), (480, 150), (452, 192), (440, 112), (372, 96)]), (440, 120), True),
        reg("visual-asociativa", suave([(482, 150), (552, 122), (582, 196), (462, 200)]), (530, 170), True),
        reg("v1", suave([(458, 202), (582, 198), (586, 232), (462, 230)]), (530, 215), True),
        reg("cingulada-anterior", "M190,216 Q182,96 300,92 L300,118 Q216,120 206,182 Q205,206 222,216Z", (212, 140), True),
        reg("cingulada-posterior", "M330,92 Q444,92 452,190 Q446,214 432,216 L426,196 Q420,120 330,118Z", (420, 108), True),
        reg("cuerpo-calloso", "M206,182 Q218,124 320,122 Q424,122 430,180 L430,196 Q424,208 406,198 Q402,150 320,148 Q240,148 234,182 Q234,202 216,206Z", (320, 136)),
        reg("septum", suave([(236, 182), (268, 160), (280, 184), (264, 206), (242, 204)]), (258, 186)),
        reg("fornix", "M408,196 Q330,158 282,184 Q262,204 300,246", (300, 175), trazo=True),
        reg("talamo", elipse(332, 206, 42, 25), (332, 206)),
        reg("pineal", elipse(404, 216, 9, 6), (404, 216)),
        reg("hipotalamo", suave([(262, 222), (300, 218), (312, 246), (286, 262), (262, 250)]), (284, 238)),
        reg("cuerpos-mamilares", elipse(312, 256, 7, 7), (312, 256)),
        reg("hipofisis", suave([(280, 270), (294, 268), (298, 292), (282, 294)]), (290, 282)),
        reg("parahipocampal", suave([(250, 300), (300, 296), (342, 292), (344, 304), (300, 312), (258, 312)]), (290, 306), True, 0),
        reg("hipocampo", suave([(262, 290), (300, 284), (340, 278), (342, 288), (300, 296), (266, 300)]), (300, 290), proyeccion=True, capa=0),
        reg("amigdala", elipse(244, 282, 14, 11), (244, 282), proyeccion=True)]
MED = {"id": "medial", "nombre": "Medial (sagital)", "viewBox": "0 0 640 440", "contorno": suave(MED_CONTORNO),
       "surcos": [suave([(458, 202), (520, 214), (586, 214)], False), suave([(470, 76), (462, 150), (452, 200)], False)],
       "orientacion": ["Anterior", "Posterior"], "regiones": med,
       "nota": "Corte por la línea media: se ven las caras internas de un hemisferio, el cuerpo calloso, el diencéfalo, el tronco y el vermis del cerebelo. El hipocampo y la amígdala no están en la línea media: se muestran punteados, proyectados desde el lóbulo temporal."}

# ------------------------------------------------------------------ coronal (a la altura del tálamo), simétrico
CX = 320
COR_IZQ = [(320, 40), (250, 45), (170, 70), (105, 120), (70, 190), (66, 250), (84, 302), (118, 352), (170, 378), (216, 372),
           (242, 342), (252, 304), (286, 292), (320, 294)]
cor_cont = COR_IZQ + espejo(COR_IZQ[::-1], CX)[1:-1]
def par(id_, pts, capa=1, recorte=False):
    return reg(id_, suave(pts) + " " + suave(espejo(pts, CX)), centro(pts), recorte, capa)
cor = [reg("lobulo-temporal", poli([(40, 258), (152, 246), (250, 332), (230, 420), (40, 420)]) + " " + poli(espejo([(40, 258), (152, 246), (250, 332), (230, 420), (40, 420)], CX)), (110, 330), True, 0),
       par("insula", [(150, 196), (168, 192), (174, 282), (154, 286)]),
       par("putamen", [(190, 190), (220, 180), (228, 256), (196, 262), (182, 226)]),
       par("globo-palido", [(224, 196), (240, 202), (243, 246), (229, 251)]),
       par("caudado", [(244, 150), (266, 147), (270, 176), (250, 180)]),
       par("talamo", [(276, 182), (314, 182), (314, 244), (268, 240), (260, 208)]),
       par("hipotalamo", [(288, 250), (314, 250), (315, 280), (294, 282)]),
       reg("subtalamico", elipse(262, 256, 10, 6) + " " + elipse(378, 256, 10, 6), (262, 256)),
       reg("sustancia-negra", elipse(270, 276, 15, 5) + " " + elipse(370, 276, 15, 5), (270, 276)),
       par("hipocampo", [(196, 306), (232, 300), (242, 326), (216, 336), (198, 326)]),
       reg("cuerpo-calloso", "M248,130 Q320,108 392,130 L392,144 Q320,124 248,144Z", (320, 124)),
       reg("fornix", elipse(306, 156, 6, 5) + " " + elipse(334, 156, 6, 5), (320, 158))]
COR = {"id": "coronal", "nombre": "Corte coronal", "viewBox": "0 0 640 440", "contorno": suave(cor_cont),
       "surcos": ["M320,42 L320,124", suave([(68, 256), (110, 252), (152, 246)], False), suave([(572, 256), (530, 252), (488, 246)], False)],
       "ventriculos": [suave([(268, 148), (306, 142), (310, 166), (272, 176)]), suave(espejo([(268, 148), (306, 142), (310, 166), (272, 176)], CX)), "M316,182 L324,182 L324,250 L316,250Z"],
       "orientacion": ["Izquierda", "Derecha"], "regiones": cor,
       "nota": "Corte frontal, como una rebanada vertical a la altura del tálamo. Se ven los ganglios basales, la ínsula escondida en la profundidad de la cisura lateral y el hipocampo en la cara interna del lóbulo temporal. La amígdala está un poco más adelante, fuera de este plano."}

# ------------------------------------------------------------------ axial (horizontal, a la altura de los ganglios basales), anterior arriba
AX = 280
AX_IZQ = [(280, 40), (210, 48), (140, 85), (95, 150), (75, 240), (72, 330), (85, 420), (115, 500), (170, 565), (230, 595), (280, 600)]
ax_cont = AX_IZQ + espejo(AX_IZQ[::-1], AX)[1:-1]
def par2(id_, pts, capa=1, recorte=False):
    return reg(id_, suave(pts) + " " + suave(espejo(pts, AX)), centro(pts), recorte, capa)
def par2p(id_, pts, etq, capa=0):
    return reg(id_, poli(pts) + " " + poli(espejo(pts, AX)), etq, True, capa)
axr = [par2p("lobulo-frontal", [(0, 0), (280, 0), (280, 150), (150, 232), (0, 232)], (180, 120)),
       par2p("lobulo-temporal", [(0, 232), (150, 232), (138, 470), (0, 470)], (100, 350)),
       par2p("lobulo-occipital", [(0, 470), (138, 470), (240, 470), (280, 470), (280, 640), (0, 640)], (190, 540)),
       par2("insula", [(140, 232), (156, 228), (160, 346), (144, 350)]),
       par2("caudado", [(226, 196), (254, 190), (258, 262), (236, 266), (222, 230)]),
       par2("putamen", [(176, 236), (206, 226), (212, 330), (182, 340), (168, 290)]),
       par2("globo-palido", [(208, 252), (228, 262), (228, 314), (212, 322)]),
       par2("talamo", [(240, 300), (274, 300), (274, 390), (246, 396), (232, 350)]),
       reg("cuerpo-calloso", "M232,176 Q280,150 328,176 L318,192 Q280,170 242,192Z M232,432 Q280,458 328,432 L318,418 Q280,440 242,418Z", (280, 170)),
       par2("v1", [(250, 560), (276, 556), (276, 596), (246, 590)]),
       par2("cingulada-anterior", [(258, 140), (276, 132), (276, 168), (260, 172)])]
AXV = {"vertical": True, "id": "axial", "nombre": "Corte axial", "viewBox": "0 0 560 640", "contorno": suave(ax_cont),
       "surcos": ["M280,42 L280,150", "M280,456 L280,598", suave([(76, 236), (110, 234), (140, 232)], False), suave([(484, 236), (450, 234), (420, 232)], False)],
       "ventriculos": [suave([(256, 200), (274, 196), (276, 258), (260, 262)]), suave(espejo([(256, 200), (274, 196), (276, 258), (260, 262)], AX)),
                       "M276,300 L284,300 L284,390 L276,390Z", suave([(240, 410), (262, 404), (250, 470), (232, 466)]), suave(espejo([(240, 410), (262, 404), (250, 470), (232, 466)], AX))],
       "orientacion": ["Anterior", "Posterior"], "regiones": axr,
       "nota": "Corte horizontal, visto desde arriba, a la altura de los ganglios basales y el tálamo. Adelante queda el lóbulo frontal; atrás, el occipital."}

# ------------------------------------------------------------------ superior (desde arriba), anterior arriba
SX = 230
SUP_IZQ = [(226, 80), (220, 54), (196, 42), (130, 62), (88, 120), (66, 200), (62, 300), (70, 410), (98, 500), (150, 560), (196, 580), (220, 570), (226, 540), (226, 300)]
def hemi(pts):
    return suave(pts + [(226, 575)])
def par3(id_, pts, etq, capa=1, recorte=True):
    return reg(id_, poli(pts) + " " + poli(espejo(pts, SX)), etq, recorte, capa)
sup = [par3("lobulo-frontal", [(0, 0), (230, 0), (230, 250), (0, 220)], (140, 130), 0),
       par3("lobulo-parietal", [(0, 220), (230, 250), (230, 470), (0, 470)], (140, 380), 0),
       par3("lobulo-occipital", [(0, 470), (230, 470), (230, 640), (0, 640)], (150, 520), 0),
       par3("cpf-dorsolateral", [(80, 110), (160, 70), (190, 110), (180, 170), (90, 180)], (135, 135)),
       par3("motora-suplementaria", [(196, 170), (226, 170), (226, 236), (198, 232)], (211, 205)),
       par3("premotora", [(0, 160), (196, 170), (198, 232), (0, 198)], (120, 190)),
       par3("motora-primaria", [(0, 198), (226, 236), (226, 262), (0, 228)], (110, 228)),
       par3("somatosensorial-primaria", [(0, 228), (226, 262), (226, 290), (0, 258)], (110, 262)),
       par3("parietal-posterior", [(110, 290), (226, 300), (226, 450), (130, 440)], (178, 370))]
L, R = SUP_IZQ, espejo(SUP_IZQ, SX)
SUP = {"vertical": True, "id": "superior", "nombre": "Superior", "viewBox": "0 0 460 620", "contorno": suave(L) + " " + suave(R),
       "surcos": [],
       "orientacion": ["Anterior", "Posterior"], "regiones": sup,
       "nota": "Los dos hemisferios vistos desde arriba, separados por la cisura interhemisférica. El surco central separa el lóbulo frontal del parietal."}


# ------------------------------------------------------------------ texturas: surcos, circunvoluciones, láminas del cerebelo, sustancia gris y blanca
import math, random


def remuestrear(pts, paso=5):
    out = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(L / paso))
        for k in range(1, n + 1):
            out.append((x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n))
    return out


def ondular(pts, amp=2.5, per=22, rnd=None, cerrado=False):
    rnd = rnd or random.Random(1)
    q = remuestrear(pts + ([pts[0]] if cerrado else []), 5)
    fase = rnd.uniform(0, 6.28)
    out, s = [], 0
    for i, (x, y) in enumerate(q):
        a, b = q[max(0, i - 1)], q[min(len(q) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        if i:
            s += math.hypot(x - q[i - 1][0], y - q[i - 1][1])
        off = amp * math.sin(2 * math.pi * s / per + fase) + rnd.uniform(-.35, .35) * amp
        if not cerrado and (i == 0 or i == len(q) - 1):
            off = 0
        out.append((x + nx * off, y + ny * off))
    out = out[::2] if len(out) > 6 else out
    return suave(out[:-1] if cerrado else out, cerrado)


def dentro(pt, poly):
    x, y = pt; c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def dispersar(poly, n, seed, largo=(24, 52), sesgo=None, excluir=(), banda=None):
    """Surcos secundarios cortos dentro de un contorno: dan la textura de las circunvoluciones."""
    rnd = random.Random(seed)
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    out, intentos = [], 0
    while len(out) < n and intentos < n * 60:
        intentos += 1
        c = (rnd.uniform(min(xs), max(xs)), rnd.uniform(min(ys), max(ys)))
        if not dentro(c, poly) or any(dentro(c, e) for e in excluir):
            continue
        if banda and min(math.hypot(c[0] - p[0], c[1] - p[1]) for p in remuestrear(poly, 8)) > banda:
            continue
        ang = sesgo(c, rnd) if sesgo else rnd.uniform(0, math.pi)
        L = rnd.uniform(*largo)
        a = (c[0] - math.cos(ang) * L / 2, c[1] - math.sin(ang) * L / 2)
        b = (c[0] + math.cos(ang) * L / 2, c[1] + math.sin(ang) * L / 2)
        m = (c[0] + rnd.uniform(-5, 5), c[1] + rnd.uniform(-5, 5))
        pts = [a, m, b]
        if rnd.random() < .45:  # rama
            ang2 = ang + rnd.choice([-1, 1]) * rnd.uniform(.7, 1.3)
            pts = [a, m, b] if rnd.random() < .5 else [b, m, a]
            out.append({"d": ondular([m, (m[0] + math.cos(ang2) * L * .4, m[1] + math.sin(ang2) * L * .4)], .6, 14, rnd), "c": "surco-fino", "clip": "contorno"})
        out.append({"d": ondular(pts, .9, 22, rnd), "c": "surco-fino", "clip": "contorno"})
    return out


def meandros(poly, principales, n, seed, sep=12, largo=(50, 140), excluir=()):
    """Surcos secundarios largos y sinuosos que no se cruzan: dejan entre ellos circunvoluciones de ancho parecido."""
    rnd = random.Random(seed)
    nube = {}
    def agregar(pt):
        nube.setdefault((int(pt[0] // sep), int(pt[1] // sep)), []).append(pt)
    def cerca(pt, d=sep):
        gx, gy = int(pt[0] // sep), int(pt[1] // sep)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for q in nube.get((gx + i, gy + j), []):
                    if (q[0] - pt[0]) ** 2 + (q[1] - pt[1]) ** 2 < d * d:
                        return True
        return False
    for pr in principales:
        for pt in remuestrear(pr, 3):
            agregar(pt)
    borde = remuestrear(poly, 4)
    for pt in borde:
        agregar(pt)
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    out, intentos = [], 0
    while len(out) < n and intentos < n * 80:
        intentos += 1
        c = (rnd.uniform(min(xs), max(xs)), rnd.uniform(min(ys), max(ys)))
        if not dentro(c, poly) or cerca(c, sep * 1.1) or any(dentro(c, e) for e in excluir):
            continue
        ang = rnd.uniform(0, 2 * math.pi)
        tramo = [c]
        for sentido in (1, -1):
            pt, a = c, ang if sentido == 1 else ang + math.pi
            camino = []
            for _ in range(int(rnd.uniform(*largo) / 2 / 5)):
                a += rnd.uniform(-.38, .38)
                nxt = (pt[0] + 5 * math.cos(a), pt[1] + 5 * math.sin(a))
                if not dentro(nxt, poly) or cerca(nxt, sep * .85) or any(dentro(nxt, e) for e in excluir):
                    break
                camino.append(nxt); pt = nxt
            tramo = (camino[::-1] + tramo) if sentido == -1 else (tramo + camino)
        if len(tramo) < 5:
            continue
        for pt in tramo:
            agregar(pt)
        out.append({"d": suave(tramo[::2] if len(tramo) > 6 else tramo, False), "c": "surco-fino", "clip": "contorno"})
    return out


def surcos(lista, rnd_seed=7, ancho="surco"):
    rnd = random.Random(rnd_seed)
    return [{"d": ondular(p, 1.3, 34, rnd), "c": ancho, "clip": "contorno"} for p in lista]


def laminas(forma, y0, y1, paso, seed, curva=10, x0=0, x1=700, clip="cerebelo"):
    rnd = random.Random(seed)
    out = []
    y = y0
    while y < y1:
        pts = [(x0, y + curva), ((x0 + x1) / 2, y - curva), (x1, y + curva)]
        out.append({"d": ondular(pts, 1.2, 16, rnd), "c": "folia", "clip": clip})
        y += paso + rnd.uniform(-1.5, 1.5)
    return out


def encoger(pts, d):
    cx, cy = centro(pts)
    out = []
    for x, y in pts:
        L = math.hypot(x - cx, y - cy) or 1
        out.append((x - (x - cx) / L * d, y - (y - cy) / L * d))
    return out


# --- lateral
_lat_frontal = lambda c, r: r.uniform(-.5, .5) if c[0] < 280 else (r.uniform(.9, 1.4) if c[0] < 400 else r.uniform(0, math.pi))
CEREB_LAT = [(430, 318), (500, 296), (560, 286), (600, 302), (606, 342), (572, 376), (502, 388), (446, 368), (424, 342)]
LAT["piezas"] = [{"d": suave(CEREB_LAT), "c": "cerebelo"}, {"d": suave([(378, 326), (424, 322), (434, 360), (404, 380), (380, 364)]), "c": "tronco"},
                 {"d": suave([(392, 380), (426, 372), (422, 424), (400, 432)]), "c": "tronco"}]
LAT["clips"] = {"cerebelo": suave(CEREB_LAT), "puente": suave([(378, 326), (424, 322), (434, 360), (404, 380), (380, 364)])}
_LAT_PR = [[(188, 258), (290, 232), (385, 206), (418, 186)], [(348, 46), (334, 110), (306, 175), (292, 214)],
           [(302, 50), (286, 120), (262, 214)], [(394, 52), (372, 122), (342, 200)], [(292, 92), (220, 80), (140, 108)],
           [(276, 160), (210, 166), (128, 196)], [(372, 128), (440, 140), (500, 150), (545, 176)], [(214, 292), (330, 262), (470, 248), (505, 238)],
           [(232, 316), (350, 300), (470, 284)], [(516, 152), (572, 196)], [(190, 258), (226, 236)]]
LAT["textura"] = (laminas(CEREB_LAT, 280, 392, 6, 3, 16, 420, 610)
                  + [{"d": ondular([(382, 334 + 8 * k), (430, 330 + 8 * k)], .8, 12), "c": "fibra", "clip": "puente"} for k in range(5)]
                  + meandros(LAT_CONTORNO, _LAT_PR, 200, 11)
                  + surcos(_LAT_PR))
LAT["surcos"] = []

# --- medial
CEREB_MED = [(420, 300), (470, 286), (540, 290), (580, 320), (570, 366), (510, 386), (450, 376), (416, 346)]
MED["piezas"] = [{"d": suave(CEREB_MED), "c": "cerebelo"}]
MED["clips"] = {"cerebelo": suave(CEREB_MED)}
arbor = []
cx0, cy0 = 452, 336
for ang in [-150, -120, -90, -60, -30, 0, 30, 60]:
    a = math.radians(ang)
    tip = (cx0 + 120 * math.cos(a), cy0 + 70 * math.sin(a))
    arbor.append({"d": suave([(cx0, cy0), ((cx0 + tip[0]) / 2, (cy0 + tip[1]) / 2 + 3), tip], False), "c": "arbor", "clip": "cerebelo"})
    for t in (.45, .7):
        b = (cx0 + (tip[0] - cx0) * t, cy0 + (tip[1] - cy0) * t)
        for sg in (-1, 1):
            a2 = a + sg * .55
            arbor.append({"d": suave([b, (b[0] + 22 * math.cos(a2), b[1] + 14 * math.sin(a2))], False), "c": "arbor-fina", "clip": "cerebelo"})
_MED_PR = [[(202, 226), (196, 150), (240, 104), (320, 94), (362, 96), (372, 58)], [(458, 212), (520, 214), (586, 212)],
           [(472, 74), (462, 150), (452, 202)], [(330, 46), (332, 66)], [(110, 232), (180, 230)]]
MED["textura"] = (laminas(CEREB_MED, 280, 392, 6, 5, 6, 410, 590) + arbor
                  + meandros(MED_CONTORNO, _MED_PR, 120, 21, excluir=[[(200, 215), (205, 125), (320, 112), (440, 120), (452, 215), (420, 330), (330, 330), (230, 300)]])
                  + surcos(_MED_PR + [], 9))
MED["surcos"] = []

# --- superior
SUP["textura"] = []
for lado, pts in (("i", SUP_IZQ), ("d", espejo(SUP_IZQ, SX))):
    m = (lambda p: p) if lado == "i" else (lambda p: espejo(p, SX))
    SUP["textura"] += surcos([m([(66, 214), (150, 232), (226, 250)]), m([(66, 184), (150, 198), (220, 216)]), m([(70, 250), (150, 262), (222, 282)]),
                              m([(150, 70), (152, 130), (158, 196)]), m([(105, 100), (100, 150), (96, 205)]), m([(110, 300), (150, 360), (170, 440)]),
                              m([(226, 470), (150, 474), (80, 470)])], 31 if lado == "i" else 32)
    _pr = [m([(66, 214), (150, 232), (226, 250)]), m([(66, 184), (150, 198), (220, 216)]), m([(70, 250), (150, 262), (222, 282)]),
           m([(150, 70), (152, 130), (158, 196)]), m([(105, 100), (100, 150), (96, 205)]), m([(110, 300), (150, 360), (170, 440)]), m([(226, 470), (150, 474), (80, 470)])]
    SUP["textura"] += meandros(pts, _pr, 130, 41 if lado == "i" else 42)
SUP["clips"] = {}
SUP["piezas"] = []

# --- coronal: corteza (gris) con circunvoluciones y sustancia blanca adentro
def seccion(cont, d_gris, seed):
    rnd = random.Random(seed)
    q = remuestrear(cont, 4)
    cx, cy = centro(cont)
    notches, i = [], 0
    while i < len(q):
        x, y = q[i]
        L = math.hypot(x - cx, y - cy) or 1
        ux, uy = (x - cx) / L, (y - cy) / L
        k = rnd.uniform(d_gris * .7, d_gris * 1.6)
        mid = (x - ux * k * .5 + rnd.uniform(-2.5, 2.5), y - uy * k * .5 + rnd.uniform(-2.5, 2.5))
        notches.append({"d": suave([(x + ux * 2, y + uy * 2), mid, (x - ux * k, y - uy * k)], False), "c": "surco", "clip": "contorno"})
        if rnd.random() < .35:
            notches.append({"d": suave([mid, (mid[0] - ux * k * .35 + uy * 6, mid[1] - uy * k * .35 - ux * 6)], False), "c": "surco-fino", "clip": "contorno"})
        i += rnd.randint(4, 8)
    return None, notches

COR["piezas"] = [{"d": ondular(encoger(cor_cont, 26), 8, 22, random.Random(52), cerrado=True), "c": "blanca"}]
COR["textura"] = seccion(cor_cont, 24, 53)[1]
COR["clips"] = {}
COR["surcos"] = ["M320,42 L320,124"]
AXV["piezas"] = [{"d": ondular(encoger(ax_cont, 26), 8, 22, random.Random(61), cerrado=True), "c": "blanca"}]
AXV["textura"] = seccion(ax_cont, 24, 62)[1]
AXV["clips"] = {}
AXV["surcos"] = ["M280,42 L280,150", "M280,456 L280,598"]
for v in (LAT, MED, SUP):
    v.setdefault("piezas", [])
# lateral derecha: espejo de lo anterior
import re as _re2
def _esp(d, ancho=640):
    return _re2.sub(r"(-?[\d.]+),(-?[\d.]+)", lambda m: f"{ancho - float(m.group(1)):.1f},{m.group(2)}", d)
LATD["piezas"] = [{"d": _esp(p["d"]), "c": p["c"]} for p in LAT["piezas"]]
LATD["clips"] = {k: _esp(d) for k, d in LAT["clips"].items()}
LATD["textura"] = [{**t, "d": _esp(t["d"])} for t in LAT["textura"]]
LATD["surcos"] = []


def plegar(cont, seed, saltar=lambda pt: False, paso=22):
    """Corte: sustancia blanca con dedos hacia cada circunvolución y surcos profundos entre ellas."""
    rnd = random.Random(seed)
    q = remuestrear(cont + [cont[0]], 2)
    cx, cy = centro(cont)
    blanca, surcos_, s, prox, gir = [], [], 0, rnd.uniform(.5, 1) * paso, True
    for i, (x, y) in enumerate(q):
        if i:
            s += math.hypot(x - q[i - 1][0], y - q[i - 1][1])
        L = math.hypot(x - cx, y - cy) or 1
        ux, uy = (x - cx) / L, (y - cy) / L
        if s >= prox:
            prox = s + paso * rnd.uniform(.75, 1.25)
            if saltar((x, y)):
                blanca.append((x - ux * 22, y - uy * 22))
                continue
            prof = rnd.uniform(20, 36)
            blanca.append((x - ux * (prof + 6), y - uy * (prof + 6)))
            curva = rnd.uniform(-4, 4)
            surcos_.append({"d": suave([(x + ux * 2, y + uy * 2), (x - ux * prof * .5 + uy * curva, y - uy * prof * .5 - ux * curva), (x - ux * prof, y - uy * prof)], False), "c": "surco", "clip": "contorno"})
            # mitad de la circunvolución siguiente: la blanca se acerca a la superficie
            gir = True
        elif gir and s >= prox - paso * .5:
            blanca.append((x - ux * 9, y - uy * 9))
            gir = False
    return suave(blanca), surcos_

_b, _s = plegar(cor_cont, 53, saltar=lambda pt: pt[1] > 284 and abs(pt[0] - 320) < 100 or (pt[1] < 60 and abs(pt[0] - 320) < 10))
COR["piezas"] = [{"d": _b, "c": "blanca"}]
COR["textura"] = _s
_b, _s = plegar(ax_cont, 62, saltar=lambda pt: abs(pt[0] - 280) < 12)
AXV["piezas"] = [{"d": _b, "c": "blanca"}]
AXV["textura"] = _s
# ------------------------------------------------------------------ inferior (desde abajo), anterior arriba
IX = 230
INF_IZQ = [(226, 70), (212, 46), (160, 44), (112, 78), (84, 140), (78, 210), (92, 244), (122, 252), (96, 262), (78, 320), (74, 400),
           (90, 480), (120, 545), (170, 585), (210, 596), (226, 586), (226, 300)]
def par4(id_, pts, etq=None, capa=1, recorte=True):
    return reg(id_, suave(pts) + " " + suave(espejo(pts, IX)), etq or centro(pts), recorte, capa)
def par4p(id_, pts, etq, capa=0):
    return reg(id_, poli(pts) + " " + poli(espejo(pts, IX)), etq, True, capa)
CEREB_INF = [(226, 448), (190, 432), (140, 440), (104, 480), (100, 535), (130, 576), (180, 590), (226, 582)]
inf = [par4p("lobulo-frontal", [(0, 0), (226, 0), (226, 248), (0, 248)], (150, 120)),
       par4p("lobulo-temporal", [(0, 248), (176, 248), (190, 470), (0, 470)], (110, 380)),
       par4p("lobulo-occipital", [(0, 470), (226, 470), (226, 640), (0, 640)], (96, 520)),
       par4("orbitofrontal", [(112, 84), (170, 62), (200, 80), (204, 200), (168, 232), (112, 222), (92, 160)], (150, 150)),
       par4("cpf-ventromedial", [(204, 62), (224, 62), (224, 226), (206, 224)], (215, 140)),
       par4("polo-temporal", [(96, 262), (128, 254), (150, 270), (142, 300), (104, 300)], (124, 280)),
       par4("fusiforme", [(128, 306), (160, 302), (172, 460), (140, 462)], (150, 390)),
       par4("parahipocampal", [(168, 282), (192, 286), (198, 420), (176, 424), (166, 330)], (183, 360)),
       reg("hipofisis", elipse(230, 266, 10, 9), (230, 266), False),
       reg("cuerpos-mamilares", elipse(222, 292, 6, 6) + " " + elipse(238, 292, 6, 6), (230, 292), False),
       reg("hipotalamo", suave([(214, 276), (246, 276), (250, 286), (210, 286)]), (230, 281), False, 0),
       reg("mesencefalo", suave([(200, 300), (260, 300), (266, 318), (194, 318)]), (230, 309), False),
       reg("puente", suave([(194, 320), (266, 320), (274, 350), (256, 376), (204, 376), (186, 350)]), (230, 348), False),
       reg("bulbo", suave([(210, 378), (250, 378), (246, 440), (214, 440)]), (230, 410), False),
       reg("cerebelo", suave(CEREB_INF) + " " + suave(espejo(CEREB_INF, IX)), (160, 520), False)]
INF = {"vertical": True, "id": "inferior", "nombre": "Inferior", "viewBox": "0 0 460 640",
       "contorno": suave(INF_IZQ) + " " + suave(espejo(INF_IZQ, IX)), "surcos": [], "orientacion": ["Anterior", "Posterior"], "regiones": inf,
       "nota": "El encéfalo visto desde abajo. Adelante, la corteza orbitofrontal y el giro recto; a los costados, los lóbulos temporales con el fusiforme y el parahipocampal; al centro, el quiasma óptico, la hipófisis, los cuerpos mamilares y el tronco; atrás, el cerebelo, que tapa buena parte del lóbulo occipital."}
INF["piezas"] = [{"d": suave(CEREB_INF) + " " + suave(espejo(CEREB_INF, IX)), "c": "cerebelo", "sobre": True},
                 {"d": suave([(194, 320), (266, 320), (274, 350), (256, 376), (204, 376), (186, 350)]), "c": "tronco", "sobre": True},
                 {"d": suave([(210, 378), (250, 378), (246, 440), (214, 440)]), "c": "tronco", "sobre": True},
                 {"d": suave([(200, 300), (260, 300), (266, 318), (194, 318)]), "c": "tronco", "sobre": True}]
INF["clips"] = {"cerebelo": suave(CEREB_INF) + " " + suave(espejo(CEREB_INF, IX))}
_exc = [[(186, 270), (274, 270), (280, 450), (180, 450)]]
_pr_inf = [[(204, 60), (206, 220)], [(150, 250), (176, 300), (180, 450)], [(128, 300), (126, 460)]]
INF["textura"] = (laminas(None, 430, 600, 6, 71, 10, 90, 370)
                  + [{"d": "M212,70 L206,205", "c": "nervio", "clip": "contorno"}, {"d": "M248,70 L254,205", "c": "nervio", "clip": "contorno"},
                     {"d": "M200,226 Q230,250 260,226 M200,274 Q230,250 260,274 M196,224 L176,214 M264,224 L284,214 M196,276 L180,296 M264,276 L280,296", "c": "nervio", "clip": "contorno"}]
                  + meandros(INF_IZQ, _pr_inf, 70, 81, excluir=_exc + [CEREB_INF]) + meandros(espejo(INF_IZQ, IX), [espejo(x, IX) for x in _pr_inf], 70, 82, excluir=[CEREB_INF and espejo(CEREB_INF, IX)] + _exc)
                  + surcos(_pr_inf + [espejo(x, IX) for x in _pr_inf], 83))
for _t in INF["textura"]:
    if _t["c"] == "folia":
        _t["clip"] = "cerebelo"

# ------------------------------------------------------------------ coronal anterior (amígdala y accumbens)
cor2 = [reg("lobulo-temporal", poli([(40, 258), (152, 246), (250, 332), (230, 420), (40, 420)]) + " " + poli(espejo([(40, 258), (152, 246), (250, 332), (230, 420), (40, 420)], CX)), (110, 330), True, 0),
        par("insula", [(150, 196), (168, 192), (174, 282), (154, 286)]),
        par("caudado", [(236, 140), (268, 136), (276, 200), (250, 214), (232, 184)]),
        par("putamen", [(188, 184), (222, 172), (234, 248), (200, 262), (182, 222)]),
        par("globo-palido", [(230, 214), (244, 220), (244, 246), (232, 250)]),
        par("accumbens", [(244, 222), (270, 214), (282, 238), (258, 252)]),
        par("amigdala", [(192, 300), (230, 296), (240, 322), (214, 336), (194, 324)]),
        reg("septum", suave([(312, 150), (328, 150), (328, 214), (312, 214)]), (320, 182)),
        reg("cuerpo-calloso", "M244,124 Q320,100 396,124 L396,140 Q320,120 244,140Z", (320, 118)),
        reg("cingulada-anterior", suave([(262, 96), (316, 84), (316, 106), (264, 118)]) + " " + suave(espejo([(262, 96), (316, 84), (316, 106), (264, 118)], CX)), (290, 100), True),
        reg("hipotalamo", suave([(298, 256), (342, 256), (338, 282), (302, 282)]), (320, 268))]
COR2 = {"id": "coronal-anterior", "nombre": "Corte coronal anterior", "viewBox": "0 0 640 440", "contorno": COR["contorno"],
        "surcos": ["M320,42 L320,96"], "orientacion": ["Izquierda", "Derecha"], "regiones": cor2,
        "ventriculos": [suave([(270, 140), (308, 136), (308, 196), (282, 206)]), suave(espejo([(270, 140), (308, 136), (308, 196), (282, 206)], CX))],
        "nota": "Rebanada vertical un poco más adelante que la anterior, a la altura de la amígdala y del núcleo accumbens, donde se unen el caudado y el putamen. En el centro, el septum separa los dos ventrículos laterales."}
_b, _s = plegar(cor_cont, 54, saltar=lambda pt: pt[1] > 284 and abs(pt[0] - 320) < 100 or (pt[1] < 60 and abs(pt[0] - 320) < 10))
COR2["piezas"] = [{"d": _b, "c": "blanca"}]
COR2["textura"] = _s
COR2["clips"] = {}

for _v, _fix in ((COR2, {"putamen": (205, 200), "globo-palido": (226, 270), "accumbens": (266, 238)}), (COR, {"putamen": (204, 214), "globo-palido": (234, 262)}), (AXV, {"putamen": (190, 262), "globo-palido": (220, 330), "insula": (150, 220)})):
    for _r in _v["regiones"]:
        if _r["id"] in _fix:
            _r["etq"] = list(_fix[_r["id"]])
VISTAS = [LAT, LATD, MED, SUP, INF, COR, COR2, AXV]
Path(__file__).resolve().parent.parent.joinpath("contenido/cerebro/vistas.json").write_text(json.dumps(VISTAS, ensure_ascii=False), encoding="utf-8")
print("vistas:", [v["id"] for v in VISTAS], sum(len(v["regiones"]) for v in VISTAS), "regiones")
