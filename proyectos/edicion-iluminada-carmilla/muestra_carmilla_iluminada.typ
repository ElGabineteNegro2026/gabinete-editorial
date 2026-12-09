// Maqueta de muestra · «Carmilla», edición iluminada a todo color · 8,25 × 11 in (KDP tapa dura, color prémium)
#let marfil = rgb("#F2E8D5")
#let papel  = rgb("#EDE1C8")
#let burdeos = rgb("#6E1423")
#let tinta = rgb("#1E1416")
#let oro = rgb("#A8823A")
#let oro2 = rgb("#C9A55A")
#set page(width: 8.25in, height: 11in, margin: (inside: 1in, outside: 1.05in, top: 1.05in, bottom: 1.15in), fill: marfil)
#set text(font: "Libertinus Serif", size: 11.8pt, fill: tinta, lang: "es", hyphenate: true)
#set par(justify: true, leading: 0.66em, spacing: 0.75em, first-line-indent: 1.3em)

#let rombo(c: oro) = box(polygon(fill: c, (0pt, 3.2pt), (3.2pt, 0pt), (6.4pt, 3.2pt), (3.2pt, 6.4pt)))
#let filete(w) = align(center, box(width: w, stack(dir: ltr, spacing: 5pt,
  box(height: 6.4pt, align(horizon, line(length: (w - 30pt)/2, stroke: 0.6pt + oro))), rombo(),
  box(height: 6.4pt, align(horizon, line(length: (w - 30pt)/2, stroke: 0.6pt + oro))))))
#let esquina(rot) = rotate(rot, box(width: 34pt, height: 34pt, {
  place(top + left, line(length: 34pt, stroke: 1.2pt + oro))
  place(top + left, line(angle: 90deg, length: 34pt, stroke: 1.2pt + oro))
  place(top + left, dx: 5pt, dy: 5pt, line(length: 20pt, stroke: 0.5pt + oro))
  place(top + left, dx: 5pt, dy: 5pt, line(angle: 90deg, length: 20pt, stroke: 0.5pt + oro))
  place(top + left, dx: 9pt, dy: 9pt, rombo(c: burdeos))
}))
#let marco = {
  place(top + left, dx: 0.55in, dy: 0.55in, rect(width: 8.25in - 1.1in, height: 11in - 1.1in, stroke: 0.9pt + oro))
  place(top + left, dx: 0.62in, dy: 0.62in, rect(width: 8.25in - 1.24in, height: 11in - 1.24in, stroke: 0.4pt + oro))
  place(top + left, dx: 0.48in, dy: 0.48in, esquina(0deg))
  place(top + right, dx: -0.48in, dy: 0.48in, esquina(90deg))
  place(bottom + right, dx: -0.48in, dy: -0.48in, esquina(180deg))
  place(bottom + left, dx: 0.48in, dy: -0.48in, esquina(270deg))
}
#let folio(n) = place(bottom + center, dy: 0.55in, text(font: "Cinzel", size: 8.5pt, fill: oro, tracking: 0.2em)[· #n ·])

// ---------- 1 · Portadilla ----------
#page(background: marco)[
  #set par(first-line-indent: 0pt)
  #v(0.55in)
  #align(center)[
    #text(font: "Cinzel", size: 10pt, fill: oro, tracking: 0.35em)[J. SHERIDAN LE FANU]
    #v(0.2in)
    #text(font: "Cormorant Garamond", size: 76pt, weight: "semibold", fill: burdeos, tracking: 0.04em)[Carmilla]
    #v(-0.1in)
    #filete(2.6in)
    #v(0.15in)
    #text(font: "Cormorant Garamond", style: "italic", size: 17pt, fill: tinta)[Edición iluminada]
    #v(0.35in)
    #box(width: 2.6in, image("ilustraciones/friston_1872_duotono.jpg", width: 2.6in))
    #v(0.12in)
    #text(style: "italic", size: 9.5pt, fill: burdeos)[D. H. Friston, para _The Dark Blue_, 1872]
    #v(1fr, weak: false)
    #v(0.25in)
    #text(font: "Cinzel", size: 9pt, fill: tinta, tracking: 0.3em)[EL GABINETE NEGRO]
    #v(0.3in)
  ]
]

