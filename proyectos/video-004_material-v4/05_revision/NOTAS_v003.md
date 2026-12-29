# Vídeo 4 · v003 (29-12-2026)

Rehace la **v002** aprobada con las mismas tomas, el mismo guion y los mismos cortes. Pidió trabajar el vídeo 4 «con las correcciones del cierre», mejor audio, música de fondo, el estilo de letras ya trabajado, el logo de Habita e iconos «no básicos ni robóticos».

| Pedido | Cómo quedó |
|---|---|
| Correcciones del cierre | `MARCA-HABITA/cierre/cierre-habita.png` (928 240 004 / 917 442 678), 6 s: 47,7–53,7 s |
| Mejorar el audio | Voz rehecha desde los brutos: menos ruido de plaza, tomas igualadas y timbre acercado al vídeo 1 aprobado (`limpiar_v003.py`, `voz_v003.py`) |
| Música de fondo | «Deep Urban» (Mixkit, licencia gratuita): suave en la pregunta inicial, el ritmo entra en 13,0 s, justo antes de «Habita.pe». Queda unos 15 LU por debajo de la voz |
| Animaciones de letras de nuestro estilo | Las del vídeo 1: Poppins 600 para la frase y 800 con degradado verde para la palabra clave, cada palabra con su voz |
| Logo de Habita | El isotipo es la puerta de entrada (12,7 s) y de salida (47,2 s), se vuelve el logo oficial en «Habita.pe» y va en los pines del mapa, el asistente, el terreno y el llavero |
| Iconos no básicos ni robóticos | Piezas 3D propias (`02_recursos/3d/`, ver `FUENTE.md`): etiqueta S/, pin, lupa, casa, edificio, terreno, moneda, cama, burbuja del asistente, llave y barrio en miniatura |

Las grabaciones de la web en la laptop, que tenían reflejos, se cambian por animaciones. Casas, tarjetas y barrio son **ilustraciones**: no llevan precios, direcciones ni datos. No hay filtro de color sobre las tomas; solo un velo detrás de los textos.

Generadores: `montar_v003.py` (tomas), `02_recursos/siluetas/silueta_v003.py`, `02_recursos/audio/{limpiar,voz,mezcla}_v003.py`, `02_recursos/3d/{escenas,montar}_v003.py`, `03_escenas/reel/construir_v003.py`.

## Render y control
`04_versiones/v003.mp4`: 1080×1920, 30 fps, 1612 fotogramas, 53,7 s, 149 MB (crf 12), −13,8 LUFS, pico −1,7 dBFS. Enviada el 29-12-2026.
Check: 0 errores, contraste 7/7. Sin fotogramas negros. Transcrita con Parakeet: se entiende todo el guion con música y efectos.
Un primer render se descartó antes de enviarlo: mancha en la lupa (la conversión a transparencia oscurecía el cristal), iconos de los filtros que se iban antes de que entrara el mapa, destello blanco en 12,7 s, velo intermitente en 16,5 s y números cortados en la puerta del cierre.
Captura: `render_v003.jpg`.
