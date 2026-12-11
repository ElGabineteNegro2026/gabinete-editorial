// Carta del general Spielsdorf a su amigo (Carmilla, cap. II) · papel envejecido de 14,5 × 20 cm (vertical).
// Imprimir al 100 % sobre el papel de Temu; la tinta es lo único que se imprime (sin fondo).
#set page(width: 145mm, height: 200mm, margin: (x: 13mm, top: 14mm, bottom: 12mm))
#let tinta = rgb("#2B2340")
#set text(font: "Pinyon Script", size: 13.6pt, fill: tinta, lang: "es", hyphenate: false)
#set par(justify: false, leading: 0.5em, spacing: 0.8em, first-line-indent: 1.4em)
#align(right)[Schloss Spielsdorf]
#v(1mm)
#par(first-line-indent: 0pt)[Mi querido amigo:]
#include "carta_texto.typ"
#v(1mm)
#align(right)[Su desdichado amigo,\ #h(1fr) General Spielsdorf]
#place(bottom + left, dy: 6mm, text(font: "Libertinus Serif", size: 5pt, fill: luma(120))[Recreación editorial de El Gabinete Negro · texto de _Carmilla_, cap. II])
