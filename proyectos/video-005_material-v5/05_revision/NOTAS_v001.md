# v001 (29-12-2026)

## Transiciones entre tomas (todas al pulso de la música, 123 ppm)
| Paso | Segundo | Transición |
|---|---|---|
| 1 → 2 | 0:03,6 | Barrido de cámara que enlaza con su giro; el ritmo de la música entra justo en «Habita.pe» |
| 2 → 3 | 0:08,2 | La casa que forma con las manos se vuelve de luz, se abre y se entra por ella |
| 3 → 4 | 0:11,6 | Deslizar hacia arriba, como en redes (habla de marketing digital) |
| 4 → sala | 0:13,5 | El anillo 360 que la rodea se abre y se entra al recorrido |
| 4 → 5 | 0:15,3 | El giro del recorrido continúa y aterriza en la toma siguiente |
| 5 → 6 | 0:19,2 | Barrido de reloj («24 horas») |
| 6 → 7 | 0:24,5 | La ficha del CRM crece hasta llenar la pantalla |
| 7 → 8 | 0:28,4 | Láminas verticales, como los troncos del bosque |
| 8 → cierre | 0:31,6 | Portal del isotipo de Habita a la imagen oficial |

## Estilo
- Poppins 600/800, palabra clave en degradado verde, cada palabra con su voz. Nuevo: la palabra grande sube y se hace pequeña para dar paso a la siguiente.
- Las animaciones siguen sus gestos: destellos en sus dos dedos («inteligencia artificial»), casa en sus manos («Cusco»), globo sobre su dedo («asistente»), manos abiertas en «24 horas».
- Sin filtro de color. Solo un velo oscuro arriba, detrás de los textos.

## Audio
- Voz limpia de viento; las tomas venían apagadas (casi sin agudos) y se abrió el timbre, igualado toma a toma.
- Música «House 02» (Lily J, Mixkit, licencia libre) 15 LU por debajo de la voz; sube en el cierre.

## Contenido ilustrativo (avisado al usuario)
- La sala 360 es una panorámica libre (Poly Haven, CC0), no una propiedad de Habita. Se puede cambiar por una real.
- Teléfono, chat, tablero y mensaje llevan líneas en lugar de texto: no se inventan datos. Los avatares son dibujos.

## Control de calidad
- `npx hyperframes check`: 0 errores. Quedan avisos de textos cortos: van al ritmo de la voz.
- Mezcla: −13,7 LUFS, pico −1,6 dB. Transcrita con música y efectos, se entiende completa y los tiempos coinciden con los textos.
- Revisión fotograma a fotograma de las transiciones (`cuadros_sueltos.py` sin fotogramas sospechosos, sin negros).
- Primer render descartado antes de enviarlo: el isotipo 3D pasaba tres fotogramas por delante de su frente en 0:04 y el velo ensuciaba el blanco de la tarjeta del logo.
