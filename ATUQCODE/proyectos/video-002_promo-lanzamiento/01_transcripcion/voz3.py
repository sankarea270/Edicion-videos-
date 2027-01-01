import torch,time,sys,soundfile as sf
src=open("voz.py").read().split("T={")[0]; exec(src)
T={"e":"Solo escanea, y mira todo lo que podemos crear juntos."}
for k,t in T.items():
  for sd in (6,7,8):
    torch.manual_seed(sd*10+ord(k)); w,sx=m.generate_voice_clone(text=t,language="Spanish",voice_clone_prompt=p,max_new_tokens=110); sf.write(f"v/{k}{sd}.wav",w[0],sx); print(k,sd,round(len(w[0])/sx,2),flush=True)
