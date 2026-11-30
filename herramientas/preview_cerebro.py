import json
V = json.load(open("contenido/cerebro/vistas.json"))
COL = {0: "#E9E1D3", 1: "#cfd8c0", 2: "#d9c7e3", 3: "#e9b98f"}
out = ['<html><body style="background:#F6F1EB;display:flex;flex-wrap:wrap">']
for v in V:
    s = f'<svg viewBox="{v["viewBox"]}" width="620" style="margin:6px;background:#fff"><defs><clipPath id="c-{v["id"]}"><path d="{v["contorno"]}"/></clipPath></defs>'
    s += f'<path d="{v["contorno"]}" fill="#efe7da" stroke="#8a8173" stroke-width="2"/>'
    for r in sorted(v["regiones"], key=lambda r: r["capa"]):
        cp = f' clip-path="url(#c-{v["id"]})"' if r["recorte"] else ""
        if r["trazo"]:
            s += f'<path d="{r["d"]}" fill="none" stroke="#7a6" stroke-width="6"{cp}/>'
        else:
            s += f'<path d="{r["d"]}" fill="{COL[r["capa"]]}" fill-opacity=".8" stroke="#6b6862" stroke-width=".8" {"stroke-dasharray=\'4 3\'" if r["proyeccion"] else ""}{cp}/>'
    for d in v.get("ventriculos", []):
        s += f'<path d="{d}" fill="#bfb6a6"/>'
    for d in v["surcos"]:
        s += f'<path d="{d}" fill="none" stroke="#6b6862" stroke-width="1.5"/>'
    for r in v["regiones"]:
        s += f'<text x="{r["etq"][0]}" y="{r["etq"][1]}" font-size="9" text-anchor="middle">{r["id"]}</text>'
    out.append(s + f'<text x="10" y="20">{v["nombre"]}</text></svg>')
open("/tmp/claude-0/-home-user-licbongiorno/50bc89c7-b81d-50d5-9a2d-18608980adeb/scratchpad/prev.html", "w").write("".join(out) + "</body></html>")
