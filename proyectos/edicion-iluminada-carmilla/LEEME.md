# Carmilla y los casos del doctor Hesselius · Edición iluminada (maquetas de diseño)

Prueba de diseño, 9-12-2026, para valorar una línea de ediciones en **color prémium de KDP** (8,25 × 11 in, tapa dura),
con la referencia de las *Illuminated Editions* de Beehive Books. **No es un proyecto aprobado.**

- `muestra_carmilla_iluminada.typ` / `.pdf`: 6 páginas de muestra (portadilla, ilustración a sangre, apertura de capítulo
  con capitular, página de texto, carta facsímil del general Spielsdorf, lámina enmarcada).
- Texto: nuestra traducción de *Carmilla* (`proyectos/noche-de-difuntos/texto/11_carmilla.md`).
- Paleta: marfil #F2E8D5 (impreso sobre el papel blanco de KDP), burdeos #6E1423, tinta #1E1416, oro viejo #A8823A.
- Tipografías (OFL): Libertinus Serif (texto), Cormorant Garamond y Cinzel (títulos), Pinyon Script (carta).
- Ilustraciones: `ilustraciones/carmilla_alcoba.png` (API de OpenAI, 1 imagen; prompt en `ilustraciones/PROMPTS.md`)
  y grabado de D. H. Friston para *The Dark Blue* (1872, dominio público) en duotono burdeos.

Maqueta 7 × 10 (vigente): `maqueta_7x10/muestra_7x10.pdf`; estilo e interior en `ESTILO_ILUSTRACION.md`.
Compilar: `python3 -c "import typst; open('maqueta_7x10/muestra_7x10.pdf','wb').write(typst.compile('maqueta_7x10/muestra_7x10.typ', root='.', font_paths=['../../fuentes']))"`
