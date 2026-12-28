// Pantalla del celular (llamada al propietario, sin nombres ni números). Uso: node pantalla.cjs <carpeta de salida>
const { chromium } = require("playwright"), path = require("path"), fs = require("fs"); const out = process.argv[2];
const f = "data:font/woff2;base64," + fs.readFileSync(path.join(__dirname, "../../03_escenas/reel/assets/fonts/poppins-latin-600-normal.woff2")).toString("base64");
const html = `<style>@font-face{font-family:P;src:url(${f})}</style><body style="margin:0;width:660px;height:1400px;position:relative;overflow:hidden;font-family:P;background:radial-gradient(100% 55% at 50% 30%,#3fae68 0,#1c7a43 45%,#0c3d24 78%,#07251a 100%)">
<div style="position:absolute;left:225px;top:34px;width:210px;height:56px;border-radius:30px;background:#04140c"></div>
${[610, 500].map((d, i) => `<div style="position:absolute;left:${330 - d / 2}px;top:${560 - d / 2}px;width:${d}px;height:${d}px;border-radius:50%;background:rgba(255,255,255,${.1 + i * .08})"></div>`).join("")}
<div style="position:absolute;left:135px;top:365px;width:390px;height:390px;border-radius:50%;background:linear-gradient(160deg,#ffffff,#dcefe2);overflow:hidden;box-shadow:0 20px 50px rgba(3,30,16,.35)"><svg viewBox="0 0 100 100" width="390"><circle cx="50" cy="39" r="17" fill="#2A98D5"/><path d="M16 100 C16 70 32 61 50 61 C68 61 84 70 84 100 Z" fill="#2A98D5"/></svg></div>
<div style="position:absolute;left:0;top:905px;width:660px;text-align:center;font-size:92px;letter-spacing:-.03em;color:#fff">propietario</div>
</body>`;
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 660, height: 1400 } }); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200); await p.screenshot({ path: `${out}/cel.png` }); await b.close(); })();
