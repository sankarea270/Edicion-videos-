# Audio · High Academy vídeo 2

- Voz: tomas T1–T3 del usuario (`../../../../brutos/video-002/`), unidas por `voz_v001.py` (sin pausas largas), +3 dB en la mezcla (nivel del vídeo 1 v005).
- Música: «Games Worldbeat» de Mixkit (https://mixkit.co/free-stock-music/, id 466), licencia gratuita de Mixkit. Distinta a la del vídeo 1 («Mi Gente»).
- Efectos (Mixkit, licencia gratuita, https://mixkit.co/free-sound-effects/), ninguno repetido del vídeo 1:
  arrow whoosh (1491), cinematic whoosh fast transition (1492), explainer video pops whoosh (3005), metallic boing hit (2895),
  funny squeaky toy hits (2813), medieval show fanfare announcement (226, recortada a 2,2 s), correct answer reward (952),
  silly pop cluster (2359), soft quick punch (2151), cartoon toy whistle (616), revealing bonus notification (958), metal hit woosh (1485).
  Descargados sin usar en v001: clown horn at circus (715), game show uplifting (944).
- Memes: audio original de los clips del usuario (`../memes/`), igualado a la voz.

## v002 (efectos acordes con la música)
Mixkit, licencia gratuita: hand tribal drum (562), tribal dry drum (558), toy drums and bell ding (560), bad joke drums (2893),
drum bass hit (2294), fast small sweep transition (166), short transition sweep (175), bubble pop up alert (2357),
dry pop up notification (2356), message pop alert (2354), tribal ritual drums (567, recortado a 1,6 s).
Siguen de v001: correct answer reward (952), revealing bonus notification (958). Descargados sin usar: joke drums (578),
spring metal hit (2302), funny cartoon tones (2892). Pulso y tonalidad: `ritmo.py` / `ritmo.json`.

## v007 · voces de los memes sin música
- Modelo de separación de voces: «Kim_Vocal_2.onnx» de Ultimate Vocal Remover (https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models).
  No se sube al repositorio (66 MB); `separar_voz.py` lo usa con onnxruntime. Solo procesa el audio de los clips del usuario.

## v009 · memes peruanos nuevos
- Voces de los memes nuevos (Pinterest, ver `../memes/FUENTES.md`) sin música: `separar_voz.py` (mismo modelo Kim_Vocal_2).
- Se usa por fin «clown horn at circus» (Mixkit 715, ya descargado en v001), solo su primer toque (0,3 s), al terminar «¿…una payasada?».
- Mismo tema y mismos efectos que v008, corridos en pulsos enteros (mezcla_v009.py). En «¡a bailar!» vuelve la música del reel con un tambor de mano (562).
