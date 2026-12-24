"""Capas del cierre (v004): de la imagen de cierre con la fecha corregida salen el papel solo y cada texto por separado, para que entren uno a uno.
Los textos se sacan como tinta sobre papel transparente; puestos en su sitio reproducen la imagen del cliente. No se redibuja nada.
Uso (desde la carpeta del proyecto): python3 02_recursos/cierre_capas.py"""
import json, pathlib
import numpy as np, cv2
O = pathlib.Path("03_escenas/reel/assets/img"); im = cv2.resize(cv2.imread("../../MARCA/cierre/cierre-high-academy_03-enero.png"), (2160, 3840), interpolation=cv2.INTER_AREA)
CAJAS = {"ciclo": (187, 792, 893, 940), "grupos": (251, 955, 829, 1060), "inicio": (299, 1160, 783, 1202), "fono": (362, 1230, 716, 1296)}      # x0, y0, x1, y1 en 1080×1920
# papel: cada zona con tinta se cambia por papel de una zona vacía de la misma imagen, cosido sin costura
papel = im.copy()
def cose(x0, y0, x1, y1, sy):
    x0, y0, x1, y1, sy = (int(2 * v) for v in (x0, y0, x1, y1, sy)); global papel
    m = np.full((y1 - y0, x1 - x0), 255, np.uint8); papel = cv2.seamlessClone(im[sy:sy + y1 - y0, x0:x1].copy(), papel, m, ((x0 + x1) // 2, (y0 + y1) // 2), cv2.NORMAL_CLONE)
for c, sy in (((340, 340, 742, 742), 1400), ((140, 760, 940, 1090), 1420), ((240, 1130, 840, 1325), 1560)): cose(*c, sy)
cv2.imwrite(str(O / "cierre_papel.jpg"), cv2.resize(papel, (1080, 1920), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 94])
D = {}
for n, (x0, y0, x1, y1) in CAJAS.items():
    g = 14; a = im[2 * (y0 - g):2 * (y1 + g), 2 * (x0 - g):2 * (x1 + g)].astype(np.float32); p = papel[2 * (y0 - g):2 * (y1 + g), 2 * (x0 - g):2 * (x1 + g)].astype(np.float32)
    r = np.clip(a / p * 1.0, 0, 1); al = 1 - r.min(2); al = np.clip((al - .035) / .965, 0, 1); q = np.where(al[..., None] > 0, np.clip((r - (1 - al[..., None])) / np.maximum(al[..., None], 1e-3), 0, 1), 0)
    if n == "ciclo":      # dentro de la placa, las letras blancas también son tinta: placa opaca
        s = (al > .3).astype(np.uint8); s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((61, 61), np.uint8)); c, _ = cv2.findContours(s, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); s = cv2.drawContours(np.zeros_like(s), c, -1, 1, -1); s = cv2.erode(s, np.ones((5, 5), np.uint8)).astype(bool)
        al = np.where(s, 1, al); q = np.where(s[..., None], a / 255, q)
    cv2.imwrite(str(O / f"cierre_{n}.png"), (np.dstack([q, al]) * 255).round().astype(np.uint8)); D[n] = (x0 - g, y0 - g, x1 - x0 + 2 * g, y1 - y0 + 2 * g)
pathlib.Path("03_escenas/reel/cierre_capas.json").write_text(json.dumps(D))
z = cv2.resize(papel, (2160, 3840)).astype(np.float32)
for n, (x, y, w, h) in D.items(): q = cv2.imread(str(O / f"cierre_{n}.png"), -1).astype(np.float32); A = q[..., 3:] / 255; z[2 * y:2 * (y + h), 2 * x:2 * (x + w)] = z[2 * y:2 * (y + h), 2 * x:2 * (x + w)] * (1 - A) + q[..., :3] * A
d = np.abs(z - im.astype(np.float32)).mean(2); d[700:1480, 680:1480] = 0; print("diferencia con la original en los textos: media", d[1560:2620].mean().round(2), "máx", d[1560:2620].max().round(0)); cv2.imwrite("/tmp/claude-0/s/582414060298/scratchpad/ha5/capas.jpg", np.hstack([cv2.resize(q.astype(np.uint8), (540, 960), interpolation=cv2.INTER_AREA) for q in (im, papel, z)]))
