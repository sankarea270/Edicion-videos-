"""Recursos gráficos del vídeo 6 v001, hechos con material real: la misma casa de habita.pe (foto de día, foto al atardecer y su ficha en la web) viaja del periódico a la plataforma.
Uso (desde video-006_material-v6): python3 02_recursos/preparar_v001.py → 03_escenas/reel/assets/img/*.jpg|png"""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
I = "02_recursos/imagenes/"; O = "03_escenas/reel/assets/img/"; R = np.random.default_rng(6); J = [1, 93]; lee = lambda n: cv2.imread(I + n)
def cubre(i, w, h, cx=.5, cy=.5): s = max(w / i.shape[1], h / i.shape[0]); j = cv2.resize(i, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4); y, x = int((j.shape[0] - h) * cy), int((j.shape[1] - w) * cx); return j[y:y + h, x:x + w]
def nit(i, s=1.2, a=.6): return np.clip(i.astype(np.float32) * (1 + a) - cv2.GaussianBlur(i, (0, 0), s).astype(np.float32) * a, 0, 255).astype(np.uint8)
dia, noc = lee("1574358954.jpg"), lee("noche_al.png"); FIC = nit(cv2.resize(dia[:, 288:912], (1170, 1500), interpolation=cv2.INTER_LANCZOS4), 1.5, .4);      # FIC: el mismo recorte que muestra la ficha en el móvil, sin sus botones
dia, noc = dia[24:774, 44:1200], noc[24:774, 44:1200]      # mismo encuadre, 1156×750
for n, i in (("casa_dia", dia), ("casa_noche", noc)): cv2.imwrite(O + n + ".jpg", nit(cv2.resize(i, (1620, 1051), interpolation=cv2.INTER_LANCZOS4), 1.5, .5), J)
web = lee("web/movil_habita-pe.jpg"); cv2.imwrite(O + "web_movil.jpg", web[:4720], J); cv2.imwrite(O + "casa_ficha.jpg", FIC, J); cv2.imwrite(O + "web_escritorio.jpg", cv2.resize(lee("web/escritorio_habita-pe.jpg"), (1920, 1240), interpolation=cv2.INTER_AREA), J)
for n, k in (("casas", None), ("terrenos", "ollanta_lote.jpg"), ("departamentos", "dormitorio.jpg")): cv2.imwrite(O + n + ".jpg", nit(cubre(cubre(dia, 1156, 750) if k is None else lee(k), 820, 535), 1.1, .35), J)
cv2.imwrite(O + "lote2.jpg", nit(cubre(lee("chinchero.jpg"), 820, 535), 1.1, .35), J); cv2.imwrite(O + "terraza.jpg", nit(cubre(lee("terraza.jpg"), 820, 535), 1.1, .35), J); cv2.imwrite(O + "valle.jpg", nit(cubre(lee("taray-cusco-information-1536x750-1.jpg"), 1300, 750, .75), 1.2, .3), J)
# ---- portón: la textura real del portón de la casa, enderezada y repetida hasta llenar la pantalla
e = lee("web/escritorio_habita-pe.jpg"); q = np.float32([[207, 288], [664, 226], [706, 712], [221, 722]]) / .8 + np.float32([1250, 950]); mh = 243; P = cv2.warpPerspective(e, cv2.getPerspectiveTransform(q, np.float32([[0, 0], [1080, 0], [1080, 4 * mh], [0, 4 * mh]])), (1080, 4 * mh), flags=cv2.INTER_LANCZOS4)
P = nit(P, 2, .8).astype(np.float32); P /= cv2.GaussianBlur(P.mean(2), (0, 0), 160)[..., None] / P.mean(); P = np.vstack([P, P])[:1920]; yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32); P *= (1.12 - .42 * (((xx - 540) / 760) ** 2 + ((yy - 900) / 1250) ** 2))[..., None]; cv2.imwrite(O + "porton.jpg", np.clip(P, 0, 255).astype(np.uint8), J)
# ---- periódico: anuncios en columnas (el texto menudo es la propia frase del guion) y la casa real impresa en trama
def trama(i, p=5.2, ang=.52):
    g = cv2.createCLAHE(2.2, (6, 6)).apply(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY)).astype(np.float32) / 255; h, w = g.shape; y, x = np.mgrid[0:h, 0:w].astype(np.float32); u, v = x * np.cos(ang) + y * np.sin(ang), -x * np.sin(ang) + y * np.cos(ang); t = .5 + .25 * (np.cos(2 * np.pi * u / p) + np.cos(2 * np.pi * v / p)); g = np.clip((g - .04) * 1.12, 0, 1); return np.clip((g - t) * 3.6 + .5, 0, 1) * .75 + g * .25
