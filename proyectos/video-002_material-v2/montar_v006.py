"""Clips y voz del vídeo 2, v006. Mismos cortes que edl.json; T7 se alarga 9 fotogramas para que el cierre no pise «nosotros».
Voz: misma cadena que el vídeo 1 aprobado, cada tramo colocado midiendo su retardo contra la toma (labios exactos).
Uso (desde video-002_material-v2): python3 montar_v006.py"""
import json, subprocess, numpy as np
from scipy.signal import correlate
E = json.load(open("edl.json"))["segmentos"]; t = 0; R = "03_escenas/reel_v006/assets/"
for e in E:
    f0 = round(e["fuente_in"] * 30); n = round(e["duracion"] * 30) + (9 if e["seg"] == 7 else 0); e.update(f0=f0, n=n, inicio=round(t / 30, 4), entrada=round(f0 / 30, 4), duracion=round(n / 30, 4)); t += n
json.dump(dict(fps=30, fin_voz=round(t / 30, 4), segmentos=E), open("edl_v006.json", "w"), indent=1)
ps = [subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", "00_fuente_1080/" + e["clip"], "-vf", f"trim=start_frame={e['f0']}:end_frame={e['f0'] + e['n']},setpts=PTS-STARTPTS", "-an", "-c:v", "libx264",
      "-crf", "14", "-preset", "fast", "-g", "15", "-pix_fmt", "yuv420p", f"{R}video/T{e['seg']}.mp4"]) for e in E if e["imagen"]]
SR = 48000
def pcm(a): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *a, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
voz = np.zeros(int(t / 30 * SR), np.float32)
for e in E:
    s = "00_fuente_1080/" + e["clip"]; d = e["duracion"]; m = int(round(d * SR)); crudo = pcm(["-i", s])[int(round(e["entrada"] * SR)):][:m]
    x = pcm(["-i", s, "-af", f"atrim={e['entrada']}:{e['entrada'] + d + .1},asetpts=PTS-STARTPTS,highpass=f=80,afftdn=nr=10:nf=-45,loudnorm=I=-18:TP=-2:LRA=7,aresample={SR}"])
    a, b = x[SR:3 * SR], crudo[SR:3 * SR]; lag = int(np.argmax(np.abs(correlate(a, b, "full", "fft")))) - len(b) + 1
    x = x[lag:] if lag >= 0 else np.pad(x, (-lag, 0)); x = np.pad(x[:m], (0, max(0, m - len(x)))); r = int(.015 * SR); x[:r] *= np.linspace(0, 1, r); x[-r:] *= np.linspace(1, 0, r)
    i = int(round(e["inicio"] * SR)); q = len(voz[i:i + m]); voz[i:i + m] += x[:q]; print(e["clip"], e["inicio"], e["duracion"], "retardo corregido", round(lag / 48), "ms")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=2.5,highshelf=f=9000:g=1.5,"
    "acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:knee=4", "-ac", "2", "-c:a", "pcm_s16le", R + "audio/voz.wav"], input=voz.tobytes(), check=True)
assert not any(p.wait() for p in ps)
