# La cámara sellada — antología gótica · Cámara Sellada (volumen especial)

**Fase:** **enviado a KDP / publicado** (30-11-2026). ASIN B0HTC54NYS; ISBN 9798147405963.

## Decisiones del responsable
- 23-11-2026: aprueba la antología (ficha `candidatos/2026-11-23_antologia-gotica-camara-sellada.md`) y la pone en producción el 24-11-2026 a las 4:05.

## Pendiente
- Traducciones propias salvo que se acrediten las publicadas; Bécquer, en el original.
- CONSULTA: precio (propuesta 19,95 € / 5,99 €), numeración, prólogo y cubierta.

## 24-11-2026
- Recibidos 5 manuscritos de la casa: *Carmilla*, *El papel amarillo y otros relatos*, *El Horla y otros cuentos*, *La casa y el cerebro* y *El hombre de arena y otros relatos*. Están en `fuente/`, que no se sube al repositorio.
- Pendientes: *Sleepy Hollow*, *¿Qué fue eso?*, *La cruz del diablo*, *La sombra y el espejo* y *Los muertos y los invisibles*.
- Por confirmar con el responsable: la reutilización de las traducciones de Raúl Pozo (los créditos de *El papel amarillo* dicen «© De la traducción: Raúl Pozo») y de Marta Luengo (*El Horla*).

## 24-11-2026 (noche)
- El responsable confirma que **todas las traducciones son de la casa** y se pueden reutilizar, también las de
  Raúl Pozo y Marta Luengo. Crédito genérico: «Traducción: El Gabinete Negro».
- Bécquer no vino en los manuscritos. Se toma de Wikisource en español: *Obras*, Librería de Fernando Fe.
  - Ortografía actualizada: «á» → «a», «fué» → «fue», guiones de corte unidos.
  - Capitulares restituidas.
- **Selección: 17 textos (16 relatos y *Carmilla*), por orden de publicación, 1816-1893**:
  - Hoffmann: «El hombre de arena» y «La casa vacía».
  - Irving: «Sleepy Hollow».
  - O’Brien: «La habitación perdida» y «¿Qué fue eso?».
  - Bulwer-Lytton: «La casa y el cerebro».
  - Bécquer: «Los ojos verdes», «El monte de las ánimas» y «Maese Pérez».
  - Le Fanu: *Carmilla*. Sus capítulos van como rótulos centrados, no como partes, para que el índice no los
    mezcle con los relatos que siguen.
  - Braddon: «La sombra en la esquina».
  - Maupassant: «La mano» y «El Horla». Las fechas del diario, en negrita.
  - Bierce: «Halpin Frayser», «La ventana tapiada» y «La cosa maldita».
  - Gilman: «El papel amarillo».
  - Unas 134.000 palabras. Comprobado: sin párrafos partidos, sin comillas rectas, sin capitulares perdidas.
- **Prólogo**: ≈ 1.900 palabras, texto seguido sin apartados (como pidió el responsable para el de Lovecraft).
  BORRADOR, pendiente de aprobación.
- **Apéndice**: ocho apartados en versales, como el de Lovecraft:
  - cronología;
  - guía de los 17 textos;
  - el espacio cerrado;
  - lo siniestro (Freud);
  - la duda fantástica (Todorov);
  - mujeres y fantasmas;
  - herencia;
  - sobre esta edición.
- **Interior**: 404 páginas, fuentes incrustadas, página de reseña.
- **Cubierta**: tapa blanda en papel crema, lomo de 25,65 mm, **13,260 × 9,250 in**. Tres propuestas (`cubierta/CREDITOS.md`):
  - **A**: Füssli, *La pesadilla* (grabado de 1791). Es la activa.
  - **B**: Friston, ilustración de *Carmilla* (1872). `_p1`.
  - **C**: Böcklin, *La isla de los muertos* (1880). Queda muy oscura. `_p2`.
- **Scripts**:
  - `cubierta.py` admite `autor_portada` (varias líneas con «|») y `autor_lomo` para antologías.
  - El volumen con texto («Edición especial») sale bien en Cámara Sellada.
  - Los nombres de autor se ajustan al marco.

## Pendiente (CONSULTA)
1. Título (provisional: *La cámara sellada. Antología esencial del relato gótico y de fantasmas (1816-1893)*).
2. Prólogo.
3. Cubierta definitiva.
4. Precio (propuesta 19,95 € / 5,99 €) y «Edición especial».

## Decisiones del responsable (24-11-2026)
- **Título**: *Noche de difuntos. Antología esencial del relato gótico y de fantasmas*. Carpeta renombrada de
  `proyectos/la-camara-sellada/` a `proyectos/noche-de-difuntos/`.
