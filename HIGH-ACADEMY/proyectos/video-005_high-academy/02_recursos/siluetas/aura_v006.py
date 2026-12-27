"""Aura (v006): vapor de luz blanca que nace del contorno del profesor y sube. Se calcula a partir de su silueta, así que lo acompaña fotograma a fotograma.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/aura_v006.py <clip> <fotograma en que se enciende> <fotogramas>   → assets/video/aura_<clip>.webm (blanco con transparencia)"""
import subprocess, sys, pathlib
import numpy as np, cv2
clip, F0, NF = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); V = pathlib.Path("03_escenas/reel/assets/video"); W, H = 648, 1152
al = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", str(V / f"{clip}_silueta.webm"), "-vf", f"alphaextract,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W).astype(np.float32) / 255
rng = np.random.default_rng(7); gr = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def campo(s, n=2):      # ruido suave que se puede desplazar sin costuras
    a = rng.standard_normal((H // 2, W // 2)).astype(np.float32); a = cv2.GaussianBlur(np.pad(a, 60, mode="wrap"), (0, 0), s / 2)[60:-60, 60:-60]; return cv2.resize(a / a.std(), (W, H), interpolation=cv2.INTER_CUBIC)
G = [campo(s) for s in (46, 20, 9)]; rueda = lambda a, dx, dy: np.roll(a, (int(dy), int(dx)), (0, 1))
A = np.zeros((H, W), np.float32); fino = A.copy()
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "16", "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(V / f"aura_{clip}.webm")], stdin=subprocess.PIPE)
for k in range(NF):
    m = al[min(F0 + k, len(al) - 1)]; ent = min(1, (k + 1) / 7)
    b = gr(m, 16); gx = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3) * 26; borde = gr(np.clip(cv2.dilate(m, np.ones((13, 13))) - cv2.erode(m, np.ones((7, 7))), 0, 1), 2.6); alto = np.clip(1.15 - yy / H * .75, .3, 1); P = 5
    for sub in range(P):     # pasos cortos: el vapor sale continuo, sin rayas
        q = 2 * (k + sub / P); u = 2.6 * rueda(G[0], q * .7, -q * 2.2) + 1.9 * rueda(G[1], -q * 1.1, -q * 4) + .7 * rueda(G[2], q * .8, -q * 6); v = 5.0 + 1.3 * rueda(G[1], q * 1.3, -q * 3); h = 2 / P
        mx, my = xx + (gx * 5 - u) * h, yy + np.maximum(v, 1) * (1 + .5 * ent) * h
        A = cv2.remap(A, mx, my, cv2.INTER_LINEAR) * .952 ** h; fino = cv2.remap(fino, mx, my, cv2.INTER_LINEAR) * .925 ** h
        veta = np.clip(.40 + .50 * rueda(G[1], q * 1.2, q * .8) + .45 * rueda(G[2], -q * .9, -q * .7), 0, 1.6)
        A += (np.maximum(A, borde * veta * alto * ent * .95) - A) * .55; fino += (np.maximum(fino, borde * np.clip(veta - .5, 0, 1) * alto * ent * 1.2) - fino) * .5
    halo = np.clip(gr(m, 34) * 1.0, 0, 1) * .34 * ent + np.clip(gr(m, 9), 0, 1) * .30 * ent
    L = 1 - (1 - np.clip(halo, 0, 1)) * (1 - np.clip(gr(A, 2.2) * .62, 0, 1)) * (1 - np.clip(gr(fino, .8) * .75, 0, 1)); L *= np.clip((yy + 30) / 120, 0, 1)
    p.stdin.write(np.dstack([np.full((H, W), 255, np.uint8)] * 3 + [(np.clip(L, 0, 1) * 255).astype(np.uint8)]).tobytes())
p.stdin.close(); p.wait(); print("ok", clip, NF)
