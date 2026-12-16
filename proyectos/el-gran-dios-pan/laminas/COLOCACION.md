# Colocación del frontispicio y las láminas — *El gran dios Pan*

Créditos completos, píxeles y resolución en `CREDITOS.md`. **No he tocado `texto/`, `texto_tapa_dura/` ni `libro.toml`.**

## (a) Frontispicio (tapa blanda y tapa dura)

Línea que debe ir **justo debajo de `## I. EL EXPERIMENTO`** en `texto/01_cap01.md`. Así sale en la página par, sin folio,
frente a la apertura del capítulo I. Como está en `texto/`, sale también en la tapa dura.

```
@lamina laminas/00_beardsley_frontispicio.jpg | A. Beardsley, portada de la primera edición de *The Great God Pan and The Inmost Light* (Londres, John Lane; Boston, Roberts Bros., 1894), serie «Keynotes».
```

Variante para la tapa blanda, sin el texto en inglés (la portada nombra *The Inmost Light*, que solo trae la tapa dura):

```
@lamina laminas/00b_beardsley_frontispicio_panel.jpg | A. Beardsley, Pan con la siringa: detalle de la portada de *The Great God Pan and The Inmost Light* (John Lane, 1894).
```

Opcional, como viñeta (no como lámina): la «llave» de la serie «Keynotes» de Beardsley, `laminas/00c_beardsley_llave-keynotes.jpg`
(2,1 × 5,7 cm a 400 ppp), por ejemplo en la página de créditos o al final del apéndice:
`![A. Beardsley, llave de la serie «Keynotes», 1894.](laminas/00c_beardsley_llave-keynotes.jpg)`

## (b) Edición especial en tapa dura: láminas para `[tapa_dura]`

Hay 5 láminas, una por capítulo como máximo. El capítulo I ya lleva el frontispicio. Lista para pegar en `[tapa_dura]`
de `libro.toml`, sustituyendo `laminas = []`:

```toml
laminas = [
  ["II. LAS MEMORIAS DEL SEÑOR CLARKE", "laminas/01_beardsley_satiro.jpg", "A. Beardsley (atrib.), *Sátiro*, estudio decorativo, pluma y aguada, h. 1892-1898."],
  ["III. LA CIUDAD DE LAS RESURRECCIONES", "laminas/02_whistler_tamesis.jpg", "J. McN. Whistler, *El Támesis*, litotinta, 1896."],
  ["VII. EL ENCUENTRO EN EL SOHO", "laminas/03_klinger_en-la-calle.jpg", "M. Klinger, *En la calle*, de la serie *Una vida*, aguafuerte y aguatinta, 1884."],
  ["VIII. LOS FRAGMENTOS", "laminas/04_redon_polipo.jpg", "O. Redon, *El pólipo deforme flotaba en las orillas, especie de cíclope sonriente y horrible*, de *Los orígenes*, litografía, 1883."],
  ["IV", "laminas/05_redon_vision.jpg", "O. Redon, *Visión*, de *En el sueño*, litografía, 1879."],
]
```

Por qué cada una:
- **II. Las memorias del señor Clarke** (Helen en el bosque, el «hombre extraño», el pilar a Nodens): Beardsley, el
  mismo artista del frontispicio. Un sátiro entre vides, que da lo pagano del bosque galés.
- **III. La ciudad de las resurrecciones** (Villiers y Herbert en el Londres de fin de siglo): Whistler, el Támesis
  en la niebla, dibujado desde el Savoy en 1896, dos años después del libro.
- **VII. El encuentro en el Soho** (Villiers sigue a la señora Beaumont): Klinger, una mujer que se vuelve en una
  calle de ciudad al anochecer. Es de la serie sobre una mujer caída, muy en la línea de Helen Vaughan.
- **VIII. Los fragmentos** (el manuscrito del doctor Matheson y la disolución de la forma humana): Redon, el cíclope
  deforme de *Les Origines*.
- **«La luz interior», IV** (Dyson halla el ópalo con su llama): Redon, *Visión*, el gran ojo-esfera radiante.

## Avisos

- **Los títulos pueden seguir cambiando en la revisión.** El encargo me llegó con «III. CIUDAD DE RESURRECCIONES» y
  «VII. ENCUENTROS EN EL SOHO», pero en `texto/` ya pone «III. LA CIUDAD DE LAS RESURRECCIONES» y «VII. EL ENCUENTRO EN
  EL SOHO». La lista de arriba usa estos últimos (16-12-2026, 19:50). `maquetar.py --tapa-dura` exige que coincidan
  exactamente con el `##` y se detiene si no encuentra el capítulo. Antes de maquetar hay que repasarlos con
  `grep -n '^## ' texto/*.md texto_tapa_dura/*.md`.
- **«IV»** es el capítulo IV de «La luz interior» (`texto_tapa_dura/09_la-luz-interior.md`, títulos «## I» a «## V»).
  `maquetar.py` toma la primera coincidencia por título. Funciona porque los capítulos de *El gran dios Pan* llevan
  título («IV. EL DESCUBRIMIENTO EN PAUL STREET»). Si «La luz interior» se titulara de otro modo, hay que ajustarlo.
  Otra opción es ponerla en «I», frente a la apertura del relato tras su página de título.
- Las láminas suman páginas (1 frontispicio + 5 láminas en la tapa dura): hay que recalcular las páginas y el lomo
  de las dos cubiertas. La tapa blanda pasa de 78 a 80 con el frontispicio, como ya preveía `[cubierta] paginas`.
