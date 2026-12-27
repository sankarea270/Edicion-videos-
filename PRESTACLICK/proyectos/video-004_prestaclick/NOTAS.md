# Prestaclick · vídeo 4 — «¿Tienes una cuota por pagar?»

**Brutos:** `PRESTACLICK/brutos/video-004/`, subidos por el usuario el 19-12-2026 (solo lectura, no se suben a GitHub).
- Tomas de cámara: T1V4_2, T2V4_2, T3V4_2, T5V4_2 y T6V4_2.
- T4V4_off es voz en off (mano, árboles y plaza grabados con el móvil). Solo se usa su audio.

**Transcripción:** Whisper medium y Parakeet v3, en español (`01_transcripcion/`).
- Los tiempos de las palabras clave se comprobaron con la energía de la voz:
  - banda 200–3500 Hz para vocales;
  - banda 3–12 kHz para las consonantes finales.
- Correcciones evidentes: cota → cuota, présemos → préstamos, PrestaClick → Prestaclick.

**Guion montado:**
> ¿Tienes una cuota por pagar y todavía no tienes el dinero completo? Para esos momentos existe Prestaclick.
> Una alternativa de préstamos rápidos con garantía electrónica. Porque sabemos que tu tiempo vale, te ofrecemos una atención
> rápida, personalizada y sin complicaciones innecesarias. Además, con nuestra plataforma podrás estar al tanto de tus créditos
> y de tus próximas fechas de pago. Así que ya sabes, si necesitas dinero, te prestamos en un click.

**Montaje:** `montar_edl.py` genera `edl.json`. Son 23,92 s de voz + 3,5 s de cierre = 27,42 s.

| Segmento | Toma | Recorte (s) |
|---|---|---|
| 1 | T1 | 0,47–3,66 |
| 2 | T2 | 0,42–2,68 |
| 3 | T3 | 0,47–3,55 |
| 4 | T4 off | 0,33–6,76 |
| 5 | T5 | 0,32–5,98 |
| 6 | T6 | 0,52–3,82 |

- T4 y T6 se cortan después de la consonante final, para no comerse la «s» de «innecesarias» ni la «k» de «click».
- T5 y T6 siguen 0,3 s en silencio para que «de pago» y «click» se lean.

## v001 (19-12-2026) — en revisión
- **Pedido:** «organiza y usa efectos de sonidos diferentes… música pro siguiendo el mismo estilo de prestaclik».
- **Estilo de marca igual que en los vídeos 1–3:**
  - Rubik y la paleta #021242 #002BE8 #DEF989 #CAD2F8 #F8F7F4.
  - Titulares arriba: frase pequeña + palabra grande, con la caja lima.
  - Lo secundario a la altura del ombligo, con velo azul noche.
  - Cursor del isotipo e imagen de cierre del cliente.
  - Sin subtítulos básicos. Sin cifras: solo lo que dice la voz.
- **Animaciones nuevas:**
  - S1: recibo impreso con sello «POR PAGAR»; billete en piezas al que le falta una.
  - S2: subrayado a mano en «momentos»; logo que gira en 3D con ondas y chispas.
  - S3: velocímetro con la aguja al máximo en «rápidos»; teléfono conectado con circuitos y candado en «garantía electrónica».
  - S4: escena gráfica, un estudio azul con haces, sobre la voz en off. Reloj que gira y se convierte en moneda con el isotipo
    («tu tiempo vale»). Tarjetas «Rápida», «Personalizada», «Sin complicaciones» con check. Lío de líneas que se convierte
    en una recta («innecesarias»).
  - S5: app de la marca en el teléfono. Sincroniza, muestra «Mis créditos» con barras de avance, la semana con el día marcado
    y el aviso «Próximo pago» con campana.
  - S6: abanico de billetes en «dinero»; clic del cursor con onda en «click».
