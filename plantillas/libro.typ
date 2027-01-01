// =====================================================================
// El Gabinete Negro — plantilla de interior para imprenta (KDP tapa blanda)
// Formato 6 x 9 pulgadas (15,24 x 22,86 cm), común a todas las colecciones.
// Se alimenta de un JSON generado por scripts/maquetar.py:
//   typst compile --root . --font-path fuentes \
//         --input datos=proyectos/<slug>/build/libro.json \
//         plantillas/libro.typ salida.pdf
// Las diferencias entre colecciones vienen de colecciones/<coleccion>.json
// (manifiesto, emblema, ex libris, título del prólogo, «Próximo título»).
// =====================================================================

#let L = json(sys.inputs.at("datos"))
#let C = L.coleccion
#let T = L.at("textos", default: (copyright: "© De la presente edición: El Gabinete Negro", coleccion: "Colección", volumen: "Volumen", dp: "Esta edición utiliza un texto en dominio público revisado y adaptado para esta colección.", publicada: "Edición publicada por El Gabinete Negro", derechos: "Reservados todos los derechos de esta edición.", firma: "— El Editor", apendice: "APÉNDICE EXPLICATIVO", indice: "Índice", lang: "es", region: "ES"))

// ---------- Tipografía y página (medidas de las plantillas Word) ----------
#let serif = ("Caladea", "Cambria")       // Caladea = métrica de Cambria, libre
#let sans = ("Carlito", "Calibri")        // Carlito = métrica de Calibri, libre
#let cuerpo = 11pt

#set document(title: L.titulo, author: L.autor)
#set text(font: serif, size: cuerpo, lang: T.lang, region: T.region,
          hyphenate: true, top-edge: "ascender", bottom-edge: "descender")
#set par(justify: true, leading: 0.18em, spacing: 6pt + 0.18em, first-line-indent: 0pt)
// Notas al pie (22-12-2026; p. ej. las notas del autor de *El fantasma de la Ópera*): 9 pt, filete corto
#set footnote.entry(separator: line(length: 25%, stroke: 0.4pt), gap: 0.5em, clearance: 0.9em)
#show footnote.entry: set text(size: 9pt)
#show footnote.entry: set par(leading: 0.15em, spacing: 0.4em)

#set page(
  width: 6in, height: 9in,
  margin: (inside: 2.1cm, outside: 1.9cm, top: 2cm, bottom: 2.5cm),
  footer-descent: 40%,
  footer: context {
    // Sin folio en las blancas que deja a-impar(): fin de sección en p-1 e inicio en p+1
    let p = here().page()
    // (o la marca de fin está en lo alto de esta misma página: la sección anterior era una página aislada, p. ej. el manifiesto)
    let blanca = query(<ini>).any(m => m.location().page() == p + 1) and query(<fs>).any(m => m.location().page() == p - 1 or (m.location().page() == p and m.location().position().y < 2cm + 1pt))
    // Sin folio tampoco en las láminas (ilustraciones a página completa, Archivo Arcano)
    let lamina = query(<lam>).any(m => m.location().page() == p)
    if not blanca and not lamina { align(center, text(size: 9pt, str(p))) }
  },
)

// Páginas sin folio: preliminares y blancas
#let sin-folio(body) = page(footer: none, body)

// Salta a la siguiente página impar (recto) dejando la par en blanco y sin folio
#let a-impar() = {
  [#metadata("fs") <fs>]
  pagebreak(to: "odd", weak: true)
  [#metadata("ini") <ini>]
}

// ---------- Estilos de título ----------
// Capítulo / relato: Calibri (Carlito) negrita 13 pt, centrado (estilo Heading 2 de las plantillas)
#show heading.where(level: 2): it => {
  set par(justify: false)
  block(above: 0pt, below: 1.4cm, width: 100%,
    align(center, text(font: sans, size: 13pt, weight: "bold", hyphenate: false, it.body)))
}
// Parte: Calibri negrita 14 pt, centrada, en página propia
#show heading.where(level: 1): it => {
  set par(justify: false)
  align(center, text(font: sans, size: 14pt, weight: "bold", it.body))
}

