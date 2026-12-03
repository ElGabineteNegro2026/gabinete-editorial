# Cotejo: folletín (*Le Journal*, 1912) frente a la edición en libro (Lafitte)

*El tapón de cristal* · Archivo Lupin, Dossier V · cotejo del 3-12-2026

## 1. Testimonios utilizados

| Sigla | Testimonio | Fuente | Calidad |
|---|---|---|---|
| **F** | Folletín de *Le Journal* (25-9 a 9-11-1912), texto de fr.wikisource | `fuente/cap01-13.txt` (base de la traducción) | texto validado |
| **L** | **Edición en libro de Pierre Lafitte**, «Aventures extraordinaires d'Arsène Lupin», volumen in-8.º ilustrado por Nemecek (90, avenue des Champs-Élysées). Por el catálogo de la contracubierta (títulos de 1914-1918), es una reimpresión de hacia 1918-1920 del texto de 1912. | Internet Archive, ítem `5-le-bouchon-de-cristal-1912-ocr` (OCR `_djvu.txt`, leído por `/stream/`) | OCR muy deficiente: maqueta a dos columnas con ilustraciones; solo se lee bien ≈ 60 % del texto. Sirve de **árbitro** en los pasajes legibles. |
| **B** | Ebooks libres et gratuits (2004, reeditado por la BEQ), texto que sigue la edición en libro | Internet Archive, ítem `leblanc_aiguille_creuse`, fichero `leblanc_bouchon_de_cristal_djvu.txt` | OCR casi completo (75.092 palabras); errores de palabras pegadas y alguna línea perdida. |

No accesibles: Livre de Poche 1965 (`lebouchondecrist00lebl`, préstamo restringido), Gallica (403), Gutenberg (no hay
edición francesa de este título). Todo lo que se da como «libro» se ha comprobado en **L** cuando era legible; lo que
solo consta en **B** se indica.

Método: alineación palabra a palabra (difflib) de **F** con **B** y con **L**, normalizando acentos, mayúsculas y
puntuación; revisión manual de cada diferencia de más de un término y de las sustituciones léxicas.

## 2. Estructura

