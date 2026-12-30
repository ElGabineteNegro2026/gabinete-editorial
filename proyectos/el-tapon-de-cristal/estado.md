# El tapón de cristal · Archivo Lupin, Dossier V

**Fase:** revisión (lectura de corrección hecha el 14-12-2026; interior 268 págs.; cubierta aprobada)

## Decisiones del responsable
- 2-12-2026: aprueba el título (ficha `candidatos/2026-12-02_el-tapon-de-cristal.md`) como novedad de enero. Envío a KDP: semana del 3-9 de enero de 2027.

## Pendiente
- Traducción propia del francés (fr.wikisource), ≈ 75.000 palabras → ≈ 240 págs.
- Precio: 13,95 € tapa blanda / 2,99 € ebook (como los Dossiers I-III), CONSULTA.

## Precio (2-12-2026)
- ~~16,49 €~~ → **14,95 € tapa blanda** (DC-6, 3-12-2026) y 2,99 € ebook. Ficha `kdp.md` corregida el 7-12-2026.

## Traducción y maqueta (3-12-2026)
- Fuente: fr.wikisource, `Le_Bouchon_de_cristal/Texte_entier` (texto validado), copia en `fuente/` con URL.
  **Incidencia**: es el texto del **folletín de *Le Journal*** (25-9 a 9-11-1912), no el de la edición en libro
  (Lafitte, 1912), que no está en Wikisource. Mismos 13 capítulos y títulos; diferencias menores sin cotejar.
- Traducción propia, capítulo a capítulo, en `texto/NN_*.md`; notas en `notas_traduccion/notas.md`.
- `libro.toml`: Dossier V, créditos con título original y año, «Traducción: El Gabinete Negro», ISBN «En
  trámite», papel crema, `dossier = "V"`, sin ilustración; sinopsis y cita provisionales (para la cubierta).
- Borradores **PENDIENTES DE APROBACIÓN**: `texto/00_prologo.md` (≈ 1.100 palabras) y `texto/99_apendice.md`
  (≈ 1.250 palabras: Lupin tras *813*, escándalo de Panamá y los «27», Poe, lugares, esta traducción).

## Capítulos (actualizado el 3-12-2026)

| Cap. | Título (fr → es) | Palabras fr | Fichero | Palabras es | Estado |
|---|---|---|---|---|---|
| 1 | Arrestations → Detenciones | 5.185 | `texto/01_detenciones.md` | 4.927 | traducido |
| 2 | Huit ôtés de neuf. reste un → De nueve quitas ocho. queda uno | 5.430 | `texto/02_nueve-menos-ocho.md` | 5.191 | traducido |
| 3 | La vie privée d’Alexis Daubrecq → La vida privada de Alexis Daubrecq | 5.466 | `texto/03_la-vida-privada.md` | 5.202 | traducido |
| 4 | Le chef des ennemis → El jefe de los enemigos | 4.827 | `texto/04_el-jefe-de-los-enemigos.md` | 4.566 | traducido |
| 5 | Les Vingt-Sept → Los Veintisiete | 6.837 | `texto/05_los-veintisiete.md` | 6.447 | traducido |
| 6 | La peine de mort → La pena de muerte | 7.059 | `texto/06_la-pena-de-muerte.md` | 6.625 | traducido |
| 7 | Le profil de Napoléon → El perfil de Napoleón | 5.416 | `texto/07_el-perfil-de-napoleon.md` | 5.294 | traducido |
| 8 | La tour des Deux-Amants → La torre de los Dos Amantes | 4.884 | `texto/08_la-torre-de-los-dos-amantes.md` | 4.592 | traducido |
| 9 | Dans les ténèbres → En las tinieblas | 5.457 | `texto/09_en-las-tinieblas.md` | 5.186 | traducido |
| 10 | Extra-dry ? → ¿Extra-dry? | 4.560 | `texto/10_extra-dry.md` | 4.380 | traducido |
| 11 | La Croix de Lorraine → La cruz de Lorena | 6.272 | `texto/11_la-cruz-de-lorena.md` | 5.923 | traducido |
| 12 | L’échafaud → El cadalso | 4.387 | `texto/12_el-cadalso.md` | 4.258 | traducido |
| 13 | La dernière bataille → La última batalla | 7.440 | `texto/13_la-ultima-batalla.md` | 7.053 | traducido |
| | **Total** | **73.220** | | **69.644** | 13/13 |

