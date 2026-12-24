"""Mide la cara del profesor a los dos lados de cada cambio de plano (centro y ancho, en píxeles de 1080×1920) para que coincidan al fundirse.
Se usa la silueta: alto y ancho de la cabeza no dependen del gesto. Uso (desde la carpeta del proyecto): python3 02_recursos/caras_enlace.py"""
import json, subprocess, numpy as np, cv2
V = "03_escenas/reel/assets/video/"; E = json.load(open("edl_v004.json")); S = {s["seg"]: s for s in E["segmentos"]}
C = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
def lee(c): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", V + c + ".mp4", "-vf", "scale=1080:1920", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 1920, 1080)
def cara(F):
    r = []
    for f in F:
        q = C.detectMultiScale(f[:1200], 1.05, 6, minSize=(150, 150))
        if len(q): x, y, w, h = max(q, key=lambda z: z[2]); r.append((x + w / 2, y + h / 2, w))
    return [round(float(v), 1) for v in np.median(r, 0)] + [len(r)] if r else None
D = {}
for n, k in ((int(a), b) for a, b in E["enlaces"].items()):
    a = lee(S[n - 1]["clip"]); m = len(a) - k // 2; D[n] = {"sale": cara(a[m - 5:m + 4]), "entra": cara(lee(f"pre_{n:02d}")[max(0, k // 2 - 4):k // 2 + 5])}; print(n, D[n])
D["s3"] = cara(lee("p03b_T1")[-14:]); print(D["s3"]); json.dump(D, open("03_escenas/reel/caras_enlace.json", "w"))
