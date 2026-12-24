"""Separa el logo de la academia en sus ocho puntas de color y el texto del centro (para que se arme en pantalla). El logo no se redibuja: son sus mismos píxeles.
Uso (desde la carpeta del proyecto): python3 02_recursos/logos_piezas.py  →  assets/img/logo_pieza_0..7.png, logo_centro.png (810 px de ancho) y logo_piezas.json"""
import json, math, pathlib
import numpy as np
from PIL import Image
from scipy import ndimage
I = pathlib.Path("03_escenas/reel/assets/img"); im = Image.open(I / "logo-high-academy_transparente.png").convert("RGBA"); a = np.asarray(im).copy(); H, W = a.shape[:2]
lab, n = ndimage.label(a[..., 3] > 60); sz = ndimage.sum(np.ones((H, W)), lab, range(1, n + 1)); gr = [k + 1 for k in np.argsort(-sz)[:8]]
# cada píxel (también el borde suave) pertenece a la punta más cercana, o al centro
q = np.zeros((H, W), int)
for i, k in enumerate(gr): q[lab == k] = i + 1
q[(lab > 0) & (q == 0)] = 9; ix = ndimage.distance_transform_edt(q == 0, return_distances=False, return_indices=True); q = q[tuple(ix)]
E = 810 / W; D = []
def guarda(m, f): b = a.copy(); b[~m] = 0; Image.fromarray(b).resize((810, round(H * E)), Image.LANCZOS).save(I / f, optimize=True)
for i, k in enumerate(gr): y, x = np.nonzero(lab == k); D.append([k, x.mean() * E, y.mean() * E, "#%02x%02x%02x" % tuple(int(v) for v in np.median(a[lab == k][:, :3], 0)), q == i + 1])
D.sort(key=lambda d: math.atan2(d[2] - H * E / 2, d[1] - 405))
for i, d in enumerate(D): guarda(d[4], f"logo_pieza_{i}.png")
guarda(q == 9, "logo_centro.png"); json.dump({"ancho": 810, "alto": round(H * E), "piezas": [[round(d[1], 1), round(d[2], 1), d[3]] for d in D]}, open("03_escenas/reel/logo_piezas.json", "w"))
