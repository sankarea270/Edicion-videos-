"""Silueta sin contorno de pegatina y con el borde ceñido (sin halo de la pared clara) para poner al profesor sobre fondos oscuros.
Antes: la misma silueta de generar_siluetas.py «<clip> todo» (sin «borde»), guardada como <clip>_suave.webm. Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/silueta_limpia.py p03b_T1"""
import subprocess, sys, pathlib, numpy as np, cv2
V = pathlib.Path("03_escenas/reel/assets/video"); c = sys.argv[1]; W, H = 1296, 2304
i = subprocess.Popen(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", str(V / f"{c}_suave.webm"), "-f", "rawvideo", "-pix_fmt", "bgra", "-"], stdout=subprocess.PIPE)
o = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "12", "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(V / f"{c}_limpia.webm")], stdin=subprocess.PIPE); n = 0; el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
while len(b := i.stdout.read(W * H * 4)) == W * H * 4:
    f = np.frombuffer(b, np.uint8).reshape(H, W, 4).copy(); a = f[..., 3].astype(np.float32) / 255; a = cv2.GaussianBlur(cv2.erode(a, el), (0, 0), 1.0); t = np.clip((a - .46) / .36, 0, 1); a = t * t * (3 - 2 * t)
    q, lab, st, _ = cv2.connectedComponentsWithStats((a > .25).astype(np.uint8)); a[lab != 1 + int(np.argmax(st[1:, 4]))] = 0
    # el color del borde se toma de dentro del cuerpo, para que no quede luz de la pared
    s = cv2.erode((a > .98).astype(np.uint8), el).astype(np.float32); p = cv2.GaussianBlur(s, (0, 0), 6); d = np.stack([cv2.GaussianBlur(f[..., k].astype(np.float32) * s, (0, 0), 6) / np.maximum(p, 1e-3) for k in range(3)], -1); m = (np.clip(1 - s, 0, 1) * (p > .02) * .75)[..., None]; f[..., :3] = np.clip(f[..., :3] * (1 - m) + np.minimum(d, f[..., :3].astype(np.float32) + 12) * m, 0, 255)
    f[..., 3] = (a * 255).astype(np.uint8); o.stdin.write(f.tobytes()); n += 1
o.stdin.close(); o.wait(); print("ok", c, n)
