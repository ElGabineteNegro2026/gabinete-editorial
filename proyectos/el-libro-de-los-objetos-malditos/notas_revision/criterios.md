# Reedición de *El libro de los objetos malditos* — criterios comunes de revisión (15-12-2026)

Decisión del responsable (15-12-2026): se mantienen las traducciones publicadas (hay licencia), **revisadas**: estilo
unificado y restos de traducción automática o de aficionado corregidos. No es una traducción nueva: se corrige lo que
esté mal, se conserva lo que esté bien.

## Ortotipografía (toda la obra igual)
- Comillas latinas « », y “ ” dentro, ‘ ’ en tercer nivel. Punto después de la comilla de cierre: «…».
- Diálogo con raya —, bien abierta y cerrada; incisos con raya; nada de guiones ni semirrayas.
- Puntos suspensivos con el carácter … (nunca «...»); sin espacio antes.
- Ortografía académica actual (2010): «solo», «este/ese/aquel» sin tilde; «guion», «truhan»; mayúsculas de cargos y
  títulos en minúscula («el canónigo», «el abad», «el profesor», «sir», «míster» → «el señor»/«Mr.» según el relato,
  pero igual en todo el relato).
- Cursiva (*…*): títulos de obras, palabras y frases extranjeras (latín, francés…), nombres de barcos y periódicos,
  énfasis del original.
- Números: fechas con el orden español («31 de diciembre de 1701»); cantidades en letra en la narración salvo cifras
  largas.
- Separador de escena: `***`. Cartas y citas largas: `> …`. Firma o fecha de carta alineada a la derecha: `-->…`.

## Traducción
- **Nombres de pila en su lengua original**, nunca hispanizados (norma de la casa, 3-12-2026): Alberic, no Alberico;
  Thomas; Mr. Dennistoun… Los apellidos y topónimos, también en original (salvo los de forma española consagrada).
- Cargos y tratamientos traducidos de verdad: *Canon* → «canónigo»; *Minor Canon* → «canónigo menor»; *Abbot* → «abad»;
  *Rector* → «rector» o «párroco» según el contexto; *Mr.* → «el señor» (o «míster», si el relato ya lo usa con
  coherencia).
- Corrige calcos, falsos amigos y frases sin sentido; coteja con el original (Gutenberg o Wikisource) **cualquier pasaje
  dudoso, roto o con aspecto de traducción automática**, y todos los textos en otras lenguas incrustados (latín, francés).
- Restituye las cursivas que la edición publicada perdió.
- Corrige erratas («em pezó», «extraordiaria», «exdamó», «concluído», «conciente»…), y los cortes de párrafo dudosos
  de `notas_revision/extraccion.md` comparando con el PDF (`fuente/publicado_interior_6x9.pdf`) o con el original.
- Respeta el estilo de cada traducción si es correcto: no reescribas por gusto.

## Formato de los ficheros
- No toques las líneas `@lamina` ni la línea de autor `-->*Autor (año)*`, salvo para corregir el año o el nombre.
- Si cambias el título de un relato, cambia su `## TÍTULO` y **dilo en tu informe** (el Editor Jefe actualiza los
  créditos de `libro.toml` y el nombre del fichero). No edites `libro.toml`.
- Anota los cambios no triviales en `notas_revision/<tu tramo>.md` (antes → después, motivo) con un recuento por tipo.
