import * as THREE from "three";
import { createBlackHole } from "../web/src/lib/scene/blackhole";
const r=new THREE.WebGLRenderer({antialias:false,alpha:true,preserveDrawingBuffer:true}); r.setPixelRatio(1); r.setSize(1080,1920); r.autoClear=false; r.setClearColor(0x000000,0); document.body.appendChild(r.domElement);
const h=createBlackHole(r,{coarse:false,reduced:false}); h.resize(1080,1920);
(window as any).paso=(t:number,p:any,ig:number)=>{ r.clear(); h.render(t,1/60,p,0,ig); return r.domElement.toDataURL("image/png"); };
(window as any).listo=true;