#let runs(rs) = {
  for r in rs {
    let (t, s) = (r.at(0), r.at(1))
    if s == "fn" { footnote(runs(r.at(2))) }
    else if s == "i" { emph(t) } else if s == "b" { strong(t) } else if s == "bi" { strong(emph(t)) } else { t }
  }
}

#let bloque(b) = {
  if b.at("menor", default: false) {
    // notas finales y bibliografía («@menor»): 9 pt
    let c = b; let _ = c.remove("menor")
    return { set text(size: 9pt); set par(leading: 0.15em, spacing: 0.5em); bloque(c) }
  }
  if "pagina" in b { pagebreak(weak: true) }
  else if "sep" in b { align(center, block(above: 1em, below: 1em, text(tracking: 0.3em)[\* \* \*])) }
  else if "cita" in b { pad(left: 1cm, right: 1cm, par(runs(b.cita))) }
  else if "verso" in b { pad(left: 1.5cm, par(justify: false, b.verso.map(l => runs(l)).join(linebreak()))) }
  else if "centrado" in b {
    // centrado y en negrita: epígrafe interno; va unido al párrafo siguiente
    // `aire_rotulos = true` en libro.toml: aire sobre los rótulos en negrita (novelas de documentos, como Drácula)
    let rot = b.centrado.len() > 0 and b.centrado.at(0).at(1) == "b"
    block(sticky: rot, above: if rot and L.at("aire_rotulos", default: false) { 1.5em } else { auto }, width: 100%, align(center, par(justify: false, runs(b.centrado))))
  }
  else if "derecha" in b { align(right, par(justify: false, runs(b.derecha))) }
  else if "imagen" in b {
    block(above: 1.2em, below: 1.2em, breakable: false, width: 100%, align(center, {
      image("/" + b.imagen, width: if "ancho_cm" in b { b.ancho_cm * 1cm } else { 100% })
      if b.pie.len() > 0 { v(0.4em); text(size: 9pt, par(justify: false, runs(b.pie))) }
    }))
  }
  // Un párrafo corto solo en negrita es un epígrafe: no se queda solo al pie de la página (22-12-2026)
  // (25-12-2026: también si es más largo o lleva nota al pie, y nunca se parte entre dos páginas)
  else if b.p.len() > 0 and b.p.all(r => r.at(1) == "b" or r.at(1) == "fn") and b.p.map(r => r.at(0).len()).sum() < 260 {
    block(sticky: true, breakable: false, par(justify: false, runs(b.p)))
  }
  else { par(runs(b.p)) }
}

// ======================= PRELIMINARES =======================

// Emblema inicial (Archivo Lupin)
#if C.emblema_inicial != none {
  sin-folio(align(center + horizon, image("../" + C.emblema_inicial, width: 3.2cm)))
  sin-folio[]
}

