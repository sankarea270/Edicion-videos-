"""Limpia las siluetas de rembg por encima del cuello: deja solo la cabeza.
Problema: u2net_human_seg pega a la cabeza el escudo «I.E.P.» del cartel morado (T1) y las caras impresas de los folletos (T3).
Solución: se localiza la cara en cada fotograma (Haar de OpenCV, con seguimiento para ignorar caras de folletos y del escudo),
se suaviza su trayectoria y, por encima de la línea del cuello, la máscara se limita a una elipse de cabeza con borde suave.
Por debajo del cuello la silueta queda igual. Las manos levantadas sobre el cuello quedan detrás del titular (no delante).
Uso (desde video-003_high-academy): python3 02_recursos/siluetas/limpiar_cabeza.py [segmentos…]
Lee  03_escenas/reel/assets/video/<seg>.mp4 y <seg>_silueta.webm; escribe <seg>_silueta.webm (el original queda como _silueta_rembg.webm)."""
import subprocess, pathlib, tempfile, sys, shutil
import numpy as np, cv2
from PIL import Image

V = pathlib.Path("03_escenas/reel/assets/video")
SEGS = sys.argv[1:] or ["m01_T1V3"]
casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def caras(mp4):
    cap = cv2.VideoCapture(str(mp4)); res = []; prev = None
    while True:
        ok, im = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(im, (540, 960)), cv2.COLOR_BGR2GRAY)
        fs = [tuple(float(v) * 2 for v in r) for r in casc.detectMultiScale(g, 1.1, 5, minSize=(40, 40))]
        if prev is None:   # primer fotograma: la cara más grande en la mitad superior
            fs = [f for f in fs if f[1] < 960] or fs
            pick = max(fs, key=lambda f: f[2]) if fs else None
        else:              # seguimiento: la más cercana a la anterior y de tamaño parecido
            cand = [f for f in fs if abs(f[2] - prev[2]) < 0.45 * prev[2]]
            pick = min(cand, key=lambda f: (f[0] + f[2] / 2 - prev[0] - prev[2] / 2) ** 2 + (f[1] + f[3] / 2 - prev[1] - prev[3] / 2) ** 2) if cand else None
            if pick is not None and np.hypot(pick[0] - prev[0], pick[1] - prev[1]) > 0.8 * prev[2]:
                pick = None
        res.append(pick if pick is not None else prev)
        prev = res[-1]
    a = np.array(res, dtype=np.float64)
    # suavizado (media móvil de 7 fotogramas) para que la elipse no tiemble
    k = 7; pad = np.pad(a, ((k // 2, k // 2), (0, 0)), mode="edge")
    return np.array([pad[i:i + k].mean(axis=0) for i in range(len(a))])


yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32)
for seg in SEGS:
    mp4, web = V / f"{seg}.mp4", V / f"{seg}_silueta.webm"
    orig = V / f"{seg}_silueta_rembg.webm"
    if not orig.exists():
        shutil.copy(web, orig)
    F = caras(mp4)
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        subprocess.run(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", str(orig), str(td / "s%04d.png")], check=True)
        fr = sorted(td.glob("s*.png"))
        for i, f in enumerate(fr):
            x, y, w, h = F[min(i, len(F) - 1)]
            cx, cy, ax, ay = x + w / 2, y + 0.40 * h, 0.66 * w, 0.84 * h
            d = np.sqrt(((xx - cx) / ax) ** 2 + ((yy - cy) / ay) ** 2)
            ell = np.clip((1.0 - d) / 0.06, 0, 1)                    # elipse de cabeza con borde suave
            cuello = y + 1.08 * h
            below = np.clip((yy - cuello) / 24.0, 0, 1)               # rampa de 24 px en la línea del cuello
            keep = np.maximum(ell, below)
            im = np.array(Image.open(f).convert("RGBA"))
            im[..., 3] = (im[..., 3].astype(np.float32) * keep).astype(np.uint8)
            Image.fromarray(im).save(td / f"o{i:04d}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(td / "o%04d.png"), "-c:v", "libvpx-vp9",
                        "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "22", "-row-mt", "1", "-auto-alt-ref", "0", str(web)], check=True)
        print(web, len(fr), "fotogramas; cara media", F.mean(axis=0).round())
