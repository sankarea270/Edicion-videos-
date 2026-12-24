"""«Médicos e ingenieros» (v004): los dos vídeos de archivo con su ambiente real (consultorio con ventanal y sala de control), en vez de grupos recortados
sobre un color. La toma horizontal se prolonga hacia arriba y hacia abajo hasta llenar el vertical y se oscurece con el verde o el azul de la academia
donde van el título y las piernas del profesor. Van a 5/6 de velocidad (25 → 30 fotogramas/s sin repetir ninguno).
Uso (desde la carpeta del proyecto): python3 02_recursos/broll/ambientes_v004.py"""
import subprocess, numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
Y0, H = 350, 1920
def panel(sal, f, t, n, esc, osc, dens):
    an, al = round(1280 * esc / 2) * 2, round(720 * esc)
    F = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f"02_recursos/broll/{f}", "-frames:v", str(n), "-vf", f"scale={an}:{al}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, al, an, 3)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{an}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-g", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"03_escenas/reel/assets/video/{sal}.mp4"], stdin=subprocess.PIPE)
    y = np.arange(H, dtype=np.float32)[:, None, None]; col = np.array(osc, np.float32)
    # cuánto tapa el color: mucho arriba (título), nada a la altura de las caras, mucho abajo
    k = np.interp(y[:, 0, 0], [0, 250, 470, 640, 900, 1250, 1920], [dens, dens * .92, .34, .10, .22, .72, .93]).astype(np.float32)[:, None, None]
    m = np.clip(1 - np.abs(np.arange(H, dtype=np.float32) - Y0) / 70, 0, 1)[:, None, None]
    for q in F:
        g = q.astype(np.float32); o = np.empty((H, an, 3), np.float32); o[Y0:Y0 + al] = g
        ar = cv2.GaussianBlur(np.repeat(g[2:10].mean(0, keepdims=True), 9, 0), (0, 0), 9)[4]; ab = cv2.GaussianBlur(np.repeat(g[-8:].mean(0, keepdims=True), 9, 0), (0, 0), 14)[4]
        lejos = lambda f, d: f * (1 - d) + cv2.GaussianBlur(np.repeat(f[None], 3, 0), (0, 0), 110)[1][None] * d      # cuanto más lejos de la toma, más liso
        o[:Y0] = lejos(ar, np.linspace(.9, 0, Y0, dtype=np.float32)[:, None, None]); o[Y0 + al:] = lejos(ab, np.clip(np.arange(H - Y0 - al, dtype=np.float32) / 260, 0, 1)[:, None, None]); z = cv2.GaussianBlur(o, (0, 0), 14); o = o * (1 - m) + z * m
        ma = np.clip((np.arange(H, dtype=np.float32) - (Y0 + al - 130)) / 130, 0, 1)[:, None, None]; o = o * (1 - ma) + z * ma
        lum = o.mean(2, keepdims=True) / 255; o = o * (1 - k) + col * (.45 + .9 * lum) * k; p.stdin.write(o.clip(0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait() == 0; return f"{sal} {an}x{H} {len(F)}"
with ThreadPoolExecutor(2) as ex:
    print(*ex.map(lambda a: panel(*a), [("amb_medicos", "mixkit-23300_720.mp4", 14.8, 46, 1.1, (3, 128, 70), .86), ("amb_ingenieros", "mixkit-23693_720.mp4", 17.6, 50, 1.2, (24, 78, 146), .86)]), sep="\n")
