"""EDL del vídeo 1 (material V1): orden T1→T6 (el del usuario). Entradas/salidas en el arranque y final reales de la voz
(medidos por energía; Parakeet adelanta los primeros tiempos). T2 es solo voz (la imagen es una mano): va con escenas gráficas.
Corta el audio de cada tramo (48 kHz) para la voz y para transcribir de nuevo cada segmento.
Uso: python3 montar_edl.py (desde video-001_material-v1)."""
import json, subprocess
F = 30
TOMAS = [("T1V1_1080.mp4", 0.50, 6.70, True), ("T2V1_off.mp4", 0.12, 14.10, False), ("T3V1_1080.mp4", 0.10, 10.30, True),
         ("T4V1_1080.mp4", 0.50, 7.20, True), ("T5V1_1080.mp4", 0.05, 11.50, True), ("T6V1_1080.mp4", 1.17, 7.30, True)]
q = lambda t: round(round(t * F) / F, 4)
segs, t0 = [], 0.0
for k, (clip, a, b, img) in enumerate(TOMAS, 1):
    a, b = q(a), q(b); d = round(b - a, 4)
    segs.append({"seg": k, "clip": clip, "fuente_in": a, "fuente_out": b, "inicio": round(t0, 4), "duracion": d, "imagen": img})
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", f"00_fuente_1080/{clip}", "-t", str(d), "-vn", "-ac", "1",
                    "-ar", "48000", f"02_recursos/audio/seg{k:02d}_T{k}.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"02_recursos/audio/seg{k:02d}_T{k}.wav", "-ar", "16000",
                    f"01_transcripcion/segmentos/seg{k:02d}.wav"], check=True)
    t0 += d
json.dump({"fps": F, "duracion_voz": round(t0, 4), "segmentos": segs}, open("edl.json", "w"), indent=1)
for s in segs: print(s)
print("voz", round(t0, 3))
