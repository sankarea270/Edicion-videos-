// graba tramos reales de la web, fotograma a fotograma, con el reloj de la página controlado (1/30 s por fotograma). node seq.js <trabajo> <i0> <i1>
const {chromium}=require('playwright'),fs=require('fs');const [,,J,A,Z]=process.argv;
const cl=x=>Math.max(0,Math.min(1,x)),eio=x=>{x=cl(x);return x*x*(3-2*x)};
const T={lad:{u:'https://atuqcode.com/demos/ladera/',v:[390,844],d:2,n:84,y:f=>10250*Math.pow(eio(f/83),.92)},
atq:{u:'https://atuqcode.com/',v:[390,844],d:2,n:135,y:f=>720*eio((f-26)/26)+4930*eio((f-58)/62)},
hero:{u:'https://atuqcode.com/',v:[1440,810],d:2,n:75,y:f=>0}}[J];
(async()=>{fs.mkdirSync(J,{recursive:true});const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
const m=J!='hero',c=await b.newContext({viewport:{width:T.v[0],height:T.v[1]},deviceScaleFactor:T.d,isMobile:m,hasTouch:m,locale:'es-PE',ignoreHTTPSErrors:true});
if(J=='lad')await c.addInitScript(()=>{const p0=performance.now.bind(performance),d0=Date.now()-p0(),raf=window.requestAnimationFrame.bind(window);let paso=false,t=0;const now=()=>paso?t:p0();window.__fija=()=>{t=p0();paso=true};window.__av=ms=>{t+=ms};performance.now=now;Date.now=()=>Math.round(d0+now());window.requestAnimationFrame=cb=>raf(()=>cb(now()))});
const p=await c.newPage();await p.goto(T.u,{waitUntil:'load',timeout:60000});
await p.addStyleTag({content:'[class*=cookie],[class*=whatsapp],[class*=wa-],.wa,a[href*="wa.me"]{display:none!important}html{scroll-behavior:auto!important}'});
await p.waitForTimeout(J=='lad'?6000:J=='hero'?3500:9000);await p.evaluate(y=>window.scrollTo(0,y),T.y(+A));await p.waitForTimeout(2500);if(J=='lad')await p.evaluate(()=>__fija());const t=Date.now();
for(let f=+A;f<Math.min(+Z,T.n);f++){await p.evaluate(y=>{window.scrollTo(0,y)},T.y(f));if(J=='lad')for(let k=0;k<3;k++)await p.evaluate(()=>new Promise(r=>{__av(11.1);requestAnimationFrame(()=>requestAnimationFrame(r))}));if(J=='lad')await p.waitForTimeout(160);await p.screenshot({path:`${J}/${String(f).padStart(4,'0')}.png`})}
console.log(J,A,Z,((Date.now()-t)/1000).toFixed(0)+'s');await b.close()})()
