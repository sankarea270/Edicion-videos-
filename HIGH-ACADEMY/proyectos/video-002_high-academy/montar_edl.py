"""High Academy vídeo 2 · montaje v001: tomas sin pausas largas + 2 memes peruanos del usuario (distintos al vídeo 1).

1) Alinea las palabras (mismo método que el vídeo 1): tramo real de voz por energía 200–3500 Hz, palabras de Whisper
   repartidas dentro de él y cada inicio ajustado al arranque de energía más cercano (±0,25 s).
2) EDL: T1 → meme «¡No te lo puedo creer!» (señor de terno bailando) → T2 → meme «Ubícate en primer lugar, hoy. Ubícate.» → T3.
3) Escribe edl.json, 01_transcripcion/palabras_montaje.json y los clips de 03_escenas/reel/assets/video/.
Uso (desde video-002_high-academy): python3 montar_edl.py"""
import json, subprocess, pathlib
import numpy as np
from scipy.signal import butter, sosfilt

T = pathlib.Path("01_transcripcion")
V = pathlib.Path("03_escenas/reel/assets/video")
AUD = pathlib.Path("02_recursos/audio")
MEMES = {  # archivo y recorte (solo la imagen del programa: sin textos, emojis ni marca de TikTok)
    "MEME": (pathlib.Path("02_recursos/memes/recopilacion_tiktok_1.mp4"), "crop=480:480:48:0"),        # señor de terno bailando
    "MEME2": (pathlib.Path("02_recursos/memes/recopilacion_piensa-pe-chato.mp4"), "crop=572:426:2:300"),  # «Ubícate en primer lugar»
}
TOMAS = {"T1V2_1": "seg01_T1V2_1", "T2V2_1": "seg02_T2V2_1", "T3V2_1": "seg03_T3V2_1"}
FIX = {"UNSAC.": "UNSAAC.", "Hay": "High", "Monroy,": "Monroy,", "únicos": "únicos,"}
SOS = butter(4, [200, 3500], btype="band", fs=16000, output="sos")

def energia(wav):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    x = sosfilt(SOS, x); w = 800
    e = np.array([20 * np.log10(np.sqrt(np.mean(x[i * w:(i + 1) * w] ** 2)) + 1e-9) for i in range(len(x) // w)])
    return e > np.percentile(e, 90) - 22   # True = voz, en pasos de 50 ms


palabras = {}
for toma in TOMAS:
    voz = energia(T / f"{toma}.wav")
    voz = voz & (np.convolve(voz, np.ones(3), mode="same") >= 2)   # sin cuadros sueltos (ruido)
    idx = np.flatnonzero(voz)
    s0, s1 = float(idx[0] * 0.05), float((idx[-1] + 1) * 0.05)
    onsets = [i * 0.05 for i in range(1, len(voz)) if voz[i] and not voz[i - 1]] + [s0]
    w = json.load(open(T / "whisper" / f"{toma}_whisper.json")); w = w if isinstance(w, list) else w["words"]
    a0, a1 = w[0]["start"], w[-1]["end"]
    k = (s1 - s0) / (a1 - a0)
    out = []
    for x in w:
        st, en = s0 + (x["start"] - a0) * k, s0 + (x["end"] - a0) * k
        near = min(onsets, key=lambda o: abs(o - st))
        if abs(near - st) <= 0.25: st = near
        tx = FIX.get(x["text"], x["text"])
        out.append({"text": tx, "start": round(st, 3), "end": round(max(en, st + 0.08), 3)})
    for a, b in zip(out, out[1:]): a["end"] = min(a["end"], b["start"])
    palabras[toma] = {"voz": [round(s0, 2), round(s1, 2)], "palabras": out}
    json.dump(palabras[toma], open(T / f"{toma}_alineado.json", "w"), ensure_ascii=False, indent=1)
    print(toma, palabras[toma]["voz"], " ".join(f"{p['text']}[{p['start']:.2f}]" for p in out))

# EDL (tiempos locales de cada toma)
AIRE = 0.08
v = lambda t: palabras[t]["voz"]
EDL = [
    ("T1V2_1", 0.0, v("T1V2_1")[1] + AIRE),
    ("MEME", 15.1, 17.0),                                     # «¡No te lo puedo creer!» (tras «la academia más exclusiva del Cusco»)
    ("T2V2_1", 0.0, v("T2V2_1")[1] + AIRE),
    ("MEME2", 13.75, 17.45),                                  # «Ubícate en primer lugar, hoy. Ubícate.» (tras «tu ingreso a la UNSAAC»)
    ("T3V2_1", 0.0, 4.2),   # la cola de «exclusivos» llega a ~4,1 s (energía)
]
segs, t0, montaje = [], 0.0, []
for n, (toma, a, b) in enumerate(EDL, 1):
    a, b = round(float(a), 3), round(float(b), 3); d = round(b - a, 3)
    nombre = f"m{n:02d}_{toma}"
    src = MEMES[toma][0] if toma in MEMES else pathlib.Path(f"00_fuente/{TOMAS[toma]}.mp4")
    if toma in MEMES:   # sin el texto ni la marca de TikTok: solo la imagen del programa, recortada
        vf = MEMES[toma][1] + ",scale=1080:-2:flags=lanczos,fps=30"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(src), "-t", str(d), "-vf", vf, "-c:v", "libx264",
                        "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(V / f"{nombre}.mp4")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(src), "-t", str(d), "-vn", "-ac", "1", "-ar", "48000",
                        str(AUD / f"{nombre}.wav")], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(src), "-t", str(d), "-c:v", "libx264", "-crf", "16",
                        "-pix_fmt", "yuv420p", "-an", str(V / f"{nombre}.mp4")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(AUD / f"{TOMAS[toma]}.wav"), "-t", str(d),
                        str(AUD / f"{nombre}.wav")], check=True)
        for p in palabras[toma]["palabras"]:
            if a - 0.01 <= p["start"] < b:
                montaje.append({"toma": toma, "text": p["text"], "start": round(t0 + p["start"] - a, 3), "end": round(t0 + min(p["end"], b) - a, 3)})
    segs.append({"seg": n, "toma": toma, "clip": nombre, "entrada": a, "salida": b, "inicio": round(t0, 3), "duracion": d})
    t0 += d
json.dump({"segmentos": segs, "fin_voz": round(t0, 3)}, open("edl.json", "w"), ensure_ascii=False, indent=1)
json.dump(montaje, open(T / "palabras_montaje.json", "w"), ensure_ascii=False, indent=1)
for s in segs: print(s)
print("total", round(t0, 3))
print(" ".join(f"{p['text']}[{p['start']:.2f}]" for p in montaje))
