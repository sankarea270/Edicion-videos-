# Prestaclick · vídeo 5 — «¿Necesitas un poco de dinero extra?»

**Brutos:** `PRESTACLICK/brutos/video-005/`, subidos por el usuario el 20-12-2026 (solo lectura, no se suben a GitHub).
- Tomas de cámara: T1V5, T2V5, T3V5, T5V5 y T6V5 (2160×3840, 30 fps).
- T4V5_off es voz en off (árboles y plaza grabados con el móvil). Solo se usa su audio.

**Transcripción:** Whisper medium y Parakeet v3, en español (`01_transcripcion/`).
- Los tiempos de las palabras clave se comprobaron con la energía de la voz:
  - banda 200–3500 Hz para vocales;
  - banda 3–12 kHz para las consonantes finales.
- Correcciones evidentes: gaso → gasto, Ylo → Y lo, PrestaClick → Prestaclick, cuanto → cuánto, o → ¿o, liquidez. → liquidez?
- Whisper junta «tú,¿necesitas» y «pendiente,¿necesitas»; se separan en el silencio que mide la energía.

**Guion montado:**
> ¡Oye, tú! ¿Necesitas un poco de dinero extra? Tal vez tienes un gasto pendiente, ¿necesitas hacer una compra?
> ¿O simplemente necesitas liquidez? Porque sabemos que tu tiempo vale, te ofrecemos una atención rápida, personalizada
> y sin complicaciones innecesarias. Y lo mejor es que puedes cotizar tu artículo desde tu celular sin compromiso.
> Somos Prestaclick, escríbenos y conoce cuánto podemos prestarte.

**Montaje:** `montar_edl.py` genera `edl.json`. Son 23,80 s de voz + 3,5 s de cierre = 27,30 s.

| Segmento | Toma | Recorte (s) |
|---|---|---|
| 1 | T1 | 0,54–3,36 |
| 2 | T2 | 0,58–3,70 |
| 3 | T3 | 0,50–2,50 |
| 4 | T4 off | 0,24–6,94 |
| 5 | T5 | 0,44–5,44 |
| 6 | T6 | 0,78–4,54 + 0,40 s congelado |

- Cada toma sigue 0,2–0,3 s en silencio tras la última palabra, para que el último titular se lea antes de la transición.
- T6 acaba a 4,55 s (no hay más grabación). Su último fotograma se congela 0,40 s para que «prestarte» se lea antes del zoom del isotipo.
  Esa cola queda casi toda bajo el isotipo.

## v001 (20-12-2026) — APROBADA
- Aprobada por el usuario el 20-12-2026 → `PRESTACLICK/entregas/prestaclick_video-005_v001.mp4`.
- **Pedido:** «Bien ahora pasemos a otro vídeo el trabajo como siempre ya sabes», es decir, el mismo trabajo que en los vídeos 1–4.
- **Estilo de marca igual que en los vídeos 1–4:**
  - Rubik y la paleta #021242 #002BE8 #DEF989 #CAD2F8 #F8F7F4.
  - Titulares arriba: frase pequeña + palabra grande, con la caja lima.
  - Lo secundario a la altura del ombligo, con velo azul noche.
  - Isotipo, logo e imagen de cierre del cliente.
  - Sin subtítulos básicos. Sin cifras: solo lo que dice la voz y el número de la imagen de cierre (917 661 758).
- **Animaciones nuevas:**
  - S1: recuadro de enfoque y punch-in de cámara en «¡oye, tú!»; billetera de la que sale el billete («dinero»);
    «+» y monedas en «extra?».
  - S2: post-it que se pega con la etiqueta «PENDIENTE» («gasto»); carrito que entra rodando y recibe bolsa y caja («compra?»).
  - S3: esfera de cristal que se llena de líquido lima y salpica en «liquidez?».
  - S4: escena gráfica crema con cuadrícula de puntos y orbes, sobre la voz en off.
    - Cronómetro cuya aguja recorre la esfera en «tiempo» y caja «vale».
    - Timbre de recepción que cae y suena en «atención».
    - Pegatinas «Rápida» y «Personalizada».
    - Pila de trámites que el viento se lleva («sin complicaciones innecesarias») y check lima.
  - S5:
    - Confeti en «mejor».
    - Balanza que duda en «cotizar», recibe el artículo y se equilibra con un check.
    - Celular con señal.
    - Cadena que se rompe en «compromiso».
  - S6:
    - Botón con el isotipo que se abre en el logo («somos Prestaclick»).
    - Avión de papel con estela en «escríbenos» y píldora con el número de la imagen de cierre.
    - Deslizador con el isotipo que llega al final en «prestarte».
    - El isotipo despega del deslizador y llena la pantalla de azul.
