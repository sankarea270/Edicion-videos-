"""Limpieza de voz con red neuronal (DPDFNet-8 48 kHz de Ceva, Apache 2.0), como en el vídeo 4: quita el viento y el ruido de la plaza; no genera voz nueva.
Requiere pip install dpdfnet. Uso (desde video-006_material-v6): python3 02_recursos/audio/limpiar_v001.py [tomas]   (entrada: T?_48k.wav, sacados de los brutos con ffmpeg a mono 48 kHz; salida: limpia/T?.wav)"""
import glob, sys, numpy as np, soundfile as sf, dpdfnet
for f in sys.argv[1:] or sorted(glob.glob("02_recursos/audio/T?_48k.wav")):
    x, sr = sf.read(f, dtype="float32"); p = np.concatenate([x[:sr][::-1], x, x[-sr // 2:][::-1]]); y = np.asarray(dpdfnet.enhance(p, sr, model="dpdfnet8_48khz_hr")).reshape(-1)[sr:sr + len(x)]; sf.write(f"02_recursos/audio/limpia/{f.split('/')[-1][:2]}.wav", y, sr, subtype="FLOAT"); print("ok", f, flush=True)
