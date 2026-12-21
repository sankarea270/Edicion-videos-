"""Voz del vídeo 3 de High Academy v002 (mismo tratamiento que la v001, con la ventaja 3 de T4V3): une los tramos de edl.json.
En el tramo del meme queda silencio: su voz (separada de la música, separar_voz.py) va aparte en la mezcla.
Paso alto 80 Hz, ruido leve (afftdn), fundidos de 15 ms en cada corte, −16 LUFS.
Nuevo en la v002: cada tramo se iguala antes a −16 LUFS (sonoridad medida por tramo, ITU-R BS.1770 con puerta), porque
«No lo olvides…» (m06) se dijo unos 4 dB más bajo que el resto y la voz debe sonar pareja de principio a fin.
Uso (desde video-003_high-academy): python3 02_recursos/audio/voz_v002.py"""
import json, subprocess
import numpy as np
from scipy.signal import lfilter

SR = 48000
B1, A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
B2, A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]


def lufs(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", "highpass=f=80", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    y = lfilter(B2, A2, lfilter(B1, A1, np.frombuffer(r.stdout, np.float32).astype(np.float64)))
    w = int(0.4 * SR); pw = np.array([np.mean(y[i:i + w] ** 2) for i in range(0, len(y) - w, w // 4)])
    pw = pw[pw > 10 ** ((-70 + 0.691) / 10)]                       # puerta absoluta
    rel = -0.691 + 10 * np.log10(np.mean(pw)) - 10                    # puerta relativa
    pw = pw[-0.691 + 10 * np.log10(pw) > rel]
    return -0.691 + 10 * np.log10(np.mean(pw))


S = json.load(open("edl.json"))["segmentos"]
ins, f = [], []
for k, s in enumerate(S):
    d = s["duracion"]
    if s["toma"].startswith("MEME"):
        ins += ["-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=mono"]
        f.append(f"[{k}:a]atrim=0:{d}[a{k}]")
    else:
        src = f"02_recursos/audio/{s['clip']}.wav"; g = -16.0 - lufs(src)
        print(s["clip"], f"{g:+.1f} dB")
        ins += ["-i", src]
        f.append(f"[{k}:a]aresample=48000,highpass=f=80,afftdn=nr=10:nf=-45,volume={g:.2f}dB,afade=t=in:d=0.015,"
                 f"afade=t=out:st={d - 0.015:.4f}:d=0.015,apad=whole_dur={d},atrim=0:{d}[a{k}]")
f.append("".join(f"[a{k}]" for k in range(len(S))) + f"concat=n={len(S)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2",
                "-c:a", "pcm_s16le", "03_escenas/reel/assets/audio/voz_v002.wav"], check=True)
print("ok voz_v002.wav")