// ---------- 2 · Ilustración a sangre (par) ----------
#page(margin: 0pt, fill: tinta)[
  #image("ilustraciones/carmilla_alcoba.png", width: 100%, height: 100%, fit: "cover")
  #place(bottom + left, dx: 0.6in, dy: -0.5in, box(fill: tinta.transparentize(25%), inset: (x: 10pt, y: 7pt),
    text(style: "italic", size: 10.5pt, fill: marfil)[«Vi una figura de pie, al pie de mi cama…»]))
]

// ---------- 3 · Apertura del capítulo I (impar) ----------
#page(background: marco)[
  #set par(first-line-indent: 0pt)
  #v(0.35in)
  #align(center)[
    #text(font: "Cinzel", size: 60pt, fill: burdeos)[I]
    #v(-0.2in)
    #filete(1.8in)
    #v(0.05in)
    #text(font: "Cinzel", size: 15pt, fill: tinta, tracking: 0.18em)[EL COMIENZO DEL HORROR]
  ]
  #v(0.45in)
  #grid(columns: (0.98in, 1fr), column-gutter: 10pt,
    rect(width: 0.98in, height: 0.98in, fill: burdeos, stroke: 1.2pt + oro, inset: 0pt,
      align(center + horizon, text(font: "Cormorant Garamond", size: 72pt, weight: "bold", fill: oro2, top-edge: "cap-height", bottom-edge: "baseline")[E])),
    par(first-line-indent: 0pt)[#text(font: "Cinzel", size: 10.5pt, tracking: 0.06em)[N ESTIRIA, AUNQUE] no pertenecemos en absoluto a la grandeza, habitamos un castillo, o _schloss_. Una pequeña renta, en esa parte del mundo, da para mucho: ochocientas o novecientas libras anuales hacen maravillas. Muy a duras penas nuestros ingresos nos habrían colocado entre los #linebreak(justify: true)])
  #v(-0.55em)
  #par(first-line-indent: 0pt)[ricos en la patria.]

  #set par(first-line-indent: 1.2em)
  Mi padre es inglés y yo llevo un apellido inglés, aunque jamás he visto Inglaterra. Pero aquí, en este sitio solitario y primitivo, donde todo es tan asombrosamente barato, no veo de qué modo una cantidad de dinero mucho mayor podría añadir nada a nuestras comodidades, o incluso lujos.

  Mi padre perteneció al ejército austríaco y se retiró con una pensión y su patrimonio, comprando esta residencia feudal y los pequeños dominios en los que se alza: una ganga. Nada puede ser más pintoresco o solitario. Se yergue sobre una pequeña eminencia en un bosque. El camino, muy viejo y estrecho, pasa frente a su puente levadizo —jamás levantado en mi tiempo— y a su foso, provisto de percas y surcado por muchos cisnes; sobre su superficie flotan hojas de lirios de agua.
  #folio(1)
]

// ---------- 4 · Página de texto (par) ----------
#page[
  Sobre todo esto, el _schloss_ muestra su fachada de innumerables ventanas, sus torres y su capilla gótica. El bosque se abre en un claro irregular y pintoresco frente a su puerta, y, a la derecha, un empinado puente gótico permite que la ruta cruce un riachuelo que serpentea en la sombra a través del bosque.

  He dicho que es un sitio muy solitario. Juzga si digo verdad: mirando desde la puerta de la sala hacia el camino, el bosque en el que se alza nuestro castillo se extiende quince millas hacia la derecha y doce hacia la izquierda. El pueblo habitado más cercano se encuentra a unas siete millas inglesas hacia la izquierda. El schloss habitado más cercano de cierta relevancia histórica es el del viejo general Spielsdorf, casi a veinte millas hacia la derecha.

  Dije «el pueblo habitado más cercano» porque, a tan solo tres millas hacia el oeste, es decir, en dirección al schloss del general Spielsdorf, hay un pueblo en ruinas, con su curiosa y pequeña iglesia ahora sin techo, en cuya nave están las tumbas esculpidas de la orgullosa familia de los Karnstein, ahora extinguida, que en otros tiempos poseyó el igualmente desolado château que domina las silenciosas ruinas de la ciudad en lo más denso del bosque. Respecto a la causa del abandono de ese lugar sorprendente y melancólico, existe una leyenda que te contaré en otro momento.

  #v(0.25in)
  #filete(1.4in)
  #v(0.15in)
  Contaré ahora hasta qué punto es minúsculo el grupo formado por los habitantes de nuestro castillo. No incluyo a los criados ni a esos subalternos que ocupan habitaciones en las edificaciones anexas al schloss. ¡Escucha y asómbrate! Mi padre, que es el hombre más amable del mundo pero que está envejeciendo, y yo, que, en la época de mi relato, tenía solo diecinueve años —ocho años han pasado desde entonces—, constituíamos la familia en el _schloss._

  Mi madre, una dama estiria, murió siendo yo niña, pero yo tenía un ama de excelente carácter que había estado conmigo casi desde mi primera infancia. No puedo recordar la época en que su grueso rostro bondadoso no constituía una imagen familiar en mi memoria. Era Madame Perrodon, natural de Berna, cuyos cuidados y buen carácter suplieron en parte para mí la ausencia de mi madre, a la que perdí tan pronto que ni siquiera la recuerdo. Constituía el tercer comensal en nuestra mesa.
  #folio(2)
]

