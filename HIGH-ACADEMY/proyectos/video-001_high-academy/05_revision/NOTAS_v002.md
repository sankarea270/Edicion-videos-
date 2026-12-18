# High Academy · vídeo 1 · v002 (18-12-2026)

Pedidos del usuario sobre v001:
1. **Pausas largas entre uniones**: cada toma traía ~0,9 s de silencio al inicio y ~1 s al final. Ahora cada toma se recorta a su voz
   con 0,08 s de aire (`montar_edl.py`, `edl.json`). Los tiempos de Parakeet/Whisper estaban corridos (empezaban en 0): se realinearon
   a la voz real por energía (`01_transcripcion/*_alineado.json`); subtítulos y efectos van ahora sincronizados.
2. **Memes peruanos del usuario, limpios** (sin textos, emojis ni marca de TikTok: solo la imagen del programa, recortada):
   - «Piensa pe, chato, piensa. ¡Estudia, sonso!» (recopilación de 72 s, tramo 62,95–66,55) tras «Asegura tu ingreso a la UNSAAC».
   - «Pero qué ven mis oídos, mano. No lo puedo creer.» (clip del cómico, 1,65–4,95) tras «Soy el Tony Montana de la química».
   Cada meme entra con golpe de zoom y temblor, a lo ancho sobre su copia desenfocada; su audio se iguala a la voz y la música baja.
   Descartados: la recopilación de TikTok de 34 s y la de «¿te lo juras?» tienen groserías o no encajan con el guion
   (guardadas en `02_recursos/memes/` por si sirven en otros vídeos).

Montaje: T1 · meme 1 · T2 · T3 («…de la química») · meme 2 · T3 («y conmigo elevarás tu nivel») · T4 · cierre = 27,8 s.
Audio `mezcla_v002.py`: voz −16 LUFS, memes a la misma sonoridad, música Mixkit de cama, 19 efectos igualados. Total −14,9 LUFS, pico −3,0 dBFS.
check: 0 errores. Render `04_versiones/v002.mp4`.