**Coinciden por completo**: 13 capítulos, mismo orden y mismos títulos (I «Arrestations», II «Huit ôtés de neuf, reste
un», III «La vie privée d'Alexis Daubrecq», IV «Le chef des ennemis», V «Les Vingt-Sept», VI «La peine de mort», VII «Le
profil de Napoléon», VIII «La tour des Deux-Amants», IX «Dans les ténèbres», X «Extra-dry ?», XI «La Croix de Lorraine»,
XII «L'échafaud», XIII «La dernière bataille»). Los cortes de capítulo caen en el mismo sitio. **L** conserva también
las dos notas al pie («Voir *813*», «Voir les volumes précédents»). El final del libro (Clarisse, «la petite maison
blanche… où vous m'attendez») es el mismo: **no hay cambios en el desenlace**.

Extensión (palabras normalizadas; en **B**, descontados índice y bibliografía):

| Cap. | F | B | Dif. | Cap. | F | B | Dif. |
|---|---|---|---|---|---|---|---|
| I | 5.323 | ≈ 5.287 | −36 | VIII | 5.028 | 5.023 | −5 |
| II | 5.556 | 5.552 | −4 | IX | 5.554 | 5.291 | **−263** |
| III | 5.675 | 5.668 | −7 | X | 4.684 | 4.677 | −7 |
| IV | 5.011 | 5.003 | −8 | XI | 6.373 | 6.353 | −20 |
| V | 7.040 | 6.989 | −51 | XII | 4.505 | 4.426 | −79 |
| VI | 7.231 | 7.200 | −31 | XIII | 7.529 | ≈ 7.430 | −99 |
| VII | 5.621 | 5.613 | −8 | **Total** | **75.130** | **≈ 74.510** | **≈ −0,8 %** |

Coincidencia literal por capítulo: 98-99 % (IX: 94 %). El libro es el folletín revisado con **retoques menores**: el
autor quita unas 600 palabras (un pasaje de 250 en el cap. IX y una veintena de incisos), cambia algunas palabras y
corrige un detalle de la ejecución en el cap. XII. No añade nada sustancial.

## 3. Diferencias relevantes y decisión

Clave: **L** = confirmado en Lafitte; **B** = solo en BEQ (Lafitte ilegible en ese punto).

### 3.1 Aplicadas en la traducción (`texto/`)

| # | Cap. | Folletín (F) | Libro | Testigo | Cambio en `texto/` |
|---|---|---|---|---|---|
| 1 | I | Lupin «fumait **un cigare**» | «une **cigarette**» | L, B | «un cigarro» → «un cigarrillo» |
| 2 | I | «déranger la police à neuf heures du soir, quelle **éducation** !» | «quelle **indiscrétion** !» | L, B | «¡qué falta de educación!» → «¡qué indiscreción!» |
| 3 | I | «je n'en veux pas. **C'est la règle chez moi. On ne tue pas.** On se laisse tuer plutôt.» | sin la frase en negrita | B | suprimido «Es la regla de mi casa. No se mata.» |
| 4 | V | «devrait, quoi qu'il advînt, **et quelle que fût l'ignominie de la chose**, se soumettre» | sin el inciso | B | suprimido «y por ignominioso que fuera» |
| 5 | V | «l'esclave obéissante **de Daubrecq, de ce monstre à la silhouette et aux allures de bête fauve,** de ce personnage innommable» | «l'esclave obéissante de ce personnage innommable» | L, B | suprimido el inciso |
| 6 | VI | «celle de tes artistes… **pendant mon absence, il est vrai…** Mais, n'est-ce pas…» | sin el inciso | B | suprimido «durante mi ausencia, es cierto…» |
| 7 | IX | «la lecture d'un télégramme annonçant…» | «d'un télégramme **publié par les journaux d'Amiens**, télégramme annonçant…» | B | añadido «publicado por los periódicos de Amiens» |
| 8 | X | «ce n'est pas ton âme que je te demande… **C'est autre chose…** […] autour de **ce désir**» | sin «C'est autre chose», y «autour de **cet amour**» | B | suprimido «Es otra cosa…»; «ese deseo» → «este amor» |
| 9 | XI | «— Tenez, brigadier. Je vais prévenir le chef de la Sûreté.» | réplica suprimida | L, B | suprimida la réplica |
| 10 | XII | Los reos suben al **furgón** («le fourgon de la mort»), se recorre el muro y «à l'angle du boulevard, le fourgon stoppa… on les fit descendre… Ils marchèrent.» | «On traversa les cours. Étape interminable, affreuse… […] **On marcha le long du mur, jusqu'à l'angle du boulevard.**» Sin furgón: van **a pie** de la Santé a la guillotina. | L, B | Sustituidos los cuatro párrafos del furgón por «Se caminó a lo largo del muro, hasta la esquina del bulevar.» y «Etapa interminable, espantosa…» llevada tras «Cruzaron los patios.» |
| 11 | XIII | carta de Gilbert: «Arsène Lupin a sa manière **d'être un honnête homme, manière** un peu spéciale» | «a sa manière un peu spéciale» | L, B | «tiene su manera, algo especial, no muy católica» |
| 12 | XIII | «Mais il m'a fallu les consolations d'une Italienne, de deux Américaines, de trois Russes, d'une grande-duchesse allemande et d'une Chinoise. — Et avec cela ? — Avec cela, et pour mettre entre **elle et moi**…» | «Mais **combien difficilement !** Et pour mettre entre **nous** une barrière infranchissable, je me suis marié.» | B (L ilegible) | «¡Oh, desde luego! ¡Pero a duras penas! Y para poner entre nosotros una barrera infranqueable, me he casado.» (se suprime «—¿Y además?») |
| 13 | XIII | «la femme que j'ai serrée contre moi **cette nuit-là, et que j'ai baisée sur les lèvres**. Oh ! pas longtemps» | «la femme que j'ai serrée contre moi… Oh ! pas longtemps» | L, B | suprimido «aquella noche y a la que besé en los labios» |

El n.º 10 es la única corrección de fondo: en 1912 las ejecuciones de París se hacían ya ante la prisión de la Santé, en
la esquina del bulevar Arago, y el libro lo refleja; el furgón del folletín es un resto de la costumbre anterior (la
Roquette). Los n.º 12 y 13 suavizan el tono galante del final; el resto son podas de estilo.

Ficheros modificados: `01_detenciones.md`, `05_los-veintisiete.md`, `06_la-pena-de-muerte.md`, `09_en-las-tinieblas.md`,
`10_extra-dry.md`, `11_la-cruz-de-lorena.md`, `12_el-cadalso.md`, `13_la-ultima-batalla.md`. Hay que **volver a
maquetar** (las cifras de páginas del `estado.md` pueden variar ligeramente).

### 3.2 Propuesta (no aplicada): corte del cap. IX

**F** (cap. IX, tras «Mais l'image de son formidable adversaire le hantait»), ≈ 250 palabras ausentes en **L** y en **B**:
Lupin reconstruye la evasión, se alarma por la lista de los Veintisiete («Elle était sur la table !»), Clarisse le
tranquiliza (Grognard avisó a Prasville; Daubrecq está herido; ella tiene «une simple égratignure, à l'épaule») y Lupin
se obsesiona con el nombre «Marie» («Questions obsédantes…»). En el libro, la frase sigue directamente con «Un matin,
Arsène Lupin se réveilla plus dispos.»

Nada posterior depende del pasaje (la pista «Marie» queda establecida en el cap. VIII y se retoma en el XI con las
mismas palabras en ambos textos).

Cambio propuesto en `texto/09_en-las-tinieblas.md`: dejar la línea 29 en «Pero la imagen de su formidable adversario lo
obsesionaba.» y **suprimir** desde «y reconstruía las fases de la evasión…» hasta «…Preguntas obsesivas a las que le era
imposible dar respuesta y que lo agotaban…» (líneas 29-47 actuales), de modo que el párrafo siguiente sea «Una mañana,
Arsène Lupin se despertó más despejado.»

### 3.3 Variantes menores no aplicadas (sin consecuencia para la traducción)

- Sinónimos o reordenaciones que la traducción no distingue o no necesita seguir: IV «Je ne sais pas» → «J'ignore»;
  VII «prit le train pour le suivre» → «en même temps que lui»; VII orden de «un homme… avait tenté» / «un homme a
  tenté»; XI «un seul point» → «une seule chose», «10 000 francs» → «Dix mille francs»; III «s'écria-t-il» → «gémit»;
  II «audace» → «adresse» (solo B).
- Microcortes del libro (pocas palabras; solo en B, que pierde a veces líneas, por lo que no son seguros): I «fit évacuer
  la maison et placer des agents» (en B la frase queda coja: probable error de B); II «Or comment les sauver ?»; V
  «des pieds à la tête», «gestes et derrière ses»; X «matin»; XII «et puis»; XIII «Je veux voir leur angoisse et»,
  «avec ces gaillards-là», «du personnel», «tout doucement», «mon bonhomme», «sans aucune défense», «prends un siège,
  allonge-toi» → «allonge-toi». Si se quiere seguir el libro al pie de la letra, pueden aplicarse en la revisión de
  conjunto; no cambian el sentido.
- VI «Une demi-minute s'écoula» (F) / «Une demi-heure» (B; L ilegible): se mantiene **medio minuto**, que es lo que pide
  la escena («Quelques secondes encore…»); probable errata de B.

## 4. Pendiente derivado

- **Apéndice** (`texto/99_apendice.md`, línea 69, borrador pendiente de aprobación): dice que la traducción se ha hecho
  «a partir del texto publicado en *Le Journal* en 1912». Si se aprueba seguir el libro, propuesta: «La traducción es nueva
  y se ha hecho para el Archivo Lupin a partir del texto publicado en *Le Journal* en 1912, transcrito y validado por los
  colaboradores de Wikisource en francés, cotejado con la edición en volumen de Pierre Lafitte, cuyas correcciones y
  supresiones se han adoptado.» (Si no se aplica el corte del cap. IX, conviene decir «la mayor parte de cuyas
  correcciones».)
- Rehacer maqueta, DOCX y EPUB tras estos cambios.

## 5. Conclusión

El texto del folletín **es correcto en lo sustancial**: mismos 13 capítulos y títulos, misma trama y mismo desenlace,
coincidencia literal del 98-99 %. El libro solo lo poda (≈ 0,8 %) y corrige un detalle (el furgón del cap. XII). Con los
13 cambios aplicados la traducción sigue ya el texto del libro en todo lo relevante salvo el pasaje de ≈ 250 palabras del
cap. IX, cuyo corte se propone en el § 3.2.

## Fuentes

- Lafitte (ilustr. Nemecek): <https://archive.org/details/5-le-bouchon-de-cristal-1912-ocr>
- Ebooks libres et gratuits / BEQ: <https://archive.org/details/leblanc_aiguille_creuse> (fichero `leblanc_bouchon_de_cristal`)
- Folletín: <https://fr.wikisource.org/wiki/Le_Bouchon_de_cristal/Texte_entier>
