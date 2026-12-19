"""Voz del vídeo 4 de Prestaclick: une los segmentos del EDL con limpieza suave (mismo método que Habita).
Paso alto 80 Hz, reducción de ruido leve (afftdn 10 dB: mirador y plaza con viento y gente), fundidos de 15 ms, −16 LUFS.
Uso (desde video-004_prestaclick): python3 02_recursos/audio/voz.py"""
import json, subprocess
E = json.load(open("edl.json"))["segmentos"]
ins, f = [], []
for k, s in enumerate(E):
    d = s["duracion"]
    ins += ["-i", f"02_recursos/audio/seg{s['seg']:02d}_{s['toma']}.wav"]
    f.append(f"[{k}:a]highpass=f=80,afftdn=nr=10:nf=-45,afade=t=in:d=0.015,afade=t=out:st={d - 0.015:.4f}:d=0.015,apad=whole_dur={d}[a{k}]")
f.append("".join(f"[a{k}]" for k in range(len(E))) + f"concat=n={len(E)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2",
                "-c:a", "pcm_s16le", "03_escenas/reel/assets/audio/voz.wav"], check=True)
print("ok voz.wav")
