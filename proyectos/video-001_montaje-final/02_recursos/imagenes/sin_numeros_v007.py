"""v007: quita del montaje los números «01 / 02 / 03» (y su logo y rótulo «error») grabados encima de las tomas de stock
de los tres errores, para sustituirlos por «1 / 2 / 3» simétricos hechos en HyperFrames.
En cada ventana: los píxeles verdes del número se rellenan por inpainting (Telea) y el plano entero se desenfoca y oscurece
un poco (fondo de rótulo); el desenfoque entra y sale en 0,12 s en los bordes de la ventana.
Entrada: 03_escenas/reel/assets/video/fuente_0-31.6.mp4 · Salida: 03_escenas/reel/assets/video/fuente_0-31.6_v007.mp4
Uso (desde video-001_montaje-final): python3 02_recursos/imagenes/sin_numeros_v007.py"""
import subprocess, numpy as np, cv2
SRC = "03_escenas/reel/assets/video/fuente_0-31.6.mp4"
OUT = "03_escenas/reel/assets/video/fuente_0-31.6_v007.mp4"
W, H, FPS = 1080, 1920, 30
VENT = [(7.10, 8.33), (11.45, 12.42), (16.45, 17.42)]   # medidas fotograma a fotograma en el montaje
RAMPA, SIGMA = 0.12, 28.0
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
k = 0; K = np.ones((3, 3), np.uint8)
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); t = k / FPS; k += 1
    for a, z in VENT:
        if a <= t < z:
            w = min(1.0, (t - a) / RAMPA + 1.0, (z - t) / RAMPA)       # entra ya desenfocado; sale en RAMPA
            s = cv2.resize(f, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
            hsv = cv2.cvtColor(s, cv2.COLOR_BGR2HSV)
            # verde del número (tono 58–92: excluye el césped, más amarillo) con poca saturación mínima para coger el relleno claro
            m = ((hsv[..., 0] > 58) & (hsv[..., 0] < 92) & (hsv[..., 1] > 45) & (hsv[..., 2] > 80)).astype(np.uint8) * 255
            m = cv2.morphologyEx(m, cv2.MORPH_OPEN, K)
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))   # cierra el interior de los dígitos
            cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            m = np.zeros_like(m); cv2.drawContours(m, [c for c in cs if cv2.contourArea(c) > 150], -1, 255, -1)
            m = cv2.dilate(m, np.ones((21, 21), np.uint8))
            s = cv2.inpaint(s, m, 9, cv2.INPAINT_TELEA)
            s = cv2.GaussianBlur(s, (0, 0), SIGMA / 2)
            bl = cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) * 0.86
            f = (f.astype(np.float32) * (1 - w) + bl * w).clip(0, 255).astype(np.uint8)
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait(); dec.wait()
print("ok", OUT, k, "fotogramas")
