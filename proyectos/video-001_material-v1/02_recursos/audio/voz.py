"""Voz del vídeo 1 (material V1): une los segmentos del EDL con limpieza suave, sin sobreprocesar.
Paso alto 80 Hz, reducción de ruido leve (afftdn 10 dB), fundidos de 15 ms en cada corte, normalización a -16 LUFS.
Uso (desde video-001_material-v1): python3 02_recursos/audio/voz.py"""
import json, subprocess
E = json.load(open("edl.json"))["segmentos"]
ins, f = [], []
for k, s in enumerate(E):
    n = s["seg"]; d = s["duracion"]
    ins += ["-i", f"02_recursos/audio/seg{n:02d}_T{n}.wav"]
    f.append(f"[{k}:a]highpass=f=80,afftdn=nr=10:nf=-45,afade=t=in:d=0.015,afade=t=out:st={d - 0.015:.4f}:d=0.015,apad=whole_dur={d}[a{k}]")
f.append("".join(f"[a{k}]" for k in range(len(E))) + f"concat=n={len(E)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2",
                "-c:a", "pcm_s16le", "03_escenas/reel/assets/audio/voz.wav"], check=True)
print("ok voz.wav")
