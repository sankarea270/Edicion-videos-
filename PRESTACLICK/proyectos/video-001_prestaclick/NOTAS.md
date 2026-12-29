# Prestaclick · vídeo 1 — «¿Tienes un negocio y te falta capital…?»

- Originales (solo lectura, no se suben): `PRESTACLICK/brutos/video-001/` — T1V1, T3V1–T7V1 (4K vertical), «T2V1 off» (4K, la mano y
  luego el cielo: se usa su voz y solo los 2 primeros segundos de imagen), música `the_mountain-new-pop-131377.mp3` (enviada por el usuario).
- Copias 1080×1920: `00_fuente/`. Color sin tocar.
- Transcripción: Whisper medium en español, recortando el silencio inicial y sumando el desfase (`01_transcripcion/`).
  Correcciones evidentes: «precemos» → préstamos, «$2,000» → dos mil, «PrestaClick/clic» → Prestaclick/click, «Ylo» → y lo.
- Montaje: `montar_edl.py` → `edl.json` (T1→T7, 29,8 s de voz) + cierre del cliente 3,5 s = 33,3 s.
- Composición: `03_escenas/reel/construir_v001.py` · Voz: `02_recursos/audio/voz.py` · Mezcla: `02_recursos/audio/mezcla_v001.py`.

## v001
Estilo: referencias 01 y 02 del usuario con la marca Prestaclick (Rubik; azul noche, azul eléctrico, lima, crema).
- Titulares arriba (frase pequeña + palabra grande), palabra clave en la caja lima del logo, cursor del isotipo que hace clic
  («más capital», «S/ 2,000», «en un click»). Subtítulos en grupos de 2–3 palabras en píldora azul noche.
- T2 (voz en off): la mano en la plaza y, al subir la cámara, una hoja crema (ref 02) con la lista «más mercadería / más productos /
  más oportunidades de venta» en baldosas azules y lima con iconos dibujados aquí.
- Cifra: «préstamos de hasta dos mil soles» la dice la presentadora (S/ 2,000). Contacto: solo el de la imagen de cierre (917 661 758).
- Cierre: `MARCA/cierre/cierre-prestaclick.png` a pantalla completa.
- Audio: voz −16 LUFS limpia; música del usuario bajo la voz (−7 dB, −4 dB más mientras habla, sube en el cierre);
  67 efectos de la carpeta «SFX 1» (sin repetir), igualados en sonoridad. Total −14,6 LUFS, pico −2,8 dBFS.
- Revisión: titulares sin tocar la cara en ninguna toma (snapshots en `05_revision/snapshots/`).
  Avisos menores aceptados: márgenes de plataforma en la franja superior y subtítulos que siguen el ritmo de la voz.

## v002
- Pedido del usuario: la toma T2 es voz en off: no se muestra la mano, solo se recupera su audio.
- S2 es ahora toda la escena crema (ref 02): «más mercadería» entra grande en el centro y sube a la lista cuando llega
  «más productos»; luego «más oportunidades de venta» y «necesitas más capital». Voz y mezcla iguales (mezcla_v001.wav).
- Generador `03_escenas/reel/construir_v002.py`. Check: 0 errores.

## v003
- Pedido del usuario (0:17): equilibrar y dar ritmo a los iconos de «artículos electrónicos».
- Cuadrícula 2×2 en espejo (celular / laptop arriba, audífonos / cámara abajo), colores en damero azul–lima, entrada en zigzag
  cada 0,25 s sincronizada con «artículos… electrónicos», salida conjunta. «Garantía»: escudo y candado en espejo.
- Audio `mezcla_v002.py`: igual que v001 + un pop para la 4.ª baldosa (68 efectos, sin repetir). Generador `construir_v003.py`.

## v004
- Pedido del usuario: en 0:03.9 se oía una voz de hombre. Era una persona de fondo (tono ~85–100 Hz; la presentadora ~230 Hz):
  la cola de T1 tras «navideña» y el arranque de T2 antes de «más». Se silencian esos tramos con fundidos (`voz_v002.py`):
  silencio de 0:03.55 a 0:04.15, sin tocar ninguna palabra. Mezcla `mezcla_v003.py`; imagen igual que v003 (`construir_v004.py`).

## v005
- Pedido del usuario: seguía la voz de hombre (toma off T2). Análisis de tono de T2: de 0.42 a 0.78 s habla un hombre (~140–180 Hz)
  y hay murmullo hasta 1.30 s; ella empieza «más mercadería» en 1.35 s (~250–330 Hz). Whisper había unido ambas voces.
- T2 se recorta desde 1.30 s (`montar_edl.py`): no queda nada de la voz de hombre. S2 dura 1.05 s menos y sus animaciones y efectos
  se adelantan lo mismo (`construir_v005.py`, `mezcla_v004.py`). Duración total 32,3 s. Check: 0 errores.

## v006
- Pedido del usuario: efectos −15 % y animaciones atenuadas pero dinámicas.
- Efectos: bus a −5,71 dB (×0,85 = −1,41 dB) en `mezcla_v005.py`. Voz y música iguales. Total −14,9 LUFS, pico −3,3 dBFS.
- Animaciones (`construir_v006.py`): rebote back.out 1.8–2 → 1.2–1.4; letras entran desde 36 px y escala 1,1 (antes 60 px y 1,25);
  desenfoques a la mitad; corte con zoom +0,06 y desenfoque 7 px (antes +0,12 y 14 px); destellos 0,35–0,55 (antes 0,6–1);
  baldosas que giran la mitad y flotan 8 px (antes 14); pulso de la caja lima 1,03; subtítulos con entrada más suave.

## v007 (17-12-2026)

Pedido del usuario sobre v006:
- Sin subtítulos básicos (los titulares de arriba ya repiten el texto): se quitó la composición `subtitulos`.
- Lo secundario baja a la franja del ombligo (y≈1080–1300), con un velo azul noche suave solo mientras está:
  logo «por eso en Prestaclick» (0:10), «de hasta S/ 2,000» con cursor, «como garantía» entre candado y escudo (0:16),
  «extra» con el cohete (0:22), «a tu negocio» con la tienda (0:23), el WhatsApp 917 661 758 y «en un click» con cursor.
- Titulares de arriba más pequeños donde se acercaban a la cara («artículos electrónicos», «impulso», «te prestamos»).
- Audio `mezcla_v006`: sin el swoosh de succión de 0:07 (infographic_swooshes), efectos −1,5 dB, música −1 dB, voz +1,5 dB.
- check: 0 errores. Render 04_versiones/v007.mp4: 32,3 s, −14,1 LUFS, pico −2,7 dBFS.

## v008 (29-12-2026)

- Misma composición y audio que la v007 (`construir_v007.py`, `mezcla_v006`); solo cambia el render: `--quality delivery --crf 12` (antes CRF 16).
- Comparada con la v007 fotograma a fotograma: 969 fotogramas, sin diferencias de contenido. check: 0 errores; −14,1 LUFS, pico −2,7 dBFS.
