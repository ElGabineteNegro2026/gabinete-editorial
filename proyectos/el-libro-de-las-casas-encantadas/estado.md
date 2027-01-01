# El libro de las casas encantadas — reedición revisada · Archivo Arcano I (tapa dura)

**Fase:** maquetado + cubierta ajustada (3-12-2026), pendiente de las CONSULTAS y de las medidas de KDP.

## Decisión del responsable (3-12-2026)
- Tras la revisión del 3-12-2026 (`gabinete-coordinacion/revisiones/2026-12-03_casas-encantadas-y-noche-de-difuntos.md`):
  **rehacer el libro con traducciones propias**, créditos correctos, interior con la plantilla de la casa y cubierta
  ajustada.

## Plan
- 18 textos (tabla en `notas_traduccion/ENCARGO.md`). Sale «La llamada de la esfinge» de Oliver Onions (†1961, protegido
  en España) y entra **W. W. Jacobs, «La casa del portazgo»** (1907; Jacobs ya figuraba en la contracubierta).
- **Blackwood** («La casa vacía», †1951): se traduce, pero solo entra si la licencia cubre la obra en España (CONSULTA).
- Prólogo: el de la primera edición, con retoques ortotipográficos mínimos («H. P.», «M. R.», título en cursiva).
- Apéndice: el de la primera edición con los títulos nuevos, una nota para Jacobs y una nota «Sobre esta edición».
- Láminas: las 17 ilustraciones de la primera edición, una por relato (`laminas/`); se quitan las tres viñetas con texto
  en inglés (periódico, carta, plano). Jacobs no tiene lámina (CONSULTA: generar 1 con la API).
- Cubierta: `cubierta/ajustar_cubierta.py` sobre el diseño original de Canva (`cubierta/original_responsable_canva.png`).
  - Arte de portada y contracubierta al 88 %: el marco queda ≥ 0,3 in dentro del corte y fuera de las bisagras.
  - Logotipo «El Gabinete Negro» agrandado.
  - Lomo rehecho al ancho de la reedición.
  - La zona del código de barras queda sin texto; el recuadro de KDP tapará la esquina inferior del marco.
  - Pendiente: medidas exactas de la calculadora de KDP con las páginas finales.

## Pendiente / CONSULTAS
- ISBN: ¿el mismo (9798199035477, revisión del título publicado) o uno nuevo (nueva edición)?
- Papel: la edición publicada, ¿en blanco o en crema? KDP no deja cambiar el papel de un título publicado.
- Licencia de Blackwood; lámina para Jacobs; créditos de las ilustraciones de la primera edición (¿generadas con IA?).

## 3-12-2026: traducciones completas, maqueta y cubierta
- **18 textos traducidos** (≈ 124.000 palabras), del inglés y del francés, sin consultar traducciones españolas; fuentes en
  `fuente/`, notas en `notas_traduccion/`. «El conductor del autobús» pasa a **«El cobrador del autobús»** (*bus-conductor*).
  Wadham: primera publicación documentada, *Weird Tales*, agosto de 1929. Henry James, versión de 1885 (familia Wingrave).
- Nota en el apéndice sobre el nombre del gato de Lovecraft (insulto racista, se reproduce como documento de época).
- Versos (poema de Poe, epígrafe de Béranger, leyenda del escudo): sintaxis nueva `| verso` en `scripts/maquetar.py`
  y en la plantilla (un verso por línea, estrofas separadas; también en DOCX/EPUB).
- **Interior**: `interior/el-libro-de-las-casas-encantadas_interior_6x9.pdf`, **396 páginas** (la edición anterior tenía
  525), Caladea/Carlito incrustadas, sin avisos; 17 láminas; ex libris; índice. DOCX y EPUB con portada.
- **Cubierta**: `cubierta/el-libro-de-las-casas-encantadas_cubierta_tapa_dura.pdf`, **14,754 × 10,417 in**, lomo
  **1,179 in PROVISIONAL** (estimación: 396 × 0,0025 + 0,189, la fórmula que cuadra con las plantillas de KDP de
  *Licántropos* y *Noche de difuntos*). Hay que confirmarlo con la calculadora de KDP antes de subir.
- Blackwood va incluido hasta que se confirme la licencia; si no, se quita y se rehace la maqueta (≈ −20 págs.).

## Decisiones del responsable (4-12-2026)
- **Mismo ISBN** (9798199035477): la reedición se sube como revisión del título publicado. **Papel crema.**
- **Blackwood**: la licencia lo cubre → «La casa vacía» se queda.
- **Sin lámina para Jacobs.** **Sin créditos de las láminas** (ni pies ni mención en créditos o apéndice).
- Cubierta: **quitar el logotipo de la portada** y poner el nombre de la editorial donde mejor quede → hecho:
  logotipo borrado (rellenado con el follaje de ambos lados) y «EL GABINETE NEGRO» en la contracubierta, en el oro del
  diseño, bajo el ornamento que cierra la lista de autores.

## 4-12-2026: subida a KDP
- **Fase: publicado (reedición revisada).** El responsable ha actualizado el título en Amazon con este interior
  (396 páginas) y la cubierta ajustada; mismo ISBN.

## 16-12-2026 · Cubierta con la nueva imagen de Archivo Arcano (EJ-31)
- Encargo del responsable: aprovechar la ilustración de la cubierta actual (la mansión victoriana), sin imágenes nuevas.
- `cubierta/el-libro-de-las-casas-encantadas_cubierta_tapa_dura_nueva.pdf`: 14,754 × 10,417 in, lomo 1,179 in (396 págs.).
  La cubierta publicada mide 14,753 in: comprobar con la plantilla de KDP de 396 págs. antes de subirla. Pendiente de
  aprobación; la resubida de cubierta no consume cupo.
- 16-12-2026: **cubierta nueva aprobada** por el responsable. Es ahora `cubierta/el-libro-de-las-casas-encantadas_cubierta_tapa_dura.pdf` (y la portada de ebook); la anterior queda como `…_anterior`.

## 30-12-2026 · Cubierta con el título grande
- **Aprobada** por el responsable: título en tres líneas, legible en miniatura. Archivos `cubierta/…_titulo_grande.*`; `libro.toml` ya la genera.
- 31-12-2026: el responsable pide publicarla también en Amazon; tapa dura enviada a KDP el 31-12-2026, en revisión (hasta 72 h); declaración de IA «Sí», aprobada por el responsable. En la web, publicada.

## 1-1-2027 · Contenido A+
- Contenido A+ nuevo («Las cinco estancias») en `aplus/`, con la cubierta de título grande. Encargo del responsable del 1-1-2027.
- 1-1-2027: enviado a KDP (Amazon.es, B0H45DPVZ4, tapa dura); sustituye al A+ de agosto de 2026. En revisión (hasta siete días laborables). En la tabla se subió a mano la portada nueva (`5_casas-encantadas_tabla-kdp.jpg`), porque Amazon aún daba la antigua.
