"""Quita la música de fondo del audio de los memes y deja solo las voces (pedido del cliente sobre v006).

Separación con un modelo MDX-Net de voces (UVR «Kim_Vocal_2.onnx», github.com/TRvlvr/model_repo, release
all_public_uvr_models), ejecutado con onnxruntime: STFT n_fft 7680, salto 1024, 3072 bandas, bloques de 256 tramas a 44,1 kHz
(misma forma de cálculo que Ultimate Vocal Remover). El modelo no se sube al repositorio (66 MB): se descarga a la ruta MODELO.
Para cada meme se separa un tramo con 1 s de margen a cada lado (más contexto) y luego se recorta el tramo exacto del montaje.
Salida: 02_recursos/audio/<clip>_voz.wav (mono, 48 kHz). No modifica los clips ni los audios anteriores.
Uso (desde video-002_high-academy): python3 02_recursos/audio/separar_voz.py [ruta_al_modelo.onnx] [edl, por defecto edl_v005.json]
v008: python3 02_recursos/audio/separar_voz.py <modelo> edl_v008.json (memes con la frase completa).
v009: python3 02_recursos/audio/separar_voz.py <modelo> edl_v009.json (memes de Pinterest: cada segmento trae su «fuente»).
v010: python3 02_recursos/audio/separar_voz.py <modelo> edl_v010.json (memes de la recopilación de YouTube)."""
import json, subprocess, sys, pathlib
import numpy as np
import librosa
import onnxruntime as ort

MODELO = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/s/456514653857/scratchpad/sep/Kim_Vocal_2.onnx"
SR, NFFT, HOP, DIM_F, DIM_T = 44100, 7680, 1024, 3072, 256
CHUNK = HOP * (DIM_T - 1)
TRIM = NFFT // 2
GEN = CHUNK - 2 * TRIM
NB = NFFT // 2 + 1
SRC = pathlib.Path("02_recursos/memes/recopilacion_tiktok_1.mp4")
A = pathlib.Path("02_recursos/audio")
MARGEN = 1.0
ses = ort.InferenceSession(MODELO, providers=["CPUExecutionProvider"])


def leer(ini, dur, src=SRC):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ini), "-i", str(src), "-t", str(dur), "-vn", "-ac", "2", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).T.astype(np.float64)


def stft(w):   # w: (2, CHUNK) → (1, 4, DIM_F, DIM_T): canal0 re, canal0 im, canal1 re, canal1 im
    S = [librosa.stft(w[c], n_fft=NFFT, hop_length=HOP, window="hann", center=True, pad_mode="reflect") for c in range(2)]
    x = np.stack([S[0].real, S[0].imag, S[1].real, S[1].imag])[None, :, :DIM_F, :]
    return x.astype(np.float32)


def istft(x):  # (1, 4, DIM_F, DIM_T) → (2, CHUNK)
    x = np.concatenate([x[0], np.zeros((4, NB - DIM_F, DIM_T), np.float32)], 1)
    return np.stack([librosa.istft(x[2 * c] + 1j * x[2 * c + 1], hop_length=HOP, window="hann", center=True, length=CHUNK)
                     for c in range(2)])


def voces(mix):
    n = mix.shape[1]; pad = GEN - n % GEN
    mp = np.concatenate([np.zeros((2, TRIM)), mix, np.zeros((2, pad)), np.zeros((2, TRIM))], 1)
    out = []
    for i in range(0, n + pad, GEN):
        spek = stft(mp[:, i:i + CHUNK])
        y = ses.run(None, {"input": spek})[0] * 0.5 - ses.run(None, {"input": -spek})[0] * 0.5   # «denoise» de UVR
        out.append(istft(y)[:, TRIM:-TRIM])
    return np.concatenate(out, 1)[:, :n]


edl = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "edl_v005.json"))
for s in edl["segmentos"]:
    if not s["toma"].startswith("MEME"):
        continue
    a, d = s["entrada"], s["duracion"]
    ini = max(0.0, a - MARGEN); mix = leer(ini, d + 2 * MARGEN, s.get("fuente", SRC))
    v = voces(mix)
    k0 = int(round((a - ini) * SR)); v = v[:, k0:k0 + int(round(d * SR))]; m = mix[:, k0:k0 + int(round(d * SR))]
    rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
    print(s["clip"], f"mezcla {rms(m):.1f} dB · voz {rms(v):.1f} dB · música quitada {rms(m - v):.1f} dB")
    mono = v.mean(0).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "48000",
                    "-c:a", "pcm_s16le", str(A / f"{s['clip']}_voz.wav")], input=mono.tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "48000",
                    "-c:a", "pcm_s16le", str(pathlib.Path(MODELO).parent / f"{s['clip']}_musica.wav")],
                   input=(m - v).mean(0).astype(np.float32).tobytes(), check=True)
