"""Sigue las dos fichas reales que el profe muestra en T3 (assets/video/m04_T3V3.mp4) fotograma a fotograma.
Plantilla de cada ficha tomada a 2,5 s (caja medida a mano sobre la toma 1080×1920) y búsqueda por correlación normalizada
(OpenCV matchTemplate) en una ventana de ±160 px alrededor de la posición anterior. Escribe seguimiento_fichas.json:
cajas (x0, y0, x1, y1) por fotograma desde 1,5 s hasta el final, que construir_v001.py usa para los marcos de enfoque.
Uso (desde 03_escenas/reel): python3 seguir_fichas.py"""
import json, cv2, numpy as np

SRC = "assets/video/m04_T3V3.mp4"
REF_T = 2.5
CAJAS = {"izq": (180, 704, 380, 984), "der": (650, 680, 910, 1056)}   # a 2,5 s
DESDE, VENT = 1.5, 160

cap = cv2.VideoCapture(SRC); fps = cap.get(cv2.CAP_PROP_FPS); frames = []
while True:
    ok, im = cap.read()
    if not ok:
        break
    frames.append(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY))
ref = frames[int(round(REF_T * fps))]
out = {"fps": fps, "desde": DESDE, "cajas": {}}
for k, (x0, y0, x1, y1) in CAJAS.items():
    tpl = ref[y0:y1, x0:x1]; w, h = x1 - x0, y1 - y0
    res = {}
    for orden in (range(int(round(REF_T * fps)), len(frames)), range(int(round(REF_T * fps)), int(DESDE * fps) - 1, -1)):
        px, py = x0, y0
        for i in orden:
            g = frames[i]
            ax, ay = max(0, px - VENT), max(0, py - VENT)
            bx, by = min(g.shape[1], px + w + VENT), min(g.shape[0], py + h + VENT)
            r = cv2.matchTemplate(g[ay:by, ax:bx], tpl, cv2.TM_CCOEFF_NORMED)
            _, score, _, loc = cv2.minMaxLoc(r)
            px, py = ax + loc[0], ay + loc[1]
            res[i] = (round(i / fps, 3), px, py, px + w, py + h, round(float(score), 3))
    out["cajas"][k] = [res[i] for i in sorted(res)]
    sc = [r[-1] for r in out["cajas"][k]]
    print(k, len(sc), "fotogramas; correlación mín", min(sc), "media", round(float(np.mean(sc)), 3))
json.dump(out, open("seguimiento_fichas.json", "w"), indent=0)
