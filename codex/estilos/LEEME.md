# Estilos de animación

Cada estilo aprendido termina en **un motor que no se toca + un archivo `proyecto.json` + un comando**. El próximo video en ese estilo se hace cambiando el contenido, no el código.

| Estilo | Para qué | Carpeta |
|---|---|---|
| **personaje-ia** | Reel con voz en off y un personaje 3D (imágenes de Gemini) que vive el antes y el después, con arco de luz, partículas y cierre de marca | `personaje-ia\` |

## Sumar un estilo nuevo
Skill `aprender-estilo`: analizar la referencia → escribir la receta → demo → si se aprueba, plantilla (`motor.html` + `armar.mjs` + `proyecto.json` + `ejemplo\`) → probarla con otro guion → agregarla a esta tabla.

## Base técnica
- **Animación:** HTML + JS (GSAP si hace falta), grabado cuadro a cuadro con Chrome sin ventana (puppeteer-core) a 30 fps. Cada cuadro se calcula según el segundo con `window.ir(t)`, así el resultado es exacto y repetible.
- **Video:** ffmpeg.
- **Voz:** Edge TTS o un `voz.wav` propio.
- **Tiempos por palabra:** faster-whisper.
- **Efectos de sonido:** `..\..\herramientas\Efectos de sonido\mezclar-sfx.mjs`, normalizado a -14 LUFS.
