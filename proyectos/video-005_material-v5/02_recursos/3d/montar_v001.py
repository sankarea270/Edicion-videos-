"""Pasa los renders de escenas_v001.py a webm con transparencia para la composición. Uso: python3 montar_v001.py <carpeta w> [escenas]. Con --prueba, lo que falte se rellena con el último fotograma."""
import sys, pathlib, subprocess, cv2, numpy as np
A = [a for a in sys.argv[1:] if a != "--prueba"]; PR = "--prueba" in sys.argv; W = pathlib.Path(A[0]); R = pathlib.Path(__file__).resolve().parents[2] / "03_escenas/reel/assets/video"
N = {"chispa": (45, 45), "megafono": (60, 60), "corazon": (45, 45), "avion": (45, 45), "calendario": (52, 66), "barrio": (46, 75)}      # (renderizados, fotogramas del vídeo: se mantiene el último)
def sangra(i, u=.5):
    """Extiende el color bajo la zona transparente para que el borde no se ensucie al comprimir."""
    a = i[..., 3].astype(np.float32) / 255; c = i[..., :3].astype(np.float32); m = (a > u).astype(np.float32); o = np.where(m[..., None] > 0, c, 0); hecho = m.copy()
    for k in (3, 7, 17, 41):
        d = cv2.blur(hecho, (k, k)); v = cv2.blur(o * hecho[..., None], (k, k)) / np.maximum(d, 1e-6)[..., None]; n = (hecho == 0) & (d > 1e-4); o[n] = v[n]; hecho[n] = 1
    s = a[..., None]; o = np.where((s > .02) & (s <= u), o * .5 + c * .5, o); return np.dstack([np.clip(o, 0, 255), i[..., 3]]).astype(np.uint8)
G = "-colorspace bt709 -color_primaries bt709 -color_trc bt709".split()
def limpia(i):
    """barrio: la sombra del suelo se funde hacia los bordes para que no se vea el rectángulo del render."""
    h, w = i.shape[:2]; a = i[..., 3].astype(np.float32) / 255; y, x = np.mgrid[0:h, 0:w]; m = np.clip(np.minimum(x, w - 1 - x) / 70, 0, 1) * np.clip((h - 1 - y) / 90, 0, 1); osc = (i[..., :3].max(-1) < 26) & (a < .93); a = np.where(osc, np.clip((a - .06) / .94, 0, 1) * .75, a); i[..., 3] = (a * m * 255).round().astype(np.uint8); return i
for d in A[1:] or N:
    q, n = N[d]; u = None; F = []
    for f in range(n):
        p = W / d / f"{min(f, q - 1):04d}.png"; ok = p.exists() and p.stat().st_size > 0
        if not ok and not PR: sys.exit(f"falta {p}")
        u = p if ok else u; F.append(u)
    im = cv2.imread(str(F[0]), -1); h, w = im.shape[:2]; h -= h % 2; w -= w % 2
    c = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", *G, "-crf", "10", "-b:v", "0", "-cpu-used", "3", "-row-mt", "1", "-auto-alt-ref", "0", "-g", "15", str(R / f"i3_{d}.webm")], stdin=subprocess.PIPE); ant = dat = None
    for f in F:
        if f != ant: i = cv2.imread(str(f), -1)[:h, :w].copy(); i = limpia(i) if d == "barrio" else i; dat = sangra(i).tobytes(); ant = f
        c.stdin.write(dat)
    c.stdin.close(); assert c.wait() == 0; print("ok", d, w, h, n)
