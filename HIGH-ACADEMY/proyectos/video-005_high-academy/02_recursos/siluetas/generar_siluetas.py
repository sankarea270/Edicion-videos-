"""Recorte del profesor (rembg, u2net_human_seg) para poner títulos, dibujos y fondos DETRÁS de él. Como en los vídeos 3 y 4.
Con «borde», añade el contorno blanco de pegatina de la referencia (REFERENCIAS/video-005).
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/generar_siluetas.py <clip> <y_hasta en 1920|todo> [borde]"""
import subprocess, pathlib, sys, tempfile
import numpy as np
from scipy import ndimage
from PIL import Image, ImageFilter
from rembg import remove, new_session
import onnxruntime as ort
V = pathlib.Path("03_escenas/reel/assets/video"); clip = sys.argv[1]; todo = sys.argv[2] == "todo"; borde = "borde" in sys.argv
o = ort.SessionOptions(); o.intra_op_num_threads = 2; s = new_session("u2net_human_seg", sess_opts=o)
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td); subprocess.run(["ffmpeg", "-v", "error", "-i", str(V / f"{clip}.mp4"), str(td / "f%04d.png")], check=True)
    fr = sorted(td.glob("f*.png")); M = []
    for f in fr:
        im = Image.open(f); H = im.height; m = remove(im, session=s, only_mask=True).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6))
        a = np.asarray(m, np.float32).copy(); lab, n = ndimage.label(a > 96)
        if n > 1:
            z = ndimage.sum(np.ones_like(a), lab, range(1, n + 1)); ok = [i + 1 for i in range(n) if z[i] > 0.02 * z.max()]; a *= ndimage.binary_dilation(np.isin(lab, ok), iterations=4)
        if not todo: a *= np.clip((int(sys.argv[2]) * H / 1920 - np.arange(H)[:, None]) / 60.0, 0, 1)
        M.append(a)
    for k, f in enumerate(fr):
        a = np.mean(M[max(0, k - 1):k + 2], axis=0); rgb = np.asarray(Image.open(f).convert("RGB"), np.float32); al = a / 255
        if borde:
            g = ndimage.gaussian_filter((ndimage.distance_transform_edt(a < 110) < 19).astype(np.float32), 1.6); g = np.clip((g - .3) / .4, 0, 1)   # contorno redondeado de ~19 px
            t = np.maximum(al, g); rgb = (rgb * al[..., None] + 255 * (1 - al[..., None])); al = t
        im = Image.fromarray(np.dstack([rgb, al * 255]).round().clip(0, 255).astype(np.uint8), "RGBA"); im.save(td / f"o{k:04d}.png", compress_level=1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(td / "o%04d.png"), "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "18",
                    "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(V / f"{clip}_silueta.webm")], check=True)
    print(clip, len(fr), "fotogramas", flush=True)