- **Prólogo**: aprobado.
- **Precio**: 19,95 € tapa blanda y 5,99 € ebook. **Volumen**: «Edición especial».
- **Cubierta**: la ilustración la hará el responsable con ChatGPT, a partir del prompt del Editor Jefe (en el
  informe del chat del 24-11-2026 y en `cubierta/PROMPT_CHATGPT.md`). Mientras tanto, la A (Füssli) es provisional.

## Pendiente
- Ilustración del responsable → componer la cubierta y regenerar el EPUB.
- Fecha de lanzamiento (CONSULTA): el título pide la temporada de difuntos y Halloween.
- ISBN, al darlo de alta en KDP.

## Cubierta definitiva (24-11-2026)
- Ilustración del responsable (ChatGPT) compuesta en el estilo de Cámara Sellada. Pasa a ser la ilustración principal.
- Cubierta: `cubierta/noche-de-difuntos_cubierta_kdp.pdf`, **13,260 × 9,250 in**, crema.
- EPUB regenerado con la portada. Füssli queda como `_p3`.
- Resolución: ≈ 255 ppp en el recuadro. KDP lo acepta, pero si ChatGPT puede exportarla mayor (≥ 1200 × 1800 px),
  basta con sustituir `cubierta/responsable_pasillo_difuntos.png` y ejecutar `cubierta.py`.

## Para subir a KDP
- **Tapa blanda**: interior `interior/noche-de-difuntos_interior_6x9.pdf` (404 páginas, papel crema, sin sangrado)
  y cubierta `cubierta/noche-de-difuntos_cubierta_kdp.pdf`.
- **Ebook**: `ebook/noche-de-difuntos_kindle_create.docx` o `ebook/noche-de-difuntos.epub`.
- Precio: 19,95 € / 5,99 €. Serie: Cámara Sellada, sin número.

## Cupo de KDP (24-11-2026)
- **Envío: semana del 29-11 al 5-12**, junto con *813* (cupo de 2 títulos nuevos por formato y semana). Lanzamiento como regalo de Navidad: **confirmado por el responsable el 24-11-2026**.

## Ficha KDP (24-11-2026)
- `kdp.md`: autor principal Bécquer, con los demás autores como colaboradores; descripción, categorías, palabras clave, precios, declaración de IA y posicionamiento.

## ISBN (30-11-2026)
- El responsable da el ISBN de la tapa blanda: **9798147405963** (ISBN gratuito de KDP). En `libro.toml`:
  `isbn = "9798147405963"` e `isbn_ebook = ""` (el ISBN de KDP no vale para el ebook).
- Interior regenerado: sigue en **404 páginas**; créditos comprobados; fuentes incrustadas. DOCX y EPUB regenerados, sin ISBN.
- La cubierta no cambia: 13,260 × 9,250 in.
- **Fase: listo para KDP.** Subir `interior/noche-de-difuntos_interior_6x9.pdf` y `cubierta/noche-de-difuntos_cubierta_kdp.pdf`.

## Firma del prólogo (30-11-2026, aviso del responsable)
- «— El Editor / El Gabinete Negro» quedaba sola en la p. 9. Corregido en la plantilla (`plantillas/libro.typ`): el
  último párrafo del prólogo va siempre unido a la firma. Ahora la p. 9 lleva el último párrafo y la firma.
- Sigue en **404 páginas** (la cubierta no cambia); fuentes incrustadas. DOCX y EPUB regenerados.
- Comprobados los demás interiores: en ninguno queda la firma sola.

## Publicación (30-11-2026)
- El responsable lo ha subido a KDP. **ASIN: B0HTC54NYS.** ISBN de la tapa blanda: 9798147405963.

## Edición en tapa dura con láminas (decisión del responsable, 1-12-2026)
- Se añade una **edición en tapa dura** con una lámina a página completa por texto (como Archivo Arcano). Es un formato
  nuevo del mismo título: **no cuenta para el cupo de KDP** (confirmado por el responsable). La tapa blanda y el ebook no cambian.
- Interior: `python3 scripts/maquetar.py proyectos/<slug> --tapa-dura` → `interior/<slug>_interior_tapa_dura_6x9.pdf`, con las
  láminas y el ISBN de la sección `[tapa_dura]` de `libro.toml`.
