# Older Than the Church — antología en inglés (folk horror)

**Fase:** revisión (cubierta definitiva, ficha KDP y decisiones del 30-11-2026); 354 págs. Pendiente: corrección final e ISBN.

## Decisiones del responsable
- 23-11-2026: aprueba la n.º 2 del plan de la línea en inglés (`candidatos/2026-11-23_plan-linea-ingles.md`) y la pone en producción el 24-11-2026 a las 4:05.

## Pendiente
- Plantilla en inglés. Introducción y notas propias (edición anotada). Lanzamiento previsto en septiembre de 2027 (Halloween).

## 25-11-2026
- Pasa a la línea nueva en inglés, **Black Cabinet Classics** (nombre provisional), como **n.º 2**. Cubierta con el
  mismo diseño que el n.º 1, en ocre o rojo óxido.

## 30-11-2026: textos completos (salvo Grant Allen) y primera maqueta
- **Fase: texto → maquetado** (primera maqueta).
- **Fuentes** (Gutenberg sigue dando 503 en este entorno):
  - Wikisource en inglés, copias transcritas de las primeras ediciones (13 relatos): Hawthorne, Nesbit, Kipling,
    Buchan («No-Man’s-Land»), M. R. James (los dos), Benson (los dos), Saki (los dos), Wharton y Lovecraft
    («The Picture in the House» y «The Festival» según *Weird Tales*; «The Dunwich Horror», *Weird Tales*, abril de 1929).
    Se descarga por `/wiki/` (la API devolvía 429).
  - Copias de Project Gutenberg conservadas en Internet Archive (texto corregido de Gutenberg, no OCR):
    Hardy, «The Withered Arm» (`wessextales03056gut`); Vernon Lee, «Dionea» (`hauntings09956gut`);
    Buchan, «The Grove of Ashtaroth» (`themoonenduretht00715gut`).
  - **Grant Allen, «Pallinghurst Barrow» (1892): no hay copia corregida** (ni Wikisource ni Gutenberg). Queda fuera
    de momento: 17 relatos. CONSULTA: dejarlo fuera o esperar a Gutenberg.
- **Limpieza**: comillas tipográficas, rayas, versalitas de arranque, cabeceras y marcas de página de Wikisource,
  secciones (`->**I**<-`), fechas de «Dionea» a la derecha. Erratas evidentes corregidas: «its Just» (Wharton),
  «awakended», «screeehin’» (Dunwich), «spattertering» (Picture). Se conservan grafías británicas y dialecto.
  Revisión ortográfica automática (pyspellchecker): solo dialecto, latín y grafías británicas.
- **Notas de cabecera** en cada relato, **introducción** (`texto/00_prologo.md`, ≈ 850 palabras, **borrador pendiente
  de aprobación**) y **notas** (`texto/99_apendice.md`: cronología, Pan y los eduardianos, la raza antigua bajo la
  colina, sobre esta edición).
- **Maqueta**: `interior/older-than-the-church_interior_6x9.pdf`, **354 páginas**, ≈ 130.000 palabras; fuentes
  incrustadas (Caladea, Carlito). Revisadas portadilla, créditos, introducción, aperturas, notas, reseña e índice.
  `ebook/older-than-the-church_kindle_create.docx` y `ebook/older-than-the-church.epub` (sin portada todavía).
- **Cubierta**: prompt para ChatGPT en `cubierta/PROMPT_CHATGPT_CUBIERTA_COMPLETA.md` (mismo diseño que el n.º 1,
  rojo óxido; 13,135 × 9,25 in para 354 páginas en crema).

## Pendiente
- CONSULTAS: introducción, color de la cubierta (rojo óxido u ocre), Grant Allen, precio (propuesta 16,99 $ / 4,99 $),
  autor principal en KDP (propuesta: H. P. Lovecraft, como en el n.º 1).
- Cubierta del responsable (ChatGPT) → PDF y portada de ebook.
- Lectura de corrección completa y ficha `kdp.md`.
- Lanzamiento previsto: septiembre de 2027 (Halloween). Todos los textos son anteriores a 1931 y sus autores murieron
  antes de 1946: derechos mundiales.

