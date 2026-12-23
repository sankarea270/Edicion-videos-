"""AtuqCode v001 · voz: toma elegida (na1, voz sintética creada con Qwen3-TTS VoiceDesign a partir de una descripción; no imita a nadie).
- el «Atuq Code» claro del inicio sustituye al del final, que salió poco claro
- se recortan las pausas y se ajustan para que cada escena empiece en medio pulso de la música (124 ppm)
Salidas: voz.wav (48 kHz, desde 0 del vídeo), palabras.json (palabras con tiempos y cortes)"""
import json,numpy as np,soundfile as sf,sys,subprocess
y,sr=sf.read("na1.wav"); y=y.astype("f4"); w=json.load(open("transcripcion_toma.json")); w=w if isinstance(w,list) else w["words"]
P=60/124; V0=.36; B0=float(sys.argv[1]) if len(sys.argv)>1 else 0.   # B0: primer pulso de la música en el vídeo
# (inicio, fin, pausa mínima antes, nombre del corte o None)  — tramos de voz en la toma original
SEG=[(0,3.11,0,None),(3.61,4.42,.30,"inv"),(5.34,8.10,.62,"somos"),(8.40,9.10,.20,"cusco"),(9.94,11.84,.42,"web"),(12.55,14.28,.24,"tienda"),(14.85,16.70,.24,"app"),(17.39,20.07,.24,"tresd"),(20.70,22.60,.24,"maq"),
     (23.62,24.86,.42,"poster"),(25.20,26.41,.16,None),(27.01,27.68,.36,"idea"),(28.24,28.84,.24,None),(29.18,30.48,.16,None),(31.44,32.17,.86,"esc"),(5.655,6.42,.16,None),(33.64,34.24,.07,None)]
L=.12; out=np.zeros(int(60*sr),"f4"); t=V0; M=[]; C={}
for a,b,p,n in SEG:
    t+=p
    if n: k=np.ceil((t-L-B0)/(P/2)-.12); t=B0+k*P/2+L; C[n]=round(float(t-L),4)
    s=y[int(a*sr):int(b*sr)].copy(); q=int(.006*sr); s[:q]*=np.linspace(0,1,q); s[-q:]*=np.linspace(1,0,q); i=int(t*sr); out[i:i+len(s)]+=s; M.append((a,b,t)); t+=b-a
fin=t; out=out[:int(fin*sr)]
def nt(x,seg=None):
    for a,b,d in (M if seg is None else [M[seg]]):
        if a-.35<=x<b-.06: return d+max(0,x-a)
    return None
W=[]
for x in w:
    s=x["start"]; tx=x.get("text",x.get("word"))
    if s>31.2: break
    if 5.4<s<6.4: continue
    r=nt(s)
    if r is None: a,b,d=min(M,key=lambda m:abs(m[1]-s)); r=d+b-a-.2
    W.append([tx,r])
i=[k for k,x in enumerate(W) if x[0].startswith("estudio")][0]; d=M[2][2]-5.34; W[i:i]=[["Atuq",5.66+d],["Code,",5.95+d]]; W[i-1][1]=5.36+d if W[i-1][0]=="Somos" else W[i-1][1]
W+=[["Escríbenos:",M[14][2]],["Atuq",M[15][2]],["Code",M[15][2]+.3],["punto",M[16][2]],["com.",M[16][2]+.34]]
for k,x in enumerate(W):
    if x[0].startswith("automat"): x[1]=W[k-1][1]+.13
W=[{"t":a,"i":round(b,3)} for a,b in W]
for k,x in enumerate(W): x["f"]=round(min(W[k+1]["i"]-.02 if k+1<len(W) else fin, x["i"]+.9),3)
C["fin"]=round(float(C["somos"]+np.ceil((fin+.12-C["somos"])/P)*P),4)   # el cierre cae en un golpe de bombo
json.dump({"inicio_voz":0,"pulso":P,"primer_pulso":B0,"cortes":C,"fin_voz":round(fin,3),"palabras":W},open("palabras.json","w"),ensure_ascii=False,indent=0)
sf.write("voz24.wav",out,sr); subprocess.run("ffmpeg -v error -y -i voz24.wav -ar 48000 -ac 1 voz.wav",shell=True,check=True)
print("fin voz",round(fin,2)); print(C); print(" ".join(f"{x['t']}[{x['i']:.2f}]" for x in W))
