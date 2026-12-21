# Audio · High Academy vídeo 3

- Voz: tomas T1V3, T2V3_1 y T3V3 del usuario (`../../../../brutos/video-003/`), unidas por `voz_v001.py`.
  Tratamiento: paso alto 80 Hz, reducción de ruido leve, fundidos de 15 ms y −16 LUFS. En la mezcla va a +3 dB.
- Música: «Summer Fever» de Twisterium (`musica_usuario/twisterium-summer-fever-644053.mp3`), entregada por el usuario
  para este vídeo.
  - Suena desde el primer fotograma, con el tema desde 0 s.
  - Al pasar al cierre salta 22 compases (88 pulsos de 0,51064 s) para que su final real caiga dentro del cierre de 8 s.
  - Se silencia durante el meme.
- Efectos: sintetizados con numpy por `sintetizar_sfx_v001.py` (`sfx_v001/`). Son distintos a los de los vídeos 1 y 2 y
  están afinados a la música (mi menor pentatónica, ~117,5 BPM). No hay efectos de terceros.
- Meme: voz original del clip de Pinterest (`../memes/FUENTES.md`), separada de su música con `separar_voz.py`.
  - Modelo: «Kim_Vocal_2.onnx» de Ultimate Vocal Remover
    (https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models).
  - El modelo no se sube al repositorio.
- Mezcla: `mezcla_v001.py` (instantes de los efectos en `../../03_escenas/reel/momentos_v001.json`, registro en
  `efectos_v001.json`).

## v002

- Voz: se suma la toma T4V3 (ventaja 3). `voz_v002.py` iguala cada toma a −16 LUFS antes de unirlas.
- Música: la misma «Summer Fever» del usuario, más alta a petición suya («súbele el volumen»).
  - Bajo la voz va a −7 dB; en la v001 iba a −12 dB.
  - En el cierre sube 5 dB.
  - Durante el meme baja 10 dB, sin cortarse.
  - Al pasar al cierre salta 66 pulsos.
- Efectos nuevos sintetizados con numpy por `sintetizar_sfx_v002.py` (`sfx_v002/`: rodillo, sello, plop). No hay
  efectos de terceros.
- Mezcla: `mezcla_v002.py`. Los instantes de los efectos están en `../../03_escenas/reel/momentos_v002.json` y el registro
  en `efectos_v002.json`.

## v003

- Voz, música y niveles: los de la v002.
- Efectos: los mismos archivos (`sfx_v001`, `sfx_v002`), reajustados a las animaciones nuevas de `construir_v003.py`
  (60 efectos). Ya no se usan el golpe seco de las medallas ni el rodillo del contador.
- Mezcla: `mezcla_v003.py`. Los instantes de los efectos están en `../../03_escenas/reel/momentos_v003.json` y el
  registro en `efectos_v003.json`.