- **Transiciones nuevas:**
  - persiana horizontal y persiana vertical;
  - whip pan con estelas de velocidad;
  - cuadrícula crema, lavanda y lima;
  - giro 3D de tarjeta;
  - iris azul que descubre la imagen de cierre.
- **Audio** (`02_recursos/audio/mezcla_v001.py`):
  - Voz limpia (`voz.py`: paso alto, reducción de ruido leve, −16 LUFS) y +1,5 dB.
  - Música pro Mixkit 33 «Motivating Mornings», nueva respecto de los vídeos 1–4 (`02_recursos/audio/musica/FUENTES.md`).
  - 46 efectos Mixkit nuevos, ninguno usado antes ni repetido (`02_recursos/audio/sfx_v5/FUENTES.md`).
- **Check:** 0 errores. Avisos aceptados, los mismos de los vídeos aprobados:
  - titulares en la zona alta;
  - «complicaciones» cerca del borde derecho de YouTube Shorts;
  - «prestarte» dura 1,03 s, menos de los 2 s que pide el check, pero la imagen de cierre lo remata.
- **Render** `04_versiones/v001.mp4`: 1080×1920, 30 fps, 27,30 s, −14,2 LUFS, pico −3,1 dBFS.
  Fotogramas de control en `05_revision/render_v001.jpg`.

## v002 (22-12-2026) — en revisión
- Correcciones del cliente sobre la v001 aprobada: «Seg 0:24 – quitar la parte de la animación del logo "P" que sale; cambiar la
  música de fondo por la subida; subir más y mejorar el volumen de la voz»; entrega en alta resolución.
- Se quitó el zoom a través del isotipo (la «P» azul que crecía y giraba) y el iris azul del cierre. Ahora S6 se funde en un velo
  crema de 0,24 s y la imagen de cierre aparece desde él (0,45 s) con su asentamiento. La perilla del deslizador conserva su
  isotipo pequeño (`construir_v002.py`).
- Música «Pop Pop Music» de Gr0za (archivo del usuario, `02_recursos/audio/musica/usuario_gr0za-pop-pop-music-627566.mp3`), desde el inicio.
- Voz (`mezcla_v002.py`): EQ (250 Hz −2 dB, 3,5 kHz +2,5 dB, agudos +1,5 dB), compresión suave 2,5:1, +4 dB (antes +1,5);
  música 1 dB más baja mientras habla. Tramo hablado −12,0 LUFS (antes −13,8).
- check: 0 errores. Render `04_versiones/v002.mp4` (`--quality delivery --crf 12`): 1080×1920, ~26 Mbps, 27,30 s,
  −12,4 LUFS, pico −2,5 dBFS.

## v003 (29-12-2026) — DESCARTADA (el usuario prefirió quedarse con la v002)
- **Pedido:** «El video v002 de 90 mb […] mejora ese con referencia al último que sacamos. Mejorando efectos transiciones y mas». El último era el vídeo 5 de Habita: se toma su nivel (objetos 3D, transiciones que nacen de los gestos, sonido), con la marca de Prestaclick.
- **Se mantiene de la v002:** mismas tomas, mismo guion y duración (27,30 s), sin la animación de la «P» al final, música del usuario («Pop Pop Music» de Gr0za), sin filtros de color.
- **Cámara** (`montar_v003.py`): la cabeza se midió cada 6 fotogramas y el encuadre la sigue con movimientos suaves; acercamientos en «tú», «extra», «celular» y planos abiertos cuando abre los brazos.
- **Objetos 3D** hechos con Blender (`02_recursos/3d/piezas_v003.py` y `escenas_v003.py`), con desenfoque de movimiento: cartera con billetes y monedas, recibo con sello «PENDIENTE», carrito con bolsas y caja, cinta de dinero que gira alrededor de ella, cronómetro, timbre, papeles, estrella, balanza con mando de consola y monedas, cadena, mensaje, torres de monedas y cursor del logo.
- **Transiciones** (nacen del objeto de cada escena): una moneda tapa el cuadro y gira como una puerta · la cámara persigue al carrito · el dinero se junta en una moneda que se vuelve cronómetro y abre la escena gráfica · los papeles vuelan a cámara y descubren la toma siguiente · se entra por el eslabón que queda libre al romperse la cadena · el cursor hace clic en «prestarte» y la onda abre el cierre («en un click»).
- **Profundidad:** «liquidez?», «mejor», la cinta de dinero y las torres pasan por detrás de ella (`02_recursos/siluetas/silueta_v003.py`).
- **Voz:** limpieza con DPDFNet (`limpiar_v003.py`), timbre igualado entre la solapa y la voz en off y mismo nivel en las seis tomas (`voz_v003.py`). **Mezcla:** `mezcla_v003.py`, 49 efectos, 27 de ellos nuevos (`02_recursos/audio/sfx_v5/FUENTES.md`).
- **Datos:** solo lo que dice la voz y el contacto de la imagen de cierre. Las monedas y billetes son ilustraciones de marca con «S/», sin valores.
- **Para rehacerla:** `texturas_v003.cjs` → `montar_v003.py <trabajo> cam` → `escenas_v003.py` (todas las escenas) → `3d/montar_v003.py` → `montar_v003.py limpia` + `silueta_v003.py` → `montar_v003.py base` (unir las partes en `assets/video/base_v003.mp4`) → `voz_v003.py` → `mezcla_v003.py` → `construir_v003.py`.
- **Control final (29-12-2026):** `hyperframes check` 0 errores; 819 cuadros sin cuadros sueltos ni negros; −12.4 LUFS, pico −2.7 dBFS; hoja de revisión en `05_revision/render_v003.jpg`. Se evitan los últimos cuadros de T3 y tres de T6, que venían movidos de cámara.