Palabras fr contadas por espacios (incluyen rayas); el texto francés tiene ≈ 67.600 palabras.
Prólogo (borrador): 1.116 palabras · Apéndice (borrador): 1.253 palabras.
**1.ª maqueta completa (3-12-2026): 270 páginas** (`interior/el-tapon-de-cristal_interior_6x9.pdf`, par), 69.608 palabras
según `maquetar.py`; las 5 fuentes incrustadas (`pdffonts`), sin avisos de «did not converge». Revisadas a baja resolución
las aperturas de los caps. VII y X, el final del XIII, el apéndice y el índice. DOCX y EPUB regenerados.
Párrafos cotejados con la fuente en VII-XIII: coinciden (XI: dirección del telegrama en una línea; XIII: se omiten
«fin» y las dos notas del folletín, ya tratadas). Para la cubierta: `paginas = 270` → lomo crema 270 × 0,0025 = 0,675 in.

## Pendiente
- Revisión de conjunto de la traducción (lectura seguida; unidad de nombres y tratamientos; ver `notas_traduccion/notas.md`).
- Cotejar, si se consigue, con la edición en libro (Lafitte, 1912): Gutenberg o Gallica.
- Maqueta definitiva, DOCX/EPUB, cubierta (2-3 propuestas, papel crema, Dossier V), ficha KDP (`kdp.md`) y
  `novedades/para-redes.md`.
- Envío a KDP: semana del 3-9 de enero de 2027.

## Consultas al responsable
1. **Prólogo y apéndice** (borradores firmados por «El Editor»): pendientes de aprobación.
2. **Nombres**: se mantienen en francés (Gilbert, Clarisse, Victoire, Jacques, Alexis Daubrecq…); en *813* se
   hispanizaron algunos nombres de pila («Rodolfo Kesselbach»). ¿Se hispanizan aquí? (reemplazo global).
3. **Fuente**: el texto es el del folletín de *Le Journal* (1912), no el de la edición en libro. ¿Se acepta, o
   se coteja con la edición Lafitte antes de cerrar?
4. **Créditos**: se incluye «Traducción: El Gabinete Negro» (en *813* se omitió la línea de traducción por ser
   la del responsable). ¿Se mantiene?

## Revisión de prólogo y apéndice frente a los caps. VII-XIII (3-12-2026)
- Prólogo: sin contradicciones y sin destripar el final (no revela el ojo de cristal, la muerte de Daubrecq ni el indulto).
- Apéndice: dos ajustes en el borrador: (1) «la confesión de haber encontrado un adversario a su altura» no está en el
  texto; se cambia por la confesión real del cap. XIII («ninguna empresa le había dado nunca tanto trabajo»); (2) «las dos
  notas se han integrado» → la primera se integra y la segunda se omite (como consta en las notas de traducción).

## Cubierta (3-12-2026)
- **Una propuesta** (norma del responsable, 3-12-2026: 1 por título): ilustración generada con la API de OpenAI (1 imagen):
  Lupin de espaldas, con chistera, alza el tapón de cristal a la luz de una farola junto al Sena. Composición de la colección.
- `cubierta/el-tapon-de-cristal_cubierta_kdp.pdf` (**12,925 × 9,250 in**, 270 págs., crema, lomo 17,14 mm) y
  `cubierta/el-tapon-de-cristal_portada_ebook.jpg`. Revisada visualmente; «DOSSIER V» (arriba a la izquierda) queda poco
  legible sobre la farola, como detalle menor. Sinopsis: cambiada la última frase («un adversario a su altura» no está en
  la novela) por «Y nunca una empresa le había costado tanto a Arsène Lupin».
- CONSULTA: aprobar la cubierta.

