"""Fotogramas → piezas de la composición. Uso: python3 codificar.py <carpeta de trabajo> <assets> nombre…
mano, tel_demos, tel_servicios, web, tienda, app, tresd, gato (WebM con alfa) · monitor (MP4) · sp_<objeto> (tira de 48 fotogramas) · o_<objeto> (fotograma 0) · muro"""
import sys, subprocess, pathlib, cv2, numpy as np
E, A = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); V, I = A / "video", A / "img"
def lee(p):   # color premultiplicado + alfa
    m = cv2.imread(str(p), cv2.IMREAD_UNCHANGED).astype(np.float32); a = m[..., 3:] / 255 if m.shape[2] == 4 else np.ones_like(m[..., :1]); return np.dstack([m[..., :3] * a, a])
def nat(o): a = np.clip(o[..., 3:], 0, 1); return np.clip(np.dstack([np.where(a > .004, o[..., :3] / np.maximum(a, .004), 0), a * 255]) + .5, 0, 255).astype(np.uint8)
def esc(o, w, h): return o if o.shape[:2] == (h, w) else cv2.resize(o, (w, h), interpolation=cv2.INTER_AREA if o.shape[1] > w else cv2.INTER_CUBIC)
for n in sys.argv[3:]:
    if n.startswith("sp_"): L = [nat(esc(lee(E / f"bl/obj_{n[3:]}/{f:04d}.png"), 256, 256)) for f in range(48)]; cv2.imwrite(str(I / f"s_{n[3:]}.webp"), np.hstack(L), [cv2.IMWRITE_WEBP_QUALITY, 90]); print(n); continue
    if n.startswith("o_"): cv2.imwrite(str(I / f"{n}.webp"), nat(lee(E / f"bl/obj_{n[2:]}/0000.png")), [cv2.IMWRITE_WEBP_QUALITY, 93]); print(n); continue
    if n == "muro": [cv2.imwrite(str(I / f"muro_{f}.webp"), cv2.imread(str(E / f"bl/muro/{f:04d}.png"))[..., :3], [cv2.IMWRITE_WEBP_QUALITY, 93]) for f in range(3)]; print(n); continue
    d = E / ("mano/f" if n == "mano" else f"bl/{n}" if n.startswith(("tel", "mon")) else f"bl/obj_{n}"); fs = sorted(d.glob("*.png")); N = [int(f.stem) for f in fs]; assert N == list(range(len(N))), (n, "faltan fotogramas")
    w, h = {"mano": (1080, 1500), "tel_demos": (950, 1690), "tel_servicios": (1080, 1920), "monitor": (1080, 1920)}.get(n, (cv2.imread(str(fs[0])).shape[1],) * 2)
    if n == "gato": fs = fs * 2   # dos vueltas del bucle: su escena dura más de 1,6 s
    mp4 = n == "monitor"; pf = "bgr24" if mp4 else "bgra"
    ar = ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "9", "-preset", "fast", "-g", "15", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709"] if mp4 else ["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-crf", "12", "-b:v", "0", "-cpu-used", "4", "-row-mt", "1", "-auto-alt-ref", "0", "-g", "30"]
    sal = V / f"{n}.{'mp4' if mp4 else 'webm'}"; p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", pf, "-s", f"{w}x{h}", "-r", "30", "-i", "-", *ar, str(sal)], stdin=subprocess.PIPE)
    for f in fs: o = esc(lee(f), w, h); p.stdin.write((np.clip(o[..., :3] + .5, 0, 255).astype(np.uint8) if mp4 else nat(o)).tobytes())
    p.stdin.close(); p.wait(); print(n, len(fs), sal.stat().st_size // 1024, "KB", flush=True)
