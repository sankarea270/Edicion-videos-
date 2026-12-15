# Fuentes de los recursos nuevos de la v002

Todos los recursos de Mixkit (mixkit.co) se descargaron el 2026-12-15 y están cubiertos por la licencia gratuita de Mixkit,
que permite el uso comercial en vídeos sin atribución: https://mixkit.co/license/

## Tomas de apoyo (02_recursos/broll → 03_escenas/reel/assets/video/broll)
Son tomas ilustrativas: no se presentan como propiedades, clientes ni operaciones de Habita.pe.
| Archivo | Mixkit | Uso en el vídeo |
| --- | --- | --- |
| mixkit_48394.mp4 → b_dron_casas.mp4 (7,0–8,6 s) | «Flying over suburban houses with quiet streets» (48394), 720p | 0:03 «vender su propiedad?» |
| mixkit_99896.mp4 → b_llamada.mp4 (0,3–3,0 s) | «A young man talking on his mobile phone…» (99896), 1080p | 0:17 «nosotros nos encargamos de todo el proceso» |
| mixkit_12877.mp4 → b_trato_llaves.mp4 (10,7–12,4 s) | «Slow motion offer of house key and handshake» (12877), 720p | 0:20 «concretamos la venta» |
| mixkit_15773.mp4 | «Closeup of business people shaking hands outside» (15773) | Alternativa, sin usar |
Los archivos *_fondo.mp4 son las mismas tomas desenfocadas con FFmpeg para el fondo de la tarjeta.

## Música (02_recursos/audio/musica)
- 173.mp3 «Better Times are Coming» (Mixkit, id 173): la que se usa.
- 101.mp3 «Smooth Grooves» y 1167.mp3 «Close Up»: alternativas, sin usar.

## Efectos de sonido (02_recursos/audio/mixkit_sfx)
1490 Fast whoosh transition · 166 Fast small sweep transition · 3115 Fast transitions swoosh · 1464 Quick swoosh accent ·
772 Quick zoom impact · 2903 Movie whoosh impact presentation · 2364 Hard pop click · 2357 Bubble pop up alert notification ·
3005 Explainer video pops whoosh light pop · 1993 Clinking coins · 2003 Coins sound · 1989 Money bag drop ·
2354 Message pop alert · 3124 Modern technology select (1492, 1143, 2531, 2900: descargados, sin usar).
Colocación exacta: 02_recursos/audio/efectos_v002.json (generado por mezcla_v002.py).

## Tipografía
Poppins 300/400/600/800/900 (SIL Open Font License), paquete npm @fontsource/poppins 5.3.1 → 03_escenas/reel/assets/fonts/.

## Material del usuario
- T2–T6 con color: subidos por el usuario desde la app el 2026-12-15 (4K 2160×3840, ya etalonados y reencuadrados).
  Copia protegida en brutos/video-003_material-v3/subidos-app/ (no va a GitHub). Escalados sin tocar el color a
  00_fuente_1080_color/. Audio idéntico a los originales (desfase 0 ms, correlación 1,000).
- foto-presentadora.jpg: fotograma de T2 con color (1,0 s). cierre-fondo.jpg: fotograma de T6 con color (4,6 s).
- logo-habita-recorte.png / logo-habita-blanco-recorte.png: logos oficiales recortados a su contenido (misma imagen).

## v004 — efectos de sonido del usuario (Google Drive «SFX 1»)
- Carpeta Drive «SFX 1» (compartida con el usuario). 41 archivos descargados a `02_recursos/audio/drive_sfx/`
  (renombrados en minúsculas; nombre original: p. ej. `woosh_2.wav` = «Woosh 2 (0-02).wav»,
  `subbass_2_hybrid.wav` = «MA_Beison_Cinematic_Sub_Bass_Boom_2_Hybrid.wav», `garna_pop_02.wav` =
  «MA_GarnaVutka_Bright_Pops_And_Whooshes_02.wav», `flash_light_1.wav` = «MA_BANT_Camera_Flash_Light_Transition_1.wav»…).
- Cada evento usa un archivo distinto (lista en `02_recursos/audio/efectos_v004.json`).
- Monedas (0:01 y 0:22–0:23) siguen siendo Mixkit 1993/1989/2003: en «SFX 1» no hay ningún sonido de dinero.

## v005 — audio enviado por el usuario (`02_recursos/audio/usuario/`)
- `musica_fondo_AUD-20261215-WA0031.mp3` (música de fondo), `Riser_1.wav` (inicio), `shutter_6/12.wav`
  (MA_SBProductions_CameraShutterCollection), `mouse_click_1/2/3/5.wav`, `bant_clicks_4.wav`,
  `typewriter_3.wav` (MA_SerhiiSopko_MechanicalTypewriterSound_3; se usa el tramo 0.15–0.90 s: `typewriter_3_corte.wav`).
  El «MA_BANT_Modern_Clicks_And_Beeps_7» enviado es idéntico a `drive_sfx/bant_clicks_7.wav` (ya en uso, 0:11.4).
