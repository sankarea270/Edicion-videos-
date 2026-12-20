"""Transcripción del vídeo 6 de Prestaclick: Whisper medium en español (motor de HyperFrames; nunca modelos .en) y Parakeet v3
como contraste. Whisper recorta el silencio inicial y da tiempos desde 0: se detecta el inicio de la voz (energía), se transcribe
el audio desde ese punto −0,10 s y se suma el desfase. Salida: 01_transcripcion/<toma>_palabras.json, parakeet_palabras.json
e inicios.json. T5V6 no se transcribe: su audio es idéntico a T4V6 (misma toma exportada dos veces; md5 del audio igual).
Uso (desde video-006_prestaclick): python3 01_transcripcion/transcribir.py"""
import subprocess, json, pathlib, shutil, os
TOMAS = ["T1V6", "T2V6off", "T3V6", "T4V6", "T6V6off", "T7V6"]
D = pathlib.Path("01_transcripcion"); ini, par = {}, {}
# inicio de la voz medido por energía (banda 200–3500 Hz, ventanas de 20 ms)
INICIO = {"T1V6": 0.56, "T2V6off": 0.34, "T3V6": 0.0, "T4V6": 0.32, "T6V6off": 0.36, "T7V6": 0.40}
env = dict(os.environ, NODE_USE_ENV_PROXY="1")
def hf(a, *extra):
    subprocess.run(["npx", "-y", "hyperframes@0.10.43", "transcribe", str(a), *extra, "--language", "es", "--json"], capture_output=True, env=env, check=True)
    ws = json.load(open(a.parent / "transcript.json")); return ws if isinstance(ws, list) else ws["words"]
for t in TOMAS:
    src = f"00_fuente/{t}_1080.mov"
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    v0 = INICIO[t]; off = max(0.0, round(v0 - 0.10, 3))
    (D / f"rec_{t}" / "p").mkdir(parents=True, exist_ok=True)
    a = D / f"rec_{t}" / "a.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-i", src, "-vn", "-ac", "1", "-ar", "16000", str(a)], check=True)
    ws = hf(a, "--engine", "whisper", "--model", "medium")
    out = [{"text": w["text"], "start": round(w["start"] + off, 3), "end": round(w["end"] + off, 3), "id": f"w{i}"} for i, w in enumerate(ws)]
    json.dump(out, open(D / f"{t}_palabras.json", "w"), ensure_ascii=False, indent=1)
    shutil.copy(a, D / f"rec_{t}" / "p" / "a.wav")
    pw = hf(D / f"rec_{t}" / "p" / "a.wav")
    par[t] = [{"text": w["text"], "start": round(w["start"] + off, 3), "end": round(w["end"] + off, 3)} for w in pw]
    ini[t] = {"voz_inicio": round(v0, 3), "desfase": off, "dur": round(dur, 3)}
    print(t, off, "\n  W:", " ".join(f"{w['text']}@{w['start']:.2f}" for w in out), "\n  P:", " ".join(f"{w['text']}@{w['start']:.2f}" for w in par[t]), flush=True)
json.dump(ini, open(D / "inicios.json", "w"), indent=1)
json.dump(par, open(D / "parakeet_palabras.json", "w"), ensure_ascii=False, indent=1)
