// Mide en el navegador dónde termina cada palabra dentro de su línea (en % del ancho de la etiqueta) → etiquetas_v010.json. Uso (en 03_escenas/reel, después de construir): node medir_etiquetas.cjs
const { chromium } = require("playwright"), fs = require("fs");
(async () => {
  const cs = fs.readdirSync("compositions").filter((f) => /^s\d+\.html$/.test(f)).map((f) => fs.readFileSync("compositions/" + f, "utf8")), css = (cs[0].match(/<style>([\s\S]*?)<\/style>/) || [])[1];
  const filas = cs.flatMap((t) => t.match(/<div class="fila"[\s\S]*?<\/div><\/div>/g) || []); fs.writeFileSync("_medir.html", `<meta charset="utf-8"><style>${css}</style><div id="root">${filas.join("")}</div>`);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); await p.goto("file://" + process.cwd() + "/_medir.html"); await p.evaluate(() => Promise.all([...document.fonts].map((f) => f.load())));
  const r = await p.evaluate(() => Object.fromEntries([...document.querySelectorAll(".fila")].map((f) => ["#" + f.id, [...f.querySelectorAll(".ln")].map((l) => { const L = l.getBoundingClientRect(), pad = parseFloat(getComputedStyle(l).paddingRight); return [...l.querySelectorAll(".w")].map((w) => [+w.className.match(/w(\d+)/)[1], +Math.min(100, (w.getBoundingClientRect().right - L.left + pad) / L.width * 100).toFixed(2)]); })])));
  fs.writeFileSync("etiquetas_v010.json", JSON.stringify(r)); fs.unlinkSync("_medir.html"); console.log(Object.keys(r).length, JSON.stringify(r).slice(0, 400), await p.evaluate(() => [...document.fonts].map((f) => f.weight + f.status).join(" "))); await b.close();
})();
