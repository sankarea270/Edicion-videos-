"""Repaso del recorte de p05 («mejor»): el mural asomaba entre el brazo izquierdo y el torso. Vuelve a recortar por zonas ampliadas
(más detalle por píxel) y se queda con lo que el recorte general y la zona dan por persona a la vez. Solo los fotogramas con fondo morado.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/repasar_p05.py"""
import subprocess, pathlib, tempfile
import numpy as np
from scipy import ndimage
from PIL import Image
from rembg import remove, new_session
import onnxruntime as ort
V = pathlib.Path("03_escenas/reel/assets/video"); W, H = 1296, 2304; N0 = 46
o = ort.SessionOptions(); o.intra_op_num_threads = 3; s = new_session("u2net_human_seg", sess_opts=o)
lee = lambda a, pf, c: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *a, "-f", "rawvideo", "-pix_fmt", pf, "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W, c)
F = lee(["-i", str(V / "p05_T2.mp4")], "rgb24", 3); S = lee(["-c:v", "libvpx-vp9", "-i", str(V / "p05_T2_silueta.webm")], "rgba", 4); A = S[..., 3].astype(np.float32)
ZONAS = [(850, 1750, 0, 800), (1150, 2050, 100, 1000)]
M = {}
for k in range(N0, len(F)):
    m = np.full((H, W), 255, np.float32)
    for y0, y1, x0, x1 in ZONAS:
        c = np.asarray(remove(Image.fromarray(F[k][y0:y1, x0:x1]), session=s, only_mask=True), np.float32)
        q = np.full((H, W), 255, np.float32); a, b = y0 + 60, y1 - 130; q[a:b, x0:x1 - 200] = c[60:-130, :-200]; m = np.minimum(m, q)
    M[k] = ndimage.gaussian_filter(ndimage.minimum_filter(m, 3), 1.2)
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    for k in range(len(F)):
        al = A[k]
        if k >= N0:
            al = np.minimum(al, np.mean([M[j] for j in range(max(N0, k - 1), min(len(F), k + 2))], axis=0)); lab, n = ndimage.label(al > 96)
            if n > 1: z = ndimage.sum(np.ones_like(al), lab, range(1, n + 1)); al = al * ndimage.binary_dilation(lab == 1 + int(np.argmax(z)), iterations=4)
        Image.fromarray(np.dstack([F[k], al.round().clip(0, 255).astype(np.uint8)]), "RGBA").save(td / f"o{k:04d}.png", compress_level=1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(td / "o%04d.png"), "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "18",
                    "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(V / "p05_T2_silueta.webm")], check=True)
print("ok", len(F))
