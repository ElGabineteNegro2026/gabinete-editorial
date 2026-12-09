#set page(width: 14.484in, height: 10.417in, margin: 0pt)
#set text(font: "Libertinus Serif", lang: "es", hyphenate: false)
#set par(justify: false)
#place(top + left, image("_base_maestra.png", width: 14.484in, height: 10.417in))
// ---- portada ----
#place(top + left, dx: 8.894118320610687in, dy: 2.235874809160306in, image("_titulo_maestra.png", width: 4.060763358778627in))
#place(top + left, dx: 8.20378854961832in, dy: 9.247459541984732in, box(width: 5.441422900763359in, align(center,
  text(font: "Cinzel", weight: "semibold", size: 9.26pt, fill: rgb("#C9A24B"), tracking: 0.16em)[ARCHIVO ARCANO · V])))
// ---- contracubierta ----
#place(top + left, dx: 1.6201374045801529in, dy: 2.290018320610687in, box(width: 3.857725190839695in, align(center, {
  set par(leading: 0.42em, spacing: 0.8em)
  text(size: 11.69pt, fill: rgb("#C9A24B"), tracking: 0.08em)[HAY ALGO EN EL BOSQUE QUE NO TERMINA DE SER UN ANIMAL]
  v(0.13535877862595422in)
  set text(size: 9.36pt, fill: rgb("#DCCDA6"))
  [Un soldado que se desnuda en un cementerio a la luz de la luna. Un caballero bretón al que su esposa roba la ropa. Un pastor de trece años que confiesa ante el Parlamento de Burdeos. Una madrastra hermosa que sale de noche en camisón y vuelve con las manos sucias. Una vieja que aúlla en la nieve de la Selva Negra. Un muchacho que toma el sol desnudo junto al río y que, cuando le preguntan de qué se alimenta, responde con toda naturalidad.

Trece textos, de la Roma de Nerón a la Inglaterra eduardiana, reúnen la gran tradición literaria del hombre lobo: leyendas medievales, actas de los procesos de licantropía, cuentos góticos victorianos y relatos de Marryat, Erckmann-Chatrian, Bierce y Saki, en nueva traducción de El Gabinete Negro, con prólogo y apéndice. Antes de la luna llena y de la bala de plata, el hombre lobo era el vecino, el marido, la esposa: alguien que guardaba un secreto.]
  v(0.13535877862595422in) ; line(length: 1.4889465648854963in, stroke: 0.4pt + rgb("#C9A24B")) ; v(0.08121526717557252in) ; text(style: "italic", size: 9.75pt, fill: rgb("#C9A24B"))[Relatos de] ; v(0.04060763358778626in) ; set par(leading: 0.3em) ; text(size: 8.38pt, fill: rgb("#C9A24B"), tracking: 0.05em)[PETRONIO \ MARIE DE FRANCE \ SABINE BARING-GOULD \ SUTHERLAND MENZIES \ FREDERICK MARRYAT \ CATHERINE CROWE \ ERCKMANN-CHATRIAN \ ERIC STENBOCK \ EUGENE FIELD \ AMBROSE BIERCE \ HONORÉ BEAUGRAND \ SAKI]
})))
#place(top + left, dx: 0.8282885496183208in, dy: 7.81265648854962in, box(width: 5.441422900763359in, align(center, {
  text(style: "italic", size: 9.26pt, fill: rgb("#C9A24B"))[Edición ilustrada · Una lámina para cada texto] ; v(0.06767938931297711in) ;
  text(size: 8.28pt, fill: rgb("#C9A24B"), tracking: 0.2em)[EL GABINETE NEGRO]
})))
// ---- lomo ----
#place(top + left, dx: 6.887in, dy: 0.7939999999999999in, rect(width: 0.7090000000000001in, height: 8.825999999999999in, stroke: 0.6pt + rgb("#C9A24B")))
#place(top + left, dx: 6.937in, dy: 0.844in, rect(width: 0.609in, height: 8.725999999999999in, stroke: 0.4pt + rgb("#C9A24B")))
#place(top + left, dx: 7.2415in, dy: 5.5569999999999995in, place(center + horizon, rotate(90deg, reflow: false,
  text(font: "Cinzel", weight: "bold", size: 21.0pt, fill: rgb("#E9DDC2"))[EL LIBRO DE LOS LICÁNTROPOS])))
#place(top + left, dx: 6.787in, dy: 8.28in, box(width: 0.909in, align(center, {
  set par(leading: 0.3em)
  text(font: "Cinzel", weight: "semibold", size: 7.5pt, fill: rgb("#C9A24B"), tracking: 0.06em)[ARCHIVO \ ARCANO]
  v(0.06in)
  text(font: "Cinzel", weight: "bold", size: 12.4pt, fill: rgb("#E9DDC2"))[V]
})))
