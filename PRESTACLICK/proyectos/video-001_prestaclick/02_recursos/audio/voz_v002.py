"""Voz del vídeo 1 de Prestaclick: une los segmentos del EDL con limpieza suave (mismo método que Habita).
Paso alto 80 Hz, reducción de ruido leve (afftdn 10 dB: la plaza tiene gente y fuente), fundidos de 15 ms, −16 LUFS.
v002 (pedido del usuario): se silencia una voz de hombre de fondo cerca de 0:04 — cola de T1 tras «navideña»
(desde 3.50 s locales) y arranque de T2 antes de «más» (hasta 0.15 s locales), con fundidos cortos. Las palabras no cambian.
Uso (desde video-001_prestaclick): python3 02_recursos/audio/voz_v002.py"""
SILENCIAR = {1: ("fin", 3.50), 2: ("ini", 0.02)}  # seg: (tramo, segundo local)
import json, subprocess
E = json.load(open("edl.json"))["segmentos"]
ins, f = [], []
for k, s in enumerate(E):
    d = s["duracion"]
    ins += ["-i", f"02_recursos/audio/seg{s['seg']:02d}_{s['toma']}.wav"]
    g = SILENCIAR.get(s["seg"])
    ini = f"afade=t=in:st={g[1]:.3f}:d=0.03" if g and g[0] == "ini" else "afade=t=in:d=0.015"
    fin = f"afade=t=out:st={g[1]:.3f}:d=0.04" if g and g[0] == "fin" else f"afade=t=out:st={d - 0.015:.4f}:d=0.015"
    f.append(f"[{k}:a]highpass=f=80,afftdn=nr=10:nf=-45,{ini},{fin},apad=whole_dur={d}[a{k}]")
f.append("".join(f"[a{k}]" for k in range(len(E))) + f"concat=n={len(E)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2",
                "-c:a", "pcm_s16le", "03_escenas/reel/assets/audio/voz.wav"], check=True)
print("ok voz.wav")
