"""Genera assets/modelos/cerebro.glb y contenido/cerebro/modelo3d.json a partir de BodyParts3D 4.0 (DBCLS, CC BY-SA 2.1 JP).

Uso: python3 herramientas/modelo_cerebro_3d.py <carpeta con los OBJ de BodyParts3D (FJxxxx.obj)>
Los OBJ se descargan de https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html (isa_ y partof_BP3D_4.0_obj_99.zip).
Requiere: pip install trimesh fast-simplification
"""
import json
import sys
from pathlib import Path

import numpy as np
import trimesh
import fast_simplification

RAIZ = Path(__file__).resolve().parent.parent
OBJ = Path(sys.argv[1])

# Elemento de BodyParts3D → id del Atlas. aprox=True: la correspondencia anatómica es aproximada.
M = {
    "motora-primaria": (["FJ1800", "FJ1801"], False, "giro precentral"),
    "somatosensorial-primaria": (["FJ1797", "FJ1798"], False, "giro poscentral"),
    "cpf-dorsolateral": (["FJ1787", "FJ1788"], True, "giro frontal medio"),
    "broca": (["FJ1744", "FJ1745"], True, "giro frontal inferior"),
    "orbitofrontal": (["FJ1793", "FJ1794"], False, "giros orbitarios"),
    "frontal-superior": (["FJ1833", "FJ1834"], False, "giro frontal superior"),
    "parietal-posterior": (["FJ1835", "FJ1836"], False, "lobulillo parietal superior"),
    "giro-supramarginal": (["FJ1841", "FJ1842"], False, "giro supramarginal"),
    "giro-angular": (["FJ1732", "FJ1733"], False, "giro angular"),
    "temporal-superior": (["FJ1837", "FJ1838"], False, "parte anterior del giro temporal superior"),
    "wernicke": (["FJ1839", "FJ1840"], True, "parte posterior del giro temporal superior"),
    "temporal-medio": (["FJ1789", "FJ1790"], False, "giro temporal medio"),
    "temporal-inferior": (["FJ1746", "FJ1747"], False, "giro temporal inferior"),
    "fusiforme": (["FJ1783", "FJ1784"], False, "giro fusiforme"),
    "parahipocampal": (["FJ1785", "FJ1786"], False, "giro parahipocampal"),
    "lobulo-occipital": (["FJ1791", "FJ1792"], False, "lóbulo occipital"),
    "insula": (["FJ1748", "FJ1749"], False, "ínsula"),
    "cingulo": (["FJ1739", "FJ1740"], False, "giro cingulado"),
    "cuerpo-calloso": (["FJ1742"], False, "cuerpo calloso"),
    "hipocampo": (["FJ1759", "FJ1807"], False, "hipocampo"),
    "amigdala": (["FJ1753", "FJ1829"], False, "amígdala"),
    "fornix": (["FJ1756", "FJ1804", "FJ1741"], False, "fórnix"),
    "septum": (["FJ1832"], False, "septum"),
    "caudado": (["FJ1754", "FJ1802"], False, "núcleo caudado"),
    "putamen": (["FJ1776", "FJ1823"], False, "putamen"),
    "globo-palido": (["FJ1757", "FJ1805"], False, "globo pálido"),
    "talamo": (["FJ1782", "FJ1827", "FJ1766", "FJ1813", "FJ1816"], False, "tálamo y cuerpos geniculados"),
    "hipotalamo": (["FJ1760", "FJ1808", "FJ1780", "FJ1828"], False, "hipotálamo"),
    "cuerpos-mamilares": (["FJ1768", "FJ1815"], False, "cuerpos mamilares"),
    "pineal": (["FJ1795", "FJ1743"], False, "glándula pineal y habénula"),
    "hipofisis": (["FJ1796"], False, "hipófisis"),
    "mesencefalo": (["FJ1770", "FJ1817", "FJ1762", "FJ1779", "FJ1810", "FJ1826"], False, "mesencéfalo y colículos"),
    "puente": (["FJ1775", "FJ1822"], False, "puente"),
    "bulbo": (["FJ1769", "FJ1831"], False, "bulbo raquídeo"),
    "cerebelo": (["FJ1781", "FJ1830"], False, "cerebelo"),
    "ventriculos": (["FJ1730", "FJ1731", "FJ1738", "FJ1767", "FJ1814"], False, "sistema ventricular"),
}
CORTEZA = {"motora-primaria", "somatosensorial-primaria", "cpf-dorsolateral", "broca", "orbitofrontal", "frontal-superior", "parietal-posterior",
           "giro-supramarginal", "giro-angular", "temporal-superior", "wernicke", "temporal-medio", "temporal-inferior", "fusiforme",
           "lobulo-occipital", "cingulo-anterior", "cingulo-posterior", "parahipocampal"}
