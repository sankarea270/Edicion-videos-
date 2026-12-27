"""v003 · Limpieza de voz con red neuronal (DPDFNet-8 48 kHz de Ceva, licencia Apache 2.0, huggingface.co/Ceva-IP/DPDFNet), en lugar del filtro afftdn de voz.py.
Quita los golpes de viento de la voz en off (seg04, grabada con el móvil en la plaza) y el ruido de calle de las demás tomas; no genera voz nueva, solo atenúa lo que no es voz.
Requiere: pip install dpdfnet. Uso (desde video-004_prestaclick): python3 02_recursos/audio/limpiar_v003.py  → 02_recursos/audio/limpia/segNN.wav"""
import glob, numpy as np, soundfile as sf, dpdfnet
for f in sorted(glob.glob("02_recursos/audio/seg0*.wav")):
    x, sr = sf.read(f, dtype="float32"); x = x.mean(1)
    p = np.concatenate([x[:sr][::-1], x, x[-sr // 2:][::-1]])      # un segundo previo reflejado, para que el modelo ya esté asentado en la primera sílaba
    y = np.asarray(dpdfnet.enhance(p, sr, model="dpdfnet8_48khz_hr")).reshape(-1)[sr:sr + len(x)]
    sf.write(f"02_recursos/audio/limpia/{f.split('/')[-1][:5]}.wav", y, sr, subtype="FLOAT"); print("ok", f)
