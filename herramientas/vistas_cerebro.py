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
        reg("mesencefalo", suave([(345, 232), (394, 228), (400, 266), (356, 272)]), (372, 250)),
        reg("puente", suave([(350, 272), (400, 268), (408, 300), (392, 320), (360, 322), (338, 300)]), (372, 296)),
        reg("bulbo", suave([(362, 322), (404, 318), (398, 384), (374, 386)]), (384, 352)),
        reg("formacion-reticular", suave([(372, 238), (386, 238), (390, 370), (380, 372)]), (381, 336), capa=2),
        reg("sgp", elipse(380, 246, 7, 6), (380, 246), capa=3),
        reg("locus-coeruleus", elipse(394, 282, 5, 5), (394, 282), capa=3),
        reg("nucleos-rafe", elipse(370, 300, 4, 15), (370, 300), capa=3)]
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
AXV = {"id": "axial", "nombre": "Corte axial", "viewBox": "0 0 560 640", "contorno": suave(ax_cont),
       "surcos": ["M280,42 L280,150", "M280,456 L280,598", suave([(76, 236), (110, 234), (140, 232)], False), suave([(484, 236), (450, 234), (420, 232)], False)],
       "ventriculos": [suave([(256, 200), (274, 196), (276, 258), (260, 262)]), suave(espejo([(256, 200), (274, 196), (276, 258), (260, 262)], AX)),
                       "M276,300 L284,300 L284,390 L276,390Z", suave([(240, 410), (262, 404), (250, 470), (232, 466)]), suave(espejo([(240, 410), (262, 404), (250, 470), (232, 466)], AX))],
       "orientacion": ["Anterior", "Posterior"], "regiones": axr,
       "nota": "Corte horizontal, visto desde arriba, a la altura de los ganglios basales y el tálamo. Adelante queda el lóbulo frontal; atrás, el occipital."}

# ------------------------------------------------------------------ superior (desde arriba), anterior arriba
SX = 230
SUP_IZQ = [(226, 45), (190, 42), (130, 62), (88, 120), (66, 200), (62, 300), (70, 410), (98, 500), (150, 560), (200, 580), (226, 578), (226, 300)]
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
SUP = {"id": "superior", "nombre": "Superior", "viewBox": "0 0 460 620", "contorno": suave(L) + " " + suave(R),
       "surcos": [],
       "orientacion": ["Anterior", "Posterior"], "regiones": sup,
       "nota": "Los dos hemisferios vistos desde arriba, separados por la cisura interhemisférica. El surco central separa el lóbulo frontal del parietal."}

VISTAS = [LAT, LATD, MED, SUP, COR, AXV]
Path(__file__).resolve().parent.parent.joinpath("contenido/cerebro/vistas.json").write_text(json.dumps(VISTAS, ensure_ascii=False), encoding="utf-8")
print("vistas:", [v["id"] for v in VISTAS], sum(len(v["regiones"]) for v in VISTAS), "regiones")
