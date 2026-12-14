"""Montaje del Reel Habita.pe: cortes por transcripción + voz procesada.

Lee los brutos (solo lectura) y escribe todo dentro del proyecto.
- 00_fuente/segNN.mp4 : vídeo 1080x1920 30 fps, sin audio, recortado a cada toma útil
- 02_recursos/audio/voz.wav : voz completa (incluye T4 y T6, que solo aportan audio)
- edl.json : lista de decisiones de edición con tiempos en la línea de tiempo final
"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BRUTOS = ROOT.parents[1] / "brutos" / "reel-habita_material-grabado"
FPS = 30

# (clip, archivo, entrada, salida, ¿usar imagen?)  -- cortes fijados con la transcripción
# palabra a palabra (01_transcripcion/T*_palabras.json) y silencedetect
CORTES = [
    ("T1", "T1V1.MP4",      0.30, 4.75, True),
    ("T2", "T2V1.MP4",      0.24, 6.60, True),
    ("T3", "T3V1.MP4",      0.16, 6.36, True),
    ("T4", "T4V1 off.MP4",  0.06, 7.60, False),   # solo audio
    ("T5", "T5V1.MP4",      0.22, 6.15, True),
    ("T6", "T6V1 off.MP4",  0.06, 5.00, False),   # solo audio
    ("T7", "T7V1.MP4",      0.14, 6.66, True),
]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-2000:])
    return r


def main():
    fuente = ROOT / "00_fuente"; audio_dir = ROOT / "02_recursos" / "audio"
    fuente.mkdir(exist_ok=True); audio_dir.mkdir(parents=True, exist_ok=True)
    edl, t, partes = [], 0.0, []
    for n, (clip, archivo, ini, fin, imagen) in enumerate(CORTES, 1):
        frames = round((fin - ini) * FPS)
        dur = frames / FPS
        src = str(BRUTOS / archivo)
        if imagen:
            run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-i", src, "-t", f"{dur:.4f}",
                 "-an", "-vf", f"scale=1080:1920:flags=lanczos,fps={FPS}",
                 "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-g", str(FPS),
                 "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(fuente / f"seg{n:02d}_{clip}.mp4")])
        wav = audio_dir / f"seg{n:02d}_{clip}.wav"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-i", src, "-t", f"{dur:.4f}",
             "-vn", "-ac", "1", "-ar", "48000",
             "-af", f"afade=t=in:d=0.012,afade=t=out:st={dur-0.02:.4f}:d=0.02", str(wav)])
        partes.append(wav)
        edl.append({"seg": n, "clip": clip, "archivo": archivo, "fuente_in": ini, "fuente_out": round(ini + dur, 4),
                    "inicio": round(t, 4), "duracion": round(dur, 4), "imagen": imagen})
        t += dur

    lista = audio_dir / "concat.txt"
    lista.write_text("".join(f"file '{p.name}'\n" for p in partes), encoding="utf-8")
    bruto = audio_dir / "voz_cruda.wav"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(bruto)])
    # Limpieza suave: paso alto, reducción de ruido ligera, compresión moderada.
    cadena = "highpass=f=80,afftdn=nr=8:nf=-30,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2"
    med = run(["ffmpeg", "-hide_banner", "-i", str(bruto), "-af",
               cadena + ",loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json", "-f", "null", "-"])
    j = json.loads(med.stderr[med.stderr.rfind("{"):med.stderr.rfind("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(bruto), "-af", cadena + "," + ln, "-ar", "48000", str(audio_dir / "voz.wav")])

    (ROOT / "edl.json").write_text(json.dumps({"fps": FPS, "duracion_total": round(t, 4), "segmentos": edl},
                                              indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"duracion_total": round(t, 3), "medicion_entrada": j}, indent=1))


if __name__ == "__main__":
    main()
