"""Voz del vídeo 3 de High Academy v001 (mismo tratamiento que el vídeo 2): une los tramos de edl.json.
En el tramo del meme queda silencio: su voz (separada de la música, separar_voz.py) va aparte en la mezcla.
Paso alto 80 Hz, ruido leve (afftdn), fundidos de 15 ms en cada corte, −16 LUFS.
Uso (desde video-003_high-academy): python3 02_recursos/audio/voz_v001.py"""
import json, subprocess
S = json.load(open("edl.json"))["segmentos"]
ins, f = [], []
for k, s in enumerate(S):
    d = s["duracion"]
    if s["toma"].startswith("MEME"):
        ins += ["-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=mono"]
        f.append(f"[{k}:a]atrim=0:{d}[a{k}]")
    else:
        ins += ["-i", f"02_recursos/audio/{s['clip']}.wav"]
        f.append(f"[{k}:a]aresample=48000,highpass=f=80,afftdn=nr=10:nf=-45,afade=t=in:d=0.015,afade=t=out:st={d - 0.015:.4f}:d=0.015,apad=whole_dur={d},atrim=0:{d}[a{k}]")
f.append("".join(f"[a{k}]" for k in range(len(S))) + f"concat=n={len(S)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2",
                "-c:a", "pcm_s16le", "03_escenas/reel/assets/audio/voz_v001.wav"], check=True)
print("ok voz_v001.wav")
