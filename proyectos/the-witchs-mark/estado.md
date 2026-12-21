# The Witch's Mark: Classic Tales of Witches and Witchcraft — antología · Black Cabinet Classics, n.º 3 provisional

**Fase:** **enviado a KDP** (21-12-2026): tapa blanda ASIN **B0HX4CN5KW** (ISBN 9798155218463; 254 págs.). Antes: maquetado (3-12-2026), aprobado (30-11-2026)

## Decisiones del responsable
- 30-11-2026: aprueba el título (ficha `candidatos/2026-11-30_the-witchs-mark.md`).

## Pendiente
- Texto en inglés + introducción y notas propias (edición anotada).
- CONSULTA: orden de producción y fecha de lanzamiento; numeración; precio (la ficha lleva propuesta); inicio de la traducción completa.


## Calendario (30-11-2026, decisión del responsable: 2 novedades por semana)
- **Envío a KDP: semana del 20-26 de diciembre de 2026.** Ver `informes/2026-11-30_calendario.md`.

## 3-12-2026: textos y primera maqueta
- **Fase: aprobado → texto → maquetado** (1.ª maqueta). Black Cabinet Classics **n.º 3**, `isbn = "Pending"`, papel crema.
- **Fuentes** (Gutenberg da 503 y las descargas de Internet Archive están bloqueadas por el proxy de este entorno: solo
  se ha podido usar en.wikisource, por `/wiki/` con User-Agent; la API daba 429). Originales en `fuente/` con su URL:
  - Burns, «Tam o’ Shanter» (*Poetical Works*, Globe; páginas validadas) · Gogol, «The Viy», trad. Claud Field (1916;
    corregido) · Barham, «The Hand of Glory» (*Ingoldsby Legends*; **6 de 8 páginas sin corregir en Wikisource**:
    corregido a mano) · Hawthorne, «Feathertop» (*Mosses*, 1854; transcripción sin escaneo: corregido a mano) ·
    Stevenson, «Thrawn Janet» (*The Merry Men*; corregido) · M. R. James, «The Ash-tree» y «Casting the Runes»
    (validados) · Whitehead, «Jumbee» (*Weird Tales*, reimpresión de 1938; validado; anuncios de la revista eliminados).
  - **Fuera por falta de copia fiable** (no están en Wikisource; Gutenberg e IA inaccesibles): Gaskell, «Lois the
    Witch»; Hogg, «The Witches of Traquair»; Freeman, «The Little Maid at the Door»; Linton, *Witch Stories* (opcional).
- **Limpieza**: comillas curvas, rayas, «…», versalitas de arranque, marcas de página, notas de Wikisource, anuncios.
  Erratas corregidas: «Dickson» → «Dickon», «rolledup», «wornout» (Hawthorne); «claught baud» → «haud», «M ’Clour»,
  «over weel. for» (Stevenson); «gibbet aims» → «airns», «Rigwooddie», «Strang», «full in this Buke» → «is» (Burns);
  «man’ eye», «had of the foe», «Groo», «murders there», «Round he neck», «Not stout oak» (Barham); «bad heard»,
  «itzelf», «da silva» (Whitehead); «mountain- slope» (Gogol); «don‘t/won‘t» (James). Revisión con pyspellchecker:
  solo quedan dialecto, escocés, latín y grafías de época. Las dos notas al pie de Stevenson pasan a las Notes.
- **Verso** (Burns, Barham): `maquetar.py` une en un párrafo las líneas seguidas, así que cada verso va como bloque
  `> ` propio (sangrado 1 cm); párrafos de verso marcados con sangría (Burns, según las sangrías de la edición) o con
  una línea en blanco (`->`+espacio de anchura cero+`<-`, Barham). Interlineado entre versos algo amplio (6 pt).
- **Aparato** (borrador, CONSULTA): introducción (`texto/00_prologo.md`, ≈ 1.800 palabras, firmada «The Editor»),
  notas de cabecera, Notes (`99_apendice.md`: cronología de los procesos, notas a cada texto con la nota sobre el
  lenguaje de «Jumbee», glosario de escocés, sobre esta edición).
- **Maqueta**: `interior/the-witchs-mark_interior_6x9.pdf`, **162 páginas** (par), ≈ 48.800 palabras de texto
  (53.000 con el aparato); fuentes incrustadas (Caladea, Carlito). Revisadas portadilla, créditos, manifiesto,
  introducción, aperturas, Notes, reseña e índice. `ebook/the-witchs-mark_kindle_create.docx` y `ebook/the-witchs-mark.epub`
  (sin portada).
- **Cubierta**: prompt en `cubierta/PROMPT_CHATGPT_CUBIERTA_COMPLETA.md` (diseño de serie; violeta #5a2d5e propuesto;
  12,655 × 9,25 in para 162 páginas en crema). Sinopsis y gancho de contracubierta en `[cubierta]` de `libro.toml`.

## Pendiente (3-12-2026)
- CONSULTAS: (1) el libro queda en 162 páginas en vez de ≈ 320: ¿se publica así (8 textos) o se buscan sustitutos de
  dominio público en Wikisource, o se espera a que el responsable descargue de Gutenberg «Lois the Witch»,
  Hogg y Freeman (n.º 76948)?; (2) introducción y notas; (3) color de la cubierta (violeta o rojo brasa);
  (4) precio (la ficha proponía 16,99 $ / 4,99 $ para ≈ 330 págs.; con 162 págs. quizá 12,99 $ / 3,99 $); (5) autor
  principal en KDP (propuesta: Robert Louis Stevenson o M. R. James); (6) se mantiene «Jumbee» con nota editorial.
