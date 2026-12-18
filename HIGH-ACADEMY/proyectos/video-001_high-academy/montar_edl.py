"""High Academy vídeo 1 · montaje v002: sin pausas largas entre tomas + meme peruano del usuario.

1) Alinea las palabras: los tiempos de Parakeet y Whisper salen corridos (empiezan en 0 aunque la voz arranca ~0,9 s después).
   Se toma el tramo real de voz de cada toma (energía 200–3500 Hz) y se reparten las palabras de Whisper dentro de él;
   después cada inicio se ajusta al arranque de energía más cercano (±0,25 s).
2) EDL: cada toma recortada a su voz (con 0,08 s de aire); memes del usuario: «piensa pe chato, estudia» tras «UNSAAC»
   y «no lo puedo creer» tras «de la química».
3) Escribe edl.json, 01_transcripcion/palabras_montaje.json y los clips de 03_escenas/reel/assets/video/.
Uso (desde video-001_high-academy): python3 montar_edl.py"""
import json, subprocess, pathlib
import numpy as np
from scipy.signal import butter, sosfilt

T = pathlib.Path("01_transcripcion")
V = pathlib.Path("03_escenas/reel/assets/video")
AUD = pathlib.Path("02_recursos/audio")
MEMES = {  # archivo y recorte (solo la imagen del programa: sin textos, emojis ni marca de TikTok)
    "MEME": (pathlib.Path("02_recursos/memes/recopilacion_te-lo-juras.mp4"), "crop=730:576:150:0"),   # v003: «¿de serio? jajaja»
    "MEME2": (pathlib.Path("02_recursos/memes/recopilacion_piensa-pe-chato.mp4"), "crop=572:426:2:300"),
}
TOMAS = {"T1V1_1": "seg01_T1V1_1", "T2V1": "seg02_T2V1", "T3V1_2": "seg03_T3V1_2", "T4V1_1": "seg04_T4V1_1"}
FIX = {"UNSAC.": "UNSAAC.", "Hayacademy.": "High Academy.", "No": "¡No", "más,": "más!"}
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
    idx = idx[idx > 2] if toma == "T3V1_2" else idx            # T3 tiene un respiro al arrancar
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
        if tx == "2027,": tx = "2027."
        out.append({"text": tx, "start": round(st, 3), "end": round(max(en, st + 0.08), 3)})
    for a, b in zip(out, out[1:]): a["end"] = min(a["end"], b["start"])
    palabras[toma] = {"voz": [round(s0, 2), round(s1, 2)], "palabras": out}
    json.dump(palabras[toma], open(T / f"{toma}_alineado.json", "w"), ensure_ascii=False, indent=1)
    print(toma, palabras[toma]["voz"], " ".join(f"{p['text']}[{p['start']:.2f}]" for p in out))

# EDL (tiempos locales de cada toma)
ws3 = palabras["T3V1_2"]["palabras"]
qi = next(i for i, p in enumerate(ws3) if p["text"].lower().startswith("química"))
CORTE3 = round(ws3[qi + 1]["start"] - 0.03, 3)   # justo antes de «y conmigo»
AIRE = 0.08
v = lambda t: palabras[t]["voz"]
EDL = [
    ("T1V1_1", v("T1V1_1")[0] - AIRE, v("T1V1_1")[1] + AIRE),
    ("MEME2", 62.95, 67.4),                                   # «Piensa pe, chato, piensa. ¡Estudia, sonso!» completo (v003)
    ("T2V1", v("T2V1")[0] - AIRE, v("T2V1")[1] + AIRE),
    ("T3V1_2", v("T3V1_2")[0] - AIRE, CORTE3),
    ("MEME", 3.3, 6.05),                                      # «¿De serio? jajajaja» (v003; antes «no lo puedo creer»)
    ("T3V1_2", CORTE3, v("T3V1_2")[1] + AIRE),
    ("T4V1_1", v("T4V1_1")[0] - AIRE, v("T4V1_1")[1] + AIRE),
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
