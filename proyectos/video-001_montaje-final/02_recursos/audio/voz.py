"""Voz limpia del montaje final del usuario (vídeo 1), reconstruida desde las grabaciones originales.
La voz del montaje (00_fuente/fuente.mp4) se alineó por correlación con las tomas originales
(../video-001_material-v1/00_fuente_1080/): coincide de forma continua en tres tramos:
  T1 desde 0,000 s de la toma, colocada en 0,035 s del montaje (hasta 6,90 s)
  T2 (voz en off) desde 0,000 s, colocada en 7,032 s (hasta 21,05 s)
  T3 desde 0,000 s, colocada en 21,043 s (hasta el final de la toma, 31,618 s)
El vídeo termina tras «potenciales compradores» (pedido del usuario), así que no se usan T4–T6.
Cadena: paso alto 80 Hz, reducción de ruido leve, fundidos de 15 ms, normalización a −16 LUFS.
Uso (desde video-001_montaje-final): python3 02_recursos/audio/voz.py"""
import subprocess
F = "../video-001_material-v1/00_fuente_1080/"
DESFASE = -0.025  # retardo de códec de las tomas medido frente al montaje (25 ms)
T = [("T1V1_1080.mp4", 0.035 + DESFASE, 6.90), ("T2V1_off.mp4", 7.032 + DESFASE, 21.05), ("T3V1_1080.mp4", 21.043 + DESFASE, 31.55)]
ins, f = [], []
for k, (clip, at, hasta) in enumerate(T):
    d = hasta - at
    ins += ["-i", F + clip]
    f.append(f"[{k}:a]atrim=0:{d:.4f},asetpts=PTS-STARTPTS,highpass=f=80,afftdn=nr=10:nf=-45,afade=t=in:d=0.015,"
             f"afade=t=out:st={d - 0.06:.4f}:d=0.06,adelay={max(0, int(round(at * 1000)))}:all=1[a{k}]")
f.append("".join(f"[a{k}]" for k in range(len(T))) + f"amix=inputs={len(T)}:normalize=0,apad=whole_dur=31.6,atrim=0:31.6,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2",
                "-c:a", "pcm_s16le", "03_escenas/reel/assets/audio/voz.wav"], check=True)
print("ok voz.wav")
