# Notas de revisión · v009 (High Academy, vídeo 2)

Pedido del cliente: «pasemos a High Academy, el vídeo 2, con esta referencia de paso (https://pin.it/2CnVDqGdo), pero fiel al
estilo del vídeo 1; cambia las tomas de memes, busca memes peruanos sin groserías pero divertidos».

## Memes nuevos (montar_v009.py → edl_v009.json)
Se buscaron en Pinterest (más de 100 vídeos de «memes peruanos»). Cada candidato se transcribió con Whisper y se descartaron
los que tenían groserías, burlas a personas o política. Elegidos, por cómo responden a lo que dice el profe:
- Tras «…la academia más exclusiva del Cusco»: policía a una fila de payasos, **«¿Usted cree que esto es una payasada?»**
  (1,9 s; frase completa). Se ve la fila de payasos y el payaso que entra a cuadro; al final, un bocinazo corto de payaso.
- Tras «…para que asegures tu ingreso a la UNSAAC»: *Al fondo hay sitio*, **«¡Señor Peter, a bailar!»** y el mayordomo
  bailando (2,678 s; frase completa). En «¡a bailar!» vuelve la música del reel y Peter baila a nuestro ritmo.
- Sin marcas de TikTok ni del canal ni textos sobreimpresos (recortes); la cruz de «visor» del TikTok, borrada.
- Los memes suenan solo con sus voces (separar_voz.py), como pidió el cliente en v007. Duraciones en pulsos enteros de la
  música (0,511 s): los cortes siguen cayendo en el golpe.

## Referencia ref03 (REFERENCIAS/ref03), fiel al estilo del vídeo 1
Aspecto idéntico al vídeo 1 (Poppins, subtítulos blancos a la altura del ombligo con palabra clave amarilla, palabras grandes
detrás de la cabeza sin borde, sin resplandor ni fondos; colores CAPO rojo, DE CAPOS marrón, AMAUTA verde, EXCLUSIVOS rojo).
De la referencia se toma solo el movimiento:
- Palabras grandes: entran barridas con desenfoque de movimiento, con letras que faltan («A MA TA», «EXC U IVOS») que caen
  enseguida y completan la palabra; salen barridas hacia el otro lado.
- Cortes: cada toma entra barrida desde la derecha con desenfoque y sale con desenfoque y destello de luz.
- Memes: entran barridos desde el lado con desenfoque y un golpe corto.

## Control
- `hyperframes check`: sin errores de lint, runtime, layout, movimiento ni audio. Avisos conocidos de v008 (estilo del vídeo 1):
  contraste del subtítulo blanco «tu ingreso» sobre la pared clara; titulares altos fuera de la zona segura de TikTok;
  frases cortas al ritmo de la voz.
- Audio de la mezcla transcrito: frases completas de la voz y de los dos memes, en su sitio.

Archivos: `montar_v009.py`, `02_recursos/audio/separar_voz.py` (ahora lee la fuente de cada meme), `02_recursos/audio/mezcla_v009.py`,
`03_escenas/reel/construir_v009.py`.

Render: `04_versiones/v009.mp4` · 1080×1920 · 30 fps · 28,0 s · −12,9 LUFS · pico −2,4 dBFS (mismo nivel que v008).
Fotogramas de control: `05_revision/render_v009.jpg`.
