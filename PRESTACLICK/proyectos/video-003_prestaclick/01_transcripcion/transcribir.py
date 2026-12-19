"""Transcripción del vídeo 3 de Prestaclick: Whisper medium en español (motor de HyperFrames; nunca modelos .en).
Whisper recorta el silencio inicial y da tiempos desde 0: se detecta el inicio de la voz (energía), se transcribe el audio
desde ese punto −0,10 s y se suma el desfase. Salida: 01_transcripcion/<toma>_palabras.json y inicios.json.
Uso (desde video-003_prestaclick): python3 01_transcripcion/transcribir.py"""
import subprocess, json, re, pathlib, shutil, os
TOMAS = ["T1V1", "T2V1", "T3V1", "T4V1", "T5V1off", "T6V1"]
D = pathlib.Path("01_transcripcion"); ini = {}
# inicio de la voz medido por energía (banda 200–3500 Hz, ventanas de 50 ms): el ruido de la plaza impide usar energía
INICIO = {"T1V1": 0.80, "T2V1": 0.70, "T3V1": 0.70, "T4V1": 0.80, "T5V1off": 0.55, "T6V1": 1.30}
env = dict(os.environ, NODE_USE_ENV_PROXY="1")
for t in TOMAS:
    src = f"00_fuente/{t}_1080.mov"
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    v0 = INICIO[t]
    off = max(0.0, round(v0 - 0.10, 3))
    (D / f"rec_{t}").mkdir(exist_ok=True)
    a = D / f"rec_{t}" / "a.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-i", src, "-vn", "-ac", "1", "-ar", "16000", str(a)], check=True)
    subprocess.run(["npx", "-y", "hyperframes@0.10.43", "transcribe", str(a), "--engine", "whisper", "--model", "medium", "--language", "es", "--json"],
                   capture_output=True, env=env, check=True)
    tr = D / f"rec_{t}" / "transcript.json"
    ws = json.load(open(tr)); ws = ws if isinstance(ws, list) else ws["words"]
    out = [{"text": w["text"], "start": round(w["start"] + off, 3), "end": round(w["end"] + off, 3), "id": f"w{i}"} for i, w in enumerate(ws)]
    json.dump(out, open(D / f"{t}_palabras.json", "w"), ensure_ascii=False, indent=1)
    ini[t] = {"voz_inicio": round(v0, 3), "desfase": off, "dur": round(dur, 3)}
    print(t, off, " ".join(f"{w['text']}@{w['start']:.2f}" for w in out))
json.dump(ini, open(D / "inicios.json", "w"), indent=1)
