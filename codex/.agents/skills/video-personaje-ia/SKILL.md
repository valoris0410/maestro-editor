---
name: video-personaje-ia
description: Genera un reel o anuncio vertical con voz en off y un personaje 3D animado que vive el antes y el después (noche fría → crisis roja → giro dorado → día cálido → marca), gratis - imágenes de Gemini + movimiento por código con la plantilla personaje-ia. Usar cuando pidan un video animado con personaje, un anuncio sin grabar o un video de historia con voz en off.
---

# Video con personaje IA (plantilla `personaje-ia`)

Plantilla: `estilos\personaje-ia\` (leé su `LEEME.md`). Ejemplo para copiar: `estilos\personaje-ia\ejemplo\`. Resultado de muestra: `video-de-muestra.mp4`.

## Pasos
1. **Guion** con la skill `historia`: una escena por frase, 4–6 escenas, 18–30 s. Arco: problema → crisis → giro → solución → marca + CTA. Escribilo en `guion.txt` tal como se dice (números en palabras: "once", no "11").
2. **Carpeta del proyecto**: `proyectos\<nombre>\` con `guion.txt`, `proyecto.json` (copiado del ejemplo) e `imagenes\`.
3. **Imágenes**: escribí un prompt por escena y dáselos al usuario para que los genere en **gemini.google.com en un mismo chat** (así mantiene el personaje). Pedile que guarde cada imagen como `proyectos\<nombre>\imagenes\escena-N.png`.
   - 1.ª: "Generá una imagen vertical 9:16: fotograma de película animada 3D estilizada. [personaje: edad, pelo, ropa de un color fuerte]. Está [acción] en [lugar recurrente], [hora y luz], [emoción]. Iluminación cinematográfica, profundidad de campo, sin texto en la imagen."
   - Siguientes: "Misma escena, mismo personaje idéntico (misma cara, pelo y [ropa]), mismo encuadre vertical 9:16. Ahora [cambio de luz y acción]. Mismo estilo, sin texto."
   - Final: "Mismo personaje idéntico, vertical 9:16, plano medio frontal mirando a cámara con una sonrisa segura, [lugar con luz de día]."
   - El lugar recurrente cambia de luz según la etapa: noche fría (problema), rojo de alarma (crisis), luz dorada (giro), día cálido (solución).
4. **`proyecto.json`**: por escena `imagen`, `desde` (primeras palabras de su frase), `foco` [x%, y%] del personaje, `ambiente` (polvo-frio, polvo-calido, papeles, espiral, lluvia, bokeh, destellos, ninguno), `tinte`, `entrada` (color, fuerza, sacudon, zoom). Generales: `claves` (color → palabras: rojo problema, dorado giro, color de marca beneficio), `cierre` (marca, desde, cta, cta_desde, acento), `voz`, `cola`. Usá los colores de la marca.
5. **Prueba**: `node estilos\personaje-ia\armar.mjs "proyectos\<nombre>" --prueba 1,4,8,12,16` → mirá `pruebas\hoja.jpg`: subtítulo sin tapar la cara, cortes en la frase correcta, cierre sin tapar la cabeza.
6. **Render**: `node estilos\personaje-ia\armar.mjs "proyectos\<nombre>"` (~5 min por 20 s) → `salida\<nombre>.mp4` + `salida\hoja.jpg`.
7. **Control** (AGENTS.md sección 7) y entrega.

## Notas
- Para cambiar el guion: borrar `voz\` y `palabras.json` (si existen, no se regeneran).
- Voz más humana: el usuario genera la narración en Google AI Studio (Generate speech) y la guarda como `voz\voz.wav`; el resto se ajusta solo.
- El personaje no se mueve; si un plano necesita acción real, animar esa imagen en Google Flow (imagen → video) y avisar que reemplazar una escena por un clip todavía es manual.
- `cuadros\` se borra en cada render.
