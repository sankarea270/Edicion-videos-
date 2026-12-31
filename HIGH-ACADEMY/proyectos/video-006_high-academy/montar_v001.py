"""Base del vídeo 6 v001 (High Academy): tomas 4K de cámara con cortes al pulso (120 ppm = 15 fotogramas), cámara digital y letras que viven en el lugar. El color de las tomas no se toca.
- T1: «CACHIMBO / UNSAAC?» montadas en la fachada y «EXCLUSIVA» que sale de detrás del tejado (seguimiento_fachada_T1.npy). T2: modalidades pintadas en el suelo y letras de plaza 4.º 5.º 1.º 2.º 3.º (seguimiento_suelo_T2.npy, 02_recursos/3d).
- T3: dron del local, carpetas 35 → 15. T4: se entra en el logo del polo y se sale por el logo de la imagen de cierre.
Los subtítulos y los títulos de detrás de la cabeza van en 03_escenas/reel/construir_v001.py.
Uso: python3 montar_v001.py <trabajo> base a b → <trabajo>/base_aaaa.mp4 · ver f1 f2 … → <trabajo>/ver/*.jpg · cam a b → <trabajo>/cam/*.jpg (sin letras, para las siluetas)"""
import json, os, subprocess, sys, functools, pathlib, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1); P = pathlib.Path(__file__).resolve().parent; HA = P.parents[1]; J = json.load(open(P / "edl.json")); E = {s["seg"]: s for s in J["segmentos"]}; B = HA / "brutos/video-006"; W, H = 1080, 1920; T = pathlib.Path(sys.argv[1]); SW, SH = 1620, 2880; ES = SW / W
D3, ALF = T / "tresd", T / "alfa"; F9 = str(P / "02_recursos/tipografias/Poppins-900.ttf"); NOCHE, BLANCO, ORO = (18, 40, 76), (253, 252, 247), (242, 189, 60)
ac = lambda f, a, b: max(0., min(1., (f - a) / (b - a))); sale = lambda k, n=4: 1 - (1 - k) ** n; entra = lambda k, n=3: k ** n; io = lambda k, n=3: .5 * (2 * k) ** n if k < .5 else 1 - .5 * (2 - 2 * k) ** n; lerp = lambda a, b, k: a + (b - a) * k; blando = lambda k: k * k * (3 - 2 * k)
bgr = lambda c: np.float32(c[::-1])
# ------------------------------------------------------------ lectura
class Toma:
    def __init__(s, ruta, ini, w, h): s.w, s.h, s.n, s.M = w, h, max(0, ini), {}; s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{s.n / 29.97:.4f}", "-i", str(ruta), "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); s.u = s.n - 1
    def __call__(s, n):
        n = max(s.n, int(n))
        while s.u < n:
            b = s.p.stdout.read(s.w * s.h * 3)
            if len(b) < s.w * s.h * 3: return s.M[s.u]
            s.u += 1; s.M[s.u] = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3)
            for q in [q for q in s.M if q < s.u - 4]: del s.M[q]
        return s.M[max(n, min(s.M))]
A_ = {}
def toma(k, n):
    if k not in A_: A_[k] = Toma(B / f"T{k}V6.MP4", int(n) - 3, SW, SH) if k != "d" else Toma(HA / "TOMAS-APOYO/dron/dron-4_edificio-letrero_cerca.mp4", int(n) - 3, W, H)
    return A_[k](n)
@functools.lru_cache(6)
def alfa(k, n): n = max({1: 0, 2: 50, 3: 0, 4: 20}[k], min({1: 209, 2: 464, 3: 344, 4: 194}[k], n)); return cv2.imread(str(ALF / f"T{k}_{n:04d}.png"), 0)
def src(k, f): return int(round(f - E[k]["desfase"] if k != 1 or f <= 148 else 160 + (f - 148) * 49 / 32))
# ------------------------------------------------------------ cámara digital: (fotograma, zoom, centro x, centro y, curva)
Z = {1: [(0, 1.34, 560, 760, 0), (14, 1.0, 540, 960, "s"), (34, 1.02, 540, 950, "l"), (74, 1.07, 540, 910, "l"), (100, 1.24, 452, 775, "io"), (112, 1.26, 450, 768, "l"), (131, 1.0, 540, 960, "io"), (180, 1.05, 540, 930, "l")],
     2: [(180, 1.0, 540, 960, 0), (252, 1.10, 532, 900, "l"), (273, 1.25, 540, 1152, "io"), (300, 1.28, 540, 1170, "l"), (317, 1.70, 520, 868, "io"), (349.4, 1.80, 520, 846, "l"), (349.5, 1.24, 540, 1146, 0), (384, 1.27, 540, 1164, "l"), (399, 1.08, 540, 1031, "io"), (449.4, 1.13, 540, 1070, "l"), (449.5, 1.24, 540, 1146, 0), (500, 1.28, 540, 1170, "l"), (515, 1.08, 500, 1031, "io"), (585, 1.14, 606, 1078, "l"), (600, 1.14, 606, 1078, "l")],
     3: [(585, 1.30, 600, 790, 0), (640, 1.38, 598, 770, "l"), (641, 1.20, 590, 810, 0), (725, 1.20, 590, 810, 0), (800, 1.32, 590, 780, "l"), (801, 1.42, 596, 745, 0), (848, 1.42, 596, 745, 0), (906, 1.52, 596, 720, "l"), (915, 1.52, 596, 720, "l")],
     4: [(915, 1.42, 560, 880, 0), (985, 1.52, 562, 850, "l"), (1003, 1.36, 560, 905, "io"), (1044, 1.40, 560, 890, "l"), (1058, 1.50, 560, 868, "io"), (1078, 1.54, 558, 868, "l"), (1100, 1.54, 558, 868, "l")]}
