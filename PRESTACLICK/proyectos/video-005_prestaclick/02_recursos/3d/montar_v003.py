"""Pasa los renders de escenas_v003.py a webm con transparencia para la composición. Uso (desde video-005_prestaclick): python3 02_recursos/3d/montar_v003.py <trabajo>/w [escenas] [--prueba]
Con --prueba, lo que falte se rellena con el último fotograma. Cada fotograma puede venir recortado a sus objetos: NNNN.txt da la esquina. Las torres se mantienen pegadas al suelo (se mueven con la cámara de cam.json)."""
import sys, json, pathlib, subprocess, cv2, numpy as np
cv2.setNumThreads(1); A = [a for a in sys.argv[1:] if a != "--prueba"]; PR = "--prueba" in sys.argv; W = pathlib.Path(A[0]); R = pathlib.Path(__file__).resolve().parents[2] / "03_escenas/reel/assets/video"; CAM = {int(k): v for k, v in json.load(open(W.parent / "cam.json")).items()}
N = {"cartera": (32, 86, 1000, 1300), "hero": (69, 94, 1080, 1920), "recibo": (102, 137, 840, 1220), "carrito": (141, 181, 1080, 980), "cinta_a": (185, 242, 1080, 780), "cinta_d": (185, 242, 1080, 780), "crono": (234, 308, 960, 1320), "timbre": (306, 383, 1000, 1920), "papeles": (374, 449, 1080, 1920), "estrella": (441, 471, 380, 380),
     "balanza": (466, 533, 960, 1520), "cadena": (553, 587, 1080, 740), "burbuja": (620, 660, 460, 460), "torres": (648, 718, 1080, 1220), "cursor": (690, 712, 420, 420), "rayo": (341, 383, 240, 240), "persona": (353, 383, 240, 240)}      # fotogramas [a, b) y tamaño del recuadro
def sangra(i, u=.5):
    """Extiende el color bajo la zona transparente para que el borde no se ensucie al comprimir."""
    a = i[..., 3].astype(np.float32) / 255; c = i[..., :3].astype(np.float32); m = (a > u).astype(np.float32); o = np.where(m[..., None] > 0, c, 0); hecho = m.copy()
    for k in (3, 7, 17, 41):
        d = cv2.blur(hecho, (k, k)); v = cv2.blur(o * hecho[..., None], (k, k)) / np.maximum(d, 1e-6)[..., None]; n = (hecho == 0) & (d > 1e-4); o[n] = v[n]; hecho[n] = 1
    s = a[..., None]; o = np.where((s > .02) & (s <= u), o * .5 + c * .5, o); return np.dstack([np.clip(o, 0, 255), i[..., 3]]).astype(np.uint8)
def alisa(i):
    """El render usa pocas muestras: suaviza el grano de los bordes y de las zonas con desenfoque de movimiento (solo donde hay transparencia parcial)."""
    p = i.astype(np.float32); p[..., :3] *= p[..., 3:] / 255; A = i[..., 3]; m = ((A > 3) & (A < 252)).astype(np.float32); d = np.clip((cv2.blur(m, (11, 11)) - .4) / .35, 0, 1)[..., None]; g = cv2.GaussianBlur(p, (0, 0), .75) * (1 - d) + cv2.GaussianBlur(p, (0, 0), 2.6) * d
    q = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)), (0, 0), .8)[..., None]; o = p * (1 - q) + g * q; a = o[..., 3:]; return np.dstack([np.clip(o[..., :3] * 255 / np.maximum(a, 1), 0, 255), np.clip(a, 0, 255)]).round().astype(np.uint8)
def lee(p, w, h):
    i = cv2.imread(str(p), -1); t = p.with_suffix(".txt"); x, y = map(int, t.read_text().split()) if t.exists() else (0, 0); o = np.zeros((h, w, 4), np.uint8); i = alisa(i[:h - y, :w - x]); o[y:y + i.shape[0], x:x + i.shape[1]] = i; return o
def sombra(i):
    """torres: la sombra del suelo (negra y semitransparente) se funde hacia los bordes y no recibe el color de las monedas."""
    h, w = i.shape[:2]; a = i[..., 3].astype(np.float32) / 255; y, x = np.mgrid[0:h, 0:w]; m = np.clip(np.minimum(x, w - 1 - x) / 70, 0, 1) * np.clip((h - 1 - y) / 80, 0, 1); k = np.clip((i[..., :3].max(-1).astype(np.float32) * a - 10) / 26, 0, 1); a = a * k + np.clip((a - .05) / .95, 0, 1) * .8 * m * (1 - k)
    c = i[..., :3].astype(np.float32); c[a < .015] = (40, 12, 2); return np.dstack([c, a * 255]).round().clip(0, 255).astype(np.uint8)
def suelo(i, f, ref=690):
    k, z, cx, cy = CAM[min(f, 713)]; _, zr, xr, yr = CAM[ref]; s = z / zr; tx = 540 + (xr - cx) * z - 540 * s; ty = 960 + (yr - cy) * z - 960 * s; p = i.astype(np.float32); p[..., :3] *= p[..., 3:] / 255      # el recuadro empieza en y = 700
    p = cv2.warpAffine(p, np.float32([[s, 0, tx], [0, s, ty + 700 * s - 700]]), (i.shape[1], i.shape[0]), flags=cv2.INTER_CUBIC); a = np.clip(p[..., 3:], 0, 255); return np.dstack([np.clip(p[..., :3] * 255 / np.maximum(a, 1), 0, 255), a]).round().astype(np.uint8)
G = "-colorspace bt709 -color_primaries bt709 -color_trc bt709".split()
for d in A[1:] or N:
    a, b, w, h = N[d]; u = None; ant = dat = None
    c = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", *G, "-crf", "10", "-b:v", "0", "-cpu-used", "4", "-row-mt", "1", "-threads", "2", "-auto-alt-ref", "0", "-g", "15", str(R / f"v3_{d}.webm")], stdin=subprocess.PIPE)
    for f in range(a, b):
        p = W / d / f"{f:04d}.png"; ok = p.exists() and p.stat().st_size > 0
        if not ok and not (PR or (d == "torres" and f > 700)): sys.exit(f"falta {p}")
        u = p if ok else u
        if u is None: dat = bytes(w * h * 4)
        elif u != ant or d == "torres": i = lee(u, w, h); dat = (suelo(sombra(i), f) if d == "torres" else sangra(i)).tobytes(); ant = u
        c.stdin.write(dat)
    c.stdin.close(); assert c.wait() == 0; print("ok", d, a, b, flush=True)
