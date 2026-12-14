"""Fondos editoriales del vídeo 4, generados por código (sin material de terceros).
papel.png : papel cálido con sombras diagonales de ventana y grano (inspirado en la referencia 3).
negro.png : negro profundo con resplandor verde Habita en una esquina (inspirado en la referencia 2)."""
import numpy as np
from PIL import Image, ImageFilter
W, H = 1080, 1920
rng = np.random.default_rng(7)
y, x = np.mgrid[0:H, 0:W].astype(np.float32)

# papel
base = np.array([246, 240, 230], np.float32)
u = (x * np.cos(np.radians(-38)) - y * np.sin(np.radians(-38)))
bands = np.zeros((H, W), np.float32)
for c, w, k in [(-300, 210, .13), (40, 120, .10), (330, 260, .14), (720, 90, .08), (980, 180, .11)]:
    bands += k * np.exp(-((u - c) / w) ** 6)
band_img = Image.fromarray((bands * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28))
bands = np.asarray(band_img, np.float32) / 255
vig = 1 - 0.06 * (((x - W / 2) / (W / 2)) ** 2 + ((y - H * .45) / (H / 2)) ** 2)
light = (1 - bands) * vig
img = base[None, None, :] * light[..., None]
img += rng.normal(0, 3.2, (H, W, 1))
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save("03_escenas/reel/assets/img/papel.png")

# negro con resplandor
img = np.zeros((H, W, 3), np.float32) + np.array([10, 12, 11], np.float32)
for cx, cy, r, k in [(W * 1.02, H * 1.02, 760, 1.0), (-60, -80, 520, .45)]:
    d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r
    g = np.exp(-d ** 2 * 2.2) * k
    img += g[..., None] * np.array([31, 138, 69], np.float32) * 1.1
img += rng.normal(0, 2.0, (H, W, 1))
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save("03_escenas/reel/assets/img/negro.png")
print("ok")
