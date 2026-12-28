"""Pasa los renders de escenas.py a los archivos que usa la composición (webm con transparencia, fotos y puerta).
Uso: python3 montar.py <carpeta de trabajo> [s5 s2 escudo medallas fijos]"""
import sys, pathlib, subprocess, glob, cv2, numpy as np
W = pathlib.Path(sys.argv[1]); R = pathlib.Path(__file__).resolve().parents[2] / "03_escenas/reel/assets"; que = sys.argv[2:] or ["fijos", "s5", "s2", "escudo", "medallas"]
def sangra(i):
    """Extiende el color bajo la zona transparente para que el borde no se ensucie al comprimir."""
    a = i[..., 3].astype(np.float32) / 255; c = i[..., :3].astype(np.float32); m = (a > .5).astype(np.float32); o = np.where(m[..., None] > 0, c, 0); hecho = m.copy()
    for k in (3, 7, 17, 41):
        d = cv2.blur(hecho, (k, k)); v = cv2.blur(o * hecho[..., None], (k, k)) / np.maximum(d, 1e-6)[..., None]; n = (hecho == 0) & (d > 1e-4); o[n] = v[n]; hecho[n] = 1
    s = a[..., None]; o = np.where((s > .02) & (s <= .5), o * .5 + c * .5, o); return np.dstack([np.clip(o, 0, 255), i[..., 3]]).astype(np.uint8)
def webm(d, out):
    F = sorted(glob.glob(f"{W}/{d}/*.png")); h, w = cv2.imread(F[0], -1).shape[:2]; w2, h2 = w + w % 2, h + h % 2; (R / "video").mkdir(exist_ok=True)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w2}x{h2}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-crf", "8", "-b:v", "0",
                          "-cpu-used", "2", "-row-mt", "1", "-auto-alt-ref", "0", "-g", "15", str(R / "video" / out)], stdin=subprocess.PIPE)
    for f in F: p.stdin.write(cv2.copyMakeBorder(sangra(cv2.imread(f, -1)), 0, h2 - h, 0, w2 - w, cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close(); assert p.wait() == 0; print(out, len(F), "fotogramas", (w2, h2), (R / "video" / out).stat().st_size // 1024, "KB")
if "fijos" in que:
    for n in ("celular", "mando", "camara"): cv2.imwrite(str(R / f"img/foto_{n}.jpg"), cv2.convertScaleAbs(cv2.resize(cv2.imread(f"{W}/foto_{n}.png"), (640, 640), interpolation=cv2.INTER_AREA), alpha=1.1), [1, 95])
    cv2.imwrite(str(R / "img/puerta3d.jpg"), cv2.imread(f"{W}/puertaG.png")[..., :3], [1, 95]); cv2.imwrite(str(R / "img/rueda3d.png"), cv2.imread(f"{W}/ruedaG.png", -1)[560:1360, 140:940])
for q, L in (("s5", [("s5", "boveda_s5")]), ("s2", [("s2", "articulos_s2")]), ("escudo", [("escudo", "escudo_s5")]), ("medallas", [("medalla1", "escudo_s6"), ("medalla2", "corazon_s6")])):
    if q in que:
        for d, o in L: webm(d, o + ".webm")
