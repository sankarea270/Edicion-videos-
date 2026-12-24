"""High Academy · vídeo 4 «Cómo llegar a High Academy», montaje v001.
Corta cada plano desde el bruto 4K (1080×1920; los drones a 1440×2560 para poder acercarse sin perder nitidez), sin tocar el color,
y monta la voz: cada toma igualada a −16 LUFS, paso alto 80 Hz y ruido leve. Escribe edl.json y assets/audio/voz_v001.wav.
Los cortes caen en el pulso de la música (96 pulsos/min, primer pulso en 0,574 s).
Uso (desde la carpeta del proyecto): python3 montar_v001.py [--solo-voz]"""
import json, subprocess, sys, pathlib
import numpy as np
SR = 48000
T, D = "../../brutos/video-004/tomas/", "../../brutos/video-004/apoyo/"
V = pathlib.Path("03_escenas/reel/assets/video"); V.mkdir(parents=True, exist_ok=True)
F = lambda s: round(round(s * 30) / 30, 4)
# escena, clip, archivo, inicio en el archivo, duración, ancho de salida
PLANOS = [
    (1, "p01_T1", T + "T1V4.mp4", 0.10, 5.5667, 1080),      # ¿Quieres ser parte de la academia más exclusiva del Cusco? Te enseñamos cómo llegar a High Academy.
    (2, "p02_T2", T + "T2V4.mp4", 0.30, 1.2667, 1080),      # Nos encontramos en el
    (3, "p03_DRON1", D + "DRON 1.mp4", 0.50, 3.1333, 1440),  # paradero o puente de Marcavalle, carril de bajada.
    (4, "p04_T2", T + "T2V4.mp4", 4.70, 1.2333, 1080),    # Sí, aquí,
    (5, "p05_DRON5", D + "DRON 5.mp4", 1.00, 3.1333, 1440), # a unos pasos del paradero. (+ recorrido)
    (6, "p06_T3", T + "T3V4.mp4", 1.90, 2.5, 1080),      # ¡Sígannos!
    (7, "p07_DRON6", D + "DRON 6.mp4", 1.60, 2.5, 1440), # edificio y letrero; «Avanzamos» entra al final
    (8, "p08_T4", T + "T4V4.mp4", 1.60, 2.5, 1080),    # hasta esta entrada y subimos hasta el
    (9, "p09_DRON4", D + "DRON 4.mp4", 0.40, 1.8667, 1440),  # cuarto piso.
    (10, "p10_T5", T + "T5V4.mp4", 0.85, 3.1333, 1080),     # Y llegamos a High Academy.
    (11, "p11_T6", T + "T6V4.mp4", 0.00, 4.3667, 1080),     # Si quieres ingresar a la universidad, somos tu mejor opción. Matrículate ahora.
]
# voz: toma, desde, hasta (en la toma), escena donde cae y tiempo local de «desde»
VOZ = [("T1V4", 0.10, 5.62, 1, 0.0), ("T2V4", 0.30, 7.50, 2, 0.0), ("T3V4", 2.68, 3.55, 6, 0.78),
       ("T4V4", 1.22, 5.05, 8, -0.38), ("T5V4", 1.10, 3.80, 10, 0.25), ("T6V4", 0.06, 4.40, 11, 0.06)]
seg, t = [], 0.0
for n, clip, f, a, d, w in PLANOS:
    d = F(d); seg.append({"seg": n, "clip": clip, "archivo": f.split("/")[-1], "desde": a, "inicio": round(t, 4), "duracion": d}); t = round(t + d, 4)
FIN = t
pal = []
INI = {s["seg"]: s["inicio"] for s in seg}
for toma, a, b, n, loc in VOZ:
    off = INI[n] + loc - a
    for w_ in json.load(open(f"01_transcripcion/{toma}_alineado.json")):
        if a - 0.3 <= w_["start"] <= b: pal.append({"text": w_["text"], "start": round(w_["start"] + off, 3), "end": round(w_["end"] + off, 3), "toma": toma})
json.dump({"fin_voz": FIN, "segmentos": seg, "voz": VOZ}, open("edl.json", "w"), indent=1, ensure_ascii=False)
json.dump(pal, open("01_transcripcion/palabras_montaje.json", "w"), indent=1, ensure_ascii=False)
# ---- voz
out = np.zeros(int((FIN + 1) * SR))
for toma, a, b, n, loc in VOZ:
    af = "highpass=f=80,afftdn=nr=8:nf=-45"
    if toma == "T3V4": af = "highpass=f=130,afftdn=nr=14:nf=-32"      # toma en la calle, más ruido
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"02_recursos/audio/{toma}_48k.wav", "-af", af, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).astype(float)[int(a * SR):int(b * SR)].copy()
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"],
                       input=np.tile(x, 4).astype(np.float32).tobytes(), capture_output=True)
    I = float([l for l in p.stderr.decode().splitlines() if l.strip().startswith("I:")][-1].split()[1])
    x *= 10 ** ((-16 - I) / 20); k = int(0.02 * SR); x[:k] *= np.linspace(0, 1, k); k = int(0.06 * SR); x[-k:] *= np.linspace(1, 0, k)
    i = int((INI[n] + loc) * SR); out[i:i + len(x)] += x; print(toma, "medida", I, "LUFS → −16, entra en", round(INI[n] + loc, 3))
out = out[:int(FIN * SR)]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s24le", "03_escenas/reel/assets/audio/voz_v001.wav"],
               input=out.astype(np.float32).tobytes(), check=True)
if "--solo-voz" not in sys.argv:
    ps = []
    for n, clip, f, a, d, w in PLANOS:
        ps.append(subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.4f}", "-i", f, "-an", "-frames:v", str(round(F(d) * 30)), "-vf", f"scale={w}:-2:flags=lanczos,fps=30",
            "-c:v", "libx264", "-preset", "fast", "-crf", "13", "-g", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(V / f"{clip}.mp4")]))
        if len(ps) == 3: [p.wait() for p in ps]; ps = []
    [p.wait() for p in ps]
for s in seg: print(s)
print("FIN", FIN)
