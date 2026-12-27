"""Silueta sin contorno de pegatina, con el borde ceñido (sin halo de la pared clara) y sin velo en los gestos rápidos, para poner al profesor sobre fondos oscuros.
Antes: la silueta de generar_siluetas.py «<clip> todo» (sin «borde»), con la máscara de cada fotograma sola (M[k], sin promediar con los vecinos) y guardada como <clip>_cruda.webm.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/silueta_limpia.py p03b_T1 → assets/video/p03b_T1_limpia.webm"""
import subprocess, sys, pathlib, numpy as np, cv2
V = pathlib.Path("03_escenas/reel/assets/video"); c = sys.argv[1]; W, H = 1296, 2304; w2, h2 = W // 2, H // 2; el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)); VP = ("-c:v", "libvpx-vp9")
lee = lambda f, vf, w, h, ent=(): np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *ent, "-i", str(V / f), "-vf", f"{vf}scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, h, w)
GR, AL = lee(f"{c}.mp4", "", w2, h2), lee(f"{c}_cruda.webm", "alphaextract,", W, H, VP); N = min(len(GR), len(AL)); dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def lleva(ref, k):      # silueta del fotograma ref colocada en el k con el movimiento de la toma
    fl = cv2.resize(dis.calc(GR[k], GR[ref], None), (W, H), interpolation=cv2.INTER_LINEAR) * 2; return cv2.remap(AL[ref].astype(np.float32) / 255, xx + fl[..., 0], yy + fl[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
# (fotograma bueno, desde, hasta, columnas): donde el recorte automático pierde un trozo, se rellena con la silueta buena llevada hasta ahí (y lo que sobresale de ella, como un trozo del escudo de la pared, se quita)
ARREGLO = {"p15_T5": [(57, 24, 71, (0, .42))]}.get(c, [])
if ARREGLO: AL = AL.copy(); AL[57] = (np.median([lleva(k, 57) for k in (36, 40, 45, 49, 57, 65, 67, 69, 71)], axis=0) * 255).astype(np.uint8); AL[57][940:1200, 110:300] = np.maximum(AL[57], cv2.morphologyEx(AL[57], cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (91, 91))))[940:1200, 110:300]      # la silueta buena: mediana de varios fotogramas casi quietos, para que no lleve restos sueltos
i = subprocess.Popen(["ffmpeg", "-v", "error", *VP, "-i", str(V / f"{c}_cruda.webm"), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
o = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", *VP, "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "12", "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(V / f"{c}_limpia.webm")], stdin=subprocess.PIPE)
for n in range(N):
    f = np.frombuffer(i.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3).astype(np.float32); a = AL[n].astype(np.float32) / 255
    if 0 < n < N - 1: p, q = lleva(n - 1, n), lleva(n + 1, n); a = np.maximum(np.minimum(a, np.maximum(p, q)), np.minimum(p, q))      # mediana de tres, siguiendo el movimiento
    for ref, k0, k1, (x0, x1) in ARREGLO:
        if k0 <= n <= k1: z = np.clip((x1 * W - np.arange(W, dtype=np.float32)) / 40, 0, 1)[None] * (np.arange(W) >= x0 * W); b = lleva(ref, n); g = cv2.GaussianBlur(cv2.dilate(b, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))), (0, 0), 2) if n >= k0 + 3 else 1.0; a = a * (1 - z) + np.minimum(np.maximum(a, b), g) * z
    if c == "p15_T5" and 14 <= n <= 23:      # al bajar el dedo, el recorte arrastra una tira fina del escudo de la pared junto a la mano: ahí solo se queda la piel
        y0, y1, u0, u1 = (740, 985, 180, 335) if n <= 20 else (740, 945, 180, 268) if n == 21 else (740, 965, 180, 250); piel = cv2.GaussianBlur(f[..., 2] - f[..., 1], (0, 0), 3)[y0:y1, u0:u1]; a = a.copy(); a[y0:y1, u0:u1] = np.minimum(a[y0:y1, u0:u1], np.clip((piel - 14) / 10, 0, 1))
    a = cv2.GaussianBlur(cv2.erode(a, el), (0, 0), 1.0); t = np.clip((a - .46) / .36, 0, 1); a = t * t * (3 - 2 * t)
    _, lab, st, _ = cv2.connectedComponentsWithStats((a > .25).astype(np.uint8)); a[lab != 1 + int(np.argmax(st[1:, 4]))] = 0
    # el color del borde se toma de dentro del cuerpo, para que no quede luz de la pared
    s = cv2.erode((a > .98).astype(np.uint8), el).astype(np.float32); p = cv2.GaussianBlur(s, (0, 0), 6); d = np.stack([cv2.GaussianBlur(f[..., k] * s, (0, 0), 6) / np.maximum(p, 1e-3) for k in range(3)], -1); m = (np.clip(1 - s, 0, 1) * (p > .02) * .75)[..., None]; f = np.clip(f * (1 - m) + np.minimum(d, f + 12) * m, 0, 255)
    o.stdin.write(np.dstack([f, a * 255]).round().astype(np.uint8).tobytes())
o.stdin.close(); o.wait(); print("ok", c, N)
