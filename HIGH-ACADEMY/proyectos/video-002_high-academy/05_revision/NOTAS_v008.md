# Notas de revisión · v008 (High Academy, vídeo 2)

Pedido del cliente sobre v007: «recorta las frases completas; una dice "¿Qué pasa, causa? ¡Gaaa!" completo».

- Meme 1 (niño): en v005–v007 entraba desde 2,05 s y se perdía «¿Qué pasa,». Ahora entra desde 1,57 s, justo cuando termina
  el «¡Estudia, sonso!» del clip anterior de la recopilación (comprobado en la voz separada y su transcripción), hasta 3,981 s
  (fin del «¡Gaaa!», antes del barrido al clip siguiente). La imagen limpia del niño empieza en 1,833 s (antes hay un barrido con
  restos del clip anterior): se sostiene ese primer cuadro 0,26 s. Dura 2,411 s, un pulso más: lo que sigue se corre 0,511 s.
- Meme 2 (señor de nariz roja): la frase «¡Papi! ¿Qué haces aquí?» (11,15–12,45 s) entra completa: 10,814–12,47 s, antes del barrido.
- Voces sin música (separar_voz.py sobre edl_v008.json); música del reel apagada durante los memes, como en v007.
- Imagen: estilo del vídeo 1 tal cual, DE CAPOS marrón, EXCLUSIVOS rojo (v006).

Archivos: `montar_v008.py` → `edl_v008.json` + clips `*_v008`, `02_recursos/audio/mezcla_v008.py`, `03_escenas/reel/construir_v008.py`.
Control: check sin errores de lint/runtime/layout/audio; contraste: el mismo aviso conocido del subtítulo blanco con sombra (estilo del vídeo 1).
Render: 04_versiones/v008.mp4 · 1080×1920 · 27.5 s · −12.6 LUFS · pico −2.6 dBFS. Audio de los memes en el render, transcrito:
«¡Pasa, causa! ¡Gaaa!» y la frase completa del señor.
