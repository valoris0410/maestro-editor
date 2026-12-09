# Estilo "personaje IA" (07-12-2026)

Reel con voz en off y **un personaje 3D tipo Pixar** que cambia de situación en cada frase. La luz cuenta el arco: noche fría (problema), alarma roja (crisis), espiral dorada (giro), día cálido (solución) y cierre con la marca.

Inspirado en anuncios de agencias con personaje 3D generado con IA (un plano por frase, arco de luz que cuenta el antes y el después). Muestra: `..\..\video-de-muestra.mp4`.

**Costo: cero.** Las imágenes se hacen con Gemini y el movimiento con código.

## Qué hay en esta carpeta
| Archivo | Para qué |
|---|---|
| `motor.html` | La animación. **No se edita por proyecto.** Incluye: la cámara 2.5D (el frente se mueve más que el fondo), las partículas, los tintes, los destellos en los cortes, los subtítulos y el cierre. |
| `armar.mjs` | Un solo comando: voz → tiempos por palabra → cuadros → MP4 → efectos de sonido → hoja de control. |
| `ejemplo\` | Proyecto completo de muestra (guion, `proyecto.json`, imágenes y salida). |

## Cómo se hace un video nuevo
1. **Carpeta del proyecto**, en `codex\proyectos\<nombre>\` (o la carpeta que elijas). Lleva `guion.txt`, `proyecto.json` (copiar el del ejemplo) e `imagenes\`.
2. **Guion:** una escena por frase (4-6 escenas para unos 18-30 s), con el arco problema → crisis → giro → solución → marca y CTA.
3. **Imágenes en Gemini** (gemini.google.com, con tu cuenta de Google):
   - Todas en **un mismo chat**, así mantiene el personaje.
   - **1.ª imagen:** "Generá una imagen vertical 9:16: fotograma de película animada 3D estilo Pixar. [personaje: edad, pelo, ropa con un color fuerte que lo identifique]. Está [acción] en [lugar recurrente], [hora y luz], [emoción]. Iluminación cinematográfica, profundidad de campo, sin texto en la imagen."
   - **Siguientes:** "Misma escena, mismo personaje idéntico (misma cara, pelo y [ropa]), mismo encuadre vertical 9:16. Ahora [cambio de luz y acción]. Estilo Pixar, sin texto."
   - **Plano final:** "Mismo personaje idéntico, encuadre vertical 9:16, plano medio frontal mirando a cámara con una sonrisa segura…"
   - **Bajarlas:** Chrome bloquea las descargas múltiples. Usar el botón **"Copiar imagen"** de cada una y guardar el portapapeles:
     `Add-Type -AssemblyName System.Windows.Forms,System.Drawing; [System.Windows.Forms.Clipboard]::GetImage().Save("<proyecto>\imagenes\escena-1.png")`
   - Salen en 756×1344. Para un cliente con cara real, pasarle a Gemini su foto como referencia.
4. **`proyecto.json`:** una entrada por escena.
   - `imagen`
   - `desde`: la primera o las dos primeras palabras de la frase donde arranca esa escena.
   - `foco`: dónde está el personaje, en % [x, y]. Ahí se centra la capa de frente del parallax.
   - `ambiente`: `polvo-frio`, `polvo-calido`, `papeles`, `espiral`, `lluvia`, `bokeh`, `destellos` o `ninguno`. Opcional `color_ambiente` para espiral y bokeh.
   - `tinte`: `{color, late, fuerza}`.
   - `entrada`: `{color, fuerza, sacudon, zoom}`.
   - `camara`: `{dir: 1|-1, fuerza}`.
   - **Generales:**
     - `claves`: color → lista de palabras. Rojo para el problema, dorado para el giro y verde para el beneficio.
     - `cierre`: `{marca: [palabra1, palabra2], desde, cta, cta_desde, acento}`.
     - `voz`: `voz:velocidad`, por defecto `es-AR-TomasNeural:+6%`.
     - `reemplazos`: para números que Whisper escribe en cifras.
     - `cola`: segundos al final.
     - `sfx`: efectos extra `{t, sfx, vol}`.
5. **Probar:** `node estilos\personaje-ia\armar.mjs "<proyecto>" --prueba 1,4,8,12` (desde la carpeta `codex`) deja `pruebas\hoja.jpg`. Hay que revisar que:
   - el subtítulo no tape la cara;
   - los cortes caigan en la frase correcta;
   - el cierre no tape la cabeza.
6. **Render:** `node estilos\personaje-ia\armar.mjs "<proyecto>"` deja `salida\<nombre>.mp4` y `salida\hoja.jpg`. Tarda unos 5 min para 18 s.
   - Si la voz o las palabras ya existen, no las rehace. Para cambiar el guion, borrar `voz\` y `palabras.json`.
   - **Para usar la voz real del cliente:** poner su audio como `voz\voz.wav` y no escribir guion.

## Reglas
- **`cuadros\` se borra en cada render.** Nunca guardar nada ahí: las imágenes van en `imagenes\`.
- **Fuera de la zona del subtítulo:** el personaje no debe tener la cara entre y 1300 y 1450. Si la imagen lo deja ahí, pedirla con el personaje más arriba o con el plano más abierto.
- **Colores:** los de la marca del cliente para `claves`, `acento` y `cta`. El verde del ejemplo es solo de muestra (Value Labs). Si la marca tiene manual de marca, mandan sus colores.
- **Limitación:** el personaje no se mueve; solo se mueven la cámara y los efectos. Para 2-3 planos con acción real, animar la imagen con image-to-video (Higgsfield con créditos, o los créditos gratis de Kling / Meta AI). Después reemplazar esa escena por el clip; esto todavía no está automatizado en el motor.
