# Prestaclick · vídeo 6 — «Préstamo rápido y con tranquilidad»

**Brutos:** `PRESTACLICK/brutos/video-006/`, subidos por el usuario el 20-12-2026 (solo lectura, no se suben a GitHub).
- Tomas de cámara: T1V6, T3V6, T4V6, T5V6 y T7V6 (2160×3840, 30 fps).
- T2V6_off (mano contra el cielo) y T6V6_off (cielo de Cusco) son voz en off grabada con el móvil (1280×720 girado).
  Solo se usa su audio, con escenas gráficas encima (como en los vídeos 3–5).
- **T5V6 no se usa:** es la misma toma que T4V6 exportada dos veces (audio idéntico, mismo md5; misma imagen).
- `00_fuente/`: copias de trabajo 1080 (audio) y 1440×2560 (imagen, para reencuadrar sin perder nitidez). No se suben a GitHub.

**Transcripción:** Whisper medium y Parakeet v3, en español (`01_transcripcion/`).
- Los tiempos de las palabras clave se comprobaron con la energía de la voz (200–3500 Hz vocales, 3–12 kHz consonantes)
  y los cierres de las oclusivas. Whisper llega hasta 0,3–0,6 s tarde en T4 y en partes de T1.
- Correcciones evidentes: PrestaClick → Prestaclick; «presta clic.» → «Prestaclick.» (nombre de la marca); y → Y, más → Más al empezar frase.

**Guion montado:**
> Un préstamo no solo debe ser rápido, también tiene que darte tranquilidad. Por eso, en Prestaclick cuidamos tus artículos
> y te damos las herramientas para tener el control de tus créditos. Conoce cuánto tienes que pagar y cuántos días te quedan.
> Y también recibe recordatorios y consulta fotografías de tus artículos. Nosotros mantenemos tus artículos protegidos y bien
> cuidados, en un ambiente de custodia seguro. Más seguridad y más confianza. Así es, Prestaclick.

**Montaje:** `montar_edl.py` genera `edl.json`. Son 24,46 s de voz + 3,5 s de cierre = 27,96 s.

| Segmento | Toma | Recorte (s) |
|---|---|---|
| 1 | T1 | 0,48–4,26 |
| 2 | T2 off | 0,28–5,86 |
| 3 | T3 | 0,00–3,34 |
| 4 | T4 | 0,26–3,74 |
| 5 | T6 off | 0,28–5,42 |
| 6 | T7 | 0,36–3,50 |

- Frases completas; cada toma sigue 0,2–0,46 s tras la última palabra para que el último titular se lea antes de la transición.

## v001 (20-12-2026) — en revisión
- **Pedido:** «te paso material para otro video siguiendo el mismo método de siempre».
- **Estilo de marca igual que en los vídeos 1–5:**
  - Rubik y la paleta #021242 #002BE8 #DEF989 #CAD2F8 #F8F7F4.
  - Titulares arriba: frase pequeña + palabra grande, con la caja lima.
  - Lo secundario a la altura del ombligo, con velo azul noche.
  - Isotipo, logo e imagen de cierre del cliente.
  - Sin subtítulos básicos. Sin cifras ni importes: solo lo que dice la voz y el número de la imagen de cierre (917 661 758).
- **Animaciones nuevas** (ninguna de los vídeos 1–5):
  - S1: el plano pasa de desenfocado a nítido. En «rápido» las letras llegan inclinadas de golpe, la cámara da un golpe de zoom
    y una línea de pulso late deprisa. En «tranquilidad» el pulso se calma en una onda lima que respira, las letras convergen
    despacio y la cámara se abre.
  - S2 (voz en off, fondo de radar azul noche): tarjeta del logo que gira en 3D («por eso, en Prestaclick»).
    - Tres artículos y una campana de cristal que baja a protegerlos («cuidamos tus artículos»).
    - Teléfono que suelta cuatro botones: pago, días, recordatorios y fotos, lo que la voz cuenta después («herramientas»).
    - Perilla de control que gira con un arco lima, sin cifras («control de tus créditos»).
  - S3: lupa que recorre una tarjeta de pago sin importes y marca el pago en «pagar»; reloj de arena que se voltea en «días»
    y empieza a caer la arena («quedan»).
  - S4: notificaciones «Recordatorio» que se apilan con su campana; destello de cámara y fotos instantáneas de artículos
    ilustrados que se abren en abanico («fotografías de tus artículos»).
  - S5 (voz en off, escena azul): escudo hexagonal de panal alrededor de los artículos con insignia («protegidos»).
    - Destellos y brillo («bien cuidados»).
    - Bóveda que guarda los artículos, cierra la puerta en «custodia», gira la rueda y enciende la luz lima con la caja «seguro».
  - S6: la puerta de la bóveda se abre a pantalla completa y aparece ella.
    - Titular en dos pisos con medallas de escudo («seguridad») y corazón con check («confianza»).
    - El logo se estampa como un sello en «Prestaclick».
