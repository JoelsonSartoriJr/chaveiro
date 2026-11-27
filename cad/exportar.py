"""Separa o STL gerado pelo SolidCraft em peças e monta a placa da Bambu Lab A1.

Uso (depois que o runner.sh gerar cad/out/NOME.stl):
    python3 cad/exportar.py cad/out/NOME.stl
Gera cad/imprimir/keychan_frente.stl, keychan_tampa.stl e keychan_placa_A1.3mf.
Só usa a biblioteca padrão do Python."""
import os, struct, sys, zipfile

src = sys.argv[1] if len(sys.argv) > 1 else "cad/out/case.stl"
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imprimir")
os.makedirs(out, exist_ok=True)

data = open(src, "rb").read()
n = struct.unpack("<I", data[80:84])[0]
tris = [struct.unpack("<12f", data[84 + i * 50: 84 + i * 50 + 48])[3:] for i in range(n)]
# A Frente fica em X perto de 0 e a Tampa em X = 46 (ver gen_case.py).
parts = {"Frente": ([], 0.0), "Tampa": ([], 46.0)}
for t in tris:
    cx = (t[0] + t[3] + t[6]) / 3
    parts["Tampa" if cx > 25 else "Frente"][0].append(t)

allp = [(t[i], t[i + 1], t[i + 2]) for t in tris for i in (0, 3, 6)]
mn = [min(p[k] for p in allp) for k in range(3)]
mx = [max(p[k] for p in allp) for k in range(3)]
off = (128 - (mn[0] + mx[0]) / 2, 128 - (mn[1] + mx[1]) / 2, -mn[2])  # centro da mesa 256x256

objs, items = [], []
for i, (name, (ts, x0)) in enumerate(parts.items(), 1):
    with open(os.path.join(out, f"keychan_{name.lower()}.stl"), "wb") as f:
        f.write(name.encode().ljust(80, b" ") + struct.pack("<I", len(ts)))
        for t in ts:
            f.write(struct.pack("<12fH", 0, 0, 0, t[0] - x0, t[1], t[2], t[3] - x0, t[4], t[5], t[6] - x0, t[7], t[8], 0))
    idx, verts, tri_idx = {}, [], []
    for t in ts:
        tri = []
        for k in (0, 3, 6):
            key = (round(t[k], 4), round(t[k + 1], 4), round(t[k + 2], 4))
            if key not in idx:
                idx[key] = len(verts)
                verts.append(key)
            tri.append(idx[key])
        if len(set(tri)) == 3:
            tri_idx.append(tri)
    v = "".join(f'<vertex x="{a}" y="{b}" z="{c}"/>' for a, b, c in verts)
    tr = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in tri_idx)
    objs.append(f'<object id="{i}" name="{name}" type="model"><mesh><vertices>{v}</vertices><triangles>{tr}</triangles></mesh></object>')
    items.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {off[0]:.4f} {off[1]:.4f} {off[2]:.4f}" printable="1"/>')

model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" '
         'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">keychan - Bambu Lab A1</metadata>'
         f'<resources>{"".join(objs)}</resources><build>{"".join(items)}</build></model>')
with zipfile.ZipFile(os.path.join(out, "keychan_placa_A1.3mf"), "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
               '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
               '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
               '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    z.writestr("3D/3dmodel.model", model)
print("ok:", ", ".join(f"{k} {len(v[0])} triângulos" for k, v in parts.items()), "->", out)
