"""Pasa los renders de escenas_v003.py a vídeo para la composición: iconos → webm con transparencia, mapa → mp4 a 1080×1920, fotos → jpg.
Uso: python3 montar_v003.py <carpeta de trabajo> [escenas]. Con --prueba, lo que aún no está renderizado se rellena con el último fotograma (o un cuadro gris)."""
import sys, pathlib, subprocess, glob, cv2, numpy as np
A = [a for a in sys.argv[1:] if a != "--prueba"]; PR = "--prueba" in sys.argv; W = pathlib.Path(A[0]); R = pathlib.Path(__file__).resolve().parents[2] / "03_escenas/reel/assets"
N = {"iso": (402, 440, 75, 560, 640), "etiqueta": (175, 257, 82, 520, 640), "pin": (262, 330, 68, 620, 560), "lupa": (340, 392, 52, 560, 560), "casa": (609, 634, 36, 720, 600), "edificio": (626, 662, 40, 720, 760), "terreno": (654, 695, 41, 720, 600),
     "moneda": (696, 740, 106, 300, 300), "pinmini": (708, 752, 94, 300, 300), "cama": (736, 780, 66, 300, 300), "burbuja": (1018, 1108, 158, 520, 520), "llave": (1380, 1441, 61, 560, 760), "mapa": (784, 973, 189, 576, 1024)}      # (primero, último, fotogramas del vídeo: si faltan se mantiene el último, ancho, alto)
def sangra(i, u=.5):
    """Extiende el color bajo la zona transparente para que el borde no se ensucie al comprimir."""
    a = i[..., 3].astype(np.float32) / 255; c = i[..., :3].astype(np.float32); m = (a > u).astype(np.float32); o = np.where(m[..., None] > 0, c, 0); hecho = m.copy()
    for k in (3, 7, 17, 41):
        d = cv2.blur(hecho, (k, k)); v = cv2.blur(o * hecho[..., None], (k, k)) / np.maximum(d, 1e-6)[..., None]; n = (hecho == 0) & (d > 1e-4); o[n] = v[n]; hecho[n] = 1
    s = a[..., None]; o = np.where((s > .02) & (s <= u), o * .5 + c * .5, o); return np.dstack([np.clip(o, 0, 255), i[..., 3]]).astype(np.uint8)
def lista(d):
    a, b, n, w, h = N[d]; F, u = [], None
    for f in range(a, a + n):
        q = min(f, b - 1) if d != "burbuja" or f < b else 2 * (b - 1) - f; p = W / d / f"{q:04d}.png"; ok = p.exists() and p.stat().st_size > 0
        if not ok and not PR: sys.exit(f"falta {p}")
        u = p if ok else u; F.append(u)
    return F, w, h
G = "-colorspace bt709 -color_primaries bt709 -color_trc bt709".split()
for d in A[1:] or [*N, "fotos"]:
    if d == "fotos":
        for k in range(6): i = cv2.imread(str(W / f"fotos/{k:04d}.png")); cv2.imwrite(str(R / f"img/il{k}.jpg"), i, [1, 93])
        print("fotos"); continue
    F, w, h = lista(d); gris = np.zeros((h, w, 4), np.uint8); gris[h // 5:-h // 5, w // 5:-w // 5] = (120, 150, 120, 200)
    if d == "mapa": c = ["-vf", "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,unsharp=5:5:0.45:5:5:0,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-g", "15", "-bf", "2", *G, "-movflags", "+faststart", str(R / "video/mapa.mp4")]
    else: c = ["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", *G, "-crf", "10", "-b:v", "0", "-cpu-used", "3", "-row-mt", "1", "-auto-alt-ref", "0", "-g", "15", str(R / f"video/i3_{d}.webm")]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}", "-r", "30", "-i", "-", *c], stdin=subprocess.PIPE); ant, dat = 0, None
    for f in F:
        if f != ant or dat is None: i = gris if f is None else cv2.imread(str(f), -1); i = np.dstack([i, np.full(i.shape[:2], 255, np.uint8)]) if i.shape[2] == 3 else i; dat = (i if d == "mapa" else sangra(i, .02 if d == "lupa" else .5)).tobytes(); ant = f
        p.stdin.write(dat)
    p.stdin.close(); assert p.wait() == 0; print(d, len(F), "fotogramas", flush=True)
