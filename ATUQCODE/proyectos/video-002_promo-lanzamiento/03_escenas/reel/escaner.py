"""Interfaz de la cámara que lee el código (esquinas y enlace). La usan la composición y la pantalla del móvil 3D, para que el corte encaje."""
import json, pathlib
IC = json.load(open(pathlib.Path(__file__).parents[3] / "video-001_promo-servicios/03_escenas/reel_v002/assets/img/iconos.json"))
DY = 40   # el código queda un poco por debajo del centro para dejar sitio al título
L = 756   # lado del marco, centrado en el código
CSS = f""".esq {{ position: absolute; left: 50%; top: 50%; width: {L}px; height: {L}px; margin: {DY - L // 2}px 0 0 -{L // 2}px; }} .esq svg {{ position: absolute; inset: 0; width: 100%; height: 100%; fill: none; stroke: #3d6cf0; stroke-width: 14; stroke-linecap: round; }}
.enl {{ position: absolute; left: 50%; top: 50%; width: 590px; height: 128px; margin: {DY + 616}px 0 0 -295px; border-radius: 64px; background: #3d6cf0; color: #fff; display: flex; align-items: center; justify-content: center; gap: 20px; font: 700 58px/1 "Hanken Grotesk"; letter-spacing: -.035em; box-shadow: 0 26px 60px rgba(40,24,8,.30); }} .enl svg {{ width: 56px; height: 56px; fill: #fff; flex: none; }}"""
r, a = 64, 150; z = L - 8
MARCO = f'<div class="esq" id="esq"><svg viewBox="0 0 {L} {L}"><path d="M8 {a}V{8 + r}Q8 8 {8 + r} 8H{a}M{L - a} 8H{z - r}Q{z} 8 {z} {8 + r}V{a}M{z} {L - a}V{z - r}Q{z} {z} {z - r} {z}H{L - a}M{a} {z}H{8 + r}Q8 {z} 8 {z - r}V{L - a}"/></svg></div>'
ENLACE = f'<div class="enl" id="enl"><svg viewBox="0 0 256 256"><path d="{IC["globo"]}"/></svg>atuqcode.com</div>'
if __name__ == "__main__":   # página que se fotografía para la pantalla del móvil (1080×2337)
    q = pathlib.Path(__file__).parent / "assets"
    print(f'<style>@font-face {{ font-family: "Hanken Grotesk"; src: url("file://{q}/fonts/HankenGrotesk.woff2"); font-weight: 100 900; }} * {{ margin: 0; box-sizing: border-box; }} body {{ width: 1080px; height: 2337px; position: relative; overflow: hidden; }}{CSS}</style><img src="file://{q}/img/bolsa.webp" style="position:absolute;left:-54px;top:{DY - 117}px;width:1188px">{MARCO}{ENLACE}<img src="file:///tmp/claude-0/s/582414060298/scratchpad/a2/web/est_os.png" style="position:absolute;left:0;top:0;width:1080px">')
