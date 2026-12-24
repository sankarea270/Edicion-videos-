"""Recorte fino del profesor con birefnet-portrait (el general, u2net, se comía el hombro y la manga contra la ventana y la pizarra blanca).
Máscara cada 3 fotogramas (en todos donde hay movimiento rápido), un proceso por máscara (gasta mucha memoria), e intermedias interpoladas. Con «borde» añade el contorno blanco de ~19 px.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/recorte_fino.py <clip> [borde]"""
import subprocess, pathlib, sys, tempfile
import numpy as np
from scipy import ndimage
from PIL import Image
if sys.argv[1] == "mascara":
    from rembg import remove, new_session
    import onnxruntime as ort
    o = ort.SessionOptions(); o.intra_op_num_threads = 4; o.enable_cpu_mem_arena = False; o.enable_mem_pattern = False
    remove(Image.open(sys.argv[2]).convert("RGB"), session=new_session("birefnet-portrait", sess_opts=o), only_mask=True).save(sys.argv[3]); sys.exit()
V = pathlib.Path("03_escenas/reel/assets/video"); clip = sys.argv[1]; borde = "borde" in sys.argv; W, H = 1296, 2304; T = pathlib.Path(tempfile.gettempdir()) / f"mascaras_{clip}"; T.mkdir(exist_ok=True)
F = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(V / f"{clip}.mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W, 3)
# cada 3 fotogramas; donde la imagen se mueve deprisa (giros de cámara, brazos), en todos: interpolar ahí deja fantasmas
G = F[:, ::12, ::12].mean(3); mov = np.r_[0, np.abs(np.diff(G, axis=0)).mean((1, 2))]; cl = set(range(0, len(F), 3)) | {len(F) - 1}
for a in range(0, len(F) - 1, 3):
    if mov[a + 1:a + 4].max() > 9.2: cl |= set(range(a, min(a + 4, len(F))))
M = {}; cl = sorted(cl); print("máscaras", len(cl), "movimiento", mov.round(1).tolist(), flush=True)
if "medir" in sys.argv: sys.exit()
for k in cl:
    q = T / f"m{k:03d}.png"
    if not q.exists(): Image.fromarray(F[k]).save(T / "f.png", compress_level=1); subprocess.run([sys.executable, __file__, "mascara", str(T / "f.png"), str(q)], check=True)
    M[k] = np.asarray(Image.open(q), np.float32) / 255; print(clip, k, "de", len(F) - 1, flush=True)
for a, b in zip(cl, cl[1:]):
    for k in range(a + 1, b): M[k] = M[a] + (M[b] - M[a]) * (k - a) / (b - a)
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    for k in range(len(F)):
        m = M[k]; lab, n = ndimage.label(m > .4); z = ndimage.sum(np.ones_like(m), lab, range(1, n + 1)); m = m * ndimage.binary_dilation(lab == 1 + int(np.argmax(z)), iterations=3)
        al = ndimage.gaussian_filter(np.clip((ndimage.minimum_filter(m, 3) - .12) / .8, 0, 1), .7); rgb = F[k].astype(np.float32); t = al
        if borde:
            g = ndimage.gaussian_filter((ndimage.distance_transform_edt(ndimage.gaussian_filter(m, 4) < .45) < 19).astype(np.float32), 1.6); g = np.clip((g - .3) / .4, 0, 1); t = np.maximum(al, g); rgb = rgb * al[..., None] + 255 * (1 - al[..., None])
        Image.fromarray(np.dstack([rgb, t * 255]).round().clip(0, 255).astype(np.uint8), "RGBA").save(td / f"o{k:04d}.png", compress_level=1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(td / "o%04d.png"), "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "18",
                    "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(V / f"{clip}_silueta.webm")], check=True)
print("ok", clip, len(F))
