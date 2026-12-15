# Cómo trabajar en este repositorio

Sistema de edición de vídeo con **Claude Code + HyperFrames**. Los vídeos se editan como código (HTML + animaciones) y se renderizan a MP4.
Las reglas permanentes del sistema están en [CLAUDE.md](CLAUDE.md). Léelas antes de editar.

## Qué hay aquí

| Carpeta | Contenido | ¿En GitHub? |
| --- | --- | --- |
| `proyectos/video-NNN_<nombre>/03_escenas/<proyecto>/` | El proyecto HyperFrames: `index.html`, `compositions/` (una escena por archivo), `assets/` (vídeo recortado 1080x1920, audio, logos, imágenes) | Sí |
| `proyectos/.../01_transcripcion/` | Transcripción palabra por palabra | Sí |
| `proyectos/.../02_recursos/` | Logos, capturas de habita.pe, audio procesado (con fuentes anotadas) | Sí |
| `entregas/` | Solo el vídeo final terminado | Sí |
| `REFERENCIAS/` | Referencias de estilo | Sí |
| `brutos/`, `MATERIAL-GRABADO/`, `TOMAS-DE-APOYO/` | Material original en 4K (pesa varios GB) | **No**: se queda en el PC de edición |
| `04_versiones/`, `05_revision/snapshots/` | Renders intermedios y capturas de control | **No**: se regeneran |

Para renderizar no hacen falta los brutos: todo lo que usa el vídeo está ya recortado dentro de `assets/`.

## Proyectos

| Proyecto | Estado | Material para la nube |
| --- | --- | --- |
| `video-002_reel-habita` | Terminado (v008 en `entregas/`) | Todo en `03_escenas/reel/assets/` |
| `video-003_material-v3` | Terminado (v001 en `entregas/reel-plan-referidos_v001.mp4`) | 6 clips 1080x1920 con audio en `00_fuente_1080/` (ver su `NOTAS.md`) |
| `video-004_material-v4` | Terminado (v002 en `entregas/reel-encuentra-tu-propiedad_v002.mp4`) | 5 tomas 1080x1920 en `00_fuente_1080/` (ver su `NOTAS.md`) |

## Proyecto: Reel Habita.pe

- Carpeta: `proyectos/video-002_reel-habita/03_escenas/reel/`
- Escenas: `s1-gancho`, `s2-habita`, `s3-herramientas`, `s4-crm-chatbots`, `s5-marketing`, `s6-respaldo`, `s7-unete`, `s8-cierre`, más `subtitulos.html`
- Plan de dirección: `SPEC.md`; notas de revisión y decisiones: `REVIEW.md`
- Último vídeo terminado: `entregas/` (se puede ver directamente en GitHub desde el móvil)

## Opción 1 · Desde el móvil (Claude Code en la app de Claude)

1. Abre la app de Claude → pestaña **Code**.
2. Conecta tu cuenta de GitHub **sankarea270** (solo la primera vez) y elige el repositorio `Edicion-videos-`.
3. Pide los cambios en español, por ejemplo:
   - «En la escena 4, cambia el texto "por ti." por "para ti."»
   - «Haz más lenta la entrada del logo en la escena 2»
   - «Revisa con `npx hyperframes check` y haz snapshot del segundo 22»
4. Claude edita las composiciones, ejecuta `npx hyperframes check` y hace commit y push a una rama. Revisa el cambio y únelo (*merge*) desde GitHub.
5. Para obtener el MP4 nuevo, renderiza en el PC (opción 2). Renderizar en la nube también es posible si el entorno tiene Node 22+, FFmpeg y Chrome, pero es más lento.

> Desde el móvil se pueden ver los MP4 de `entregas/` abriéndolos en GitHub.

## Opción 2 · Desde un ordenador

Requisitos: Git, Node.js 22 o superior y FFmpeg.

```bash
git clone https://github.com/sankarea270/Edicion-videos-.git
cd Edicion-videos-/proyectos/video-002_reel-habita/03_escenas/reel
npx hyperframes preview          # vista previa editable en el navegador
npx hyperframes check            # validación (obligatoria antes de renderizar)
npx hyperframes snapshot --at 8,22,38   # fotogramas para revisar
npx hyperframes render -o ../../04_versiones/v006.mp4 -q delivery
```

Cuando el vídeo esté aprobado, cópialo a `entregas/` y sube el cambio:

```bash
git pull
git add -A
git commit -m "Reel Habita v006: <qué cambió>"
git push
```

## Trabajar con otras cuentas

1. Desde la cuenta **sankarea270**, en GitHub: repositorio → **Settings → Collaborators → Add people**, e invita a cada cuenta.
2. La otra persona acepta la invitación (le llega por correo o en github.com/notifications) y ya puede clonar, o conectarlo en Claude Code.
3. Para no pisarse el trabajo:
   - Ejecuta siempre `git pull` antes de empezar.
   - Cada persona trabaja en una rama (`git checkout -b cambio-escena-4`) y abre un *pull request*.
   - No editéis la misma escena (`compositions/sX-...html`) a la vez.

## Reglas que no se rompen

- Los brutos nunca se modifican. Si se necesita una toma nueva, se recorta a `assets/` con FFmpeg desde una copia.
- Cada render es una versión nueva (`v001`, `v002`…): nunca se sobrescribe una anterior.
- `npx hyperframes check` antes de cada render.
- Nada de cifras, logos ni datos inventados (ver CLAUDE.md, regla 9).
- No se sube a GitHub ningún secreto (contraseñas, tokens, `.env`).

## Si falta material pesado

Las grabaciones originales en 4K solo están en el PC de edición. Si otra persona necesita recortar una toma nueva, compártelas aparte (Drive, disco) y que las ponga en `brutos/` en su copia: esa carpeta está ignorada por Git a propósito.