// Portadilla
#sin-folio({
  set par(justify: false)
  let ilustrada = L.at("portadilla_imagen", default: none) != none
  if ilustrada {
    align(center, text(size: 22pt, weight: "bold", hyphenate: false, L.titulo))
    if L.subtitulo != none and L.subtitulo != "" { v(0.1cm); align(center, text(size: 14pt, hyphenate: false, L.subtitulo)) }
    v(0.35cm)
    align(center, text(size: 12pt, L.autor))
    v(0.45cm)
    align(center, image("/" + L.portadilla_imagen, height: 12.2cm))
    v(0.4cm)
    align(center, text(size: 9pt)[#C.linea_coleccion · #L.volumen \ El Gabinete Negro])
  } else {
  v(2.2cm)
  align(center, text(size: 22pt, weight: "bold", hyphenate: false, L.titulo))
  if L.subtitulo != none and L.subtitulo != "" {
    v(0.2cm)
    // segunda línea del título (corta) a 22 pt; subtítulo descriptivo (largo) a 14 pt, sin negrita
    if L.subtitulo.len() > 40 { v(0.3cm); align(center, text(size: 14pt, hyphenate: false, L.subtitulo)) }
    else { align(center, text(size: 22pt, weight: "bold", hyphenate: false, L.subtitulo)) }
  }
  v(1.6cm)
  align(center, text(size: 14pt, L.autor))
  v(2.4cm)
  align(center, text(size: 9pt)[#C.linea_coleccion · #L.volumen \ El Gabinete Negro])
  }
})

// Créditos (verso)
#sin-folio({
  set text(size: 9.5pt)
  set par(justify: false)
  [#T.copyright]
  parbreak()
  [#T.coleccion: #C.nombre \ #L.at("volumen_txt", default: T.volumen + " " + L.volumen)]
  v(0.4cm)
  if L.creditos_obra != none { for l in L.creditos_obra { par(l) } }
  v(0.6cm)
  par(T.dp)
  if L.traduccion != none { par(L.traduccion) }
  par[ISBN: #L.isbn]
  v(0.6cm)
  par(T.publicada)
  par(T.derechos)
})

// Ex libris (Archivo Arcano)
#if C.ex_libris != none {
  sin-folio(align(center + horizon, image("../" + C.ex_libris, width: 8cm)))
  sin-folio[]
}

// Manifiesto editorial
#sin-folio({
  if C.manifiesto_subtitulo != none {
    align(center, text(weight: "bold", size: 10pt)[#C.manifiesto_titulo \ #C.manifiesto_subtitulo])
    v(0.8cm)
  } else {
    text(weight: "bold", size: 10pt, C.manifiesto_titulo)
    v(0.3cm)
  }
  for grupo in C.manifiesto { par(grupo.join(linebreak())) }
})

// ======================= PRÓLOGO =======================
#if L.prologo != none and L.prologo.len() > 0 {
  a-impar()
  heading(level: 2, C.prologo_titulo)
  // El último bloque va unido a la firma: «— El Editor» nunca queda sola en una página. Si ese bloque es una frase corta
  // (p. ej. «Y quizás nunca lo hizo.»), arrastra también el anterior, para que no quede una línea huérfana con la firma
  // en la última página (22-12-2026).
  let texto-de(b) = if "p" in b { b.p.map(r => r.at(0)).join() } else { "" }
  let n = if L.prologo.len() > 1 and texto-de(L.prologo.last()).len() < 120 { 2 } else { 1 }
  for b in L.prologo.slice(0, -n) { bloque(b) }
  block(breakable: false, width: 100%, {
    for b in L.prologo.slice(L.prologo.len() - n, -1) { bloque(b) }
    bloque(L.prologo.last())
    v(1.2cm)
    align(right, par(justify: false)[#T.firma \ El Gabinete Negro])
  })
}

// Lámina a página completa (Archivo Arcano y ediciones en tapa dura): página par, sin folio, frente a la apertura
#let lamina-pagina(lam) = {
  [#metadata("fs") <fs>]
  pagebreak(to: "even", weak: true)
  [#metadata("ini") <ini>]
  [#metadata("lam") <lam>]
  block(height: 100%, width: 100%, align(center + horizon, layout(size => {
    let tope = if lam.pie.len() > 0 { size.height * 0.9 } else { size.height }
    let im = image("/" + lam.imagen, width: size.width)
    if measure(im, width: size.width).height > tope { im = image("/" + lam.imagen, height: tope) }
    im
    if lam.pie.len() > 0 { v(0.4em); text(size: 8.5pt, style: "italic", par(justify: false, runs(lam.pie))) }
  })))
  pagebreak()
}

// ---------- Poema bilingüe enfrentado (22-12-2026): par = original, impar = traducción, estrofas a la misma altura ----------
#let bilingue(items, tope) = context {
  let ancho = 6in - 4cm
  let alto = 9in - 4.5cm - 2pt
  let con-glosa = items.any(i => i.at("gen", default: ()).len() > 0)
  let largo = calc.max(..items.map(i => calc.max(0, ..i.at("es", default: ()).map(l => l.map(r => r.at(0).len()).sum(default: 0)))))
  let tam = if largo > 52 { 10pt } else { 10.5pt }
  let ag = if con-glosa { 2.95cm } else { 0cm }
  let av = ancho - if con-glosa { ag + 0.35cm } else { 0cm }
  let sangria = if con-glosa { 0cm } else if largo > 52 { 0cm } else { 1.6cm }
  let verso(ls, lengua) = box(width: av, pad(left: sangria, {
    set text(size: tam, lang: lengua, hyphenate: false)
    set par(justify: false, leading: 0.2em, spacing: 0.2em, hanging-indent: 1em)
    for l in ls {
      if l.len() > 0 and l.at(0).at(1) == "voz" { text(font: sans, size: 8pt, tracking: 0.08em, l.at(0).at(0)); parbreak() }
      else { par(runs(l)) }
    }
  }))
  let glosa(gs, lengua, lado) = box(width: ag, {
    set text(size: 7.8pt, lang: lengua, hyphenate: false)
    set par(justify: false, leading: 0.14em, spacing: 0.5em)
    set align(lado)
    for g in gs { par(emph(runs(g))) }
  })
  let titulo(t) = box(width: ancho, align(center, text(font: sans, size: 11.5pt, weight: "bold", tracking: 0.06em, t)))
  let hm(x) = measure(x).height
  // Reparto en dobles páginas
  let dobles = ()
  let act = ()
  let y = 0pt
  let (g1, g2) = (0pt, 0pt)     // hasta dónde llega la última glosa en cada página
  let cola = ()                 // láminas pendientes
  let cierre(act, cola) = (filas: act, laminas: cola)
  for (k, it) in items.enumerate() {
    if "titulo" in it {
      let h = hm(titulo(it.titulo.at(1)))
      let sig = if k + 1 < items.len() { hm(verso(items.at(k + 1).es, "es")) } else { 0pt }
      let previo = if act.len() > 0 { 0.9cm } else { 0.3cm }
      if act.len() > 0 and y + previo + h + 0.5cm + sig > alto {
        dobles.push((filas: act, laminas: ())); act = (); y = 0pt; g1 = 0pt; g2 = 0pt; previo = 0.3cm
      }
      y = calc.max(y + previo, if act.len() > 0 { calc.max(g1, g2) + 0.4cm } else { 0pt })
      act.push((tipo: "t", y: y, en: it.titulo.at(0), es: it.titulo.at(1)))
      y += h + 0.45cm
      continue
    }
    let sep = if act.len() == 0 or it.seguido or act.last().tipo == "t" { if it.seguido { 0.2em.to-absolute() } else { 0pt } } else if tope < 9 { 1.1cm } else { 0.34cm }
    let h = calc.max(hm(verso(it.en, "en")), hm(verso(it.es, "es")))
    let ha = if it.gen.len() > 0 { hm(glosa(it.gen, "en", right)) } else { 0pt }
    let hb = if it.ges.len() > 0 { hm(glosa(it.ges, "es", left)) } else { 0pt }
    let ya = calc.max(y + sep, if g1 > 0pt { g1 + 0.2cm } else { 0pt })
    let yb = calc.max(y + sep, if g2 > 0pt { g2 + 0.2cm } else { 0pt })
    let fin = calc.max(y + sep + h, if ha > 0pt { ya + ha } else { 0pt }, if hb > 0pt { yb + hb } else { 0pt })
    if act.len() > 0 and (fin > alto or act.filter(f => f.tipo == "e").len() >= tope) {
      dobles.push((filas: act, laminas: cola)); act = (); cola = (); y = 0pt; g1 = 0pt; g2 = 0pt; sep = 0pt; ya = 0pt; yb = 0pt
    }
    act.push((tipo: "e", y: y + sep, en: it.en, es: it.es, gen: it.gen, ges: it.ges, ya: ya, yb: yb))
    if ha > 0pt { g1 = ya + ha }
    if hb > 0pt { g2 = yb + hb }
    y = y + sep + h
    cola += it.laminas
  }
  dobles.push((filas: act, laminas: cola))
  let pagina(filas, izq) = block(width: 100%, height: alto, inset: (top: if tope < 9 { 3.2cm } else { 0cm }), {
    let lengua = if izq { "en" } else { "es" }
    for f in filas {
      let t = if izq { f.en } else { f.es }
      if f.tipo == "t" { place(top + left, dy: f.y, titulo(t)) }
      else {
        place(top + left, dx: if izq and con-glosa { ag + 0.35cm } else { 0cm }, dy: f.y, verso(t, lengua))
        let gs = if izq { f.gen } else { f.ges }
        if gs.len() > 0 {
          place(top + left, dx: if izq { 0cm } else { av + 0.35cm }, dy: if izq { f.ya } else { f.yb },
            glosa(gs, lengua, if izq { right } else { left }))
        }
      }
    }
  })
  let lam-sola(lam) = {
    [#metadata("lam") <lam>]
    block(height: 100%, width: 100%, align(center + horizon, layout(size => {
      let tope = size.height - 1.6cm
      let im = image("/" + lam.imagen, width: size.width)
      if measure(im, width: size.width).height > tope { im = image("/" + lam.imagen, height: tope) }
      im
      if lam.pie.len() > 0 { v(0.35em); text(size: 8.5pt, style: "italic", par(justify: false, runs(lam.pie))) }
    })))
  }
  // Las láminas van siempre por parejas (par + impar) para no romper el enfrentado
  let espera = ()
  [#metadata("fs") <fs>]
  pagebreak(to: "even", weak: true)
  [#metadata("ini") <ini>]
  for (n, d) in dobles.enumerate() {
    if n > 0 { pagebreak() }
    pagina(d.filas, true)
    pagebreak()
    pagina(d.filas, false)
    espera += d.laminas
    while espera.len() >= 2 {
      pagebreak(); lam-sola(espera.at(0)); pagebreak(); lam-sola(espera.at(1))
      espera = espera.slice(2)
    }
  }
  for l in espera { pagebreak(); lam-sola(l) }
}

// ======================= CUERPO =======================
#let previo = none
#for s in L.cuerpo {
  if s.tipo == "parte" and L.at("partes_ilustradas", default: false) and s.at("lamina", default: none) != none {
    // La imagen ya lleva el título de la parte: página impar con la imagen y el título oculto (para el índice)
    a-impar()
    [#metadata("lam") <lam>]
    place(hide(heading(level: 1, s.titulo)))
    block(height: 100%, width: 100%, align(center + horizon, layout(size => {
      let im = image("/" + s.lamina.imagen, width: size.width)
      if measure(im, width: size.width).height > size.height { im = image("/" + s.lamina.imagen, height: size.height) }
      im
    })))
  } else if s.tipo == "parte" {
    if s.at("lamina", default: none) != none { lamina-pagina(s.lamina) }
    // Si va justo tras la página de título interior, comparte página con ella (como en Belfegor)
    if previo == "titulo-obra" { v(1.5cm) } else { a-impar(); v(4.5cm) }
    heading(level: 1, s.titulo)
    if s.subtitulo != none {
      v(0.3cm)
      align(center, text(font: sans, size: 14pt, weight: "bold", s.subtitulo))
    }
    // La parte ocupa su página; el capítulo siguiente empieza en impar
  } else if s.tipo == "titulo-obra" {
    // Página de título interior (p. ej. «BELFEGOR» antes de la primera parte)
    a-impar()
    v(2.5cm)
    align(center, text(font: sans, size: 12pt, weight: "bold", s.titulo))
    if s.at("subtitulo", default: none) != none {
      v(0.25cm)
      align(center, text(font: sans, size: 11pt, s.subtitulo))
    }
    // Dedicatoria o epígrafe del autor (líneas entre «% TÍTULO» y la primera parte), en la misma página
    let bl = s.at("bloques", default: ())
    if bl.len() > 0 {
      v(1.2cm)
      for b in bl { bloque(b) }
    }
  } else {
    let lam = s.at("lamina", default: none)
    if lam != none {
      lamina-pagina(lam)
    } else if s.at("impar", default: false) or previo == "parte" { a-impar() } else { pagebreak(weak: true) }
    v(1cm)
    heading(level: 2, s.titulo)
    for b in s.bloques { if "bilingue" in b { bilingue(b.bilingue, b.max) } else { bloque(b) } }
  }
  previo = s.tipo
}

// ======================= APÉNDICE =======================
#if L.at("apendice_pdf", default: none) != none {
  // Apéndice de páginas ya diseñadas: cada página del PDF a página completa, con su propio folio
  a-impar()
  for i in range(L.apendice_pdf.paginas) {
    page(margin: 0pt, footer: none, {
      if i == 0 { place(hide(heading(level: 1, T.apendice))) }
      image("/" + L.apendice_pdf.ruta, page: i + 1, width: 100%, height: 100%)
    })
  }
} else if L.apendice == none or L.apendice.len() == 0 {
  a-impar()   // sin apéndice explicativo (p. ej. Drácula, con su propio aparato documental)
} else {
  a-impar()
  v(1cm)
  heading(level: 2, T.apendice)
  if L.apendice != none { for b in L.apendice { bloque(b) } }
}
#pagebreak(weak: true)
#{
  text(weight: "bold", style: "italic", size: 10pt)[El Gabinete Negro]
  v(0.5cm)
  pad(left: 1cm, right: 1cm, par(justify: false, C.apendice.join(linebreak())))
  if C.proximo_titulo and L.proximo_titulo not in (none, "") {
    v(0.8cm)
    align(center, par(justify: false)[Próximo título: #if L.proximo_titulo != none { emph(L.proximo_titulo) }])
  }
}

// ============ PETICIÓN DE RESEÑA (si no se desactiva en libro.toml) ============
#if L.at("resena", default: none) != none {
  pagebreak()
  v(5cm)
  align(center, text(font: sans, size: 13pt, weight: "bold", L.resena.titulo))
  v(0.8cm)
  pad(left: 1cm, right: 1cm, {
    set par(justify: false)
    for t in L.resena.texto { align(center, par(t)) }
  })
  v(0.4cm)
  pad(right: 1cm, align(right, text(style: "italic")[— El Gabinete Negro]))
}

// ======================= ÍNDICE =======================
#pagebreak(weak: true)
#{
  set par(justify: false, spacing: 0.6em)
  v(1cm)
  align(center, text(font: sans, size: 14pt, weight: "bold", T.indice))
  v(1cm)
  context {
    for t in query(heading) {
      let p = counter(page).at(t.location()).first()
      let sangria = if t.level == 2 { 0.5cm } else { 0cm }
      let cuerpo-h = if t.level == 1 { strong(t.body) } else { t.body }
      block(above: if t.level == 1 { 1em } else { 0.5em }, below: 0pt,
        // Sin link(): en el PDF de imprenta KDP elimina los enlaces como «marcas no imprimibles»
        pad(left: sangria, grid(columns: (auto, 1fr, auto), column-gutter: 3pt,
          text(size: 10pt, cuerpo-h),
          box(width: 100%, repeat(text(size: 10pt)[.#h(2pt)])),
          text(size: 10pt, str(p)))))
    }
  }
}

// Número total de páginas par (requisito de imprenta): maquetar.py compila, cuenta
// y, si sale impar, recompila con blanca_final=1 para añadir una página en blanco sin folio.
#if sys.inputs.at("blanca_final", default: "0") == "1" { page(footer: none, hide[.]) }
