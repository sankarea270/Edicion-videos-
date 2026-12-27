"""Silueta de cuerpo entero (v006): con la sala apagada el recorte ya no puede terminar a media altura. La mitad de arriba es el recorte ya revisado; la de abajo sale de
birefnet cada 3 fotogramas (el cuerpo casi no se mueve). Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/silueta_completa.py <clip> <nombre nuevo> [primer fotograma]"""
import subprocess, pathlib, sys, tempfile
import numpy as np, cv2
from scipy import ndimage
from PIL import Image
V = pathlib.Path("03_escenas/reel/assets/video"); clip, nuevo = sys.argv[1:3]; F0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0; W, H = 1296, 2304; T = pathlib.Path(tempfile.gettempdir()) / f"mascaras_{nuevo}"; T.mkdir(exist_ok=True)
F = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(V / f"{clip}.mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W, 3)
A = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", str(V / f"{clip}_silueta.webm"), "-vf", "alphaextract", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W)
N = min(len(F), len(A)); cl = sorted(set(range(F0, N, 3)) | {N - 1}); M = {}; fino = str(pathlib.Path(__file__).with_name("recorte_fino.py")); print("máscaras", len(cl), flush=True)
for k in cl:
    q = T / f"m{k:03d}.png"
    if not q.exists(): Image.fromarray(F[k]).save(T / "f.png", compress_level=1); subprocess.run([sys.executable, fino, "mascara", str(T / "f.png"), str(q)], check=True)
    M[k] = np.asarray(Image.open(q), np.float32) / 255; print(nuevo, k, "de", N - 1, flush=True)
for a, b in zip(cl, cl[1:]):
    for k in range(a + 1, b): M[k] = M[a] + (M[b] - M[a]) * (k - a) / (b - a)
y = np.arange(H, dtype=np.float32)[:, None]; arr = np.clip((1010 - y) / 90, 0, 1)      # de aquí para arriba, el recorte ya revisado
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "18", "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(V / f"{nuevo}_silueta.webm")], stdin=subprocess.PIPE)
for k in range(N):
    al = A[k].astype(np.float32) / 255
    if k >= F0:
        m = M[k]; lab, n = ndimage.label(m > .4); z = ndimage.sum(np.ones_like(m), lab, range(1, n + 1)); m = m * cv2.dilate((lab == 1 + int(np.argmax(z))).astype(np.uint8), np.ones((7, 7)))
        b = cv2.GaussianBlur(np.clip((cv2.erode(m, np.ones((3, 3))) - .12) / .8, 0, 1), (0, 0), .7); al = al * arr + b * (1 - arr)
    p.stdin.write(np.dstack([F[k], (al * 255).round().clip(0, 255).astype(np.uint8)]).tobytes())
p.stdin.close(); p.wait(); print("ok", nuevo, N)
