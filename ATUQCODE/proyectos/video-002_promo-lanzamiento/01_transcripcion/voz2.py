import torch,time,sys,soundfile as sf
src=open("voz.py").read().split("T={")[0]; exec(src)
T={"e":"Escanea, y mira todo lo que podemos crear juntos.","g":"Tú la imaginas. Nosotros la hacemos realidad.","h":"Atuk Code: software y diseño, desde Cusco.","c":"Cuéntanos qué necesitas. Nosotros lo diseñamos, lo programamos, y lo publicamos.","d":"Tu nueva web. Tu nueva tienda. Tu nueva aplicación."}
for k,t in T.items():
  for sd in (3,4):
    torch.manual_seed(sd*10+ord(k)); q=time.time(); w,s=m.generate_voice_clone(text=t,language="Spanish",voice_clone_prompt=p,max_new_tokens=160)
    sf.write(f"v/{k}{sd}.wav",w[0],s); print(k,sd,round(len(w[0])/s,2),"s en",round(time.time()-q),flush=True)
