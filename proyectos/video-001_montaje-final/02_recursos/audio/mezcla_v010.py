"""Mezcla del vídeo 1 (montaje final del usuario), v010: igual que v009 (solo cambia la forma de las tarjetas).
v009: igual que v008 (solo cambia la geometría del carrusel).
v008: entrada y salida del carrusel en cilindro (21,45 swoosh, 26,3 whoosh); resto igual que v007.
v007: números 1 / 2 / 3 con el mismo acento limpio (tittle_2) al entrar,
  en lugar de glitch y sonidos de error; pops suaves en los mensajes del chat de Habby (0:33); resto igual que v006.
v006: en «tres errores» se cambia el corte de aire (paula_air_cut)
  y el golpe (wooshboom_4), que sonaban raros, por un whoosh corto y limpio en el reencuadre (5,6 s) y un acento de
  título (tittle_3) cuando aparece «errores» (6,22 s). Resto igual que v005.
v005: igual que v004 (carrusel en órbita; mismos tiempos).
v004: efectos del carrusel nuevo y de sus rótulos (0:21–0:27),
  en el fotograma de cada animación, sincronizados con la voz.
v003: efectos re-sincronizados con las transiciones nuevas
  (casa a pantalla completa en 8,25 s con obturador, zoom a través de la pizarra en 21,28 s, métricas nuevas) y voz +2,5 dB.
v002: el vídeo completo hasta 0:59 + imagen de cierre.
- v002: voz T1–T6 (voz_v002.py); efectos también en la segunda mitad (0:31,5–0:59), cada uno en el fotograma de su
  corte o animación del montaje (medidos por diferencia de fotogramas por zonas y con la transcripción).
- Voz limpia (voz.py), elemento principal.
- Música: «Motivating Mornings» (Mixkit id 33, licencia gratuita de Mixkit) desde el segundo 10 (parte con ritmo),
  cama ≈ −12.3 LUFS, −6 dB bajo la voz, −4 dB extra mientras habla, −3 dB en el cierre, fundidos.
- Efectos de la carpeta Drive «SFX 1» y de los enviados por el usuario (../video-001_material-v1/02_recursos/audio/),
  cada uno alineado por su pico con el fotograma exacto de su animación o corte (tiempos medidos en el montaje y en
  03_escenas/reel/construir_v001.py), con la misma sonoridad percibida entre sí y más altos que en v004 del otro proyecto.
Uso (desde video-001_montaje-final): python3 02_recursos/audio/mezcla_v001.py
"""
import subprocess, pathlib, json
from scipy.signal import lfilter
import numpy as np
SR = 48000
A = pathlib.Path("02_recursos/audio")
SFXD = pathlib.Path("../video-001_material-v1/02_recursos/audio")
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v010.wav")
FIN, CIERRE = 59.0, 3.5
TOTAL = FIN + CIERRE
MUSICA, MUS_INI, MUS_LUFS = A / "musica/mixkit_33_motivating-mornings.mp3", 10.0, -9.0
SFX_LUFS, SFX_BUS_DB = -13.8, -0.8

def load(p):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()
def db(x): return 10 ** (x / 20)
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
KB2, KA2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
def kmax(x):
    y = lfilter(KB2, KA2, lfilter(KB1, KA1, x, axis=0), axis=0); w, h = int(0.1 * SR), int(0.025 * SR)
    if len(y) < w: y = np.pad(y, ((0, w - len(y)), (0, 0)))
    return -0.691 + 10 * np.log10(max((y[k:k + w] ** 2).mean(axis=0).sum() for k in range(0, len(y) - w + 1, h)) + 1e-12)

