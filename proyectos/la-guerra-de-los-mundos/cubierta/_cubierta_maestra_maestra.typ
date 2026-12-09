#set page(width: 14.339in, height: 10.417in, margin: 0pt)
#set text(font: "Libertinus Serif", lang: "es", hyphenate: false)
#set par(justify: false)
#place(top + left, image("_base_maestra.png", width: 14.339in, height: 10.417in))
// ---- portada ----
#place(top + left, dx: 8.749118320610688in, dy: 2.235874809160306in, image("_titulo_maestra.png", width: 4.060763358778627in))
#place(top + left, dx: 8.05878854961832in, dy: 9.247459541984732in, box(width: 5.441422900763359in, align(center,
  text(font: "Cinzel", weight: "semibold", size: 9.26pt, fill: rgb("#C9A24B"), tracking: 0.16em)[ARCHIVO ARCANO · VII])))
// ---- contracubierta ----
#place(top + left, dx: 1.6201374045801529in, dy: 2.290018320610687in, box(width: 3.857725190839695in, align(center, {
  set par(leading: 0.42em, spacing: 0.8em)
  text(size: 11.69pt, fill: rgb("#C9A24B"), tracking: 0.08em)[LA TIERRA ESTABA SIENDO OBSERVADA]
  v(0.13535877862595422in)
  set text(size: 9.36pt, fill: rgb("#DCCDA6"))
  [En los últimos años del siglo XIX, nadie habría creído que los asuntos humanos eran observados con atención por inteligencias más vastas que la nuestra. Una noche cae un cilindro en un arenal de Surrey. Lo que sale de él avanza hacia Londres sobre trípodes de metal y deja tras de sí el rayo calórico, el humo negro y la hierba roja.

La novela que inventó la invasión de otro mundo, en traducción nueva y con las ilustraciones que Warwick Goble dibujó para su primera publicación en #emph[Pearson's Magazine] (1897).]
  
})))
#place(top + left, dx: 0.8282885496183208in, dy: 7.81265648854962in, box(width: 5.441422900763359in, align(center, {
  text(style: "italic", size: 9.26pt, fill: rgb("#C9A24B"))[Edición ilustrada · Grabados de Warwick Goble] ; v(0.06767938931297711in) ;
  text(size: 8.28pt, fill: rgb("#C9A24B"), tracking: 0.2em)[EL GABINETE NEGRO]
})))
// ---- lomo ----
#place(top + left, dx: 6.887in, dy: 0.7939999999999999in, rect(width: 0.5640000000000001in, height: 8.825999999999999in, stroke: 0.6pt + rgb("#C9A24B")))
#place(top + left, dx: 6.937in, dy: 0.844in, rect(width: 0.464in, height: 8.725999999999999in, stroke: 0.4pt + rgb("#C9A24B")))
#place(top + left, dx: 7.1690000000000005in, dy: 5.5569999999999995in, place(center + horizon, rotate(90deg, reflow: false,
  text(font: "Cinzel", weight: "bold", size: 18.7pt, fill: rgb("#E9DDC2"))[LA GUERRA DE LOS MUNDOS])))
#place(top + left, dx: 6.787in, dy: 8.28in, box(width: 0.764in, align(center, {
  set par(leading: 0.3em)
  text(font: "Cinzel", weight: "semibold", size: 6.3pt, fill: rgb("#C9A24B"), tracking: 0.06em)[ARCHIVO \ ARCANO]
  v(0.06in)
  text(font: "Cinzel", weight: "bold", size: 10.5pt, fill: rgb("#E9DDC2"))[VII]
})))
