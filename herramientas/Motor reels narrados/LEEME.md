# Motor de reels narrados (canvas)

Para reels de historia con voz en off, sin persona a cámara y sin video generado con IA. Todo se dibuja con código en una página 1080×1920 y se graba cuadro a cuadro.

## Archivos
| Archivo | Qué es |
|---|---|
| `base.html` | La librería: cámara virtual (`CAM`, `apply` con parallax por profundidad, temblor, rotación), capas con desenfoque (`layer`), luz (`glow`, `beams` volumétricos, `dust`), post (`post`: grano, viñeta, cálido/frío, light leak, aberración), textos (`cond` condensada Archivo, `script` cursiva Pinyon, `sans`, `slam` = golpe de texto, `T` = posicionar), siluetas con contraluz (`profile`), celular realista (`phone`). |
| `lib2d.js` / `lib3d.js` | Define `sc(...)` para declarar escenas (2D) o escenas con planos de Blender (3D). |
| `tail.js` / `tail3d.js` | Transiciones de entrada por escena: `whipL`, `whipUp` (con desenfoque de movimiento), `zoomIn` (atraviesa la pantalla), `flash`, `fade`, `cut`, `black`. |
| `build.py` | Arma `stage.html` = base + escenas + tiempos + transiciones. |
| `render.mjs` | Graba: cuadros sueltos para revisar o el video completo sin audio. |
| `ejemplo\escenas.js` | Dos escenas de muestra para copiar. |

## Cómo se arma un reel
1. **Guion y voz.** Generá la voz (Google AI Studio por tramos, o tu voz) y transcribila con Whisper para tener el segundo de cada frase.
2. **Carpeta del proyecto** con `escenas.js`. Cada escena:
   `sc(inicio, fin, 'transición', (t, u, p) => { ...dibujo... })` — `t` = segundo del video, `u` = segundos desde que empezó la escena, `p` = progreso de 0 a 1.
   Arriba de todo, `var TOTAL = <duración>;` (si no usás warp).
3. **Warp (opcional):** para acelerar la voz (~1,12×) o meter silencios dramáticos sin rehacer las escenas, armá `warp.json` = pares `[segundo del audio final, segundo visual]` en las frases clave. El motor estira el tiempo visual para que calce.
4. **Armar y revisar:**
   ```
   python build.py "<proyecto>"
   node render.mjs "<proyecto>" sheet 1,5,9,14
   ```
   Mirá `<proyecto>\frames\` antes del render completo.
5. **Render:** `node render.mjs "<proyecto>" all` → `<proyecto>\renders\sin_audio.mp4`.
6. **Audio:** voz + efectos con `..\Efectos de sonido\mezclar-sfx.mjs` (tiempos en segundos del audio final).

## Reglas aprendidas
- Algo cambia cada 2-3 s; golpes de texto con rotación; transiciones con movimiento.
- Nada de caras ni manos dibujadas: siluetas con contraluz, profundidad y luz volumétrica.
- Efectos de sonido: pocos (~1 cada 3 s), cada uno distinto, bajos bajo la voz.
- Todo texto dentro de la zona segura (x 60-940, y 260-1480).
- Final con una transformación que cierre la pregunta del principio; CTA solo escrito.
- Aun con luz de cine se ve 2D. Para planos protagonistas con personas, video de stock real o el estilo personaje IA (`..\..\codex\estilos\personaje-ia\`).

## Modo 3D (planos de Blender + textos encima)
1. Cada plano se renderiza en Blender (`..\Blender\`) como secuencia JPG a 540×960 y 15 fps en `<proyecto>\blender\frames\<plano>\0001.jpg ...`.
2. En `escenas.js`: `sc(inicio, fin, 'transición', ['plano1'], (t,u,p) => { shot('plano1', p, {s: 1.05, sh: 2, t}); ... })`. `shot` dibuja el plano con punch-in, temblor o rotación extra; encima van textos y `post()`.
3. `python build.py "<proyecto>" --3d` y el render igual que en 2D.
- Si renderizás por tramos, verificá que cada tramo tenga todos sus cuadros antes de unir: un tramo que falla en silencio deja el video cortado.
