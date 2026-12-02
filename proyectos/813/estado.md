# 813 — Maurice Leblanc · Archivo Lupin, Dossier IV

**Fase:** **publicado** en Amazon (24-11-2026)

## Decisiones del responsable
- 16-11-2026: aprueba *813* para Archivo Lupin (Dossier IV, según la ficha `candidatos/2026-11-16_813-arsene-lupin.md`).
- 16-11-2026: aporta la traducción (RTF; copia en `fuente/813_traduccion_responsable.rtf`).

- 16-11-2026 (2.ª respuesta):
  - Se omite de los créditos la línea de traducción.
  - Nombres «Arsène» / «Sholmès» aprobados.
  - Cubierta: le gusta la A; aporta una ilustración propia (ChatGPT) para adaptarla, y es la que se usa ahora.
  - Precio: 13,95 € tapa blanda y 2,99 € ebook, IVA incluido. Papel crema.
  - ISBN: lo dará el responsable al iniciar el proceso en KDP.
  - Próximo título: *El tapón de cristal*.

- 16-11-2026: aprueba el prólogo y el apéndice reescritos.
- 16-11-2026 (decisiones finales):
  - Papel crema, definitivo.
  - Lanzamiento la semana del 23 al 29 de noviembre de 2026.
  - Ilustración de la cubierta D aceptada tal cual, a 1333 × 2000 px.
  - Se eliminan todas las notas del traductor.
  - Se corrigen los párrafos partidos.

## Hecho (16-11-2026)
- Texto limpio en `texto/` desde el RTF:
  - 159 párrafos partidos por saltos de página, unidos.
  - Restituidas las 17 capitulares perdidas.
  - «---» → raya, «...» → «…» y cursivas reparadas.
  - Normalización: «Arsenio» → «Arsène» y «Sholmes» → «Sholmès», como en los Dossiers I-III.
  - La nota 1 del traductor se ha colocado como «Nota del autor» en el cap. I.
- Borradores de prólogo (`00_prologo.md`, PENDIENTE DE APROBACIÓN) y apéndice (`99_apendice.md`).
- Maquetación: `interior/813_interior_6x9.pdf`, 440 páginas, 112.193 palabras, fuentes incrustadas, sin avisos.
  Revisadas portadilla, créditos, manifiesto, prólogo, aperturas de parte y de capítulo, apéndice e índice.
