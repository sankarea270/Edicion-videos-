"""Recorta a los grupos de médicos e ingenieros (vídeos de archivo de Mixkit, licencia gratuita) para ponerlos DETRÁS del profesor en
«médicos e ingenieros», con el mismo borde blanco que él pero más fino. Son imágenes ilustrativas: no son alumnos de la academia.
Modelo: birefnet-portrait (rembg), máscara cada 3 fotogramas (un proceso por máscara: gasta mucha memoria) e intermedias interpoladas.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/recortar_profesionales.py <medicos|ingenieros>"""
import subprocess, pathlib, sys, tempfile
import numpy as np
from scipy import ndimage
from PIL import Image
from rembg import remove, new_session
import onnxruntime as ort
if sys.argv[1] == "mascara":      # proceso hijo: una sola máscara y se cierra
    o = ort.SessionOptions(); o.intra_op_num_threads = 4; o.enable_cpu_mem_arena = False; o.enable_mem_pattern = False
    remove(Image.open(sys.argv[2]).convert("RGB"), session=new_session("birefnet-portrait", sess_opts=o), only_mask=True).save(sys.argv[3]); sys.exit()
V = pathlib.Path("03_escenas/reel/assets/video"); g = sys.argv[1]; T = pathlib.Path(tempfile.gettempdir()) / f"mascaras_{g}"; T.mkdir(exist_ok=True)
# archivo, inicio, fotogramas (a 25/s), ganancia por canal, gamma
CFG = {"medicos": ("mixkit-23300_720.mp4", 14.8, 30, (1.30, 1.17, 1.06), .78), "ingenieros": ("mixkit-23693_720.mp4", 17.6, 40, (1.16, 1.05, .96), .84)}
f, a, n, gan, gam = CFG[g]; W, H, K, BOR = 1280, 720, 1.5, 9
F = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-i", f"02_recursos/broll/{f}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W, 3)
M = {}; cl = sorted(set(list(range(0, len(F), 3)) + [len(F) - 1]))
for k in cl:
    q = T / f"m{k:03d}.png"
    if not q.exists(): Image.fromarray(F[k]).save(T / "f.png"); subprocess.run([sys.executable, __file__, "mascara", str(T / "f.png"), str(q)], check=True)
    M[k] = np.asarray(Image.open(q), np.float32) / 255; print(g, k, flush=True)
for a, b in zip(cl, cl[1:]):
    for k in range(a + 1, b): M[k] = M[a] + (M[b] - M[a]) * (k - a) / (b - a)
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    for k in range(len(F)):
        m = np.zeros((H, W + 80), np.float32); m[:, 40:-40] = M[k]; c = np.zeros((H, W + 80, 3), np.float32); c[:, 40:-40] = F[k]; c[:, :40] = F[k][:, :1]; c[:, -40:] = F[k][:, -1:]
        lab, q = ndimage.label(m > .4); z = ndimage.sum(np.ones_like(m), lab, range(1, q + 1)); m = m * ndimage.binary_dilation(np.isin(lab, [i + 1 for i in range(q) if z[i] > .04 * z.max()]), iterations=3)
        c = np.clip(np.clip(c / 255, 0, 1) ** gam * np.array(gan), 0, 1); y = c.mean(-1, keepdims=True); c = np.clip(y + (c - y) * 1.12, 0, 1)
        w, h = int(c.shape[1] * K) // 2 * 2, int(H * K) // 2 * 2
        c = np.stack([np.asarray(Image.fromarray(c[..., i]).resize((w, h), Image.LANCZOS)) for i in range(3)], -1); c = np.clip(c + .55 * (c - ndimage.gaussian_filter(c, (2, 2, 0))), 0, 1)
        al = np.clip((np.asarray(Image.fromarray(m).resize((w, h), Image.BICUBIC)) - .35) / .5, 0, 1); d = ndimage.distance_transform_edt(ndimage.gaussian_filter(al, 3) < .45)
        b = np.clip((ndimage.gaussian_filter((d < BOR).astype(np.float32), 1.3) - .3) / .4, 0, 1); t = np.maximum(al, b); c = c * al[..., None] + 1 - al[..., None]
        Image.fromarray((np.dstack([c, t]) * 255).round().astype(np.uint8), "RGBA").save(td / f"o{k:04d}.png", compress_level=1)
    sal = V / f"grupo_{g}.webm"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "25", "-i", str(td / "o%04d.png"), "-vf", "fps=30", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "18", "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(sal)], check=True); print(sal.name, w, h)
