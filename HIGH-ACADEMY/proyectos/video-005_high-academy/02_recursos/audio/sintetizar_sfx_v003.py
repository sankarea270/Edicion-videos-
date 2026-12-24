"""Efectos propios del vídeo 5, v003: los de la v001 reafinados a la música nueva («PlaceIt World 02», sol mayor, llevada de 102 a 100
pulsos/min, o sea 34 centésimas más grave) y los nuevos: remolino, toque y cristal (te señala), grada_1-8, hito_1/2/3 y estela (trayectoria), timbal.
Uso (desde la carpeta del proyecto): python3 02_recursos/audio/sintetizar_sfx_v003.py"""
import numpy as np, subprocess, pathlib
from scipy.signal import butter, sosfilt
SR = 48000; O = pathlib.Path("02_recursos/audio/sfx_v003"); O.mkdir(exist_ok=True); rng = np.random.default_rng(5)
t_ = lambda d: np.arange(int(d * SR)) / SR
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def nota(f, d, dec, arm=((1, 1), (4, .3), (10, .08))):
    t = t_(d); return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * dec * (1 + .5 * (m - 1))) for m, a in arm if f * m < 20000)
def verb(x, d=.7, mix=.22):
    n = int(d * SR); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 7); ir = bp(ir, 300, 6000); L = len(x) + n
    y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L); y /= np.max(np.abs(y)) + 1e-9; z = np.zeros(L); z[:len(x)] = x / np.max(np.abs(x)); return z + mix * y
def guarda(n, x):
    x = x / np.max(np.abs(x)) * .9; k = int(.02 * SR); x[-k:] *= np.linspace(1, 0, k); x[:96] *= np.linspace(0, 1, 96)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", str(O / f"{n}.wav")], input=x.astype(np.float32).tobytes(), check=True)
def pon(x, t0, y): i = int(t0 * SR); y = y[:len(x) - i]; x[i:i + len(y)] += y; return x
def suma(L, ns):
    x = np.zeros(int(L * SR))
    for t0, f, a, d, dec in ns: pon(x, t0, nota(f, d, dec) * a)
    return x
