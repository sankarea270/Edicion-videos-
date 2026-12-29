# Efectos · vídeo 5 Prestaclick
- Todos son de Mixkit: `assets.mixkit.co/active_storage/sfx/<id>/<id>-preview.mp3`, descargados el 20-12-2026.
  Licencia gratuita de Mixkit. Cada archivo se llama `mixkit_<id>.mp3`.
- Efectos DIFERENTES, como pidió el cliente. Ninguno de estos se usó en los vídeos 1–4 de Prestaclick:
  - Los vídeos 1 y 2 usaron la biblioteca «SFX 1».
  - El vídeo 3 usó un banco sintetizado y las monedas Mixkit 1993 y 2003.
  - El vídeo 4 usó los 39 de `../../../../video-004_prestaclick/02_recursos/audio/sfx_v4/FUENTES.md`.
- Son 46 efectos, sin repetir ninguno. Solo se guardan los que se usan; las demás candidatas no se copiaron al proyecto.
- Cada efecto se iguala a −13,8 LUFS (máximo con ponderación K) y luego se aplica el bus a −7,2 dB.
  Lo hace `02_recursos/audio/mezcla_v001.py`, y los tiempos quedan en `02_recursos/audio/efectos_v001.json`.

| Escena | Momento | Mixkit id «título en Mixkit» |
|---|---|---|
| S1 | punch-in de cámara en «¡oye, tú!» | 772 «Quick zoom impact» |
| S1 | clic del recuadro de enfoque | 1430 «Camera shutter hard click» |
| S1 | llega la billetera | 1464 «Quick swoosh accent» |
| S1 | sale el billete («dinero») | 1104 «Page turn single» |
| S1 | «+» y caja lima «extra?» | 2364 «Hard pop click» |
| S1 | monedas | 1936 «Magical coin win» |
| S1 | persiana horizontal | 174 «Fast sweep transition» |
| S2 | post-it pegado («gasto») | 2384 «Paper quick slice» |
| S2 | etiqueta «PENDIENTE» | 1364 «Hard typewriter hit» |
| S2 | el post-it cae | 1105 «Big paper page turn» |
| S2 | el carrito entra rodando | 3094 «Skateboard idle movement» |
| S2 | cae la bolsa | 3192 «Egg bubble pop» |
| S2 | cae la caja | 2182 «Wood hard hit» |
| S2 | barrido rápido (whip pan) | 1469 «Flying fast swoosh» |
| S3 | aparece la esfera | 3000 «Liquid bubble» |
| S3 | se llena | 2826 «Pouring water in a glass» |
| S3 | salpicadura en «liquidez» | 1311 «Water splash» |
| S3 | cuadrícula que cubre | 960 «Tile game reveal» |
| S4 | llega el cronómetro | 2605 «Quick air woosh» |
| S4 | la aguja recorre («tiempo») | 1056 «Ticking timer» |
| S4 | botón del cronómetro | 2857 «Gear fast lock tap» |
| S4 | destello y caja «vale» | 221 «Positive interface beep» |
| S4 | timbre de recepción («atención») | 931 «Service bell» |
| S4 | pegatina «Rápida» (rayo) | 2600 «Electricity static power up» |
| S4 | pegatina «Personalizada» | 1124 «Plastic bubble click» |
| S4 | cae la pila de papeles | 2388 «Paper debris pour in office» |
| S4 | el viento se los lleva | 2653 «Papers blowing in the windstorm» |
| S4 | check lima | 952 «Correct answer reward» |
| S4 | giro 3D de tarjeta | 2604 «Deep air woosh» |
| S5 | confeti en «mejor» | 2352 «Magic glitter or particles» |
| S5 | llega la balanza | 1485 «Metal hit woosh» |
| S5 | cae el artículo (cámara) | 1440 «Classic camera click» |
| S5 | caen las monedas | 3187 «Bag of coins touch» |
| S5 | se equilibra, check | 914 «Sci Fi confirmation» |
| S5 | celular | 2578 «Opening software interface» |
| S5 | señal del celular | 911 «Interface hint notification» |
| S5 | aparece la cadena | 2838 «Keys moving and clicking» |
| S5 | se rompe en «compromiso» | 2177 «Metal grill quick hit» |
| S5 | persiana vertical | 164 «Fast sweeping transition» |
| S6 | botón del logo | 2365 «Electric pop» |
| S6 | brillo del logo | 2350 «Magic sparkle whoosh» |
| S6 | avión de papel («escríbenos») | 1491 «Arrow whoosh» |
| S6 | píldora con el número | 2344 «Magic notification ring» |
| S6 | el deslizador avanza | 1049 «Retract clock mechanism» |
| S6 | onda al final («prestarte») | 2544 «Metal button radio ping» |
| S6→S7 | el isotipo despega y llena la pantalla; golpe al abrirse el cierre | 2903 «Movie whoosh impact presentation» |

## Añadidos en la v003 (29-12-2026)
Mismo origen y licencia (Mixkit, gratuita). Ninguno se había usado en otro vídeo de Prestaclick. Los tiempos están en `../mezcla_v003.py` y `../efectos_v003.json`.

| Momento | Mixkit id «título en Mixkit» |
|---|---|
| acercamiento en «tú» | 175 «Short transition sweep» |
| la moneda vuela a cámara y tapa el cuadro | 3183 «Fluttering coin», 1473 «Long hit swoosh» |
| recibo: llega y cae | 2996 «Quick paper crumple sound», 1482 «Ending wind swoosh» |
| segunda bolsa · barrido tras el carrito | 2582 «Quick switch click», 168 «Fast air sweep transition» |
| el dinero sube y gira · se recoge en una moneda | 2586 «Magical light sweep», 2343 «Cinematic whoosh magic gust» |
| cronómetro: aparece · «vale» | 1064 «Watch clock knob spin», 1791 «Cooking bell ding» |
| cae el timbre · «rápida» · «personalizada» | 3158 «Thin metal plate drop», 2589 «Shot light energy flowing», 3062 «Magic wand sparkle» |
| hojas a cámara · se abren | 1097 «Turning the newspaper big page», 1471 «Cinematic wind swoosh» |
| estrella · mando en la balanza · todo entra en el celular | 871 «Fairy magic sparkle», 3138 «Metal bar movement hits», 868 «Fairy teleport» |
| la cadena se rompe · el eslabón viene a cámara | 833 «Metal hammer hit», 3024 «Meteor whoosh» |
| brillo del logo · torres de monedas · clic · cierre | 2638 «Magic transition sweep presentation», 1939 «Coins handling», 1989 «Money bag drop», 1113 «Mouse click close», 2902 «Movie impact intro presentation» |
