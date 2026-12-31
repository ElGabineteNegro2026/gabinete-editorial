# El libro de los objetos malditos · Archivo Arcano III (tapa dura, publicado)

**Fase:** **reedición subida a KDP** (16-12-2026; 308 págs., cubierta nueva). ISBN 9798166010254, 25,49 €.

## Decisiones del responsable
- 15-12-2026: entrega el interior y la cubierta publicados (`fuente/`, no se suben) y pide una revisión del libro y la
  cubierta con el nuevo diseño de Archivo Arcano (EJ-30, EJ-31). Ese mismo día **reanuda la generación de imágenes**.

## Hecho (15-12-2026)
- Cubierta con el estándar «propuesta B»: `cubierta/el-libro-de-los-objetos-malditos_cubierta_tapa_dura.pdf`,
  **14,579 × 10,417 in** (lomo 1,004 in, 326 págs.), **la misma medida que la cubierta publicada**, así que sirve para
  resubirla sin tocar el interior. Portada de ebook: `cubierta/el-libro-de-los-objetos-malditos_portada_ebook.jpg`.
- Ilustración nueva con la API de OpenAI (1 imagen): pata de mono, diablillo en la botella, grabado de la mansión,
  calavera, huevo de cristal, silbato, anillo y el álbum del canónigo Alberic.
- Script de cubierta mejorado: el título largo del lomo se ajusta al hueco libre y las tildes de la línea de autores ya no se cortan.

- Revisión del interior: `revision_2026-12-15.md`. Lo más grave: Wells («El huevo de cristal») no es DP en España hasta
  el 1-1-2027; traducciones ajenas (tres coinciden con Ciudad Seva) y dos con restos de traducción automática (Alberico,
  Abad Thomas); sistemas de diálogo y comillas distintos por relato; créditos (Poe 1845, falta la traducción); sin página
  de reseña; índice incompleto; doble pie en el apéndice; viñeta de la Venus deformada.

## Pendiente
- CONSULTA (EJ-49): ¿licencia para las traducciones? ¿Reedición con traducciones propias y la plantilla de la casa, como
  *Cultos prohibidos*, con el mismo ISBN y después del 1-1-2027?
- Aprobación de la cubierta por el responsable y resubida en KDP (no consume cupo).

## 15-12-2026 · Decisiones del responsable (EJ-49)
- **Cubierta nueva aprobada**: lista para resubir en KDP (`cubierta/el-libro-de-los-objetos-malditos_cubierta_tapa_dura.pdf`,
  14,579 × 10,417 in). Si la reedición cambia el número de páginas, habrá que rehacer el lomo con la plantilla nueva.
- **Hay licencia para todas las traducciones incluidas.**
- **Reedición**: se mantienen esas traducciones, revisadas (estilo y ortotipografía unificados, restos de traducción
  automática corregidos), con la plantilla de la casa, como la de *Cultos prohibidos*. Mismo ISBN.
- **Fase: reedición en curso** (extracción del texto publicado).

## 15-12-2026 · Reedición: texto revisado y maquetado
- Extraído el texto publicado a `texto/` (14 relatos + prólogo), con láminas (`laminas/`) y el apéndice «Expedientes
  reservados» sin el doble pie (`fuente/preparar_apendice.py` → `fuente/expedientes_reservados.pdf`).
- **Revisión completa de las traducciones** con criterios comunes (`notas_revision/criterios.md`), cotejadas con los
  originales: ortotipografía unificada (« », raya, …, ortografía de 2010, cursivas restituidas), nombres de pila en
  original, cientos de errores de sentido y omisiones corregidos (detalle en las notas, en `privado/`).
  - **07 y 08 (M. R. James) han quedado prácticamente retraducidos** sobre el original: la versión publicada estaba
    resumida y con restos de traducción automática. 02 (Stevenson) tenía 16 pasajes omitidos, repuestos.
  - Títulos: «La pata de mono» (antes «del mono»), «El álbum del canónigo Alberic» (antes «El libro del canon Alberico»),
    «La calavera que grita» (antes «aullante»). Créditos actualizados; Poe con «The Oval Portrait» (1845).
- Interior: **306 págs.** (antes 326), plantilla de la casa, página de reseña, índice completo con el apéndice; fuentes
  incrustadas. DOCX y EPUB generados.
- Cubierta ajustada a 306 págs.: 14,529 × 10,417 in, lomo 0,954 in (**provisional** hasta la plantilla de KDP; la fórmula
  cuadró al milésimo con las plantillas de 232 y 326). La versión de 326 págs., para resubir solo la cubierta con el
  interior antiguo: `cubierta/…_cubierta_tapa_dura_326pags.pdf`.
- Texto, interior, ebook y notas, **solo en `gabinete-coordinacion/privado/el-libro-de-los-objetos-malditos/`**
  (traducciones con licencia; este repositorio es público).

### Pendiente
- Plantilla de KDP para 306 págs. (crema) y resubida de interior y cubierta (mismo ISBN; no consume cupo).
- Origen de las 14 viñetas interiores (¿generadas con IA para la 1.ª edición?) para la declaración de IA de KDP.
- «La pata de mono» es una versión abreviada (falta ≈ un tercio del original): ¿traducción íntegra? (CONSULTA).
- En las imágenes del apéndice, la ficha de Jacobs sigue diciendo «La pata del mono».

## 16-12-2026 · «La pata de mono» íntegra y fichas del apéndice (decisión del responsable)
- **«La pata de mono»: traducción íntegra nueva de la casa** (3.934 palabras en inglés → 4.041 en español, del texto de 1902,
  Gutenberg n.º 12122), en tres partes. Sustituye a la versión abreviada (3.121 palabras). Al ser de la casa, no depende de
  la licencia.
- **Fichas del apéndice corregidas** con los títulos de la reedición (AA-001, AA-007, AA-009, AA-012), en EB Garamond, la
  tipografía original: `fuente/fichas_corregidas/`.
- Interior: **308 págs.**; apéndice en las págs. 291-305; fuentes incrustadas. Cubierta ajustada: 14,534 × 10,417 in, lomo
  0,959 in (**provisional** hasta la plantilla de KDP de 308 págs.).
- Pendiente: plantilla de KDP de 308 págs. y resubida (mismo ISBN).
- 16-12-2026: **las 14 viñetas interiores se generaron con IA para la primera edición** (responsable). Ficha de resubida y declaración de IA en `kdp.md`.
- 16-12-2026: el responsable decide **no añadir** a los créditos la traducción de «La pata de mono»: los créditos siguen sin datos de traducción, como en *Cultos prohibidos*.
- **16-12-2026: reedición SUBIDA a KDP por el responsable** (interior de 308 págs. y cubierta nueva, mismo ISBN).

- 16-12-2026: ASIN de la tapa dura **B0HPL6ZSRT** (dato del responsable).

## 23-12-2026 · Contenido A+
- Preparado en `aplus/` con el estilo «Las cinco estancias» (petición del responsable, 23-12-2026). Doble página: «La pata de mono» (traducción de la casa).

## 30-12-2026 · Cubierta con el título grande
- **Aprobada** por el responsable: título en tres líneas, legible en miniatura. Archivos `cubierta/…_titulo_grande.*`; `libro.toml` ya la genera.
- 31-12-2026: el responsable pide publicarla también en Amazon; tapa dura enviada a KDP el 31-12-2026, en revisión (hasta 72 h); declaración de IA «Sí», aprobada por el responsable. En la web, publicada.
