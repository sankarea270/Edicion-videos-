"""Rehace el recorte con contorno blanco (p03 y p15) por votación: recorte general, recorte del torso ampliado y recorte de cada brazo ampliado.
Cada píxel vale lo que diga la mediana de los tres; así no parpadean el codo ni las manos ni asoman los escudos del mural.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/repasar_borde.py <clip> <primer fotograma visible>"""
import subprocess, pathlib, tempfile, sys
import numpy as np
from scipy import ndimage
from PIL import Image
from rembg import remove, new_session
import onnxruntime as ort
V = pathlib.Path("03_escenas/reel/assets/video"); W, H = 1296, 2304; clip, N0 = sys.argv[1], int(sys.argv[2])
o = ort.SessionOptions(); o.intra_op_num_threads = 2; s = new_session("u2net_human_seg", sess_opts=o)
F = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(V / f"{clip}.mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W, 3)
rec = lambda im: np.asarray(remove(Image.fromarray(im), session=s, only_mask=True), np.float32)
M = []
for k in range(N0, len(F)):
    g = rec(F[k]); a = g.copy(); a[340:1640] = rec(F[k][300:1700])[40:-60]
    b = np.where(np.abs(g - a) > 0, (g + a) / 2, g)
    b[540:1340, 0:640] = rec(F[k][500:1400, 0:740])[40:-60, :640]; b[540:1340, 656:] = rec(F[k][500:1400, 556:])[40:-60, 100:]
    M.append(ndimage.gaussian_filter(np.median([g, a, b], axis=0).astype(np.float32), 1.4))
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    for k in range(len(F)):
        if k < N0: Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(td / f"o{k:04d}.png", compress_level=1); continue
        j = k - N0; a = np.mean(M[max(0, j - 1):j + 2], axis=0); a = np.clip((a - 90) / 110, 0, 1)
        lab, n = ndimage.label(a > .4); z = ndimage.sum(np.ones_like(a), lab, range(1, n + 1)); a = a * ndimage.binary_dilation(lab == 1 + int(np.argmax(z)), iterations=3)
        al = ndimage.gaussian_filter(ndimage.minimum_filter(a, 3), .8); rgb = F[k].astype(np.float32)
        g = ndimage.gaussian_filter((ndimage.distance_transform_edt(ndimage.gaussian_filter(a, 4) < .45) < 19).astype(np.float32), 1.6); g = np.clip((g - .3) / .4, 0, 1)
        t = np.maximum(al, g); rgb = rgb * al[..., None] + 255 * (1 - al[..., None])
        Image.fromarray(np.dstack([rgb, t * 255]).round().clip(0, 255).astype(np.uint8), "RGBA").save(td / f"o{k:04d}.png", compress_level=1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(td / "o%04d.png"), "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "18",
                    "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(V / f"{clip}_silueta.webm")], check=True)
print("ok", clip, len(F))