## Cubierta (30-11-2026)
- Decisiones del responsable (30-11-2026): **color rojo óxido** (#9b3d23); **generar 2 propuestas** de ilustración con
  la API de OpenAI (saldo recargado).
- Generadas 2 ilustraciones (`gpt-image-2`, 1024 × 1536; coste: 2 imágenes en calidad alta). Créditos en `cubierta/CREDITOS.md`.
- Cubierta compuesta por el Editor Jefe con `cubierta/componer_cubierta.py`, en el diseño de serie del n.º 1: banda
  superior, Oswald y Cormorant Garamond (OFL), fondo hueso con grano. Barras de KDP: hueco libre abajo a la derecha de la contra.
  - Propuesta 1: `cubierta/older-than-the-church_cubierta_kdp_p1.pdf` / `.jpg` y `…_portada_ebook_p1.jpg`.
  - Propuesta 2: `cubierta/older-than-the-church_cubierta_kdp_p2.pdf` / `.jpg` y `…_portada_ebook_p2.jpg`.
  - Medida: **13,135 × 9,250 in** (354 páginas, crema, lomo 22,48 mm). PDF solo de imagen (sin fuentes que incrustar).
  - Resolución de la ilustración en el recuadro: ≈ 200 ppp (1024 px en 5,1 in). KDP la acepta, pero para imprenta
    convendría ampliarla (≥ 1536 px de ancho): CONSULTA (nueva generación a mayor tamaño o ampliación).
- CONSULTA: elegir la propuesta definitiva (1 o 2).

## Cubierta definitiva (30-11-2026)
- Decisión del responsable (30-11-2026): **propuesta 1**, ampliada por el Editor Jefe (sin nueva generación).
- Ampliación local ×2 (Lanczos + enfoque suave): `cubierta/ilustracion_20261130_1121_1_x2.png`, 2048 × 3072 px → ≈ 400 ppp
  en el recuadro. Revisada a 300 ppp: trazo limpio, sin artefactos.
- **Definitiva**: `cubierta/older-than-the-church_cubierta_kdp.pdf` (13,135 × 9,250 in, 354 páginas, crema) y
  `cubierta/older-than-the-church_portada_ebook.jpg` (1600 × 2560). Las `_p1` y `_p2` quedan como propuestas (la 2, descartada).
- EPUB regenerado con la portada. Si cambia el número de páginas, volver a ejecutar
  `componer_cubierta.py cubierta/ilustracion_20261130_1121_1_x2.png "" 0.02`.

## Decisiones del responsable (30-11-2026)
- **Introducción aprobada.**
- **Grant Allen, «Pallinghurst Barrow», fuera**: el libro queda en 17 relatos.
- **Precio**: 16,99 $ la tapa blanda y 4,99 $ el ebook (resto de mercados, según `kdp.md`).
- **Autor principal en KDP**: H. P. Lovecraft.
- Ficha KDP preparada: `kdp.md`.

## Pendiente
- Lectura de corrección completa (texto ya cotejado con corrector ortográfico; falta lectura humana o pasada final).
- ISBN gratuito de KDP al dar de alta el libro (envío previsto en septiembre de 2027).


## Calendario (30-11-2026, decisión del responsable: 2 novedades por semana)
- **Envío a KDP: semana del 13-19 de diciembre de 2026 (antes, septiembre de 2027).** Ver `informes/2026-11-30_calendario.md`.

## Corrección final (3-12-2026)
Pasada completa de corrección sobre `texto/*.md` (revisión automática de todo el texto: comillas por párrafo, cursivas,
guiones de corte, espacios, palabras duplicadas, palabras desconocidas, párrafos partidos; lectura de introducción, notas de
cabecera y notas; cotejo con Wikisource de los pasajes dudosos). **≈ 90 cambios**; ortografía histórica y dialecto intactos.
- **Comillas** (≈ 40): comillas de cierre convertidas en apertura tras raya o cursiva (`——“` → `——”`, `tenebris*“` →
  `tenebris*”`) en Nesbit, Buchan, Benson (2 relatos), Saki, Wharton, Lovecraft («Picture») y M. R. James; aperturas anidadas
  `‘”` → `‘“` (Hardy, Kipling, «Count Magnus»); cierres `——‘` → `——’`; «‘im», «‘ud» → «’im», «’ud»; Hardy «in ‘13» → «’13»;
  comilla de cierre equivocada o ausente («A Warning to the Curious», «The Dunwich Horror»).
- **Guiones de corte de línea** (Hardy, 11): «three- fourths», «well- nigh», «bed- chamber», «mail- coach», «Port- Bredy»…
- **Erratas**: «New New Year» (Kipling); «Have not not yet seen» (James; errata de la 1.ª edición, corregida en las posteriores);
  «IIth chapter of Ist Kings» → «11th… 1st», «manad» → «maenad», punto final ausente (Buchan, «Ashtaroth»); «Kerfol.” she said»
  → «Kerfol,” she said» (Wharton); «with him, Or did» → «. Or did» (James); «*Necronomicon *»; «Dlaus Wormius» → «Olaus» y
  «thoirgh» → «though» (erratas de *Weird Tales* que reproduce Wikisource); «involuntarily,» → «.» (Hardy).
- **Vernon Lee** (copia de Gutenberg sin acentos): «Montemiro» → «Montemirto» (fecha de la primera carta), Tannhäuser, Dupré,
  *enchantées*, *protégé(e)* (7).
- **Uniformidad**: rayas sin espacios en Hawthorne (5, como en el resto del libro); «… .» → «…» (9).
- **Notas y datos**: «No-Man’s-Land» no transcurre en los Borders (el pastor dice que su familia era «de los remotos Borders»;
  la acción está en las colinas de Galloway: Cairnsmore, los Rhynns) → «hills of south-western Scotland» en la nota de
  cabecera y en las notas; *The Novel of the Black Seal* → «“The Novel of the Black Seal”, an episode of *The Three Impostors*
  (1895)»; «Wharton’s *Kerfol* (1916)» → *Xingu and Other Stories* (1916); *Mosses from an Old Manse* (1846). Introducción:
  «arranged in the order in which they appeared» → «arranged, broadly, in the order…» («The Festival», *Weird Tales*, enero de
  1925, es anterior a «A Warning to the Curious», *London Mercury*, agosto de 1925); el término *folk horror* «around 1970» →
  «in the early 1970s» (*The Wicker Man* es de 1973). Resto de fechas, revistas y datos de la cronología: correctos.
- **Maqueta**: **354 páginas, sin cambios** (la cubierta de 13,135 × 9,250 in sigue valiendo); fuentes incrustadas; sin avisos de
  convergencia. DOCX y EPUB (con portada) regenerados.

### CONSULTAS para el responsable
1. Orden de «A Warning to the Curious» (15) y «The Festival» (16): se ha matizado la introducción («broadly»); la alternativa es
   intercambiarlos. `kdp.md` dice «arranged in the order they were written», que tampoco es exacto: propuesta «arranged in order of
   first publication» si se intercambian, o «in roughly chronological order».
2. «The Man Who Went Too Far», «First published in 1904»: no he podido verificar la primera publicación en revista; la fecha
   segura es la del libro *The Room in the Tower* (1912).
3. El texto de «Dionea» (Gutenberg) parece de una edición americana («parlor», «neighboring»), aunque la nota de la edición cita
   *Hauntings* (1890). Se deja así; se puede matizar la nota.

## Decisión del responsable (3-12-2026)
- **Los relatos van en estricto orden cronológico** (de primera publicación).
- Aplicado (3-12-2026): orden estrictamente cronológico de primera publicación. Cambios: «The Man Who Went Too Far» pasa
  al n.º 11 (primera publicación documentada: *The Room in the Tower*, 1912; la fecha de 1904 no se pudo confirmar), tras
  los dos de Saki (1911); «The Festival» (enero de 1925) va antes de «A Warning to the Curious» (agosto de 1925).
  Corregidos la nota de cabecera de Benson, los créditos, la cronología, la introducción («in the order in which they
  first appeared») y `kdp.md`. Interior regenerado: **354 páginas** (la cubierta no cambia); DOCX y EPUB regenerados.

## 14-12-2026
- **DC-12** (aprobada el 11-12-2026): palabras clave n.º 5 y n.º 7 de `kdp.md` cambiadas (`folk horror books pagan ritual standing stones`; `christmas gift for horror fans paperback`).

## 16-12-2026 · ISBN
- **ISBN de la tapa blanda: 9798153236605** (KDP, dado por el responsable). Interior regenerado con él en los créditos;
  fuentes incrustadas. **Fase: listo para KDP.**

## 16-12-2026 · Enviado
- Tapa blanda creada en KDP: **ASIN B0HWFJ14TJ** (dato del responsable).
