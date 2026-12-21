# Vídeo 2 · v014 (30,5 s · −12,5 LUFS · pico −2,2 dBFS)

Pedido sobre v013 (aprobada: «perfecto, solo esto más»): «la imagen de cierre, que tenga un ligero acercamiento y que dure 2 s
más; cierre dinámico, podría ser una animación dinámica con el logo».

## Cierre (`construir_v014.py`, S6)
- **Duración:** 8 s (antes 6), con un acercamiento lento y continuo de toda la tarjeta (1,00 → 1,07).
- **Animación del logo:**
  1. El logo de la marca (PNG transparente) entra girando y grande en el centro, sobre la tarjeta velada y desenfocada.
  2. Vuela a su sitio exacto en la imagen de cierre (x 406–676, y 405–674) y aterriza con un rebote mientras la tarjeta se
     aclara.
  3. Después se balancea suave y respira.
- **Logo impreso:** queda tapado por un parche del mismo papel con bordes suaves, para que no se vea doble.
- **Brillos:** dos brillos cruzan la tarjeta.
- **Datos:** solo los de la imagen de cierre, sin cambios.

## Audio (`mezcla_v014.py`)
- **Música:** se mantiene la de v013. Para que el final del tema caiga en el cierre, ahora más largo, la música salta 4 pulsos
  atrás en el pulso que sigue al corte, con un fundido cruzado de 30 ms. El último golpe del tema cae a ≈28,1 s.
- **Efectos del cierre:** barrido y pop cuando entra el logo, aire cuando vuela, golpe cuando aterriza y destellos con los
  brillos.

## Comprobación
- **Resto del vídeo:** idéntico a v013.
- **`check`:** marca contraste bajo en «a la UNSAAC» sobre la camiseta blanca, en el segundo 15,2. Ya ocurría en v013 (aprobada),
  pero allí el check no lo detectaba porque no muestreaba ese segundo. No se tocó, por respetar la versión aprobada.
