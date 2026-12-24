"""Separa los 8 brazos de la estrella del logo (MARCA) para poder abrirlos uno a uno alrededor del número de «cuarto piso».
Uso (desde la carpeta del proyecto): python3 02_recursos/separar_estrella.py → 03_escenas/reel/assets/img/brazos/b1…b8.png (lienzo 760×760, centrado)"""
import numpy as np, pathlib
from PIL import Image
from scipy.ndimage import label
im = Image.open("03_escenas/reel/assets/img/logo-high-academy_transparente.png").convert("RGBA"); a = np.array(im).astype(float)
sat = a[..., :3].max(-1) - a[..., :3].min(-1); m = (a[..., 3] > 90) & (sat > 60)
lab, n = label(m); tam = np.bincount(lab.ravel()); ids = [i for i in np.argsort(-tam) if i][:8]
print(im.size, "piezas", n, "tamaños", [int(tam[i]) for i in ids])
cen = np.array([[np.mean(np.where(lab == i)[1]), np.mean(np.where(lab == i)[0])] for i in ids]); cx, cy = cen.mean(0); R = max(np.hypot(*(np.argwhere(np.isin(lab, ids))[:, ::-1] - [cx, cy]).T))
ang = (np.degrees(np.arctan2(cen[:, 1] - cy, cen[:, 0] - cx)) + 90) % 360; orden = np.argsort((ang + 20) % 360)
O = pathlib.Path("03_escenas/reel/assets/img/brazos"); O.mkdir(exist_ok=True); from scipy.ndimage import binary_dilation, distance_transform_edt
_, (iy, ix) = distance_transform_edt(~np.isin(lab, ids), return_indices=True); duenyo = lab[iy, ix]      # cada píxel de borde va con su brazo más cercano
for k, j in enumerate(orden):
    i = ids[j]; q = a.copy(); zona = binary_dilation(lab == i, iterations=3) & (duenyo == i); q[..., 3] *= zona
    s = 370 / R; L = 760; p = Image.fromarray(q.astype(np.uint8)).transform((L, L), Image.AFFINE, (1 / s, 0, cx - 380 / s, 0, 1 / s, cy - 380 / s), Image.BICUBIC); p.save(O / f"b{k + 1}.png")
    print(k + 1, "ángulo", round(float(ang[j])), "color", a[lab == i][:, :3].mean(0).round().astype(int).tolist())
