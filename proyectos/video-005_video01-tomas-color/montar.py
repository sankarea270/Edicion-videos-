"""EDL y voz del vídeo 1 nuevo (tomas colorizadas). Cortes en fotogramas enteros (30 fps), en los silencios medidos.
Voz: paso alto 80 Hz, reducción de ruido leve, menos barro (250 Hz), más presencia (3,5 kHz), compresión suave, −16 LUFS.
Uso (desde video-005_video01-tomas-color): python3 montar.py"""
import json, subprocess
S = [("T1V1", 0, 198), ("T2V1off", 6, 412), ("T3V1", 5, 298), ("T4V1", 14, 199), ("T5V1", 15, 323), ("T6V1", 24, 202)]
E, t = [], 0
for i, (toma, f0, n) in enumerate(S, 1):
    E.append(dict(seg=i, toma=toma, entrada=round(f0 / 30, 4), duracion=round(n / 30, 4), inicio=round(t / 30, 4), f0=f0, n=n)); t += n
json.dump(dict(fps=30, fin_voz=round(t / 30, 4), segmentos=E), open("edl.json", "w"), indent=1)
# 1620×2880 desde el 4K: los acercamientos de hasta 1,5× siguen siendo nítidos
ps = []
for e in E:
    if e["toma"] != "T2V1off":  # T2 es voz en off: solo se usa su audio
        ps.append(subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", f"../../brutos/video-001_tomas-colorizadas/{e['toma']}.mp4", "-vf",
            f"fps=30,trim=start_frame={e['f0']}:end_frame={e['f0'] + e['n']},setpts=PTS-STARTPTS,scale=1620:2880:flags=lanczos", "-an", "-c:v", "libx264", "-crf", "14",
            "-preset", "veryfast", "-g", "15", "-pix_fmt", "yuv420p", f"03_escenas/reel/assets/video/{e['toma']}.mp4"]))
assert not any(p.wait() for p in ps)
# Cada tramo se procesa solo y se coloca midiendo su retardo contra el audio de la propia toma: labios y voz quedan al milisegundo
# (loudnorm y afftdn mueven el audio; encadenados con concat acumulaban hasta 0,2 s).
import numpy as np
from scipy.signal import correlate
SR = 48000
def pcm(args): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *args, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
voz = np.zeros(int(round(E[-1]["inicio"] * SR + E[-1]["duracion"] * SR)), np.float32)
for e in E:
    src = f"00_fuente/{e['toma']}_color_1080.mov"; d = e["duracion"]; m = int(round(d * SR))
    crudo = pcm(["-i", src])[int(round(e["entrada"] * SR)):][:m]
    x = pcm(["-i", src, "-af", f"atrim={e['entrada']}:{e['entrada'] + d + .1},asetpts=PTS-STARTPTS,highpass=f=80,afftdn=nr=10:nf=-45,loudnorm=I=-18:TP=-2:LRA=7,aresample={SR}"])
    a, b = x[SR:3 * SR], crudo[SR:3 * SR]; lag = int(np.argmax(np.abs(correlate(a, b, "full", "fft")))) - len(b) + 1
    x = x[lag:] if lag >= 0 else np.pad(x, (-lag, 0)); x = np.pad(x[:m], (0, max(0, m - len(x))))
    r = int(.015 * SR); x[:r] *= np.linspace(0, 1, r); x[-r:] *= np.linspace(1, 0, r)
    i = int(round(e["inicio"] * SR)); voz[i:i + m] += x[:len(voz) - i]; print(e, "retardo corregido", round(lag / SR * 1000), "ms")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=2.5,"
                "highshelf=f=9000:g=1.5,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:knee=4", "-ac", "2", "-c:a", "pcm_s16le",
                "03_escenas/reel/assets/audio/voz.wav"], input=voz.tobytes(), check=True)
