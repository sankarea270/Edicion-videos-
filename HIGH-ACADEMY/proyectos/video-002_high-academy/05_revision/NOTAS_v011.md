# Vídeo 2 · v011 (28,5 s · −12,4 LUFS · pico −2,6 dBFS)

Pedido sobre v010: «agrega efectos de sonido, cambia el meme de "lo logró, señor" por uno más acorde; también efectos de cámara,
animaciones y efectos avanzados, modernos, no robóticos, diseño profesional».

## Memes
- El meme 2 cambia: «El futuro es hoy, ¿oíste, viejo?». Es la escena 148 de la recopilación y va después de «…asegures tu
  ingreso a la UNSAAC». Lleva la frase completa, sin groserías, y suena solo con la voz.
- Corrección del meme 1 (Derbez): en v010 sus últimos 0,37 s mostraban otra toma de la película. Ahora se congela el último
  cuadro de Derbez y el audio no cambia.

## Cámara y animación (`construir_v011.py`)
- **Cámara en mano:** la toma del profe, con las palabras detrás de su cabeza, se mueve con una deriva suave y continua.
  Al empezar hay un enfoque (de desenfocado a nítido).
- **Golpes de zoom:** tiemblan con un movimiento que se amortigua y un leve giro.
- **Transiciones variadas:**
  - whip pan con desenfoque de movimiento hacia el meme 1 y de vuelta a T3;
  - zoom a través de la tarjeta del meme 1 hacia T2;
  - franjas de la marca hacia el meme 2 y hacia el cierre.
- **Fugas de luz** cálidas en las entradas y en los golpes.
- **Viñeta y grano** fino de cine sobre las tomas del profe.
- **Subtítulos** que giran en 3D palabra a palabra y salen desenfocándose.
- **Tarjetas de los memes** que flotan.

## Audio (`mezcla_v011.py`)
- Son 43 efectos (antes 26). Siete son nuevos y están sintetizados (`sintetizar_sfx_v011.py`): whip, platillo al revés, zoom,
  tick, pop, aire y destello.
- Todos van sincronizados con su animación o movimiento de cámara.

## Comprobación
- `check` sin errores. Quedan los avisos ya conocidos de zonas seguras y contraste.