ONSET = {"type"}
TAIL = {"type": 1.6, "hit": 3.0, "riser": 1.5}
# (tiempo en el montaje, familia, archivo) — cortes: 7.00 11.43 14.60 16.43 17.50* 19.60 21.10 27.30 30.40 31.53 (*nuevos)
EV = [
    (0.05, "riser", "usuario:Riser_1"), (0.25, "impact", "subbass_2_hybrid"), (1.0, "pop", "garna_pop_02"),
    (3.3, "click", "usuario:mouse_click_1"), (4.37, "whoosh", "woosh_9"), (5.6, "whoosh", "quickwhoosh_1"),
    (6.22, "pop", "tittle_3"),                                   # «errores»
    (7.0, "whoosh", "negativist_camtrans_3"), (7.14, "impact", "tittle_2"),  # v007: «1»
    (8.25, "swoosh", "infographic_swish"), (8.25, "shutter", "usuario:shutter_6"),  # v003: la toma pasa a la casa (destello de cámara)
    (10.68, "pop", "garna_pop_10"), (11.25, "whoosh", "woosh_5"),                  # «potencial» / salen los rótulos
    (11.43, "sweep", "swoosh_transition_3"), (11.49, "impact", "tittle_2"), (12.6, "pop", "garna_pop_06"),  # error 02
    (14.0, "click", "bant_clicks_3"), (14.6, "whoosh", "woosh_7"), (15.7, "pop", "garna_pop_03"),
    (16.43, "sweep", "swoosh_transition_5"), (16.49, "impact", "tittle_2"),  # v007: «3»
    (17.5, "whoosh", "quickwhoosh_1"), (17.75, "click", "bant_clicks_5"), (19.15, "impact", "tittle_4"),
    (19.6, "swoosh", "infographic_slide"), (20.25, "click", "bant_clicks_6"), (20.42, "pop", "garna_pop_07"),
    (21.28, "whoosh", "woosh_2"), (21.30, "impact", "subbass_5_slow"), (21.26, "light", "flash_light_2"),  # v003: zoom a través de la pizarra
    (21.47, "accent", "infographic_shine"), (21.52, "pop", "garna_pop_05"),           # v004: «habita.pe» + entra el carrusel
    (22.28, "click", "usuario:mouse_click_3"), (22.94, "pop", "infographic_pop"),    # «creamos» / «videos»
    (24.83, "click", "usuario:bant_clicks_4"), (25.51, "pop", "garna_pop_01"),       # «lanzamos» / «anuncios»
    (26.45, "swoosh", "infographic_swish"),                                          # v008: sale el carrusel
    (27.3, "whoosh", "swoosh_transition_1"), (27.3, "impact", "tittle_3"),                           # métricas
    (27.5, "pop", "bant_infographic_3"), (27.9, "pop", "bant_infographic_7"), (28.3, "pop", "bant_infographic_11"),  # v003: tarjetas
    (27.7, "type", "infographic_digital_pops"), (29.25, "msg", "idea_pop_ding_1"), (29.4, "msg", "idea_pop_ding_2"),
    (29.55, "msg", "idea_pop_ding_3"), (30.24, "whoosh", "woosh_3"), (30.5, "pop", "infographic_bubbles"),
    # — v002: segunda mitad del montaje (0:31,5–0:59) —
    (31.53, "sweep", "swoosh_transition_4"), (32.4, "swoosh", "infographic_swoosh"), (32.65, "impact", "tittle_1"), (32.97, "msg", "idea_pop_ding_1"), (33.87, "msg", "idea_pop_ding_2"),  # «usamos IA» + chat
    (34.47, "whoosh", "woosh_4"), (34.7, "pop", "infographic_plops"),                                               # tarjeta Habby CRM
    (35.35, "pop", "garna_pop_08"), (36.3, "pop", "garna_pop_09"), (36.85, "pop", "bant_infographic_6"),            # filas
    (37.63, "whoosh", "woosh_8"), (37.93, "sweep", "paula_air_swhish"), (38.57, "click", "bant_clicks_1"),
    (38.97, "impact", "wooshboom_1"), (40.43, "whoosh", "woosh_1"), (40.6, "click", "usuario:mouse_click_2"),       # vendido / vuelta
    (41.0, "pop", "infographic_pops"), (41.2, "impact", "tittle_2"),                                               # «no basta»
    (42.8, "click", "bant_clicks_2"), (44.13, "impact", "subbass_4_dark"),                                         # «precio correcto»
    (45.95, "pop", "infographic_accept"), (46.43, "pop", "infographic_access"),                                    # compradores adecuados
    (47.8, "impact", "wooshboom_2"), (48.33, "click", "bant_clicks_7"),                                            # «seguimiento»
    (49.57, "swoosh", "infographic_woosh"), (50.8, "click", "usuario:mouse_click_5"),
    (51.47, "whoosh", "wooshboom_3"), (51.95, "impact", "subbass_7_space"),                                        # «Cusco»
    (52.47, "swoosh", "infographic_swooshes"), (52.63, "pop", "bant_beep_1"),                                      # barra de WhatsApp
    (53.13, "type", "usuario:typewriter_3"), (55.2, "msg", "bant_beep_4"),
    (55.5, "whoosh", "wooshboom_5"), (55.83, "accent", "infographic_hitech"), (56.2, "light", "flash_light_1"),     # tarjeta final del montaje
    (FIN, "hit", "subbass_6_dark2"), (FIN, "whoosh", "wooshboom_8"), (FIN + 0.1, "light", "flash_light_5"),
]
n = int(TOTAL * SR)
sfx = np.zeros((n, 2), np.float32)
for t, kind, fid in EV:
    p = SFXD / "usuario" / f"{fid[8:]}.wav" if fid.startswith("usuario:") else SFXD / "drive_sfx" / f"{fid}.wav"
    x = load(p); env = np.abs(x).max(axis=1); pk = int(np.argmax(env)); x = x / (env.max() + 1e-9)
    end = min(len(x), (int(TAIL["type"] * SR) if kind in ONSET else pk + int(TAIL.get(kind, 1.2) * SR)))
    x = x[:end].copy(); f = min(int(0.25 * SR), end - (0 if kind in ONSET else pk))
    x[end - f:] *= np.linspace(1, 0, f)[:, None]; x[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))[:, None]
    x *= db(SFX_LUFS - kmax(x))
    st = int(t * SR) - (0 if kind in ONSET else pk); a, b = max(0, st), min(n, st + len(x))
    if b > a: sfx[a:b] += x[a - st:b - st]
