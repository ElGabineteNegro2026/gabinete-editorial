# Extracción del texto de la edición publicada — 15-12-2026

Fuente: `fuente/publicado_interior_6x9.pdf` (326 págs., python-docx → OpenOffice, Cambria 11). Scripts, adaptados de los de
*El libro de los cultos prohibidos*:

1. `python3 fuente/extraer.py fuente/publicado_interior_6x9.pdf texto` → `texto/00_prologo.md` y `01…14_*.md`;
2. `python3 fuente/comillas.py texto` → raya y comillas (no volver a ejecutarlo sobre texto ya revisado: parte siempre de
   la extracción);
3. `python3 fuente/extraer_laminas.py fuente/publicado_interior_6x9.pdf laminas <tmp>` → láminas;
4. `python3 fuente/preparar_apendice.py fuente/publicado_interior_6x9.pdf 283 fuente/expedientes_reservados.pdf fuente/apendice_ebook`
   → apéndice (el 283 es la página donde empieza el apéndice en la maqueta nueva: **si cambia la paginación, hay que
   volver a ejecutarlo con la nueva página de inicio**, porque escribe los folios).

## Qué se ha hecho
- **Párrafos**: se unen las líneas por la separación vertical (14,8 pt dentro del párrafo, 24,8 pt entre párrafos). En los
  cambios de página, el párrafo sigue si la última línea de la página va justificada (espacio entre palabras mayor que el
  natural, 2,42 pt). Folios, titulillos, el título «Prólogo», la firma del prólogo y la línea de autor de cada relato se
  quitan. Guiones de final de línea: solo había dos compuestos (*bric-à-brac*, *Bagnères-de-Bigorre*), que se conservan.
- **Títulos**: `## TÍTULO` en versales, como el resto de Archivo Arcano; debajo, la lámina y `-->*Autor (año)*` como en
  Cultos. En la línea de autor se ha normalizado el nombre: «Prosper Merimée» → «Mérimée», «M.R. James» → «M. R. James».
- **Cursivas**: se leen con PyMuPDF (fuente Cambria-Italic) y se marcan con `*…*`. **Pero la edición publicada apenas tenía
  cursivas**: solo los tres primeros títulos citados en el prólogo y las dos cartas de M. R. James. No hay cursiva en
  títulos de obras, extranjerismos ni latines (*Sertum*, *Depositum custodi*, *Gare à qui la touche*, *black jacks*,
  *Tess of the D’Urbervilles*, etc.): hay que ponerlas en la revisión.
- **Cartas en cursiva** («Muy señor nuestro…» en *El grabado*; la de William Brown en *El tesoro del abad Thomas*): como
  bloque `> *…*` y la despedida alineada a la derecha (`-->`).
- **Separadores**: «\*\*\* \*\*\* \*\*\*» (Crawford, 5) y «\* \* \*» (Doyle, 1) → `***`.
- **Raya** (mecánico, `fuente/comillas.py`, función `previo`):
  - *El diablo de la botella*: todo el diálogo iba con semirraya (–) → raya (—);
  - *La Venus de Ille*: guion (-) desde la p. 95 → raya, al principio de párrafo y en los incisos (« -dijo-, »);
  - *El grabado*: incisos con guion → raya; *La pata del mono*: un diálogo con guion («-¡La pata de mono!»).
  - Rayas de apertura de inciso a final de línea («malabaristas —|dijo»): se unen sin espacio.
- **Comillas**: « » en primer nivel, “ ” en segundo, ‘ ’ en tercero; comilla de seguir » en las citas de varios párrafos;
  coma y punto tras la comilla de cierre (como en Cultos; se respeta «etc.».). Las comillas rectas (*Alberico*, *Abad
  Thomas*, *Retrato oval*, una en *Silba*) y las simples de palabra ('atrio', 'rio', 'i') reciben su nivel. Apóstrofos
  rectos → ’ (Robin’s, D’Urbervilles, *Sempr’ ab ti*). *El embudo de cuero*: «—»black jacks»—» → «—«black jacks»—».
  No queda ninguna comilla recta.
- **El retrato oval**: la cita del volumen («Era una joven…» hasta «¡Estaba muerta!») solo tenía la comilla de cierre
  final. Se han puesto las comillas de seguir en sus párrafos y la exclamación del pintor ha pasado a “ ” (segundo nivel).

## Cortes de página: comprobar
Párrafos que acaban justo al final de una página (la decisión se toma por la justificación de la última línea; parece
fiable, pero conviene mirarlos al revisar):
- separados (la última línea no estaba justificada): pp. 38/39, 52/53 (*Diablo*), 63/64 (*Retrato oval*), 123/124 (*Grabado*);
- unidos aunque la línea acaba en punto (justificada): pp. 21/22 (*Pata*), 113/114 (*Venus*), 144/145 (*Alberico*),
  216/217 (*Poynter*), 250/251, 254/255, 256/257 (*Calavera*), 275/276 (*Embudo*), 306/307 (*Huevo*).

## No se ha tocado (para la revisión)
- **Rayas con espacio a los dos lados** (no es seguro cuál es el inciso): *El pie de la momia* («mientras me vestía — vamos
  a ir»), *El diario del señor Poynter* («hacia él — mientras»), *La calavera aullante* («[Nota — Los estudiosos»).
- *El grabado*: «978.- Anónimo» (entrada de catálogo; quizá «978. Anónimo» o «978.— Anónimo»).
- **Puntos suspensivos** de tres puntos («...») en 9 relatos (111 casos): no se han pasado a «…».
- *El tesoro del abad Thomas*: la narración de Somerton empieza con raya y sigue en párrafos con comilla de seguir (»):
  es correcto, pero la cita que hay dentro va ahora en “ ”. «era: : diez mil» sigue igual.
- *El libro del canon Alberico*: el título (y el nombre del fichero y los créditos) siguen diciendo «canon», como en la
  edición publicada; si se corrige a «canónigo», hay que cambiar a la vez el `##`, el nombre del fichero y
  `creditos_obra` en `libro.toml`. «je I’ai vu… je I’ai senti» (debe ser *je l’ai*) sigue igual.
- Erratas del original vistas al pasar: «em pezó», «extraordiaria», «exdamó» (*Diablo*); la carta de William Brown tiene
  faltas a propósito («Honorabe», «estranjeros»: en inglés también es semianalfabeta).
- Tildes de «sólo» y de los demostrativos, «Diciembre», «concluído», «conciente», etc.: ver `revision_2026-12-15.md`.
