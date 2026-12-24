"""High Academy · vídeo 5 «Trayectoria comprobada», montaje v001.
Corta cada plano desde el bruto 4K (1296×2304 para poder acercarse sin perder nitidez), sin tocar el color, y monta la voz: cada toma con
la saturación reparada (adeclip), paso alto 80 Hz, ruido leve e igualada a −16 LUFS. Escribe edl.json y assets/audio/voz_v001.wav.
Los cortes caen en el pulso de la música (100 pulsos/min = 18 fotogramas).
Las tomas de apoyo son de 60 fotogramas: la cámara lenta (vel < 1) usa fotogramas reales.
Uso (desde la carpeta del proyecto): python3 montar_v001.py [--solo-voz]"""
import json, subprocess, sys, pathlib
import numpy as np
SR = 48000
T, A = "../../brutos/video-005/tomas/", "../../brutos/video-005/apoyo/"
V = pathlib.Path("03_escenas/reel/assets/video"); V.mkdir(parents=True, exist_ok=True)
# escena, clip, archivo, inicio en el archivo, duración, velocidad
PLANOS = [
    (1, "p01_C0642", A + "C0642.MP4", 0.00, 1.8, 0.70),   # He visto pasar miles de alumnos
    (2, "p02_C0642", A + "C0642.MP4", 2.40, 1.2, 0.80),   # por mis aulas, que ahora   (pantalla en tres: + p02b, p02c)
    (3, "p03_T1", T + "T1V5.MP4", 3.80, 2.4, 1),          # ya son médicos e ingenieros.
    (4, "p04_T2", T + "T2V5.MP4", 0.30, 1.8, 1),          # ¿Y sabes cuál es la diferencia?
    (5, "p05_T2", T + "T2V5.MP4", 2.10, 2.4, 1),          # Que ellos vinieron a aprender del mejor.
    (6, "p06_T3", T + "T3V5.MP4", 0.50, 0.6, 1),          # Y ojo,
    (7, "p07_C0645", A + "C0645.MP4", 0.10, 1.8, 0.80),   # mi método no es moda, es
    (8, "p08_T3", T + "T3V5.MP4", 2.90, 2.1, 1),          # trayectoria comprobada.
    (9, "p09_T4", T + "T4V5.MP4", 0.90, 0.9, 1),          # Si quieres aprender
    (10, "p10_C0642", A + "C0642.MP4", 1.30, 1.2, 0.85),  # física de verdad,
    (11, "p11_T4", T + "T4V5.MP4", 3.00, 1.8, 1),         # no vayas con principiantes,
    (12, "p12_C0641", A + "C0641.MP4", 0.72, 1.2, 1),     # ven con el verdadero
    (13, "p13_T4", T + "T4V5.MP4", 6.00, 1.5, 1),         # especialista.
    (14, "p14_T5", T + "T5V5.MP4", 0.84, 2.7, 1),         # Recuerda que nuestras clases son los días domingo.
    (15, "p15_T5", T + "T5V5.MP4", 3.54, 2.4, 1),         # Empezamos este 3 de enero.
    (16, "p16_T6", T + "T6V5.MP4", 0.94, 4.2, 1),         # Únete a la academia más exclusiva del Cusco, High Academy.
    (17, "p17_C0644", A + "C0644.MP4", 0.30, 1.2, 0.60),  # (música) te señala
]
EXTRA = [("p02b_C0645", A + "C0645.MP4", 2.60, 1.2, 0.80), ("p02c_C0641", A + "C0641.MP4", 0.05, 1.2, 0.55)]
# voz: toma, desde, hasta (en la toma), escena donde cae y tiempo local de «desde»
VOZ = [("T1V5", 0.80, 6.00, 1, 0.0), ("T2V5", 0.44, 4.45, 4, 0.14), ("T3V5", 0.56, 4.75, 6, 0.06),
       ("T4V5", 0.92, 7.20, 9, 0.02), ("T5V5", 0.84, 5.60, 14, 0.0), ("T6V5", 0.94, 5.14, 16, 0.0)]
seg, t = [], 0.0
for n, clip, f, a, d, v in PLANOS:
    seg.append({"seg": n, "clip": clip, "archivo": f.split("/")[-1], "desde": a, "velocidad": v, "inicio": round(t, 4), "duracion": d}); t = round(t + d, 4)
FIN = t; INI = {s["seg"]: s["inicio"] for s in seg}; pal = []
for toma, a, b, n, loc in VOZ:
    off = INI[n] + loc - a
    for w in json.load(open(f"01_transcripcion/{toma}_alineado.json")):
        pal.append({"text": w["text"], "start": round(w["start"] + off, 3), "end": round(w["end"] + off, 3), "toma": toma})
json.dump({"fin_voz": FIN, "segmentos": seg, "voz": VOZ}, open("edl.json", "w"), indent=1, ensure_ascii=False)
json.dump(pal, open("01_transcripcion/palabras_montaje.json", "w"), indent=1, ensure_ascii=False)
# ---- voz
out = np.zeros(int((FIN + 1) * SR))
for toma, a, b, n, loc in VOZ:
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"02_recursos/audio/{toma}_48k.wav", "-af", "volume=-4dB,adeclip=window=55:overlap=75:threshold=8,highpass=f=80,afftdn=nr=8:nf=-45", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).astype(float)[int(a * SR):int(b * SR)].copy()
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=np.tile(x, 4).astype(np.float32).tobytes(), capture_output=True)
    I = float([l for l in p.stderr.decode().splitlines() if l.strip().startswith("I:")][-1].split()[1])
    x *= 10 ** ((-16 - I) / 20); k = int(0.02 * SR); x[:k] *= np.linspace(0, 1, k); k = int(0.06 * SR); x[-k:] *= np.linspace(1, 0, k)
    i = int((INI[n] + loc) * SR); out[i:i + len(x)] += x; print(toma, "medida", I, "LUFS → −16, entra en", round(INI[n] + loc, 3), "pico", round(20 * np.log10(np.abs(x).max()), 1))
out = out[:int(FIN * SR)]; print("pico voz", round(20 * np.log10(np.abs(out).max()), 1))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_f32le", "03_escenas/reel/assets/audio/voz_v001.wav"], input=out.astype(np.float32).tobytes(), check=True)
if "--solo-voz" not in sys.argv:
    ps = []
    for clip, f, a, d, v in [p[1:] for p in PLANOS] + EXTRA:
        vf = (f"setpts=(PTS-STARTPTS)/{v}," if v != 1 else "") + "scale=1296:-2:flags=lanczos,fps=30"
        ps.append(subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.4f}", "-i", f, "-an", "-vf", vf, "-frames:v", str(round(d * 30)),
            "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-g", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(V / f"{clip}.mp4")]))
        if len(ps) == 3: [p.wait() for p in ps]; ps = []
    [p.wait() for p in ps]
for s in seg:
    s["n"] = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(V / f"{s['clip']}.mp4")], capture_output=True, text=True).stdout.strip() or 0) if (V / f"{s['clip']}.mp4").exists() else -1
    print(s["seg"], s["clip"], s["inicio"], s["duracion"], "fotogramas", s["n"], "" if s["n"] == round(s["duracion"] * 30) else "  <-- FALTAN")
print("FIN", FIN)