- Ilustración/cubierta del responsable (ChatGPT) → PDF y portada de ebook; recalcular si cambian las páginas.
- Lectura de corrección completa; ficha `kdp.md`; `novedades/para-redes.md` cerca del lanzamiento.
- Envío a KDP: semana del 20-26 de diciembre de 2026.

## 3-12-2026 (tarde): 2.ª maqueta con «Lois the Witch»
- Nueva vía indicada por el coordinador: copias Gutenberg de Internet Archive por `https://archive.org/stream/<id>/<fichero>`.
- **Añadido**: Gaskell, «Lois the Witch» (1859), ≈ 36.300 palabras, de Gutenberg n.º 24879 (*Curious, if True*;
  `fuente/gaskell_lois-the-witch_gutenberg24879.txt`) → `texto/05_gaskell.md`, entre Hawthorne y Stevenson (los
  ficheros de Stevenson, James y Whitehead se renumeran 06–09). Limpieza: comillas curvas, rayas, la cita de *Hudibras*
  reintegrada en su párrafo, declaración de los jurados en bloque. Dos caracteres dañados en la copia de IA
  («tête-à-tête», «Cæsar’s») restituidos. El texto plano de Gutenberg no conserva las cursivas (consta en las Notes).
- **Cotejo**: «Feathertop» de Wikisource coincide palabra por palabra con Gutenberg n.º 512 (*Mosses*,
  `fuente/hawthorne_feathertop_gutenberg512_cotejo.txt`), salvo mis correcciones «rolled-up», «worn-out».
- **Sigue fuera**: Hogg, «The Witches of Traquair» (IA solo tiene el vol. I de *The Shepherd’s Calendar*, que no lo
  incluye, ni está en *The Brownie of Bodsbeck* ni en *Great English Short-Story Writers*); Freeman, «The Little Maid at
  the Door» (*Silence*, Gutenberg n.º 76948, no está en IA); Barham sin cotejar (las *Ingoldsby Legends* de Gutenberg no
  están en IA). Linton, *Witch Stories* (n.º 32176), sí está, pero no se incluye: es ensayo histórico y su capítulo de
  Salem repite el asunto de Gaskell (CONSULTA si se quiere el de Pendle).
- Actualizados: introducción (≈ 2.000 palabras, párrafo sobre Gaskell), Notes (cronología 1697 y 1859, nota a «Lois»,
  sobre esta edición), créditos y sinopsis en `libro.toml`, `paginas = 254`, prompt de cubierta (12,885 × 9,25 in).
- **Maqueta**: **254 páginas** (par), 9 textos, ≈ 85.100 palabras de texto; fuentes incrustadas (solo Caladea y
  Carlito). Sin avisos. Revisadas a baja resolución la apertura y el final de «Lois», Thrawn Janet, Notes e índice.
- La consulta (1) del bloque anterior queda así: ¿se publica con 9 textos y 254 págs., o se espera a Hogg y Freeman?
  Precio propuesto con 254 págs.: 14,99 $ / 4,99 $ (CONSULTA).

## Cubierta (3-12-2026)
- **Una propuesta** (norma del responsable, 3-12-2026: 1 por título): ilustración generada con la API de OpenAI (1 imagen),
  linograbado violeta belladona (#5a2d5e) y negro sobre hueso, diseño de serie de los n.º 1 y 2.
- `cubierta/the-witchs-mark_cubierta_kdp.pdf` (**12,885 × 9,250 in**, 254 págs., crema, lomo 0,635 in) y
  `cubierta/the-witchs-mark_portada_ebook.jpg`. Revisada visualmente: textos legibles, lomo centrado, zona del código libre.
- CONSULTA: aprobar la cubierta (y con ella el color violeta).

## Decisiones del responsable (3-12-2026)
- Se publica con **9 textos y 254 páginas** (sin Hogg ni Freeman).
- Precio aprobado: **14,99 $ tapa blanda y 4,99 $ ebook**.
- **Introducción y notas aprobadas**. Se mantiene **«Jumbee»** con su nota editorial.
- Autor principal en KDP: **M. R. James**.
- **Cubierta violeta aprobada** (definitiva).
- Pendiente: ficha `kdp.md` e ISBN → listo para KDP. Envío: 20-26 dic.
- Ficha `kdp.md` hecha (3-12-2026). **Fase: listo para KDP salvo ISBN.** Territorios: todos salvo México y Colombia (como el n.º 2), por confirmar.
- 3-12-2026: territorios confirmados por el responsable: todos salvo México y Colombia.

## 21-12-2026 · ISBN
- El responsable da el ISBN de KDP de la tapa blanda: **9798155218463**. Interior, DOCX y EPUB regenerados: **254 págs.**
  (sin cambios), fuentes incrustadas, créditos revisados. La cubierta vale tal cual. **Listo para KDP** (envío 20-26 dic.).

## 21-12-2026 · Línea en inglés en pausa
- El responsable pausa la línea en inglés, pero lo que está listo se publica: *The Witch's Mark* sigue con su envío del 20-26 dic.

## 21-12-2026 · Enviado a KDP
- ASIN de la tapa blanda dado por el responsable: **B0HX4CN5KW**.
