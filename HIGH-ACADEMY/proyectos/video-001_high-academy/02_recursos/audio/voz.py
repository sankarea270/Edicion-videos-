"""Voz del vídeo 1 de High Academy: une las 4 tomas completas (T1–T4) con limpieza suave, sin sobreprocesar.
Paso alto 80 Hz, reducción de ruido leve, fundidos de 15 ms en cada unión, normalización a −16 LUFS.
Uso (desde video-001_high-academy): python3 02_recursos/audio/voz.py"""
import subprocess
S = [("seg01_T1V1_1", 5.5), ("seg02_T2V1", 6.0), ("seg03_T3V1_2", 6.0), ("seg04_T4V1_1", 6.5)]
ins, f = [], []
for k, (n, d) in enumerate(S):
    ins += ["-i", f"02_recursos/audio/{n}.wav"]
    f.append(f"[{k}:a]atrim=0:{d},highpass=f=80,afftdn=nr=10:nf=-45,afade=t=in:d=0.015,afade=t=out:st={d - 0.015:.4f}:d=0.015,apad=whole_dur={d}[a{k}]")
f.append("".join(f"[a{k}]" for k in range(len(S))) + f"concat=n={len(S)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2",
                "-c:a", "pcm_s16le", "03_escenas/reel/assets/audio/voz.wav"], check=True)
print("ok voz.wav")