voz = np.zeros((n, 2), np.float32); v = load("03_escenas/reel/assets/audio/voz_v002.wav"); voz[:min(n, len(v))] = v[:n]
voz *= db(2.5)  # v003: voz +2,5 dB (pedido del usuario)
mus = load(MUSICA)[int(MUS_INI * SR):][:n] * db(-12.3 - MUS_LUFS); mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
tt = np.arange(n) / SR
base = np.where(tt < FIN, db(-6), db(-3)).astype(np.float32) * np.clip(tt / 0.6, 0, 1) * np.clip((TOTAL - tt) / 1.2, 0, 1)
k = int(0.12 * SR); ve = np.convolve(np.abs(voz).max(axis=1), np.ones(k) / k, mode="same")
duck = np.convolve(np.where(ve > 0.02, db(-4), 1.0), np.ones(k) / k, mode="same").astype(np.float32)
mus *= (base * duck)[:, None]
b = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af",
                    "acompressor=threshold=0.05:ratio=8:attack=0.5:release=60:makeup=4,alimiter=limit=0.7:attack=1:release=40:level=false",
                    "-f", "f32le", "-"], input=sfx.tobytes(), capture_output=True, check=True).stdout
sfx = np.frombuffer(b, np.float32).reshape(-1, 2)[:n]; sfx = np.pad(sfx, ((0, n - len(sfx)), (0, 0))) * db(SFX_BUS_DB)
mix = voz + mus + sfx
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af",
                "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB,aresample=192000,alimiter=limit=0.84:attack=0.1:release=30:level=false,aresample=48000",
                "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
used = [f for _, _, f in EV]
print("ok", OUT, round(TOTAL, 3), "s,", len(EV), "efectos; repetidos:", sorted({f for f in used if used.count(f) > 1}) or "ninguno")
json.dump([{"t": t, "tipo": kk, "archivo": f} for t, kk, f in EV], open(A / "efectos_v010.json", "w"), indent=1, ensure_ascii=False)
