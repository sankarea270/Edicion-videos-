import torch,sys,time,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained("qwen",device_map="cpu",dtype=torch.bfloat16,attn_implementation="sdpa")
G=("Tu negocio puede ser increíble, pero si nadie lo encuentra... es invisible. "
"Somos Atuk Code, estudio de software y diseño, desde Cusco. "
"Páginas web rápidas y claras. Tiendas en línea abiertas a toda hora. Aplicaciones en la mano de tus clientes. Experiencias en 3D que hacen memorable a tu marca. Y automatizaciones que trabajan por ti. "
"Curiosos como un gato, precisos como el código. "
"¿Tienes una idea? Cuéntanosla, aunque todavía no tenga forma. Escríbenos: Atuk Code punto com.")
I={"a":"Locutor de comercial de televisión, hombre latinoamericano de unos 30 años, acento peruano neutro. Habla RÁPIDO, con ritmo ágil, dinámico y continuo, casi sin pausas entre frases. Voz grave, cálida, segura y sonriente. Dicción nítida.",
"b":"Fast-paced commercial voice-over. Latin American man in his early thirties, neutral Peruvian Spanish accent, deep warm confident voice, energetic and modern, speaks quickly with very short pauses, crisp studio recording.",
"c":"Hombre joven latinoamericano, voz grave y con cuerpo, tono de tráiler tecnológico: directo, seguro, enérgico. Velocidad de habla alta, pausas muy cortas, remata cada frase con fuerza. Español latino neutro, grabación de estudio limpia."}
for a in sys.argv[1:]:
    k,sd=a[0],int(a[1:]); torch.manual_seed(sd); t=time.time()
    w,sr=m.generate_voice_design(text=G,language="Spanish",instruct=I[k],max_new_tokens=520)
    sf.write(f"voz/n{a}.wav",w[0],sr); print(a,round(len(w[0])/sr,1),"s de audio en",round(time.time()-t),"s",flush=True)
