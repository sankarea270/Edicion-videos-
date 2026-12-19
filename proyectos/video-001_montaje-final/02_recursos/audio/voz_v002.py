"""Voz limpia del montaje final del usuario (vídeo 1), v002: el vídeo completo hasta 0:59.
Alineación por correlación de cada toma original (../video-001_material-v1/00_fuente_1080/) con la voz del montaje
(00_fuente/fuente.mp4); posición del segundo 0 de cada toma en el montaje:
  T1 0,035 · T2 (off) 7,032 · T3 21,043 · T4 31,108 · T5 38,191 · T6 48,406   (correlación 0,7–0,86)
Tramos usados (tiempo del montaje): T1 hasta 6,90 · T2 hasta 21,05 · T3 hasta 31,55 · T4 hasta 38,78 · T5 hasta 49,47 ·
T6 hasta el final de la toma (≈55,95). Cortes en los silencios entre frases.
Cadena: paso alto 80 Hz, reducción de ruido leve, fundidos de 15/60 ms, normalización a −16 LUFS.
Uso (desde video-001_montaje-final): python3 02_recursos/audio/voz_v002.py"""
import subprocess
F = "../video-001_material-v1/00_fuente_1080/"
DESFASE = -0.025  # retardo de códec de las tomas medido frente al montaje (25 ms)
LARGO = 59.0
# (toma, posición del segundo 0 en el montaje, desde, hasta) — desde/hasta en tiempo del montaje
T = [("T1V1_1080.mp4", 0.035, 0.035, 6.90), ("T2V1_off.mp4", 7.032, 7.032, 21.05), ("T3V1_1080.mp4", 21.043, 21.043, 31.55),
     ("T4V1_1080.mp4", 31.108, 31.55, 38.78), ("T5V1_1080.mp4", 38.191, 38.78, 49.47), ("T6V1_1080.mp4", 48.406, 49.47, 55.95)]
ins, f = [], []
for k, (clip, cero, desde, hasta) in enumerate(T):
    a0, d = desde - cero, hasta - desde
    ins += ["-i", F + clip]
    f.append(f"[{k}:a]atrim={a0:.4f}:{a0 + d:.4f},asetpts=PTS-STARTPTS,highpass=f=80,afftdn=nr=10:nf=-45,afade=t=in:d=0.015,"
             f"afade=t=out:st={d - 0.06:.4f}:d=0.06,adelay={max(0, int(round((desde + DESFASE) * 1000)))}:all=1[a{k}]")
f.append("".join(f"[a{k}]" for k in range(len(T))) + f"amix=inputs={len(T)}:normalize=0,apad=whole_dur={LARGO},atrim=0:{LARGO},loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2",
                "-c:a", "pcm_s16le", "03_escenas/reel/assets/audio/voz_v002.wav"], check=True)
print("ok voz_v002.wav")
