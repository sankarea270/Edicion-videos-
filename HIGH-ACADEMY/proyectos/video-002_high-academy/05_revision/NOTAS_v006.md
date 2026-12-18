# Notas de revisión · v006 (High Academy, vídeo 2)

Pedido del cliente sobre v005: «mantén el estilo del vídeo 1 entregado, la tipografía y más; solo cambia los colores a colores que
hagan contraste para no perderse».

- Estilo del vídeo 1 tal cual: el CSS base es idéntico a `video-001_high-academy/03_escenas/reel/construir_v005.py` (comprobado):
  subtítulos blancos Poppins con palabra clave amarilla y sombra, titulares detrás de la cabeza sin borde, sin resplandor ni fondos.
  Se deshacen los cambios de v004 (resplandor, cápsula) y de v005 (todo en negro, subtítulos negro/azul).
- **Solo cambia el color** de los dos titulares que se perdían en la lona morada (v003):
  - «DE CAPOS»: azul → **marrón** de la marca `#8F331E`.
  - «EXCLUSIVOS»: morado → **rojo** de la marca `#E51D27`.
  - «CAPO» (rojo) y «AMAUTA» (verde) ya se leían: sin cambios.
  Elegidos midiendo cada color de la marca sobre el fondo real de cada titular (ΔE2000 y contraste de luminancia en cada píxel
  de letra) y revisando las muestras a ojo.
- Memes de v005 (no salen en el vídeo 1): niño «…¡causa! ¡Gaaa!» y «¡Papi, papi!». Audio `mezcla_v005.wav`.

Control: check sin errores de lint/runtime/layout. El control de contraste marca «para que asegures» (blanco sobre el polo blanco)
porque no cuenta la sombra del texto: es el mismo estilo de subtítulo del vídeo 1 aprobado y se lee en el snapshot (13,5 s).
Render: 04_versiones/v006.mp4 · 1080×1920 · 26.97 s · −12.3 LUFS · pico −2.4 dBFS.
