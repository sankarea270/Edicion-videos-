# Vídeo 2 · v013 (28,5 s · −12,2 LUFS · pico −2,2 dBFS)

Pedido sobre v012: «no lo agrandes mucho, se ve feo; adáptalo tipo reel o con un trasfondo del vídeo; adapta el estilo al
vídeo 1 (sus efectos y tipografías); que la música comience con el vídeo y súbele un poco».

## Análisis del vídeo 1 (`video-001_high-academy/03_escenas/reel/construir_v005.py`, aprobado)
- **Subtítulos:** Poppins 800 blancos a la altura del ombligo, palabra clave amarilla en 900, solo con sombra. Entran con un
  saltito (`back.out`) y salen rápido.
- **Titulares detrás de la cabeza:** sus letras caen y rebotan, y al salir se desenfocan.
- **Iconos de línea** que se dibujan.
- **Transiciones:** zoom que se asienta con un destello corto al entrar, y destello blanco al salir.
- **Memes:** a todo el ancho, sobre su propia copia desenfocada, con golpe de zoom y temblor.

## Cambios en v013 (`construir_v013.py`)
- **Estilo:** se copian tal cual las funciones del vídeo 1 (ENTER, SUB, TRAS, MEME, DRAW, OUT, FL y meme). Se quitan los
  añadidos de v010–v012: subtítulos 3D, glitch, franjas, tarjeta 3D, fugas de luz y grano. Solo se mantiene la cámara en mano
  suave en el profe.
- **Memes:** a todo el ancho, 1080×810, sobre el fondo desenfocado del propio clip, como en el vídeo 1. La ampliación es solo
  ×1,125, así que se ven nítidos. Son los mismos clips de `edl_v011.json`.
- **«tu ingreso»** en azul de la marca: en blanco y amarillo, y también en rojo, se perdía sobre la camiseta blanca. Solo
  cambia el color.

## Audio (`mezcla_v013.py`)
- **Música:** arranca en el segundo 5,88 del tema, donde entra la batería, así que golpea con el primer fotograma. Los primeros
  ~6 s del tema son una introducción casi muda. La cama va 3 dB más alta (voz −12 dB) y el final natural del tema cae en el
  cierre.
- **Efectos:** se ajustan a las animaciones del estilo del vídeo 1; son 27.

## Comprobación
- `check` sin errores.