- **Transiciones nuevas:**
  - tijera diagonal lima y azul;
  - barrido de reloj con manecilla lima;
  - diafragma de cámara;
  - ondas concéntricas lima, azul noche y azul;
  - zoom a la puerta de la bóveda, que se abre a pantalla completa;
  - franjas diagonales que descubren la imagen de cierre.
- **Audio** (`02_recursos/audio/mezcla_v001.py`):
  - Voz limpia (`voz.py`: paso alto, reducción de ruido leve, −16 LUFS) y +1,5 dB.
  - Música pro Mixkit 173 «Better Times are Coming», nueva respecto de los vídeos 1–5 (`02_recursos/audio/musica/FUENTES.md`).
  - 50 efectos Mixkit nuevos, ninguno usado antes ni repetido (`02_recursos/audio/sfx_v6/FUENTES.md`).
- **Check:** 0 errores. Avisos aceptados, los mismos de los vídeos aprobados:
  - titulares en la zona alta;
  - tarjetas «Recordatorio» cerca de los bordes de TikTok y Shorts;
  - «de tus créditos» dura 0,90 s, porque la escena acaba con «créditos»;
  - «así es,» dura 1,27 s, menos de los 2 s que pide el check, pero la imagen de cierre lo remata.
- **Corrección durante la revisión:** los zooms de cámara se hacían desde el centro, porque el origen solo estaba en los valores
  iniciales de GSAP. Ahora `comp6()` lo repite en los finales y el titular «pagar» ya no toca el pelo.
- **Render** `04_versiones/v001.mp4`: 1080×1920, 30 fps, 27,97 s, −14,0 LUFS, pico −3,2 dBFS.
  Fotogramas de control en `05_revision/render_v001.jpg`.

## v002 (22-12-2026) — en revisión
- Correcciones del cliente: «cambiar la música de fondo por la música subida; subir más y mejorar el volumen de la voz»;
  entrega en alta resolución.
- Música «Upbeat Pop Music» de Ikoliks_aj (archivo del usuario, `02_recursos/audio/musica/usuario_ikoliks_aj-upbeat-pop-music-423118.mp3`),
  desde 17,02 s (golpe de entrada del ritmo completo).
- Voz (`mezcla_v002.py`): EQ (250 Hz −2 dB, 3,5 kHz +2,5 dB, agudos +1,5 dB), compresión suave 2,5:1, +4 dB (antes +1,5);
  música 1 dB más baja mientras habla. Tramo hablado −11,7 LUFS (antes −13,6).
- Imagen igual que la v001 (`construir_v002.py` solo cambia el audio). check: 0 errores.
- Render `04_versiones/v002.mp4` (`--quality delivery --crf 12`): 1080×1920, ~27 Mbps, 27,97 s, −12,2 LUFS, pico −3,0 dBFS.

## v003 (28-12-2026) — en revisión
- Correcciones del cliente: «Seg 0:15 cambiar los audífonos por el mando de consola, igual en el Seg 0:18»; «Del Seg 0:17 al Seg 0:22 mejorar
  la calidad de la voz, mejorando los iconos no tan básicos».
- **Mando de consola** en lugar de los audífonos: foto del centro (0:14–0:16) y artículos protegidos (0:17–0:20).
- **Iconos en 3D de verdad**, modelados por código en Blender con la paleta de marca (`02_recursos/3d/`: `piezas.py`, `escenas.py`, `pantallas.cjs`,
  `montar.py`; sin modelos de terceros): celular, mando, cámara, laptop, escudo, corazón y bóveda.
  - 0:17–0:21: los tres artículos entran girando y flotan dentro del hexágono; escudo 3D arriba; la bóveda se abre, los guarda en la balda, cierra la puerta,
    gira la rueda y enciende la luz lima en «seguro».
  - 0:21: la puerta a pantalla completa y su rueda también son 3D. 0:21–0:23: medallas de escudo y corazón en 3D.
  - 0:14–0:16: las tres fotos son fotos de estudio de esos mismos objetos. 0:05–0:06 (campana de cristal): los mismos objetos, para que el estilo sea uno solo.
  - Las pantallas no llevan cifras ni datos: solo el logo e iconos.
- **Voz** (`limpiar_v003.py` con DPDFNet-8 48 kHz, Apache 2.0 → `voz_v003.py` → `mezcla_v003.py`): sin viento en la voz en off de 0:16–0:21 y más clara en todo el vídeo.
  Medida automática (DNSMOS) de ese tramo: global 2,11 → 2,71 y fondo 1,92 → 3,13.
- Sin cambios: tiempos, textos, transiciones, música, los 50 efectos (3 dB más bajos solo bajo las dos voces en off) e imagen de cierre.
- check: 0 errores; avisos aceptados, los mismos de la v001 y la v002.
- Render `04_versiones/v003.mp4` (`--quality delivery --crf 12`): 1080×1920, 30 fps, 839 fotogramas, 27,97 s, 99 MB (~28 Mbps), −12,6 LUFS, pico −3,1 dBFS.
  Los tramos no tocados son iguales a la v002 (solo ruido de compresión). Fotogramas de control en `05_revision/render_v003.jpg`.
