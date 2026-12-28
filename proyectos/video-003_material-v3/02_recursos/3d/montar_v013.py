"""Pasa los renders de iconos_v013.py a webm con transparencia para la composición. Uso: python3 montar_v013.py <carpeta de trabajo> [casa celular monedas]"""
import sys, pathlib, subprocess, glob, cv2, numpy as np
W = pathlib.Path(sys.argv[1]); R = pathlib.Path(__file__).resolve().parents[2] / "03_escenas/reel/assets/video"; que = sys.argv[2:] or ["casa", "celular", "monedas"]
def sangra(i):
    """Extiende el color bajo la zona transparente para que el borde no se ensucie al comprimir."""
    a = i[..., 3].astype(np.float32) / 255; c = i[..., :3].astype(np.float32); m = (a > .5).astype(np.float32); o = np.where(m[..., None] > 0, c, 0); hecho = m.copy()
    for k in (3, 7, 17, 41):
        d = cv2.blur(hecho, (k, k)); v = cv2.blur(o * hecho[..., None], (k, k)) / np.maximum(d, 1e-6)[..., None]; n = (hecho == 0) & (d > 1e-4); o[n] = v[n]; hecho[n] = 1
    s = a[..., None]; o = np.where((s > .02) & (s <= .5), o * .5 + c * .5, o); return np.dstack([np.clip(o, 0, 255), i[..., 3]]).astype(np.uint8)
def webm(d, out):
    F = sorted(glob.glob(f"{W}/{d}/*.png")); h, w = cv2.imread(F[0], -1).shape[:2]; w2, h2 = w + w % 2, h + h % 2
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w2}x{h2}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-crf", "8", "-b:v", "0",
                          "-cpu-used", "2", "-row-mt", "1", "-auto-alt-ref", "0", "-g", "15", str(R / out)], stdin=subprocess.PIPE)
    for f in F: p.stdin.write(cv2.copyMakeBorder(sangra(cv2.imread(f, -1)), 0, h2 - h, 0, w2 - w, cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close(); assert p.wait() == 0; print(out, len(F), "fotogramas", (w2, h2), (R / out).stat().st_size // 1024, "KB")
for d in que: webm(d, f"ico3d_{d}.webm")
