"""v003 · Limpieza de voz con red neuronal (DPDFNet-8 48 kHz de Ceva, licencia Apache 2.0, huggingface.co/Ceva-IP/DPDFNet), como en los vídeos de Prestaclick.
Quita el ruido de la plaza (gente, coches, viento) de las seis tomas; no genera voz nueva, solo atenúa lo que no es voz.
Requiere: pip install dpdfnet. Uso (desde video-004_material-v4): python3 02_recursos/audio/limpiar_v003.py  → 02_recursos/audio/limpia/segNN.wav"""
import glob, numpy as np, soundfile as sf, dpdfnet
for f in sorted(glob.glob("02_recursos/audio/v3_seg0*.wav")):
    x, sr = sf.read(f, dtype="float32"); p = np.concatenate([x[:sr][::-1], x, x[-sr // 2:][::-1]])
    y = np.asarray(dpdfnet.enhance(p, sr, model="dpdfnet8_48khz_hr")).reshape(-1)[sr:sr + len(x)]
    sf.write(f"02_recursos/audio/limpia/{f.split('_')[-1][:5]}.wav", y, sr, subtype="FLOAT"); print("ok", f, flush=True)