- Ebook: `ebook/813_kindle_create.docx` (para Kindle Create) y `ebook/813.epub` (con portada A).
- Cubierta tapa blanda: papel crema, lomo de 27,94 mm (13,350 × 9,250 in).
  - Activa: propuesta A (*L'Assassinat*, Vallotton 1893).
  - Alternativa: propuesta B (*L'Anarchiste*, 1892), en `cubierta/propuestas/`.
- Plantilla (afecta a todos los libros): ya no sale folio en la blanca que sigue al manifiesto.
- `cubierta.py` admite ahora `invertir_grabado`, `recorte_grabado` y `encuadre`, y ajusta el texto del lomo.

- 16-11-2026 (tarde):
  - Créditos sin la línea de traducción; «Próximo título: El tapón de cristal».
  - Cubierta C con la ilustración del responsable (`cubierta/chatgpt_lupin_caja_fuerte.png`), sin teñir. Es la cubierta activa; la A (Vallotton) queda en `propuestas/`.
  - En la sinopsis, «Rudolf» → «Rodolfo», como en el texto.

- 16-11-2026 (noche): el responsable descarta la cubierta C por parecerse demasiado al Dossier I y aporta otra ilustración.
  Cubierta D (`cubierta/chatgpt_etretat_noche.png`) compuesta y activa; la C queda en `propuestas/`.

- 16-11-2026: el responsable pide prólogo y apéndice más extensos, con el volumen III como referencia (`demo.odt`).
  Reescritos: prólogo ≈ 1.000 palabras y apéndice ≈ 1.250, con apartados en versales y cierre «El expediente continúa abierto».
  Interior: 446 páginas. Cubierta regenerada: lomo de 28,32 mm.

- 16-11-2026: eliminada la única nota del traductor que quedaba en el texto (la nota 1, colocada como «Nota del autor» en el cap. I). La nota 2 ya no estaba.
  Unidos 6 párrafos partidos, todos en textos en cursiva: notas de prensa y cartas de Lupin.
  Búsqueda automática de párrafos que terminan sin puntuación o empiezan en minúscula: no queda ninguno.
  Interior: 444 páginas. Cubierta regenerada: lomo de 28,19 mm. DOCX y EPUB regenerados.

## Pendiente
- ISBN (al iniciar KDP): añadirlo a libro.toml y regenerar el interior, los ebooks y la cubierta.
- Revisión de lectura completa (opcional): la búsqueda automática no detecta párrafos partidos que terminan con punto.

## Revisión semanal (23-11-2026)
- Sin cambios de contenido; fuentes incrustadas comprobadas.
- Página de petición de reseña en la plantilla: aquí está desactivada (`pagina_resena = false`) hasta que el responsable la apruebe (CONSULTA 3 del informe del 23-11-2026). Si se activa, suma 2 páginas y hay que regenerar la cubierta.

## ISBN (23-11-2026)
- El responsable da el ISBN de la tapa blanda: **9798145222968**. Es el ISBN gratuito de KDP, así que solo vale
  para la tapa blanda: `isbn_ebook = ""` y el DOCX y el EPUB salen sin ISBN, como en *Makt myrkranna*.
- Interior regenerado: 444 páginas, igual que antes; fuentes incrustadas; créditos comprobados. DOCX y EPUB regenerados.
- La cubierta no cambia: no lleva ISBN y el número de páginas es el mismo (13,360 × 9,250 in, crema).
- Para subir a KDP:
  - `interior/813_interior_6x9.pdf` (tapa blanda, 6 × 9, papel crema, sin sangrado);
  - `cubierta/813_cubierta_kdp.pdf`;
  - el ebook, desde `ebook/813_kindle_create.docx` (Kindle Create) o `ebook/813.epub`.
- Sigue abierta la CONSULTA 2 del informe del 23-11-2026: acreditar la traducción.
- Sigue abierta la CONSULTA 3: página de reseña. Ahora está desactivada; si se activa antes de subir, el libro
  pasa a 446 páginas y hay que regenerar la cubierta.

## Página de reseña (23-11-2026, aprobada por el responsable)
- Activada. El interior pasa a **446 páginas**; fuentes incrustadas.
- Cubierta regenerada: lomo de 28,32 mm, **13,365 × 9,250 in** en papel crema. Revisada.
- DOCX y EPUB regenerados. **Listo para KDP** con estos archivos; el ancho que pida KDP debe ser 13,365 in.

## Cupo de KDP (24-11-2026)
- El cupo de títulos nuevos de esta semana (22-28 nov.) lo ocupan *El peligro azul* y *Lo que yace eternamente*. **Envío de *813*: semana del 29-11 al 5-12** (domingo 29 o lunes 30).

- 24-11-2026: el responsable lo ha subido a KDP y ya está **a la venta**. **ASIN: B0HSP9CJNB.** Se subió **sin página de reseña**.
- 24-11-2026: el repositorio vuelve a la versión publicada:
  - `pagina_resena = false`; interior de **444 páginas**;
  - cubierta de **13,360 × 9,250 in**;
  - DOCX y EPUB regenerados.
  - Para añadir la página de reseña en una resubida (no cuenta para el cupo de KDP): quitar esa línea de
    `libro.toml`, maquetar y regenerar la cubierta (446 páginas, 13,365 in).


## Página de reseña: no se resube (30-11-2026)
- Decisión del responsable: **no se vuelve a subir** con la página de reseña. El repositorio queda como la versión publicada (`pagina_resena = false`).

## PVP (2-12-2026)
- Decisión del responsable: **PVP de la tapa blanda 16,49 €**, igual en la tienda web y en Amazon.es (Ley 10/2007 del precio fijo). Sustituye al precio aprobado antes.