- **Transiciones nuevas:** cortina lima diagonal con el isotipo, barrido vertical con desenfoque y puertas azul noche.
- **Audio** (`02_recursos/audio/mezcla_v001.py`):
  - Voz limpia (`voz.py`: paso alto, reducción de ruido, −16 LUFS) y +1,5 dB.
  - Música pro Mixkit 726 «Uplifting Bass», nueva respecto de los vídeos 1–3 (`02_recursos/audio/musica/FUENTES.md`).
  - 39 efectos Mixkit nuevos, ninguno usado antes ni repetido (`02_recursos/audio/sfx_v4/FUENTES.md`).
- **Check:** 0 errores. Avisos aceptados, los mismos de los vídeos aprobados:
  - titulares en la zona alta;
  - «Sin complicaciones» cerca del borde derecho de TikTok;
  - «te prestamos en un click» dura menos de 2 s, pero la imagen de cierre lo repite.
- **Render** `04_versiones/v001.mp4`: 1080×1920, 30 fps, 27,43 s, −14,1 LUFS, pico −3,1 dBFS.
  Fotogramas de control en `05_revision/render_v001.jpg`.

## v002 (22-12-2026) — en revisión
- Pedido: «procede con el siguiente vídeo 4, máxima resolución» con la música que pasó el usuario. Mismas correcciones de
  audio que el vídeo 3 v002 (el vídeo 4 no tiene icono de audífonos).
- Música «Summer Fever» de Twisterium (archivo del usuario, `02_recursos/audio/musica/usuario_twisterium-summer-fever-644053.mp3`),
  desde su primer golpe (0,12 s). Es la misma canción que el usuario dio para High Academy vídeo 3.
- Voz (`mezcla_v002.py`): EQ (250 Hz −2 dB, 3,5 kHz +2,5 dB, agudos +1,5 dB), compresión suave 2,5:1, +4 dB (antes +1,5);
  música 1 dB más baja mientras habla. Tramo hablado −11,8 LUFS (antes −13,7).
- Imagen igual que la v001 (`construir_v002.py` solo cambia el audio). check: 0 errores.
- Render `04_versiones/v002.mp4` (`--quality delivery --crf 12`): 1080×1920, ~24 Mbps, 27,43 s, −12,2 LUFS, pico −2,9 dBFS.

## v003 (27-12-2026) — en revisión
- Pedido: «Del Seg 0:08 al Seg 0:14 el sonido del audio está medio distorsionado, mejorar la calidad. y mejora la voz».
- Causa: ese tramo (8,53–14,96 s) es la voz en off grabada con el móvil. Tenía golpes de viento en el micrófono, los más fuertes en «vale, te ofrecemos»,
  y el filtro `afftdn` de `voz.py` dejaba huecos en los agudos entre palabras. No había recorte de picos ni exceso del limitador final.
- Voz nueva en todo el vídeo: `limpiar_v003.py` (red neuronal DPDFNet-8 48 kHz, Apache 2.0; solo atenúa lo que no es voz) → `voz_v003.py` (menos caja a 480 Hz, más claridad y aire,
  la voz en off igualada al timbre del micro de solapa con +4,5 dB a 4,8 kHz, compresión suave, misma sonoridad en las seis tomas) → `mezcla_v003.py`.
- Misma música, mismos 39 efectos y mismos tiempos. En la voz en off, los efectos bajan 3 dB; la música baja 1 dB más mientras se habla en todo el vídeo.
- Medido con DNSMOS (0–5) en ese tramo, solo voz: fondo 2,31 → 4,14; global 2,37 → 3,26. Transcripción de la mezcla: todas las palabras del guion.
- Desfase de la voz con la imagen: 27 ms → 7 ms.
- Imagen: la misma de la v002, copiada sin recomprimir (`-c:v copy`, mismo MD5); audio AAC a 320 kb/s. check: 0 errores.
- Render `04_versiones/v003.mp4`: 1080×1920, 27,43 s, 83 MB, −12,4 LUFS, pico −3,2 dBFS.
