# AtuqCode · Vídeo 1 · Promo de servicios

**Pedido (23-12-2026):** «crear un vídeo fuera de todo lo trabajado, de AtuqCode, promocionando nuestros servicios, de 30 a 40 s,
incluye música de fondo, voz hombre, somos de Cusco», con 4 referencias de Pinterest.

## v001 (en revisión)
- 35,3 s · 1080×1920 · 30 fps · voz de hombre + música + efectos suaves.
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