R = lambda d: rng.standard_normal(int(d * SR))
AF = 100 / 102   # la música va 34 centésimas por debajo de 440
D5, G5, B5, D6, G6, B6, D7, G7, B7 = (AF * f for f in (587.33, 783.99, 987.77, 1174.66, 1567.98, 1975.53, 2349.32, 3135.96, 3951.07))
A5, C6, E6, A6, E5 = G5, B5, D6, G6, D5   # mismos papeles que en la v001, ahora sol-si-re
guarda("arpegio", verb(suma(.8, [(k * .065, f, .7 + .1 * k, .5, 8) for k, f in enumerate((A5, C6, E6, A6))])))
guarda("marimba_1", verb(suma(.5, [(0, E5, .8, .4, 10), (.08, A5, 1, .4, 9)]), .4, .15))
guarda("marimba_2", verb(suma(.5, [(0, A5, .8, .4, 10), (.08, C6, .9, .4, 10), (.16, E6, 1, .34, 9)]), .4, .15))
t = t_(.9); guarda("golpe", np.sin(2 * np.pi * np.cumsum(55 + 75 * np.exp(-t * 22)) / SR) * np.exp(-t * 4.5) + .25 * bp(R(.9), 1500, 6000) * np.exp(-t * 60))
t = t_(1.6); guarda("caida", np.sin(2 * np.pi * np.cumsum(55 + 130 * np.exp(-t * 5)) / SR) * np.exp(-t * 2.2) + .2 * bp(R(1.6), 300, 5000) * np.exp(-t * 9))
t = t_(.55); e = t / .55; f = 392 * AF * 2 ** e; guarda("subida", (np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)) * e ** 1.5 * .5 + .4 * bp(R(.55), 1500, 8000) * e ** 2)
guarda("destello", verb(suma(1.0, [(rng.uniform(0, .5), f, rng.uniform(.3, 1), .4, 12) for f in (G6, B6, D7, G7, B6, B7, G7, D7)]), .8, .35))
# proyector de cine antiguo (apertura en blanco y negro): tableteo a 18 cuadros por segundo + soplo
x = .05 * bp(R(1.8), 200, 3000)
for k in range(int(1.75 * 18)): pon(x, k / 18 + rng.uniform(-.002, .002), bp(R(.03), 1200, 5200) * np.exp(-t_(.03) * 160) * (1 if k % 2 else .7))
x *= np.minimum(1, (1.8 - t_(1.8)) / .5); guarda("proyector", x)
# latido (médicos): lub-dub grave y un pitido suave
x = np.zeros(int(.8 * SR))
for t0, a in ((0, 1), (.16, .7)): t = t_(.3); pon(x, t0, a * np.sin(2 * np.pi * np.cumsum(48 + 40 * np.exp(-t * 30)) / SR) * np.exp(-t * 14))
pon(x, .02, .28 * nota(A5, .22, 6, ((1, 1),))); guarda("latido", verb(x, .3, .08))
# engranajes (ingenieros): dientes metálicos finos
x = np.zeros(int(.8 * SR))
for k in range(9): pon(x, k * .075, (.5 + .5 * (k % 2)) * sum(np.sin(2 * np.pi * f * t_(.06)) for f in (1870, 2930, 4410)) * np.exp(-t_(.06) * 90) * (1 - k / 12))
guarda("engrane", verb(x, .3, .12))
# canica: choque del péndulo de Newton
guarda("canica", verb(sum(a * np.sin(2 * np.pi * f * t_(.35)) * np.exp(-t_(.35) * d) for f, a, d in ((3520, 1, 26), (5274, .6, 34), (7902, .35, 48))) + .5 * bp(R(.35), 3000, 9000) * np.exp(-t_(.35) * 220), .4, .15))
# rasgo: plumón que tacha dos veces
x = np.zeros(int(.42 * SR))
for t0 in (0, .11): n = .17; e = t_(n) / n; pon(x, t0, bp(R(n), 1800, 5200) * np.sin(np.pi * e) ** .7 * (1 + .5 * np.sin(2 * np.pi * 62 * t_(n))))
guarda("rasgo", x)
# derrumbe: letras de madera que caen
x = np.zeros(int(.75 * SR))
for k in range(9): t0 = .02 + .06 * k + rng.uniform(0, .02); f = rng.choice([196 * AF, 246.94 * AF, 293.66 * AF, 392 * AF]); pon(x, t0, (.4 + .07 * k) * (np.sin(2 * np.pi * f * t_(.14)) * np.exp(-t_(.14) * 38) + .3 * bp(R(.14), 600, 3000) * np.exp(-t_(.14) * 70)))
guarda("derrumbe", verb(x, .4, .15))
# hoja: página de calendario
n = .26; e = t_(n) / n; guarda("hoja", bp(R(n), 900, 7000) * (np.sin(np.pi * e) ** 2 * (.6 + .4 * np.sin(2 * np.pi * 38 * t_(n)))) + .8 * np.pad(bp(R(.05), 500, 4000) * np.exp(-t_(.05) * 120), (int(.2 * SR), int(n * SR) - int(.2 * SR) - int(.05 * SR))))
# ---- v003 · te señala: cintas que giran alrededor de la mano (aire que da vueltas y se acelera), toque suave y cristal que se abre
d = .60; t = t_(d); e = t / d; giro = 2 * np.pi * (.9 * e + 2.3 * e ** 3); x = np.zeros(len(t))
for lo, hi, a, f in ((350, 900, 1, 0), (900, 2600, .9, 1.1), (2600, 7500, .55, 2.2)): x += a * bp(R(d), lo, hi) / 1.0 * (.5 + .5 * np.sin(giro - f)) * (e ** (.8 + f * .7))
guarda("remolino", verb(x * np.minimum(1, (d - t) / .05), .5, .18)[: int(.85 * SR)])
t = t_(1.0); x = np.sin(2 * np.pi * np.cumsum(49 * AF + 70 * np.exp(-t * 20)) / SR) * np.exp(-t * 5) * np.minimum(1, t / .004) + .35 * bp(R(1.0), 300, 2500) * np.exp(-t * 22) * np.minimum(1, t / .006)
guarda("toque", verb(x, .8, .15))
arp = lambda ns, p, g: suma(1.3, [(k * p, f, g ** k * v, .9, 5) for k, (f, v) in enumerate(ns)])
guarda("cristal", verb(arp(((G5, .8), (B5, .85), (D6, .9), (G6, 1), (B6, .7), (D7, .5)), .034, 1), 1.0, .38))
guarda("cristal_2", verb(arp(((D6, .8), (G6, .9), (B6, .7), (D7, .5)), .045, 1), 1.0, .42))
# ---- v003 · trayectoria: estela de aire que da vuelta y media y tres notas que suben sol-si-re
d = .95; t = t_(d); e = t / d; x = np.zeros(len(t))
for lo, hi, a, f in ((300, 800, .8, 0), (800, 2400, 1, .9), (2400, 7000, .6, 1.8)): x += a * bp(R(d), lo, hi) * (.45 + .55 * np.sin(np.pi * 3 * e ** .8 - f) ** 2) * np.sin(np.pi * np.clip(e * 1.02, 0, 1)) ** .8 * (.5 + f / 3 * e)
guarda("estela", verb(x, .6, .22))
for k, (f, g) in enumerate(((G5, D6), (B5, G6), (D6, B6)), 1): guarda(f"hito_{k}", verb(suma(.6, [(0, f, 1, .5, 8), (.05, g, .55, .45, 9)]), .6, .22) + 0)
# ocho gradas: notas que suben por la escala de sol (sol la si re mi sol la si), cortas y redondas, con un golpecito de aire
for k, f in enumerate((391.995, 440, 493.883, 587.33, 659.255, 783.991, 880, 987.767), 1): guarda(f"grada_{k}", verb(suma(.42, [(0, f * AF, 1, .32, 5), (0, 2 * f * AF, .3, .16, 6)]), .35, .16))
# ---- v003 · timbal: refuerzo grave de los golpes de la música
t = t_(1.1); guarda("timbal", verb(np.sin(2 * np.pi * np.cumsum(49 * AF + 45 * np.exp(-t * 18)) / SR) * np.exp(-t * 4) + .5 * np.sin(2 * np.pi * 98 * AF * t) * np.exp(-t * 8) + .3 * bp(R(1.1), 200, 1800) * np.exp(-t * 40), .9, .16))
print("ok", sorted(p.stem for p in O.glob("*.wav")))