- En curso: búsqueda de láminas de dominio público (hasta 6 generadas con OpenAI para los huecos).
- Pendiente: plantilla de KDP de tapa dura (papel crema) con el número de páginas → cubierta adaptada; ISBN de la tapa dura; precio.
- 1-12-2026: **11 láminas de dominio público** (créditos en `laminas/CREDITOS.md`), 6 de ellas originales o de época del
  propio texto: dibujo de Hoffmann para «El hombre de arena», Darley (Sleepy Hollow, 1850), Redon (*La Maison hantée*, 1896,
  para Bulwer-Lytton), Friston (*Carmilla*, 1872), Julian-Damazy (*El Horla*, h. 1908) y Hatfield («The Yellow Wall-Paper»,
  1892); además Britten, Füssli y tres Doré.
- **6 huecos** (La habitación perdida, Los ojos verdes, La sombra en la esquina, La mano, La ventana tapiada, La cosa maldita),
  con prompts en `laminas/CREDITOS.md`. **CONSULTA**: aprobar 6 imágenes generadas con OpenAI para estos dos omnibus (la
  aprobación de «hasta 6» era para *El libro de las momias*).
- Interior de tapa dura provisional, con 11 láminas: **418 páginas** (con las 17, unas 430); fuentes incrustadas.

## Tapa dura: plantilla de KDP, ISBN y precio (1-12-2026)
- Plantilla de KDP: **418 páginas, papel crema, 14.809 × 10,417 in, lomo 1.234 in**. ISBN de la tapa dura: pendiente (el responsable no puede crearlo esta semana: cupo de subidas de KDP cerrado).
- **Precio aprobado: 27,95 €** (tapa dura).
- Cubierta: `python3.13 scripts/cubierta.py proyectos/noche-de-difuntos --tapa-dura` → `cubierta/noche-de-difuntos_cubierta_tapa_dura.pdf`, mismo
  diseño que la tapa blanda, a la medida exacta de la plantilla; comprobada sobre las guías (lomo, bisagras, vuelta). La portada
  del ebook no cambia.
- Interior: `interior/noche-de-difuntos_interior_tapa_dura_6x9.pdf` (418 páginas).
- Lista salvo ISBN; se crea en KDP cuando se reabra el cupo.
- 1-12-2026: el responsable decide **no generar** las 6 láminas que faltaban: la tapa dura queda con 11 láminas (418 páginas).

## Revisión tipográfica de la portada (3-12-2026, encargo del responsable)
- Título con jerarquía: «NOCHE» grande (Cinzel Bold) y «de difuntos» como subtítulo (Cormorant Garamond cursiva).
- Autores fuera del recuadro, sobre el fondo oscuro, en un cuerpo mayor (legibles en miniatura); «EDICIÓN ESPECIAL»
  más cerca y con menos espaciado. Opciones nuevas de `scripts/cubierta.py` para Cámara Sellada (`titulo_estilo =
  "jerarquia"`, `autores_fuera = true`); el resto de la colección no cambia.
- Regeneradas: tapa blanda `cubierta/noche-de-difuntos_cubierta_kdp.pdf` (13,260 × 9,250 in, sin cambio de medida),
  **tapa dura** `cubierta/noche-de-difuntos_cubierta_tapa_dura.pdf` (14,809 × 10,417 in, plantilla de KDP), portada de
  ebook y EPUB. Al estar publicado, la tapa blanda y el ebook se actualizan con una resubida (no cuenta para el cupo).
- CONSULTA: aprobar la portada corregida.
- **4-12-2026: portada corregida aprobada** por el responsable (tapa blanda, tapa dura y ebook). Pendiente: resubirla en
  KDP (tapa blanda y ebook; la tapa dura, cuando se cree el título).

## Tapa dura: ISBN (7-12-2026)
- **ISBN de la tapa dura: 9798149890798** (dado por el responsable). Puesto en `[tapa_dura]` de `libro.toml` y en `kdp.md`.
- Interior regenerado (`python3 scripts/maquetar.py proyectos/noche-de-difuntos --tapa-dura`): **418 páginas**, como la plantilla
  de KDP, así que la cubierta `cubierta/noche-de-difuntos_cubierta_tapa_dura.pdf` (14,809 × 10,417 in) vale tal cual; fuentes incrustadas.
- **Tapa dura: lista para KDP.** Subir `interior/noche-de-difuntos_interior_tapa_dura_6x9.pdf` y la cubierta de tapa dura (portada corregida del 4-12).

## Tapa dura publicada (8-12-2026)
- El responsable confirma que la **tapa dura ilustrada** está a la venta: **ASIN B0HV74VZW1** (ISBN 9798149890798).

- 23-12-2026: contenido A+ «Las cinco estancias» creado en `aplus/` a petición del responsable, para subirlo a KDP (tapa dura, tapa blanda y ebook).
