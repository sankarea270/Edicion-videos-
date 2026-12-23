# AtuqCode · Vídeo 1 · Promo de servicios

**Pedido (23-12-2026):** «crear un vídeo fuera de todo lo trabajado, de AtuqCode, promocionando nuestros servicios, de 30 a 40 s,
incluye música de fondo, voz hombre, somos de Cusco», con 4 referencias de Pinterest.

## v001 (en revisión)
- 35,8 s · 1080×1920 · 30 fps · voz de hombre + música + efectos suaves.
- **Guion** (frases propias de la web): Tu negocio puede ser increíble, pero si nadie lo encuentra… es invisible. / Somos Atuq Code, estudio de
  software y diseño, desde Cusco. / Páginas web rápidas y claras. Tiendas en línea abiertas a toda hora. Aplicaciones en la mano de tus clientes.
  Experiencias en 3D que hacen memorable a tu marca. Y automatizaciones que trabajan por ti. / Curiosos como un gato, precisos como el código. /
  ¿Tienes una idea? Cuéntanosla, aunque todavía no tenga forma. / Escríbenos: atuqcode.com.
- **Escenas:** tienda que desaparece al buscarla → «invisible» → agujero negro de la web con el logo dentro → muro inca con la piedra de los
  doce ángulos en azul y el gato encima → (la piedra se convierte en el fondo) web real en un portátil → tienda en línea que gira el cartel a
  «abierto» → app en la mano → gato de alambre que se vuelve sólido → máquina que convierte piedras en cubos azules → póster azul con la sombra
  del gato → masa sin forma que se vuelve esfera → escríbenos → cierre con contacto.
- **Voz:** sintética (Qwen3-TTS VoiceDesign, Apache-2.0), creada desde una descripción escrita; no imita a ninguna persona.
  Montaje en `01_transcripcion/monta_voz.py` (cortes sobre los pulsos de la música, 124 ppm).
- **Música:** Mixkit 623 «Deep Urban», Eugenio Mininni (licencia gratuita de Mixkit, uso comercial). El bajo entra en «Somos Atuq Code».
- **Efectos:** banco del usuario, 22 LU por debajo de 0 y siempre bajo la voz. Mezcla en `02_recursos/audio/mezcla_v001.py`.
- **3D:** objetos propios en Blender (`02_recursos/3d/esc.py`); gato = modelo `atuq_cat.glb` de la web; agujero negro = shader de la web.
- **Imagen real usada:** mano con móvil de Mixkit 42636 en blanco y negro (toma de recurso, no es un cliente). La app y la tienda que se ven son
  ejemplos ilustrativos rotulados «tu negocio». La pantalla del portátil es una captura real de atuqcode.com.
- **No se usó:** Ladera ni Forge (son demos, no clientes), la promoción del 10 % (vence el 31-12-2026), cifras ni precios.
- **Control de calidad del render** (`04_versiones/v001.mp4`, 40,6 MB, no está en git): 1080×1920, 30 fps, 35,8 s, −14,2 LUFS, pico −1,4 dBFS,
  `check` con 0 errores. Transcrito el audio final: coincide con el guion; el reconocedor escribe la marca como «a TuCode» / «TatuCode»
  (nombre propio). Pendiente de que el usuario confirme la pronunciación de «Atuq Code».
- Avisos aceptados: contacto del cierre entre y 1214 y 1420 (el margen más estricto de Reels/TikTok lo marca), y «a tu marca» 0,6 s en pantalla (lo dice la voz).

## v002 · Navidad (enviada, en revisión)
**Pedido (23-12-2026):** «me gusta pero podrías darle el toque navideño, estilo navideño, recuerda que es Navidad; al final no incluyas el número, solo redes y demás».
- **Igual que v001:** guion, tiempos, tipografía, música y composición. Dura 36,8 s (1 s más por el saludo).
- **3D navideño** (`02_recursos/3d/navidad/`: `nav.py` con las piezas, `patch.py` crea `esc_nav.py` desde `esc.py`): gorro rojo en el gato (cuelga del hueso de la cabeza),
  tienda con nieve, luces, corona y arbolito, muro nevado con luces, portátil y máquina con gorro, regalos azules con lazo, esfera convertida en adorno.
- **Composición** (`03_escenas/reel_v002/construir_v002.py`): nieve en toda la pieza (casi invisible sobre los textos), guirnaldas de luces en el contacto y el cierre, logo con gorro.
- **Cierre:** «feliz navidad», atuqcode.com, Instagram @atuqcodesite, Facebook «Atuq Code» y Cusco, Perú. **Sin número de teléfono.** Redes tomadas de `social.ts` de la web.
- **Audio** (`mezcla_v002.py`): cascabeles y caja de música propios con «Jingle Bells» (J. L. Pierpont, 1857, dominio público); bajan solos mientras se habla.
  «¡Feliz Navidad!» con la misma voz sintética (Qwen3-TTS Base usando como referencia nuestra propia toma `na1.wav`, `gen_navidad.py`).
- **Control de calidad del render** (`04_versiones/v002.mp4`, 48,9 MB, no está en git): 1080×1920, 30 fps, 36,8 s, −14,1 LUFS, pico −1,3 dBFS, `check` con 0 errores,
  sin cuadros negros ni congelados; transcrito el audio final: coincide con el guion y termina en «Feliz Navidad».
- Para regenerar el 3D: `patch.py` → `esc_nav.py`, `cola.sh` y `cola2.sh` (≈1 h 15), `codificar_nav.py` y `construir_v002.py`.