CU = {"l": lambda k: k, "s": lambda k: sale(k, 4), "io": lambda k: io(k, 2.6), 0: lambda k: float(k >= 1)}
def cam(k, f):
    L = Z[k]; v = L[0][1:4] if f <= L[0][0] else L[-1][1:4]
    for a, b in zip(L, L[1:]):
        if a[0] < f <= b[0]: u = CU[b[4]](ac(f, a[0], b[0])); v = [lerp(p, q, u) for p, q in zip(a[1:4], b[1:4])]; break
    z, x, y = v; return z, min(max(x, 540 / z), W - 540 / z), min(max(y, 960 / z), H - 960 / z)
def MC(c): z, x, y = c; return np.float64([[z, 0, 540 - x * z], [0, z, 960 - y * z], [0, 0, 1]])      # toma (1080) → pantalla
def reencuadra(I, c, e=ES, interp=cv2.INTER_CUBIC):
    if e > 1 and c[0] < 1.4: I = cv2.GaussianBlur(I, (0, 0), .40 * (1.5 / c[0] - .85) + .05)
    M = MC(c) @ np.diag([1 / e, 1 / e, 1.]); M[:2, 2] += (M[0, 0] - 1) / 2; return cv2.warpAffine(I, M[:2], (W, H), flags=interp, borderMode=cv2.BORDER_REPLICATE)
