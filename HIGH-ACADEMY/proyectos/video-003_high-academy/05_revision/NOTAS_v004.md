# Vídeo 3 · v004

## Pedido del cliente (sobre la v003)

- Cambiar los iconos y los apoyos que acompañan a los textos. Los números 1, 2 y 3 están bien.
- Los demás apoyos deben ser de otros tipos, más dinámicos y profesionales, y no repetir el mismo formato.
- El «35» (alumnos por salón) necesita otro formato, más profesional.
- Guiarse de las referencias de Habita. Nada básico ni robótico.
- Bajar un poquito la música y subir un poco la voz.

## Referencias revisadas

`REFERENCIAS/pinterest/partes`, vídeos 1 a 9:

- cifras enormes con volumen o que cuentan («200Ft», «100,000»);
- pin de ubicación con luz y trazo punteado (ref. 8);
- tarjetas de interfaz y teléfonos (ref. 4);
- iconos de línea que se dibujan.

Solo se toma el lenguaje visual. Paleta, Poppins y logo siguen siendo de High Academy.

## Cambios

Antes, todos los apoyos eran el mismo botón de cristal. Ahora cada uno tiene su propio formato.

| Momento | v003 | v004 |
| --- | --- | --- |
| «de física» | botón azul con átomo | átomo de línea blanca con luz azul: las órbitas se dibujan y los electrones amarillos las recorren |
| «para matricularte» | botón verde con portapapeles | tarjeta de interfaz blanca (ficha) que sube inclinada en 3D; se marca el check verde y se llenan sus líneas |
| «Profesores» | botón azul con birrete | birrete de línea amarilla y blanca que se dibuja; la borla se mece |
| «con alto nivel académico» | botón verde con barras | gráfico de barras con 4 colores de la marca que crecen una tras otra; la flecha blanca sube |
| «GRUPOS REDUCIDOS» | botón verde con personas | sin icono: dos corchetes amarillos se dibujan y se cierran sobre el titular en «reducidos» |
| «solo 35» | rombo verde con etiqueta amarilla | ver abajo |
| «ambiente motivador» | botón naranja con cohete | destello blanco de 4 puntas con luz amarilla; en «motivador» se dibujan y abren sus rayos (más el confeti de estrellas) |
| «del Cusco» | botón rojo con pin | pin rojo con volumen y luz: llega por un trazo punteado, baja y emite ondas de ubicación en «Cusco» |

**«solo 35»**

- Cifra grande con volumen: cara verde con extrusión, como «200Ft» de la ref. 8.
- Cuenta de 0 a 35 mientras lo dice.
- Encima, «solo» en cursiva azul.
- Al lado, 35 figuras de alumno (7 × 5) que se encienden con los colores del logo al ritmo del contador.
- El dato lo dice la voz.

**Sin cambios:** los rombos 1, 2 y 3 con la etiqueta «número», los títulos grandes, las transiciones, el meme, el cierre y los efectos de sonido.

## Audio (`mezcla_v004.py`)

- Voz: +3 → +4,5 dB.
- Música: −7 → −9,5 dB respecto de la voz, es decir, 1 dB más baja en absoluto. Ahora la voz destaca 2,5 dB más sobre la música.
- Tramo hablado: −12,3 LUFS (v003: −12,5).
- Cierre: −14,7 LUFS (v003: −13,8).

## Control de calidad

- **`check`:** 0 errores.
- **Contraste:** quedan 2 avisos de «solo» y «35» muestreados durante su entrada desenfocada. Después «solo» pasó a azul; «35» es verde con extrusión sobre la pared blanca.
- **Snapshots revisados:** átomo, ficha, birrete, barras, corchetes, 35, destello, pin y cierre.
- **Render:** `--quality delivery --crf 12` → `04_versiones/v004.mp4`.
  - 1080×1920, 33,47 s, ~21,7 Mbps.
  - −12,7 LUFS, pico −3,7 dBFS.
