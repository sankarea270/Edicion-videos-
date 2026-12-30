# v001 (30-12-2026)

## Idea
Una misma casa real de habita.pe recorre el vídeo: anuncio de periódico («manera tradicional») → el papel se rasga → foto a color → se enciende al atardecer («transformación») → ficha en la web del móvil → se levanta de la pantalla («visibilidad») → formatos de anuncio («promoción») → su portón, con la palabra «venta», se abre y aparece la siguiente toma.

## Transiciones entre tomas (al pulso de la música, 105 ppm)
| Paso | Segundo | Transición |
|---|---|---|
| 1 → 2 | 0:04,0 | El periódico llena la pantalla y se rasga; entra el ritmo |
| 2 → 3 | 0:08,6 | El barrido de luz que cambió la casa vuelve y destapa la toma |
| 3 → off | 0:12,3 | La ficha crece y se convierte en la pantalla del móvil |
| off → 5 | 0:18,9 | El portón sube |
| 5 → 6 | 0:23,7 | Acelerón de cámara hacia ella |
| 6 → off | 0:27,4 | La barra de búsqueda pasa a ser la dirección del navegador |
| off → 8 | 0:33,2 | Trazo de tinta verde, como una firma |
| 8 → cierre | 0:38,9 | La cámara sube al cielo (ella misma levanta la cámara al final de la toma) |

## Estilo
- Poppins 600/800, blanco y verde, cada palabra con su voz. «artificial» y «Cusco» van detrás de ella.
- Sin iconos: fotos reales, papel, la web real y clips. Sin Blender: todo es composición web, por eso el render es corto.
- Sin filtro de color en las tomas. Solo un velo verde oscuro arriba, detrás de los textos.
- «casa en Cusco» en la barra de búsqueda es un ejemplo ilustrativo.

## Audio
- Las 8 tomas (a cámara y en off) con el mismo timbre, compresión y sonoridad momentánea (−13 en la pista de voz), con ambiente de plaza continuo por debajo para que las voces en off no suenen aparte.
- Música «Close Up» (Mixkit) 15 LU por debajo de la voz; el ritmo entra en 4,00 s y vuelve en 24,57 s con «inteligencia artificial».
- Efectos con sonidos reales: periódico, rotulador, rasgado, obturador, portón y firma.

## Contenido ilustrativo (avisado al usuario)
- Los tres clips de manos (documentos, apretón de manos, firma) son stock libre de Mixkit: no son personal ni clientes de Habita.
- Las chinchetas sobre el valle no marcan direcciones reales.
- El cartel del balcón llevaba un teléfono que no es de Habita y se veía el número de la calle: borrados de las fotos (el cartel «Casa en venta» sigue).

## Control de calidad
- `npx hyperframes check`: 0 errores (avisos de textos cortos: van al ritmo de la voz).
- Mezcla: −13,5 LUFS, pico −1,7 dB. Transcrita con música y efectos, se entiende completa.
- Primer render descartado antes de enviarlo: la foto de la firma reaparecía un cuadro sobre ella en 0:33,6, el logo le cruzaba la cara en 0:06,7 y el texto decía «la nueva forma» (ella dice «una»). El primero no lo veía `cuadros_sueltos.py`; `saltos.py` sí.