# Ids compuestos del Atlas → nodos del modelo.
COMPUESTOS = {
    "lobulo-frontal": ["motora-primaria", "cpf-dorsolateral", "broca", "orbitofrontal", "frontal-superior"],
    "lobulo-parietal": ["somatosensorial-primaria", "parietal-posterior", "giro-supramarginal", "giro-angular"],
    "lobulo-temporal": ["temporal-superior", "wernicke", "temporal-medio", "temporal-inferior", "fusiforme"],
    "corteza-auditiva": ["temporal-superior"], "polo-temporal": ["temporal-superior"],
    "premotora": ["frontal-superior"], "motora-suplementaria": ["frontal-superior"],
    "cpf-ventromedial": ["orbitofrontal"], "visual-asociativa": ["lobulo-occipital"], "v1": ["lobulo-occipital"],
    "union-temporoparietal": ["giro-angular", "wernicke"], "precuneo": ["parietal-posterior"],
    "cingulada-anterior": ["cingulo-anterior"], "cingulada-posterior": ["cingulo-posterior"],
    "vermis": ["cerebelo"], "sustancia-negra": ["mesencefalo"], "sgp": ["mesencefalo"], "subtalamico": ["mesencefalo"],
    "formacion-reticular": ["mesencefalo", "puente", "bulbo"], "locus-coeruleus": ["puente"], "nucleos-rafe": ["mesencefalo", "puente", "bulbo"],
    "accumbens": ["caudado", "putamen"],
}
APROX_COMP = {"premotora", "motora-suplementaria", "cpf-ventromedial", "visual-asociativa", "v1", "union-temporoparietal", "precuneo",
              "vermis", "sustancia-negra", "sgp", "subtalamico", "formacion-reticular", "locus-coeruleus", "nucleos-rafe", "accumbens",
              "corteza-auditiva", "polo-temporal"}


def cargar(fj):
    m = trimesh.load(OBJ / f"{fj}.obj", force="mesh", process=True)
    return m


def simplificar(m, proporcion):
    if len(m.faces) < 400:
        return m
    v, f = fast_simplification.simplify(m.vertices.astype(np.float32), m.faces.astype(np.int32), target_reduction=1 - proporcion)
    return trimesh.Trimesh(v, f, process=True)


partes = {}
for id_, (fjs, aprox, nombre) in M.items():
    ms = [cargar(f) for f in fjs if (OBJ / f"{f}.obj").exists()]
    if not ms:
        print("falta", id_); continue
    m = trimesh.util.concatenate(ms)
    partes[id_] = m

# Cíngulo: anterior / posterior según el eje anteroposterior (y: más negativo = anterior).
cing = partes.pop("cingulo")
cy = (cing.bounds[0][1] + cing.bounds[1][1]) / 2
cen = cing.triangles_center[:, 1]
for nombre, mask in (("cingulo-anterior", cen < cy), ("cingulo-posterior", cen >= cy)):
    sub = cing.submesh([np.where(mask)[0]], append=True)
    partes[nombre] = sub

# Normalizar: centrar, escalar a ~2 unidades y pasar a ejes de three.js (x derecha, y arriba, z hacia el observador = anterior).
todo = trimesh.util.concatenate(list(partes.values()))
centro = todo.bounds.mean(axis=0)
escala = 2.0 / (todo.bounds[1] - todo.bounds[0]).max()
R = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], dtype=float)  # BP3D: x=izquierda del cuerpo (+), y=anterior (-), z=arriba → three: x=izquierda del cuerpo, y=arriba, z=anterior (rotación propia, sin espejar)
escena = trimesh.Scene()
total = 0
for id_, m in sorted(partes.items()):
    prop = .2 if id_ in CORTEZA or id_ == "cerebelo" else .4
    m = simplificar(m, prop)
    v = (m.vertices - centro) * escala
    m = trimesh.Trimesh(v @ R.T, m.faces, process=True)
    trimesh.smoothing.filter_taubin(m, iterations=6)
    m.fix_normals()
    total += len(m.faces)
    escena.add_geometry(m, node_name=id_, geom_name=id_)
destino = RAIZ / "assets/modelos/cerebro.glb"
destino.parent.mkdir(parents=True, exist_ok=True)
destino.write_bytes(escena.export(file_type="glb"))

nodos = set(partes) - {"cingulo"}
mapa = {k: {"nodos": [k], "aprox": M.get(k, (0, False))[1]} for k in nodos if k in M}
mapa.update({"cingulada-anterior": {"nodos": ["cingulo-anterior"], "aprox": False}, "cingulada-posterior": {"nodos": ["cingulo-posterior"], "aprox": False}})
for k, v in COMPUESTOS.items():
    mapa[k] = {"nodos": v, "aprox": k in APROX_COMP}
info = {"fuente": "BodyParts3D 4.0, © The Database Center for Life Science (DBCLS), licencia CC BY-SA 2.1 Japón",
        "url": "https://dbarchive.biosciencedbc.jp/en/bodyparts3d/", "corteza": sorted(CORTEZA), "contexto": ["ventriculos"], "mapa": mapa}
(RAIZ / "contenido/cerebro/modelo3d.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(partes)} piezas · {total} triángulos · {destino.stat().st_size / 1e6:.2f} MB")