def alfa_cam(k, f, c): return reencuadra(alfa(k, src(k, f)), c, 1, cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255
# ------------------------------------------------------------ desenfoques de movimiento
def radial(I, a, c=(540, 760)):
    if a < .004: return I
    n = int(min(41, 9 + a * 90)); S = np.zeros((H, W, 3), np.float32)
    for j in range(n): z = 1 + a * j / (n - 1); S += cv2.warpAffine(I, np.float32([[z, 0, c[0] * (1 - z)], [0, z, c[1] * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return (S / n).astype(np.uint8)
def barrido(I, dx=0., dy=0., bx=0, by=0):      # desplaza (borde en espejo) y desenfoca en la dirección del movimiento
    m = 700; X = cv2.copyMakeBorder(I, m if dy or by else 0, m if dy or by else 0, m if dx or bx else 0, m if dx or bx else 0, cv2.BORDER_REFLECT_101); ox, oy = (m if dx or bx else 0), (m if dy or by else 0)
    X = cv2.warpAffine(X, np.float32([[1, 0, dx], [0, 1, dy]]), (X.shape[1], X.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101); bx, by = int(abs(bx)) | 1, int(abs(by)) | 1
    if bx > 2 or by > 2: X = cv2.blur(cv2.blur(X, (bx, by)), (max(1, bx // 3) | 1, max(1, by // 3) | 1))
    return X[oy:oy + H, ox:ox + W]
def mezcla(F, C, a): return F * (1 - a) + C * a
# ------------------------------------------------------------ letras sueltas (alfa por letra, en una mesa común)
def letras(s, px, tr=-.035, fu=F9, m=40):
    ft = ImageFont.truetype(fu, px); x = m; R = []; L = []
    for i, c in enumerate(s):
        L.append((c, x)); x += ft.getlength(s[i:i + 2]) - (ft.getlength(s[i + 1]) if i + 1 < len(s) else 0) + tr * px
    w = int(x + m); h = int(px * 1.25) + 2 * m
    for c, x0 in L: I = Image.new("L", (w, h), 0); ImageDraw.Draw(I).text((x0, m), c, font=ft, fill=255); R.append(np.asarray(I, np.float32) / 255)
    q = np.where(sum(R).max(0) > .5)[0]; v = np.where(sum(R).max(1) > .5)[0]; a, b, c, d = q[0], q[-1] + 1, v[0], v[-1] + 1; mm = 46; R = [np.pad(r, ((mm, mm), (mm, mm)))[c:d + 2 * mm, a:b + 2 * mm] for r in R]; return R, (b - a, d - c, mm)
def desliza(A, dx, dy, e=1.):
    if abs(dx) < .01 and abs(dy) < .01 and e == 1: return A
    h, w = A.shape[:2]; return cv2.warpAffine(A, np.float32([[e, 0, dx + w / 2 * (1 - e)], [0, e, dy + h / 2 * (1 - e)]]), (w, h), flags=cv2.INTER_LINEAR)
def rotulo(A, cara, canto, g=11, luz=None):      # letra corpórea: cara lisa y canto hacia abajo a la derecha → RGBA premultiplicado (color, alfa)
    cu = np.zeros_like(A)
    for j in range(1, g + 1): cu = np.maximum(cu, desliza(A, j * .8, j))
    a = np.maximum(cu, A)[..., None]; col = bgr(canto) * (cu[..., None] * (1 - A[..., None])) + bgr(cara) * A[..., None]; return col, a[..., 0]
def lamina(F, C, a, M, op=1., mascara=None, ex=None):      # pega una lámina (color premultiplicado, alfa) con la homografía M (lámina → pantalla)
    Q = cv2.warpPerspective(np.dstack([C, a * 255]).astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR); al = Q[..., 3:] / 255 * op; c = Q[..., :3] * op
    if mascara is not None: al, c = al * mascara, c * mascara
    return F * (1 - al) + c
# ------------------------------------------------------------ T1: fachada y cielo
H1 = np.load(P / "02_recursos/seguimiento_fachada_T1.npy"); PH = cv2.getPerspectiveTransform(np.float32([[0, 0], [1, 0], [1, 1], [0, 1]]), np.float32([[216, 148], [552, 92], [550, 296], [212, 322]])).astype(np.float64)      # plano del letrero real en el fotograma de referencia (120)
H1 = H1.copy()
for q in range(202, 210): H1[q] = H1[201] + (H1[206] - H1[201]) * (q - 201) / 5 if q != 206 else H1[206]
@functools.lru_cache(8)
def let(s, px, tr=-.035): return letras(s, px, tr)
def fachada(F, f, C, al):
    M1 = MC(C) @ H1[src(1, f)]
    for s, t0, x0, x1, v0 in (("CACHIMBO", 37, -.32, 1.60, .0), ("UNSAAC?", 54, -.32, 1.60, .50)):
        if not t0 - 3 <= f < 100: continue
        R, (w, h, m) = let(s, 230); e = (x1 - x0) / w; Mt = M1 @ PH @ np.float64([[e, 0, x0 - m * e], [0, e * 1.32, v0 - m * e * 1.32], [0, 0, 1]]); N = len(R); col, a, so = 0, 0, 0
        for i, L in enumerate(R):
            u = ac(f, t0 - 3 + i * 1.1, t0 + 5 + i * 1.1); q = ac(f, 90 + i * .5, 96 + i * .5); o = sale(u, 2) * (1 - q)
            if o <= 0: continue
            X = desliza(L, 0, 46 * entra(q, 2) - 70 * (1 - sale(u, 3)), 1); X = cv2.blur(X, (1, 1 + 2 * int(12 * (1 - sale(u, 2)) + 10 * q))); c_, a_ = rotulo(X, BLANCO, (22, 52, 104), 15); col = c_ * o + col * (1 - a_[..., None] * o); a = a_ * o + a * (1 - a_ * o); so = np.maximum(so, X * o)
        if np.isscalar(a): continue
        s_ = cv2.GaussianBlur(desliza(so, 20, 30), (0, 0), 9); F = lamina(F, np.zeros((*s_.shape, 3), np.float32), s_ * .42, Mt, 1, 1 - al); F = lamina(F, col, a, Mt, 1, 1 - al)
    # «academia»: un trazo dorado recorre el marco del letrero real
    u, q = io(ac(f, 98, 112), 2), ac(f, 118, 126)
    if u > 0 and q < 1:
        g = .035; Q = np.float32([[-g, -g], [1 + g, -g], [1 + g, 1 + g], [-g, 1 + g], [-g, -g]]); L = np.r_[0, 1, 2, 3, 4] / 4; pts = [cv2.perspectiveTransform(np.float64([[lerp(Q[int(min(3, t * 4))], Q[int(min(3, t * 4)) + 1], t * 4 - int(min(3, t * 4)))]]), M1 @ PH)[0, 0] for t in np.linspace(0, u, 90)]; K = np.zeros((H, W), np.uint8)
        cv2.polylines(K, [np.int32(np.float32(pts) * 16)], False, 255, 9, cv2.LINE_AA, 4); k = K.astype(np.float32)[..., None] / 255; hz = cv2.GaussianBlur(k, (0, 0), 14)[..., None]; F = mezcla(F, bgr((255, 214, 90)), np.clip(hz * .9, 0, 1) * (1 - q) * (1 - al)); F = mezcla(F, bgr(ORO), k * (1 - q) * (1 - al))
    return F
TEJ = cv2.perspectiveTransform(np.float64([[[-900, -900], [2200, -900], [2200, 548 - .1835 * 2060], [118, 552], [118, 2400], [-900, 2400]]]), np.linalg.inv(H1[170]))[0]      # cielo: por encima del tejado
def cielo(F, f, C, al):
    if f < 124: return F
    M1 = MC(C) @ H1[src(1, f)]; K = np.zeros((H, W), np.uint8); cv2.fillPoly(K, [np.int32(np.clip(cv2.perspectiveTransform(TEJ[None], M1)[0], -9000, 9000) * 16)], 255, cv2.LINE_AA, 4); K = cv2.GaussianBlur(K, (0, 0), .8).astype(np.float32)[..., None] / 255 * (1 - al)
    a_ = np.arctan(-.1835) * .82; e = 850 / let("EXCLUSIVA", 240)[1][0]; R, (w, h, m) = let("EXCLUSIVA", 240); co, si = np.cos(a_), np.sin(a_); col, a = 0, 0
    for i, L in enumerate(R):
        u = ac(f, 126 + i * .9, 144 + i * .9)
        if u <= 0: continue
        X = desliza(L, 0, (h + 60) * (1 - sale(u, 3.2))); c_, q_ = rotulo(X, NOCHE, (74, 108, 168), 9); col = c_ + col * (1 - q_[..., None]); a = q_ + a * (1 - q_)
    if np.isscalar(a): return F
    # base de la palabra: 30 px por encima del tejado, medidos en la referencia
    b = cv2.perspectiveTransform(np.float64([[[140, 548]]]), np.linalg.inv(H1[170]))[0, 0]; ox, oy = b[0] - 92, b[1] - 2 - (h * 1.12 * e) - 22; Mt = M1 @ np.float64([[co, -si, ox], [si, co, oy], [0, 0, 1]]) @ np.float64([[e, 0, -m * e], [0, e * 1.12, -m * e * 1.12], [0, 0, 1]]); F = lamina(F, col, a, Mt, 1, K)
    u = ac(f, 131, 139)      # etiqueta «más», como en el vídeo 5
    if u > 0:
        X, am = chapa("más"); s = .52 * (1.25 - .25 * sale(u, 3)); hh, ww = am.shape; Mc = Mt @ np.float64([[1, 0, m + 6], [0, 1, m - hh * .5 - 34], [0, 0, 1]]) @ np.float64([[s / 1, 0, 0], [0, s, -hh * (s - .52)], [0, 0, 1]]); F = lamina(F, X, am, Mc, sale(u, 2), K)
    return F
@functools.lru_cache(4)
def chapa(s):
    ft = ImageFont.truetype(F9, 190); w = int(ft.getlength(s)) + 130; h = 250; e = 2; I = Image.new("L", (w * e, h * e), 0); ImageDraw.Draw(I).rounded_rectangle((8, 8, w * e - 8, h * e - 8), 62 * e, fill=255); a = np.asarray(I.resize((w, h), Image.LANCZOS), np.float32) / 255; I = Image.new("L", (w, h), 0); ImageDraw.Draw(I).text((65, -26), s, font=ft, fill=255); t = np.asarray(I, np.float32)[..., None] / 255
    return (bgr((249, 209, 78)) * (1 - t) + bgr((18, 18, 20)) * t) * a[..., None], a
# ------------------------------------------------------------ T2: pintura en el suelo y letras de plaza
H2 = np.load(P / "02_recursos/seguimiento_suelo_T2.npy"); FO, HO, HC = 1600., 890., 1.12
def suelo(n, n0): M = np.linalg.inv(H2[min(max(n - 40, 0), len(H2) - 1)]) @ H2[n0 - 40]; return M / M[2, 2]
GR = np.float64([[FO, 540, 0], [0, HO, HC * FO], [0, 1, 0]])      # (X, Z) en metros → fotograma de referencia
_r = np.random.default_rng(6); RU = cv2.GaussianBlur(_r.random((700, 1500)).astype(np.float32), (0, 0), 1.3); RU = (RU - RU.mean()) / RU.std(); RG = cv2.resize(cv2.GaussianBlur(_r.random((90, 190)).astype(np.float32), (0, 0), 2.2), (1500, 700), interpolation=cv2.INTER_CUBIC); RG = (RG - RG.mean()) / RG.std()
@functools.lru_cache(8)
def pintada(s, an): R, (w, h, m) = letras(s, 300, -.02); A = np.clip(sum(R), 0, 1)[m:-m, m:-m]; A = cv2.resize(A, (1400, 600), interpolation=cv2.INTER_AREA); d = np.clip((RU[:600, :1400] * .55 + RG[:600, :1400] * .8 + 2.05) * 1.5, 0, 1); A = A * (.12 + .88 * d); return np.pad(A, 6)
# palabra, fotograma en que se dice, dura, X izquierda, X derecha, Z cerca, Z lejos, color
PIN = [("ORDINARIO", 276, 16, -.54, .50, 2.02, 2.68, BLANCO, 270, 350), ("PRIMERA", 357, 12, -.55, .49, 2.34, 2.82, BLANCO, 350, 404), ("OPCIÓN", 368, 10, -.47, .41, 1.92, 2.26, (255, 209, 92), 350, 404), ("REFORZAMIENTO", 459, 17, -.58, .52, 2.34, 2.84, BLANCO, 450, 518), ("ESCOLAR", 478, 11, -.47, .41, 1.92, 2.26, (255, 209, 92), 450, 518)]
def firme(I):      # 1 = suelo libre; 0 = maceteros azules y su borde amarillo
    h, s, v = cv2.split(cv2.cvtColor(I, cv2.COLOR_BGR2HSV)); m = ((h > 95) & (h < 140) & (s > 70)) | ((h > 18) & (h < 36) & (s > 120) & (v > 150)); m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9))); n, L, st, _ = cv2.connectedComponentsWithStats(m); g = np.zeros_like(m)
    for i in range(1, n): g[L == i] = st[i, 4] > 3500
    return 1 - cv2.GaussianBlur(cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((25, 25))).astype(np.float32), (0, 0), 1.5)[..., None]
def plaza(F, f, C, al):
    n = src(2, f); V = [p for p in PIN if p[8] <= f < p[9] and f >= p[1] - 4]; Q = [q for q in LET if q[6] <= f < q[7] and f >= q[1] - 7]
    if not V and not Q: return F
    I = F.astype(np.uint8); lib = firme(I); lum = cv2.cvtColor(I, cv2.COLOR_BGR2GRAY).astype(np.float32)[..., None]; so = np.clip((lum / 168) ** .62, .25, 1.12)
    for s, t0, d, xa, xb, za, zb, co, i_, f_ in V:
        A = pintada(s, 0); h, w = A.shape; u = ac(f, t0 - 4, t0 - 4 + d); x = np.linspace(0, 1, w)[None]; A = A * np.clip((u * 1.22 - x + RG[:h, :w] * .025) / .10, 0, 1); G = MC(C) @ suelo(n, t0 - 4 - 125) @ GR @ np.float64([[(xb - xa) / w, 0, xa], [0, -(zb - za) / h, zb], [0, 0, 1]])
        a = cv2.warpPerspective(A.astype(np.float32), G, (W, H), flags=cv2.INTER_AREA)[..., None] * (1 - al) * lib * .93 * (1 - ac(f, f_ - 12, f_ - 2)); F = mezcla(F, np.clip(bgr(co) * so, 0, 255), a)
    for det in (1, 0):      # primero las que van detrás de ella; luego las de delante
        for s, t0, x0, y0, n0, det_, i_, f_, h_, dx_ in Q:
            if det_ != det: continue
            M = suelo(n, n0); b = cv2.perspectiveTransform(np.float64([[[x0 + dx_, y0]]]), M)[0, 0]; hz = cv2.perspectiveTransform(np.float64([[[x0, HO + 60]]]), M)[0, 0]; e = (b[1] - hz[1]) / (y0 - HO - 60) * h_; L, SO = pieza(s); k = f - t0
            al_ = 520 * (1 - ac(f, t0 - 6, t0) ** 2) if k < 0 else 26 * np.exp(-k * .55) * abs(np.sin(k * .9)); by = int(520 * (2 * ac(f, t0 - 6, t0) / 6) * .5) if k < 0 else 0; op = ac(f, t0 - 7, t0 - 4); mk = np.where(gx[..., None] > 700, lib, 1.) * ((1 - al) if det else 1.)
            Mt = MC(C) @ np.float64([[e, 0, b[0] - e * x0], [0, e, b[1] - e * y0], [0, 0, 1]]); Ms = Mt @ np.float64([[1, 0, al_ * .34], [0, 1, -al_ * .10], [0, 0, 1]]); F = lamina(F, SO[..., :3], SO[..., 3], Ms, op * (1 - .75 * min(1, al_ / 520)), mk)
            X = L if by < 3 else cv2.blur(L, (1, by | 1)); F = lamina(F, X[..., :3], X[..., 3], Mt @ np.float64([[1, 0, 0], [0, 1, -al_], [0, 0, 1]]), op, mk)
    return F
@functools.lru_cache(8)
def pieza(s): return tuple((lambda a: np.dstack([a[..., :3] * (a[..., 3:] / 255), a[..., 3] / 255]).astype(np.float32))(cv2.imread(str(D3 / f"{s}{q}.png"), -1).astype(np.float32)) for q in ("", "_sombra"))
# letra, fotograma en que cae, base (x, y) en la referencia, fotograma de la toma de referencia, detrás de ella, desde, hasta, escala, corrimiento en x
LET = [("n4", 401, 222, 1470, 276, 1, 392, 450, .85, 40), ("n5", 414, 838, 1470, 276, 1, 392, 450, .85, -8), ("n1", 518, 178, 1632, 393, 0, 505, 600, .82, 2), ("n2", 533, 512, 1632, 393, 0, 505, 600, .82, -52), ("n3", 551, 874, 1632, 393, 0, 505, 600, .82, -106)]
def golpe(f): return sum(5.5 * np.exp(-(f - t) * .6) * np.sin((f - t) * 2.2) for _, t, *_ in LET if 0 <= f - t < 9)
# ------------------------------------------------------------ carpetas: 35 → 15
@functools.lru_cache(60)
def sp(i):
    a = cv2.imread(str(D3 / f"c{i:02d}.png"), -1).astype(np.float32); y, x = np.where(a[..., 3] > 2); q = (max(0, y.min() - 2), y.max() + 3, max(0, x.min() - 2), x.max() + 3); a = a[q[0]:q[1], q[2]:q[3]].copy(); h, w = a.shape[:2]; rx = lambda n, i, d: np.clip(np.minimum((np.arange(n) - 2) / i, (n - 3 - np.arange(n)) / d), 0, 1); m = blando(rx(w, 12, 44))[None] * blando(rx(h, 8, 26))[:, None]; so = np.clip((70 - a[..., :3].max(2)) / 40, 0, 1) * (a[..., 3] < 235); a[..., 3] *= 1 - so * (1 - m); return np.dstack([a[..., :3] * (a[..., 3:] / 255), a[..., 3] / 255]), q[2], q[0]
@functools.lru_cache(1)
def fondo():      # azul marino de la casa con un foco suave sobre las carpetas y grano fino (sin bandas)
    d = np.exp(-(((gx - 540) / 620) ** 2 + ((gy - 1130) / 760) ** 2))[..., None]; e = np.exp(-(((gx - 540) / 700) ** 2 + ((gy - 420) / 420) ** 2))[..., None]; F = bgr((12, 27, 58)) + (bgr((40, 88, 166)) - bgr((12, 27, 58))) * (.92 * d + .30 * e).clip(0, 1); return (F + np.random.default_rng(4).normal(0, 1.1, (H, W, 1))).clip(0, 255).astype(np.float32)
@functools.lru_cache(30)
def cifra(i): a = cv2.imread(str(D3 / f"cifra_{i:02d}.png"), -1).astype(np.float32); return np.dstack([a[..., :3] * (a[..., 3:] / 255), a[..., 3] / 255])
AU = json.load(open(D3 / "aula.json")) if (D3 / "aula.json").exists() else None
QUEDAN = {1: 0, 2: 1, 3: 2, 11: 3, 12: 4, 13: 5, 16: 6, 17: 7, 18: 8, 26: 9, 27: 10, 28: 11, 31: 12, 32: 13, 33: 14}      # carpeta de las 35 → sitio entre las 15
def pega(F, S, x, y, e, op=1.):
    h, w = S.shape[:2]; F0 = F
    if e != 1: S = cv2.resize(S, (max(1, int(w * e)), max(1, int(h * e))), interpolation=cv2.INTER_AREA if e < 1 else cv2.INTER_LINEAR)
    h, w = S.shape[:2]; fx, fy = x - np.floor(x), y - np.floor(y); S = cv2.warpAffine(S, np.float32([[1, 0, fx], [0, 1, fy]]), (w + 1, h + 1)); x, y = int(np.floor(x)), int(np.floor(y)); a, b, c, d = max(0, x), min(W, x + w + 1), max(0, y), min(H, y + h + 1)
    if a < b and c < d: q = S[c - y:d - y, a - x:b - x]; F[c:d, a:b] = F[c:d, a:b] * (1 - q[..., 3:] * op) + q[..., :3] * op
    return F
def aula(f):
    F = fondo().copy(); cam_ = 1 + .035 * ac(f, 676, 735) if f < 760 else 1.035 + .035 * ac(f, 790, 860); q = io(ac(f, 814, 838), 2.6) if f > 760 else 0
    G = []
    for i in range(35):
        fi, c = divmod(i, 5); t0 = 682 + fi * 2.6 + abs(c - 2) * 1.6; u = ac(f, t0, t0 + 11) if f < 760 else 1; S, x, y = sp(i); xb, yb, eb = AU[i]
        if i in QUEDAN and q > 0: j = 35 + QUEDAN[i]; xd, yd, ed = AU[j]; S2, x2, y2 = sp(j); k = q; px, py, pe = lerp(xb, xd, k), lerp(yb, yd, k), lerp(eb, ed, k); G.append((py, S2, px + (x2 - xd) * pe / ed, py + (y2 - yd) * pe / ed, pe / ed, 1.)) if k > .5 else G.append((py, S, px + (x - xb) * pe / eb, py + (y - yb) * pe / eb, pe / eb, 1.)); continue
        s = ac(f, 812 + (fi * 1.1 + abs(c - 2) * 1.4), 822 + (fi * 1.1 + abs(c - 2) * 1.4)) if f > 760 else 0; k = sale(u, 3); G.append((yb, S, x, y - 120 * (1 - k) + 50 * entra(s, 2), 1., sale(u, 2) * (1 - s)))
    for _, S, x, y, e, op in sorted(G, key=lambda g: g[0]):
        if op > .003: F = pega(F, S, x, y, e, op)
    # cifra
    i = int(round(np.clip((f - 813) , 0, 23))) if f > 760 else 0; u = ac(f, 677, 690) if f < 760 else 1; k = sale(u, 3.4); C = cifra(i); op = sale(ac(f, 677, 684), 2) if f < 760 else 1; e = .98 * (1 + .22 * (1 - k)) * (1 + .03 * np.sin(np.pi * ac(f, 813, 837))); su = 1000 * entra(ac(f, 726, 735) if f < 760 else ac(f, 846, 855), 2); M = np.float64([[e, 0, 540 - 540 * e], [0, e, 455 - su - 960 * e], [0, 0, 1]])      # al irse, la cifra sale por arriba: no cruza la cara
    s = cv2.GaussianBlur(C[..., 3], (0, 0), 26); F = lamina(F, np.zeros_like(C[..., :3]), s * .55, np.float64([[1, 0, 0], [0, 1, 34], [0, 0, 1]]) @ M, op); F = lamina(F, C[..., :3], C[..., 3], M, op); return np.clip(cv2.warpAffine(F, np.float32([[cam_, 0, 540 * (1 - cam_)], [0, cam_, 700 * (1 - cam_)]]), (W, H), flags=cv2.INTER_LINEAR), 0, 255).astype(np.uint8)
# ------------------------------------------------------------ dron y cierre
def dron(f): k = ac(f, 626, 690); return reencuadra(toma("d", 6 + (f - 626) * .9), (1.04 + .16 * k, 540 - 20 * k, 960 + 10 * k), 1)
@functools.lru_cache(1)
def cie(): return cv2.imread(str(HA / "MARCA/cierre" / os.environ.get("CIERRE", "cierre-high-academy.png")))      # v002: CIERRE=cierre-high-academy_modalidades.png
def cierre(e, x, y):      # imagen oficial a escala e; el centro de su logo (541, 540) queda en (x, y)
    I = cie(); r = I.shape[1] / W; I = cv2.GaussianBlur(I, (0, 0), .45 * r / e) if r / e > 1.15 else I; M = np.float64([[e / r, 0, x - 541 * e], [0, e / r, y - 540 * e]]); return cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
LOGO = (517, 981, 216)      # logo del polo en T4, fotograma 187 (centro y ancho, en la toma a 1080)
def fin(f):
    L = lambda g: np.exp(np.interp(g, [1076, 1092, 1110], [np.log(LOGO[2] * cam(4, 1076)[0]), np.log(980.), np.log(270.)])); s = lambda g: 1076 + 34 * io(ac(g, 1076, 1110), 1.7); an = L(s(f)); v = np.log(L(s(f + .5)) / L(s(f - .5))); q = blando(ac(f, 1089, 1095)); u = blando(ac(f, 1076, 1091)); c0 = cam(4, 1076); x0, y0 = (LOGO[0] - c0[1]) * c0[0] + 540, (LOGO[1] - c0[2]) * c0[0] + 960; x, y = lerp(x0, 541, u), lerp(lerp(y0, 900, u), 540, blando(ac(f, 1092, 1110)))
    F = None
    if q < 1: z = an / LOGO[2]; n = min(191, f - 889); I = toma(4, n); r = np.radians(-7.5 * u); c_, s_ = z * np.cos(r), z * np.sin(r); ly = LOGO[1] + 3.1 * (n - 187); M = np.float64([[c_ / ES, -s_ / ES, x - LOGO[0] * c_ + ly * s_], [s_ / ES, c_ / ES, y - LOGO[0] * s_ - ly * c_]]); F = cv2.warpAffine(I, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    if q > 0: G = cierre(an / 270, x, y); F = G if F is None else cv2.addWeighted(F, 1 - q, G, q, 0)
    return radial(F, min(.22, abs(v) * .8), (x, y)) if abs(v) > .02 else F
# ------------------------------------------------------------ montaje
def placa(k, f, limpio=False):
    c = cam(k, f)
    if k == 2 and not limpio: g = golpe(f); c = (c[0], c[1], c[2] + g / c[0])
    F = reencuadra(toma(k, src(k, f)), c)
    if limpio or k > 2: return F
    al = alfa_cam(k, f, c); G = F.astype(np.float32); G = cielo(fachada(G, f, c, al), f, c, al) if k == 1 else plaza(G, f, c, al); return np.clip(G, 0, 255).astype(np.uint8)
def cuadro(f, li=False):
    p = lambda k, g=f: placa(k, g, li)
    if f < 180:
        b = 150 * entra(ac(f, 172, 180), 1.6); return barrido(p(1), 0, 0, b) if b > 2 else p(1)
    if f < 192: k = 1 - sale(ac(f, 179, 191), 3); d = lambda g: -620 * (1 - sale(ac(g, 179, 191), 3)); return barrido(p(2), d(f), 0, abs(d(f + .5) - d(f - .5)) * 1.1)
    if 344 <= f < 350 or 444 <= f < 450: a = 344 if f < 350 else 444; k = entra(ac(f, a, a + 6), 2); return barrido(p(2), 0, -260 * k, 0, 120 * k)
    if 350 <= f < 359 or 450 <= f < 459: a = 349 if f < 400 else 449; d = lambda g: 420 * (1 - sale(ac(g, a, a + 9), 3)); return barrido(p(2), 0, d(f), 0, abs(d(f + .5) - d(f - .5)) * 1.1)
    if f < 575: return p(2)
    if f < 598:      # se entra en el verde del árbol y se sale por el verde del sauce
        def A():      # la placa ya lleva las letras: se amplía entera para que entren en el zoom
            k = entra(ac(f, 574, 586), 2.2); c = cam(2, f); r = 1 + 3.0 * k; u = blando(min(1, k * 2.4)); z = c[0] * r; x, y = lerp(c[1], 868, u), lerp(c[2], 610, u)
            I = placa(2, f, li); return radial(cv2.warpAffine(I, np.float32([[r, 0, 540 - 540 * r + (c[1] - x) * z], [0, r, 960 - 960 * r + (c[2] - y) * z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), .30 * k, (540, 900))
        def B_(): k = 1 - sale(ac(f, 582, 598), 3); c = cam(3, max(585, f)); return radial(reencuadra(toma(3, max(12, src(3, f))), (c[0] * (1 + 2.6 * k), lerp(c[1], 430, k ** .5), lerp(c[2], 200, k ** .5))), .30 * k, (540, 900))
        q = blando(ac(f, 581, 587)); return A() if q <= 0 else B_() if q >= 1 else cv2.addWeighted(A(), 1 - q, B_(), q, 0)
    if f < 624: return p(3)
    if f < 641:      # la cámara sube: del sauce al dron
        g = lambda t: io(ac(t, 624, 640), 2.8); s, v = g(f), (g(f + .5) - g(f - .5)) * H; A, D = p(3), dron(f); so = 300; r = np.linspace(0, 1, so)[:, None, None]; X = np.concatenate([D[:H - so], (D[H - so:] * (1 - r) + A[:so] * r).astype(np.uint8), A[so:]]); y = (1 - s) * (X.shape[0] - H); X = cv2.copyMakeBorder(X, 260, 260, 0, 0, cv2.BORDER_REFLECT_101); X = cv2.warpAffine(X, np.float32([[1, 0, 0], [0, 1, -y]]), (W, X.shape[0])); b = int(v * .8) | 1
        return (cv2.blur(cv2.blur(X, (1, b)), (1, max(1, b // 3) | 1)) if b > 2 else X)[260:260 + H]
    if f < 666: return dron(f)
    if f < 690:      # por el logo del letrero se entra en el salón de carpetas
        k = entra(ac(f, 666, 679), 2.4); j = 1 - sale(ac(f, 675, 689), 3); q = blando(ac(f, 673, 679)); X = Y = None
        if q < 1: z = 1 + 5 * k; X = radial(cv2.warpAffine(dron(f), np.float32([[z, 0, 540 - VEN[0] * z + (VEN[0] - 540) * (1 - blando(k ** .5))], [0, z, 960 - VEN[1] * z + (VEN[1] - 960) * (1 - blando(k ** .5))]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101), .32 * k, (540, 960))
        if q > 0: z = 1 + .35 * j; Y = aula(f); Y = radial(cv2.warpAffine(Y, np.float32([[z, 0, 540 * (1 - z)], [0, z, 960 * (1 - z)]]), (W, H)), .25 * j, (540, 960)) if j > .01 else Y
        return X if Y is None else Y if X is None else cv2.addWeighted(X, 1 - q, Y, q, 0)
    if f < 727: return aula(f)
    if f < 745:      # la toma siguiente se descubre con un borde ancho (como en el vídeo 5) mientras el salón se desenfoca
        k = ac(f, 727, 744); a = (gx * .80 + gy * .20) / (W * .80 + H * .20); m = np.clip((blando(k) * 1.42 - a) / .42, 0, 1); m = (m * m * (3 - 2 * m))[..., None]; X = cv2.GaussianBlur(aula(f), (0, 0), .1 + 30 * entra(min(1, k * 1.5), 2)); return (X * (1 - m) + p(3) * m).astype(np.uint8)
    if f < 789: return p(3)
    if f < 806:      # la cámara baja: del banco a las carpetas
        g = lambda t: io(ac(t, 789, 805), 2.8); s, v = g(f), (g(f + .5) - g(f - .5)) * H; A, D = p(3), aula(f); so = 300; r = np.linspace(0, 1, so)[:, None, None]; X = np.concatenate([A[:H - so], (A[H - so:] * (1 - r) + D[:so] * r).astype(np.uint8), D[so:]]); y = s * (X.shape[0] - H); X = cv2.copyMakeBorder(X, 260, 260, 0, 0, cv2.BORDER_REFLECT_101); X = cv2.warpAffine(X, np.float32([[1, 0, 0], [0, 1, -y]]), (W, X.shape[0])); b = int(v * .8) | 1
        return (cv2.blur(cv2.blur(X, (1, b)), (1, max(1, b // 3) | 1)) if b > 2 else X)[260:260 + H]
    if f < 849: return aula(f)
    if f < 862: q = blando(ac(f, 849, 861)); X, Y = aula(f), p(3); X = cv2.GaussianBlur(X, (0, 0), .1 + 80 * min(1, q * 1.3) ** 1.2); Y = cv2.GaussianBlur(Y, (0, 0), .1 + 26 * (1 - q) ** 1.5); return cv2.addWeighted(X, 1 - q, Y, q, 0)
    if f < 915: b = 170 * entra(ac(f, 905, 914), 1.5); return barrido(p(3), 0, 0, b) if b > 2 else p(3)
    if f < 927: d = lambda g: 640 * (1 - sale(ac(g, 914, 926), 3)); return barrido(p(4), d(f), 0, abs(d(f + .5) - d(f - .5)) * 1.1)
    if f < 1076: return p(4)
    if f < 1110: return fin(f)
    k = ac(f, 1110, J["total"]); return cierre(1 + .012 * k, 541, 540)
VEN = (560, 1010); gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
if __name__ == "__main__":
    que = sys.argv[2]
    if que == "ver":
        (T / "ver").mkdir(exist_ok=True)
        for f in map(int, sys.argv[3:]): cv2.imwrite(str(T / f"ver/{f:04d}.jpg"), cv2.resize(cuadro(f), (540, 960), interpolation=cv2.INTER_AREA), [1, 92]); [A_.pop(q).p.kill() for q in list(A_)]
    elif que == "cam":
        (T / "cam").mkdir(exist_ok=True); a, b = int(sys.argv[3]), int(sys.argv[4])
        for f in range(a, b): cv2.imwrite(str(T / f"cam/{f:04d}.jpg"), cuadro(f, True), [1, 97])
    else:
        a, b = int(sys.argv[3]), int(sys.argv[4]); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "medium", "-crf", "11", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-g", "30", "-threads", "2", str(T / f"base_{a:04d}.mp4")], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(cuadro(f).tobytes())
        p.stdin.close(); assert p.wait() == 0
    print("ok", *sys.argv[2:5])