LF = lambda s, b="Regular": ImageFont.truetype(f"/usr/share/fonts/truetype/liberation/LiberationSerif-{b}.ttf", s)
PW, PH = 2480, 3280; im = Image.new("L", (PW, PH), 255); d = ImageDraw.Draw(im); FR = "todavía buscas propiedades o intentas vender la tuya de manera tradicional ".split(); CX, CY, CW, CH = 640, 860, 1200, 1500      # el anuncio de la casa
def columna(x, y, w, h, s=25):
    f = LF(s); k = int(R.integers(0, len(FR))); yy = y
    while yy < y + h - s:
        if R.random() < .11: yy += s * .5; d.line([(x, yy), (x + w, yy)], fill=70, width=2); yy += s * .7; continue
        l, t = [], 0
        while True:
            p = FR[k % len(FR)]; a = f.getlength(p + " ")
            if t + a > w: break
            l.append(p); t += a; k += 1
        g = (w - sum(f.getlength(p) for p in l)) / max(1, len(l) - 1); xx = x
        for p in l: d.text((xx, yy), p, font=f, fill=45); xx += f.getlength(p) + g
        yy += s * 1.16
nc, mg, gp = 6, 90, 34; cw = (PW - 2 * mg - gp * (nc - 1)) / nc
for k in range(nc):
    x = mg + k * (cw + gp)
    for y0, y1 in ((120, PH - 100),) if x + cw < CX - 20 or x > CX + CW + 20 else ((120, CY - 60), (CY + CH + 60, PH - 100)): columna(x, y0, cw, y1 - y0)
    if k and not (CX - 20 < x - gp / 2 < CX + CW + 20): d.line([(x - gp / 2, 120), (x - gp / 2, PH - 100)], fill=120, width=2)
A = np.array(im).astype(np.float32) / 255; A[CY - 34:CY + CH + 34, CX - 34:CX + CW + 34] = 1
for a, g in ((26, 7), (12, 2)): cv2.rectangle(A, (CX - a, CY - a), (CX + CW + a, CY + CH + a), .16, g)
A[CY:CY + CH, CX:CX + CW] = trama(cubre(FIC, CW, CH), 7.5); A = cv2.GaussianBlur(A, (0, 0), .8)
n = cv2.GaussianBlur(R.normal(0, 1, (PH // 2, PW // 2)).astype(np.float32), (0, 0), 1.1); n = cv2.resize(n / n.std(), (PW, PH)); m = cv2.resize(cv2.GaussianBlur(R.normal(0, 1, (PH // 20, PW // 20)).astype(np.float32), (0, 0), 7), (PW, PH), interpolation=cv2.INTER_CUBIC); m /= m.std(); yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
pap = 1 + .012 * n + .018 * m; dob = np.exp(-((yy - 1640) / 10) ** 2) * -.10 + np.exp(-((yy - 1672) / 34) ** 2) * .05 + np.exp(-((xx - 1240) / 9) ** 2) * -.05 + np.exp(-((xx - 1262) / 30) ** 2) * .03; T = np.float32([206, 226, 233]) / 255 * (pap + dob)[..., None]; tin = np.float32([44, 40, 38]) / 255
D = tin + (T - tin) * (A[..., None] ** .92); D = np.clip(D * 255, 0, 255).astype(np.uint8); cv2.imwrite(O + "diario.jpg", cv2.resize(D, (1860, 2460), interpolation=cv2.INTER_AREA), [1, 88])
# la zona que llena la pantalla al acercarse y sus dos mitades rasgadas
zw = 1080 / .82; zh = zw * 16 / 9; cx, cy = CX + CW / 2, CY + CH / 2; Z = cv2.warpAffine(D, np.float32([[zw / 1080, 0, cx - zw / 2], [0, zw / 1080, cy - zh / 2]]), (1080, 1920), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); print("zona", (cx - zw / 2) / PW, (cy - zh / 2) / PH, zw / PW, zh / PH)
def campo(a, sg, s): r = cv2.GaussianBlur(np.random.default_rng(s).normal(0, 1, (1920, 1080)).astype(np.float32), (0, 0), sg); return a * r / r.std()
Y, X = np.mgrid[0:1920, 0:1080].astype(np.float32); dis = X - (640 - .16 * Y + 26 * np.sin(Y / 170.)) + campo(20, 46, 1) + campo(8, 13, 2) + campo(2.2, 2.6, 3); fib = 24 + campo(9, 22, 4) + campo(5, 6, 5) + campo(1.6, 1.8, 6)      # borde irregular y fibra blanca, sin dientes
bl = np.float32([228, 240, 245]) * (1 + campo(.018, 1.2, 7) + campo(.02, 9, 8))[..., None]
for nom in ("rasga_i", "rasga_d"):
    if nom[-1] == "i": f = np.clip(dis / 2.4 + .5, 0, 1); al = np.clip((fib - dis) / 1.6 + .5, 0, 1); so = np.exp(-np.clip(dis, 0, None) / 7) * (dis > 0)
    else: f = np.clip((8 + .25 * (fib - 24) - dis) / 3 + .5, 0, 1) * .9; al = np.clip(dis / 1.6 + .5, 0, 1); so = 0 * dis
    q = Z.astype(np.float32) * (1 - f[..., None]) + bl * (1 - .16 * so[..., None]) * f[..., None]; cv2.imwrite(O + nom + ".png", np.dstack([np.clip(q, 0, 255), al * 255]).astype(np.uint8), [16, 9])
cv2.imwrite(O + "casa_trama.jpg", np.clip((tin + (np.float32([206, 226, 233]) / 255 - tin) * trama(cv2.resize(dia, (1620, 1051), interpolation=cv2.INTER_LANCZOS4), 7.5)[..., None]) * 255, 0, 255).astype(np.uint8), J); print("ok")