## Decisiones del responsable (3-12-2026)
- **Prólogo y apéndice aprobados**.
- **Nombres de pila en francés** (Gilbert, Clarisse, Victoire…). Norma general: nunca más hispanizados.
- Texto del folletín de *Le Journal*: aprobado **si es correcto** → cotejo con la edición de Lafitte en curso.
- Se mantiene la línea «Traducción: El Gabinete Negro» en créditos.
- **Cubierta aprobada** (definitiva).
- Pendiente: cotejo folletín/libro, lectura de corrección, `kdp.md`, ISBN. Envío: 3-9 ene.

## Cotejo folletín / libro (3-12-2026)
- Edición en libro de Lafitte (Internet Archive, reimpresión ilustrada por Nemecek, h. 1918-1920) y texto BEQ, cotejados con el
  folletín de *Le Journal*: mismos 13 capítulos, mismos títulos y desenlace; coincidencia del 98-99 %. **El texto es correcto**;
  se han seguido las correcciones del libro (13 cambios menores; cap. XII, los reos van a pie; cap. IX, suprimido un pasaje de
  unas 250 palabras). Detalle: `fuente/COTEJO_LIBRO_FOLLETIN.md`.
- Apéndice: la nota sobre el texto de base menciona ahora el cotejo con la edición de Lafitte (cambio mínimo, por exactitud).
- Interior regenerado: **268 páginas**. Cubierta recompuesta: **12,920 × 9,250 in** (lomo 0,670 in). DOCX y EPUB regenerados.
- 3-12-2026: revisión humana de la traducción confirmada por el responsable (declaración de IA de KDP).

## Lectura de corrección (14-12-2026)
- Lectura completa de los caps. I-XIII con cotejo del francés en los pasajes dudosos: **138 correcciones** (77 puntuales:
  24 calcos, 22 frases torpes, 9 de claridad, 12 gramaticales —sobre todo leísmo de 3.ª persona—, 3 de puntuación,
  3 de coherencia «d’Albufex», 2 léxicas, 2 ortotipográficas; y 61 sistemáticas de punto tras comilla de cierre, norma RAE
  como en *813*). Prólogo y apéndice: solo una errata (cursiva de título en el prólogo). Detalle y dudas:
  `notas_correccion_2026-12-14.md`.
- Ningún nombre de pila hispanizado. Párrafos por capítulo frente al francés: sin pasajes omitidos.
- Maqueta regenerada: **268 páginas (sin cambios; la cubierta sigue valiendo)**, fuentes incrustadas, sin avisos de
  convergencia; DOCX y EPUB regenerados. `kdp.md`: precio 14,95 € (DC-6) comprobado.
- CONSULTAS: (1) «villa María Teresa» → ¿«villa Marie-Thérèse»?; (2) frase del prólogo sobre la forma francesa de los
  nombres «como en los volúmenes anteriores» (inexacta respecto a *813*).
- Pendiente: ISBN; `novedades/para-redes.md`; envío a KDP semana del 3-9 de enero de 2027.

## Correcciones finales (28-12-2026)
- El responsable aprueba EJ-46: «villa Marie-Thérèse» (10 apariciones), frase del prólogo sobre los nombres y *La aguja hueca* en
  el apéndice. Aplicadas. Maqueta regenerada: **268 páginas** (la cubierta no cambia), DOCX y EPUB regenerados.
- Envío a KDP **adelantado a la semana del 27-12-2026 al 2-1-2027**. Se crean borradores de tapa blanda y ebook; publicar, con su visto bueno.
- ISBN de tapa blanda (KDP): **9798158074868**, en los créditos; interior regenerado (268 páginas).
- **Borradores completos en KDP (28-12-2026)**: tapa blanda TV39BH0C4BT (14,95 € con IVA) y ebook A1GPUPLHXJZBY5 (2,99 €, KDP Select).
  Vista previa de KDP sin errores. Falta el visto bueno del responsable para publicar.
- **Serie**: falta añadirlo a «El Archivo Lupin» como n.º 5; KDP lo aplica a la serie ya publicada, así que se hace al publicar.
- **Enviado por el responsable el 28-12-2026**: ebook en línea (B0HY4FPF5M, a 3,99 € en KDP) y tapa blanda (B0HY44WH9L), en línea el 30-12-2026. Ya figura en la serie «El Archivo Lupin».