## v004 (30-12-2026) — en revisión
- **Pedido:** «Del Seg 0:08 al Seg 0:14 el sonido del audio está medio distorsionado, mejorar la calidad» + «Trabajemos con la versión antes de ese cambio, v002 de 90 MB, quedemos en esa, solo corregir». Parte de la **v002**; la v003 queda descartada.
- **Causa:** ese tramo es la voz en off grabada con el móvil: viento en el micrófono (grave por debajo de 700 Hz, sobre todo 0:08–0:11,5) y 4 golpes que llegaron al tope. Al subir la voz +4 dB en la v002, también subió ese ruido.
- **Arreglo:** `limpiar_v004.py` (crestas reconstruidas, grave del viento fuera, DPDFNet-8) → `mezcla_v004.py` (timbre y nivel igualados al resto de la voz; efectos −3 dB solo en ese tramo). Música, efectos y tiempos de la v002.
- **Comprobado:** fuera de 7,84–14,66 s la mezcla es idéntica a la v002 muestra a muestra. Voz del tramo (DNSMOS, 0–5): fondo 2,57 → 3,8; calidad general (P.808) 3,09 → 3,85. La transcripción recoge todas las palabras. Espectros en `05_revision/audio_v004.png`.
- **Imagen:** la de la v002 copiada sin recomprimir (mismo MD5). Audio AAC a 320 kb/s. `hyperframes check`: 0 errores (`construir_v004.py`).

## v005 (30-12-2026) — en revisión
- **Pedido:** sobre la v004: «en las tomas de off, que solo se rescata el audio, al unir que se oiga de forma natural, fluida con las otras tomas; aumentarle el volumen; que la voz sea sincronizada».
- **Volumen:** en la v004 la voz en off quedó unos 3 dB por debajo de las tomas de cámara (se comparó una medida estéreo con otra mono). Ahora se iguala con la sonoridad momentánea y se sube 0,7 dB más.
- **Unión:** ambiente de plaza continuo bajo la voz en off (ruido con el espectro de las pausas de las propias tomas, −40 dB), fundidos en las uniones y sin el golpe de viento del arranque de T5. «Y sin complicaciones innecesarias» entra 0,10 s después: la pausa con «Y lo mejor» pasa de 0,47 a 0,33 s.
- **Sincronía:** los tiempos de S4 se habían medido con el viento encima; varios textos salían de 0,1 a 0,36 s tarde («tiempo», «vale», «atención», «rápida», «personalizada»). Medidos de nuevo sobre la voz limpia (`construir_v005.py`); también «prestarte» en S6. La voz de las tomas de cámara se adelanta 25 ms (retraso del filtro de `voz.py`): desfase 0 ms con la grabación.
- Diseño, música y resto de escenas: los de la v002. Mezcla: `mezcla_v005.py`. `hyperframes check`: 0 errores.
- Fallo heredado de la v002 corregido: en 1,60 s el billete de la cartera se escondía durante un cuadro antes de salir.
- **Render** `04_versiones/v005.mp4`: 1080×1920, 27,30 s, 90 MB, −12,1 LUFS, pico −3,0 dBFS; sin cuadros sueltos ni negros. Hoja en `05_revision/render_v005.jpg`.
- **Aprendido:** medir los tiempos de las palabras sobre la voz ya limpia, y comparar el volumen entre tomas siempre con la misma medida.
