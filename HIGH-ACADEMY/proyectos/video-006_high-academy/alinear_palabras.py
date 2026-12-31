"""High Academy vídeo 6 · tiempos por palabra con alineado forzado (CTC, wav2vec2 en español) sobre el texto revisado.
Texto: Parakeet y Whisper medium. Uso: <python con torch y transformers> alinear_palabras.py (desde la carpeta del proyecto)"""
import json, re, subprocess, unicodedata
import numpy as np, torch
from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
TXT = {"T1V6": "¿Quieres ser el próximo cachimbo de la UNSAAC? Entonces, únete a la academia más exclusiva del Cusco.",
       "T2V6": "Para este verano tenemos tres modalidades: Ordinario, para los chicos que ya terminaron el cole; Primera Opción, para los chicos de cuarto y quinto de secundaria; y Reforzamiento Escolar, para los chicos de primero, segundo y tercero de secundaria.",
       "T3V6": "Recuerda que somos la única academia que trabajamos con 35 alumnos por salón para Ordinario y Primera Opción, y solo con 15 alumnos para Reforzamiento Escolar.",
       "T4V6": "Reserva tu vacante y, ya sabes, High Academy: no únicos, pero sí exclusivos."}
FON = {"high": "jai", "academy": "acádemi", "35": "treintaicinco", "15": "quince", "unsaac": "unsac"}     # cómo suena
ID = "facebook/wav2vec2-base-10k-voxpopuli-ft-es"
P = Wav2Vec2Processor.from_pretrained(ID); M = Wav2Vec2ForCTC.from_pretrained(ID).eval(); voc = P.tokenizer.get_vocab(); BL = P.tokenizer.pad_token_id
for toma, txt in TXT.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"01_transcripcion/{toma}.wav", "-af", "highpass=f=100", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    with torch.no_grad(): lp = torch.log_softmax(M(P(x, sampling_rate=16000, return_tensors="pt").input_values).logits[0], -1).numpy()
    toks, own = [], []
    ws = txt.split()
    for i, w in enumerate(ws):
        s = re.sub(r"[^\wáéíóúñü]", "", w.lower()); s = FON.get(s, s)
        for c in s:
            if c not in voc: c = unicodedata.normalize("NFD", c)[0]
            if c in voc: toks.append(voc[c]); own.append(i)
        if i < len(ws) - 1: toks.append(voc["|"]); own.append(-1)
    # Viterbi sobre blanco/símbolo intercalados
    S = [BL]; O = [-1]
    for a, b in zip(toks, own): S += [a, BL]; O += [b, -1]
    n, m = len(lp), len(S); sc = np.full((n, m), -1e9); bk = np.zeros((n, m), int); sc[0, 0] = lp[0, BL]; sc[0, 1] = lp[0, S[1]]
    for t in range(1, n):
        for j in range(m):
            c = [sc[t-1, j], sc[t-1, j-1] if j else -1e9, sc[t-1, j-2] if j > 1 and S[j] != BL and S[j] != S[j-2] else -1e9]
            k = int(np.argmax(c)); sc[t, j] = c[k] + lp[t, S[j]]; bk[t, j] = j - k
    j = m - 1 if sc[-1, m-1] > sc[-1, m-2] else m - 2; path = [j]
    for t in range(n - 1, 0, -1): j = bk[t, j]; path.append(j)
    path = path[::-1]; fr = len(x) / 16000 / n; out = []
    for i, w in enumerate(ws):
        ts = [t for t, j in enumerate(path) if O[j] == i]; out.append({"text": w, "start": round(ts[0] * fr, 3), "end": round((ts[-1] + 1) * fr + 0.03, 3)})
    json.dump(out, open(f"01_transcripcion/{toma}_alineado.json", "w"), indent=1, ensure_ascii=False)
    print(toma, " ".join(f"{w['text']}[{w['start']:.2f}-{w['end']:.2f}]" for w in out), flush=True)
