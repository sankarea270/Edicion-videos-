# Vídeo 3 · v002

## Pedido del cliente (sobre la v001)

Llegó la toma nueva `T4V3.mp4` con este mensaje, junto a una captura de la v001 en «el ZORRO de física» (0:01):
«Te falta el número 3 en la imagen; ordena los espacios y añade animaciones de entrada a los textos grandes como zorro;
la música que te pasé también inclúyela, súbele el volumen».

| Pedido | Qué se hizo |
| --- | --- |
| Falta el número 3 | Ventaja 3 con T4V3, con su medalla «3» verde y su etiqueta «número», como la 1 y la 2. |
| Ordenar los espacios | Retícula fija para todas las escenas (ver «Espacios»). |
| Entradas de los textos grandes | Cada título grande tiene su animación propia y visible (ver «Entradas»). |
| Música más alta | Cama a la voz −7 dB (antes −12 dB), +5 dB en el cierre, sin cortes durante el meme. |

## Montaje (edl.json, 25,46 s de voz + 8 s de cierre = 33,46 s)

| Tramo | Contenido | Duración |
| --- | --- | --- |
| T1V3 | «Yo, Miguel Ugarte, el zorro de física, te doy tres ventajas para matricularte en High Academy.» | 5,69 s |
| Meme | Patacláun «¡La curiosidad me está matando!» (sin cambios) | 1,64 s |
| T2V3_1 | «Número 1. Profesores top con alto nivel académico.» | 3,59 s |
| T3V3 | «Número 2, fichas y boletines actualizados.» | 3,24 s |
| T4V3 (a) | «Número 3, grupos reducidos, solo 35 alumnos por salón, y un ambiente motivador.» | 6,48 s |
| T4V3 (b) | «No lo olvides, te espero en la academia más exclusiva del Cusco: High Academy.» | 4,82 s |
| Cierre | Cierre de 8 s del vídeo 2 v014+ (aprobado), igual | 8 s |

- T4V3 se transcribió con Whisper medium en español. El modelo `small.en` que eligió `hyperframes transcribe` por
  defecto se descartó, porque la regla prohíbe los modelos `.en`.
- Cada frase se ubicó transcribiendo los tramos entre pausas, y cada sílaba por los valles de energía
  (`alinear_palabras.py`).
- Única corrección del texto: «sólo» → «solo».
- T4V3 se corta en la pausa de 0,4 s antes de «No lo olvides», para pasar a un plano más corto.
- Todo lo que se muestra lo dice la voz: «35 alumnos por salón», «Cusco».

## Espacios (lo que pedía la captura)

En la v001, la etiqueta «el» pisaba la Z de ZORRO, ZORRO iba casi de borde a borde, la medalla «3» y el logo tocaban el
borde de arriba y cada icono flotaba en un sitio distinto. En la v002 la retícula es la misma en todas las escenas:

- **Márgenes laterales:** al menos 80 px.
  - ZORRO pasa de 280 a 240 px y queda con unos 130 px de margen a cada lado.
- **Franja de cabecera (y 170–470), por encima de la cabeza:**
  - «número» + medalla van centradas como un solo grupo; en la v001 iban separadas a izquierda y derecha.
  - «el» va centrada encima de ZORRO, con unos 40 px de aire.
  - También van aquí: 3 VENTAJAS como grupo centrado, TOP, «solo 35», «¡NO LO OLVIDES!», «más EXCLUSIVA» y el logo.
  - El logo de T1 se movió a y = 120 para no tocar el borde.
- **Franja de subtítulo (centro y = 1245, sobre el velo):** el icono 3D va en línea con el texto, a su izquierda, y ambos
  forman un solo bloque centrado.
- **Último plano:** el acercamiento se ancla a lo alto de la cabeza, para que los títulos de arriba no la toquen.

## Entradas de los títulos grandes

