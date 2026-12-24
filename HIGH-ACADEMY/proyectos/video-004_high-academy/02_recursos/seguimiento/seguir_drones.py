"""Sigue puntos fijos del suelo/edificio en las tomas de dron (homografía por ORB + RANSAC contra el fotograma ancla del plano).
Escribe seguimiento.json: por plano y punto, posición [x, y] por fotograma, en coordenadas de 1080×1920.
Uso (desde la carpeta del proyecto): python3 02_recursos/seguimiento/seguir_drones.py"""
import cv2, json, numpy as np, pathlib
V = pathlib.Path("03_escenas/reel/assets/video")
PUNTOS = json.load(open("02_recursos/seguimiento/puntos.json"))
out = {}
for clip, pts in PUNTOS.items():
    cap = cv2.VideoCapture(str(V / f"{clip}.mp4")); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(cv2.cvtColor(cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY))
    orb = cv2.ORB_create(5000); k0, d0 = orb.detectAndCompute(fr[0], None); bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    names = list(pts); P0 = np.float32([pts[n] for n in names]); tr = np.zeros((len(fr), len(names), 2)); inl = []
    for i, f in enumerate(fr):
        k, d = orb.detectAndCompute(f, None); m = bf.match(d0, d)
        a = np.float32([k0[x.queryIdx].pt for x in m]); b = np.float32([k[x.trainIdx].pt for x in m])
        for j, p in enumerate(P0):       # homografía local: pesan los puntos cercanos al que se sigue
            near = np.hypot(*(a - p).T) < 420
            H, ms = cv2.findHomography(a[near], b[near], cv2.RANSAC, 3.0) if near.sum() > 30 else cv2.findHomography(a, b, cv2.RANSAC, 3.0)
            tr[i, j] = cv2.perspectiveTransform(p.reshape(1, 1, 2), H)[0, 0]
            inl.append(int(ms.sum()))
    k = np.array([1, 2, 3, 4, 3, 2, 1.]); k /= k.sum()
    pad = np.concatenate([2 * tr[:1] - tr[3:0:-1], tr, 2 * tr[-1:] - tr[-2:-5:-1]])
    sm = np.stack([[np.convolve(pad[:, j, c], k, "valid") for c in (0, 1)] for j in range(len(names))]).transpose(2, 0, 1)
    print(clip, len(fr), "fot; inliers mín", min(inl), "| desajuste máx tras suavizar", round(float(np.abs(sm - tr).max()), 2), "px")
    out[clip] = {n: [[round(float(x), 1), round(float(y), 1)] for x, y in sm[:, j]] for j, n in enumerate(names)}
    out[clip]["_fot"] = len(fr)
json.dump(out, open("02_recursos/seguimiento/seguimiento.json", "w"))