// ---------- 5 · Documento facsímil (impar): carta del general Spielsdorf ----------
#page(fill: rgb("#E4D3AE"))[
  #set par(first-line-indent: 0pt)
  #place(top + left, dx: -0.3in, dy: -0.2in, rotate(-1.6deg, rect(width: 6.6in, height: 8.9in, fill: rgb("#F1E4C3"),
    stroke: 0.4pt + rgb("#B79B62"), inset: 0.55in, {
      set text(font: "Pinyon Script", size: 17pt, fill: rgb("#2A2140"))
      set par(justify: false, leading: 0.55em, spacing: 0.9em)
      align(right, text(size: 15pt)[Gratz, a 9 de septiembre])
      v(0.15in)
      [Mi querido amigo:]
      v(0.05in)
      [He perdido a mi amada hija, porque como tal la quería. Durante los últimos días de la enfermedad de mi querida Bertha no pude escribirle. Antes no tenía yo idea de su peligro. La he perdido, y ahora lo sé todo, pero demasiado tarde. Murió en la paz de la inocencia, y con la gloriosa esperanza de una eternidad de bendición. El diablo que traicionó nuestra ciega hospitalidad lo ha hecho todo. Pensé que recibía en mi casa a la inocencia, la alegría, a una compañera encantadora para mi perdida Bertha. ¡Cielo santo! ¡Qué loco he sido! Doy gracias a Dios de que mi niña muriera sin la menor sospecha de la causa de sus sufrimientos. Se ha ido sin ni siquiera conjeturar la naturaleza de su mal y la maldita pasión del agente de toda esta desgracia. Dedicaré lo que me quede de vida a perseguir y aniquilar a un monstruo. Me dicen que puedo esperar el cumplir mi legítimo y piadoso propósito. En este  …]
    })))
  #place(bottom + right, dx: -0.2in, dy: -0.35in, box(width: 1in, height: 1in, {
    place(center + horizon, circle(radius: 0.5in, fill: rgb("#8E1B22"), stroke: 2.5pt + rgb("#6A1018")))
    place(center + horizon, circle(radius: 0.36in, stroke: 0.8pt + rgb("#B5434C")))
    place(center + horizon, text(font: "Cinzel", size: 26pt, weight: "bold", fill: rgb("#C2585E"))[S])
  }))
  #place(bottom + left, dx: -0.3in, dy: 0.55in, text(style: "italic", size: 9pt, fill: burdeos)[Recreación de la carta del general Spielsdorf (capítulo I). Documento editorial.])
]

// ---------- 6 · Lámina con marco (par) ----------
#page(background: marco)[
  #set par(first-line-indent: 0pt)
  #v(0.25in)
  #align(center)[
    #rect(stroke: 1.5pt + oro, inset: 6pt, rect(stroke: 0.5pt + oro, inset: 0pt,
      image("ilustraciones/friston_1872_duotono.jpg", width: 5.2in)))
    #v(0.2in)
    #filete(1.6in)
    #v(0.08in)
    #text(style: "italic", size: 11pt, fill: burdeos)[«Ella me rodeaba el cuello con sus bellos brazos…»]
    #v(0.04in)
    #text(font: "Cinzel", size: 8pt, fill: oro, tracking: 0.2em)[D. H. FRISTON · THE DARK BLUE · 1872]
  ]
]