| Título | Entrada |
| --- | --- |
| ZORRO | Las letras caen desde arriba, girando, y rebotan una a una; luego salen subiendo en cascada. |
| 3 VENTAJAS | Una barra amarilla barre de izquierda a derecha, revela las letras y se recoge hacia la derecha. |
| TOP | Cae enorme y desenfocado, golpea (con golpe de zoom) y suelta dos ecos de contorno. |
| GRUPOS / REDUCIDOS | GRUPOS: las letras suben con rebote. REDUCIDOS: las letras llegan separadas y se juntan («se reducen»). Va con un icono de grupo de personas. |
| solo 35 | Contador de rodillo 00 → 35 con rayos de los 8 colores del logo y un golpe de zoom al llegar. |
| ¡NO / LO / OLVIDES! | Tres sellos que se estampan, uno por palabra, al ritmo de la voz. |
| más EXCLUSIVA | Etiqueta amarilla «más» y letras que giran en 3D una a una. |
| Cusco | Un pin de ubicación cae con rebote junto a «más exclusiva del Cusco». |
| High Academy | El logo entra girando con confeti de estrellas, y de su centro nace el iris de estrella hacia el cierre. |

- **Ambiente motivador:** cohete naranja y confeti de estrellas.
- **Transiciones:**
  - Nueva: barrido vertical con desenfoque (ventaja 2 → ventaja 3).
  - Nueva: salto a plano corto con destello (→ «No lo olvides»).
  - El iris de estrella ahora sale del logo.
  - Las demás siguen como en la v001.

## Audio (voz_v002.py, mezcla_v002.py, sintetizar_sfx_v002.py)

- **Voz:**
  - Cada toma se iguala a −16 LUFS antes de unirlas, porque «No lo olvides…» se dijo unos 4 dB más bajo.
  - Medida por tramos: −15,9 a −17,0 LUFS.
- **Música «Summer Fever» (del usuario), más alta:**
  - Bajo la voz va a −7 dB; en la v001 iba a −12 dB.
  - En el cierre sube 5 dB.
  - Durante el meme baja 10 dB en vez de cortarse.
  - Al pasar al cierre salta 66 pulsos, para que su final real caiga dentro del cierre.
- **Efectos:** 55 en total, los de `sfx_v001` más tres nuevos de `sfx_v002`:
  - rodillo: el contador;
  - sello: «¡NO LO OLVIDES!»;
  - plop: el pin de Cusco.
- **Mezcla:**

  | Tramo | Sonoridad |
  | --- | --- |
  | T1 | −12,6 |
  | Meme | −11,1 |
  | Ventaja 1 | −12,0 |
  | Ventaja 2 | −12,1 |
  | Ventaja 3 | −12,4 |
  | «No lo olvides…» | −13,1 |
  | Cierre | −13,6 |

  - Total: −12,7 LUFS, pico −1,5 dBFS.

## Control de calidad

- **`npx hyperframes check`:** 0 errores. Quedan 5 avisos, los mismos que se aceptaron en la v001:
  - el meme y su fondo desenfocado usan el mismo vídeo;
  - dos tweens solapados del logo del cierre;
  - desborde del acercamiento del cierre;
  - la última línea, «High Academy», antes del cierre de 8 s.
- **Corregido antes del render:**
  - contraste del «35» (verde oscuro de la marca);
  - los ecos de TOP y las cifras que pasan rodando dejan de contar como texto;
  - «¡NO LO OLVIDES!» se mantiene 1,2 s;
  - rayos de las medallas sin `z-index` negativo.
- **Snapshots revisados en 42 momentos.** Arreglado tras verlos:
  - el «35» rozaba el pelo: más arriba y más pequeño;
  - «¡NO LO / OLVIDES!» tenía las líneas pegadas;
  - «EXCLUSIVA» y el logo tocaban la cabeza: más arriba, con el acercamiento anclado a la cabeza.
- **Render:** `--quality delivery --crf 12` → `04_versiones/v002.mp4`.
  - Vídeo: H.264, 1080×1920, 30 fps, 33,47 s, ~21,7 Mbps.
  - Sonido del render: −12,8 LUFS y pico −4,2 dBFS (AAC).
  - Revisado sobre el MP4 final en 12 momentos clave: ZORRO cayendo, barra de VENTAJAS, ecos de TOP, «número 3»,
    GRUPOS REDUCIDOS, contador «35», cohete, sellos, EXCLUSIVA, logo con confeti y cierre.
