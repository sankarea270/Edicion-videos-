// node r.js modo n0 n1 ; modo a = entrada (S2), b = cierre
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [m,n0,n1,st]=[process.argv[2],+process.argv[3],+process.argv[4],+(process.argv[5]||1)];
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('console',e=>{if(e.type()=='error')console.log(e.text().slice(0,300))});await p.goto('file://'+__dirname+'/index.html');await p.waitForFunction('window.listo');
const ez=x=>1-Math.pow(1-x,3);
for(let i=n0;i<n1;i+=st){const t0=Date.now();const k=i/90;const P=m=='a'?{nx:0,ny:.12,dist:64-34*ez(Math.min(1,k)),incl:.16+.05*k,roll:-.3+.16*ez(Math.min(1,k)),fade:1,energy:.6,cool:.25}:{nx:0,ny:.51,dist:34-2*k,incl:.17,roll:-.14+.03*k,fade:1,energy:.45,cool:.25};
 let u;for(let q=0;q<(i==n0?6:2);q++)u=await p.evaluate(([t,P,g])=>window.paso(t,P,g),[8+(i+q*.5)/30,P,1]);
 fs.writeFileSync(`${__dirname}/f/${m}_${String(i).padStart(4,'0')}.png`,Buffer.from(u.split(',')[1],'base64'));if(i==n0)console.log('ms',Date.now()-t0)}
await b.close();console.log('ok')})()
