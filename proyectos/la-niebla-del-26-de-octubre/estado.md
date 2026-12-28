# La niebla del 26 de octubre y otras historias singulares — Maurice Renard · Límite Abisal

**Fase:** texto traducido completo, once relatos, **corregido** (lectura de corrección, 14-12-2026) y **maquetado**
(286 págs.). Cubierta aprobada el 3-12-2026. `kdp.md` al día. Pendientes: dudas de la corrección (ver «Lectura de corrección»). Envío a KDP: **semana del 27-12-2026 al 2-1-2027**.

## Decisiones del responsable
- 30-11-2026: aprueba el título (ficha `candidatos/2026-11-30_la-niebla-del-26-de-octubre.md`).
- 30-11-2026: envío a KDP la semana del 27-12-2026 al 2-1-2027 (`informes/2026-11-30_calendario.md`).
- 2-12-2026: precio aprobado: 17,95 € tapa blanda (sustituido el 16-12-2026).
- 16-12-2026 (DC-14): precio de la tapa blanda **14,95 €** · **14,99 $** · **12,99 £**; ebook sin cambios.
- 23-12-2026 (DC-17): 7 palabras clave nuevas, aplicadas en `kdp.md`.
- 23-12-2026: precio del ebook aprobado: **2,99 €** · **2,99 $** · **2,49 £**.
- 3-12-2026: prólogo aprobado; volumen **XXI** de Límite Abisal; traducir e incluir «Le Voyage immobile»; nota de
  contexto en el apéndice sobre los estereotipos antijudíos de «La gloria del Comacchio»; cubierta de John Martin no
  aprobada (ver «Decisiones del responsable (3-12-2026)» al final). **Aplicado** lo que toca al interior (ver abajo).

## Traducción (3-12-2026)
Fuente: fr.wikisource (textos validados), descargada por la API: `fuente/` (`.html` + `.txt` con URL de origen; no se
suben) y `fuente/FUENTES.md`. Notas y dudas: `notas_traduccion/renard.md`.

| Fichero | Relato (original, libro) | Palabras fr. | Palabras es. | Estado |
|---|---|---|---|---|
| 01 | «La niebla del 26 de octubre» (Le Brouillard du 26 octobre, 1913) | 10.870 | 10.970 | traducido íntegro |
| 02 | «Un gentilhombre físico, el señor d’Outremort» (1913) | 4.530 | 4.880 | traducido íntegro |
| 03 | «La cantante» (La Cantatrice, 1913) | 5.770 | 5.870 | traducido íntegro |
| 04 | «El hombre de cuerpo sutil» (L’Homme au corps subtil, 1913) | 7.220 | 7.330 | traducido íntegro |
| 05 | «La gloria del Comacchio» (La Gloire du Comacchio, 1913) | 12.150 | 11.980 | traducido íntegro |
| 06 | «El viaje inmóvil» (Le Voyage immobile, 1909) | 14.450 | 14.880 | traducido íntegro (3-12-2026) |
| 07 | «La cita» (Le Rendez-vous, 1909) | 10.890 | 10.670 | traducido íntegro |
| 08 | «El singular destino de Bouvancourt» (1909) | 4.550 | 4.500 | traducido íntegro |
| 09 | «La muerte y la caracola» (La Mort et le Coquillage, 1909) | 1.300 | 1.320 | traducido íntegro |
| 10 | «Castillo encantado» (Château hanté, 1921) | 6.000 | 6.110 | traducido íntegro |
| 11 | «El rumor en la montaña» (La Rumeur dans la montagne, 1921) | 5.530 | 5.590 | traducido íntegro |

Total traducido: **≈ 84.100 palabras** (relatos) + prólogo (≈ 1.290) + apéndice (≈ 1.700).

- «El viaje inmóvil» (3-12-2026): va el primero del grupo de 1909, como en su libro (del que era el relato titular),
  entre «La gloria del Comacchio» y «La cita»: contrasta el relato más risueño con los dos más sombríos. Ficheros 06-10
  renumerados a 07-11 con `git mv`. Créditos de `libro.toml`, apéndice (los tres libros + nota propia) y prólogo
  actualizados. Notas en `notas_traduccion/renard.md`.
- Prólogo (aprobado): único cambio, un párrafo de dos frases sobre «El viaje inmóvil» en la enumeración de relatos
  («Hay un náufrago que cae del cielo…»), tras el del Comacchio; sin él, el relato más largo del libro quedaba sin
  mención. El resto, intacto («tres piezas más breves que cierran el volumen» sigue siendo cierto).
- Apéndice: «Los diez relatos» → «Los once relatos»; «El viaje inmóvil» entre los relatos de 1909; apartado
  **EL VIAJE INMÓVIL** (aviación de 1908-1909, monorraíl de Brennan, Roebling, Charles Renard, y una frase sobre los
  comentarios del narrador sobre el criado negro Jim); **nota de contexto** al final de LA GLORIA DEL COMACCHIO.

- Orden del libro: el de la ficha, salvo que los dos relatos de Bouvancourt quedan en orden biográfico (04 su hazaña,
  07 su muerte), aunque en libro aparecieron al revés (1913 y 1909).
- `texto/00_prologo.md`: prólogo firmado por «El Editor» (≈ 1.290 palabras), **aprobado el 3-12-2026**.
- `texto/99_apendice.md`: apéndice explicativo (Renard y el *merveilleux scientifique*, los tres libros, una nota por
  relato, la edición), ≈ 1.400 palabras, apartados en versales como en *El peligro azul*.

## Maquetación provisional (3-12-2026)
- `interior/la-niebla-del-26-de-octubre_interior_6x9.pdf`: **240 páginas** (par), fuentes incrustadas (Caladea,
  Carlito), sin avisos de «did not converge». `pdffonts` muestra «Syntax Error: Suspects object is wrong type
  (boolean)»: es un aviso de poppler con los PDF etiquetados de Typst 0.15 (sale igual en *Momias*, *Older Than the
  Church* y *El huésped de Drácula*); no afecta a las fuentes.
- Revisados a baja resolución: portadilla, créditos, manifiesto, prólogo (firma), apertura de «La niebla…» (epígrafe),
  «La cantante», «La cita», cita sangrada de «El rumor…», apéndice, página de cierre e índice.
- `ebook/la-niebla-del-26-de-octubre_kindle_create.docx` y `ebook/la-niebla-del-26-de-octubre.epub` (sin portada).
- Lomo tapa blanda, crema: 240 × 0,0025 = 0,600 in. Con «Le Voyage immobile» serían ≈ 290 páginas.

## Maquetación con «El viaje inmóvil» (3-12-2026)
- Volumen XXI en `libro.toml`: créditos «Volumen XXI»; portadilla «Colección Límite Abisal · XXI».
- `interior/…_interior_6x9.pdf`: **286 páginas** (par; antes 240), fuentes incrustadas, sin «did not converge».
  «El viaje inmóvil», págs. 143-188; «La cita» pasa a la 189; apéndice desde la 279; índice en la 286.
- Revisados a baja resolución: portadilla, créditos, apertura de «El viaje inmóvil», diálogo de Gaétan, carta final en
  cursiva, apéndice (nota nueva del Comacchio y apartado nuevo) e índice. DOCX y EPUB regenerados (11 capítulos).
- Observación (script, no corregida): Typst deja a veces una raya de apertura de inciso al final de línea (10 casos en
  el libro, p. ej. apéndice, pág. 282). Es cosa de `plantillas/libro.typ`, no del texto.
- **Cubierta desfasada**: la propuesta de John Martin se hizo con 240 págs. Con 286: lomo 286 × 0,0025 = **0,715 in**;
  ancho total 12,965 × 9,250 in. La sinopsis de `[cubierta]` dice «diez historias»: debe decir **once**.

## Cubierta, 3-12-2026
Propuesta **única** (instrucción del responsable del 3-12-2026: como máximo una propuesta por título).
- Ilustración: John Martin (1789-1854), *The Country of the Iguanodon*, acuarela, 1837 (dominio público), teñida a la
  paleta de Límite Abisal: `cubierta/martin_pais_del_iguanodon_1837.jpg` (3840 × 2706 px; créditos y URL en
  `cubierta/CREDITOS.md`). Paisaje del tiempo profundo en bruma, sol pálido sobre el mar y saurios en lucha.
- `cubierta/la-niebla-del-26-de-octubre_cubierta_kdp.pdf` (+ `.jpg` de vista previa con guías) y
  `cubierta/la-niebla-del-26-de-octubre_portada_ebook.jpg` (1600 × 2560 px).
- Medidas: tapa blanda, 240 págs., crema: lomo 240 × 0,0025 = 0,600 in (15,24 mm); total **12,850 × 9,250 in**
  (326,4 × 234,9 mm). Título en el lomo; zona del código de barras libre; texto a > 0,25 in del corte.
- La portada muestra «por asignar» bajo «Colección Límite Abisal» hasta que se fije el volumen (propuesta XXI).
- EPUB regenerado con portada; el PDF interior sigue en 240 páginas.

## Lectura de corrección (14-12-2026)
- **Hecha**: lectura completa de `texto/01`-`11` y del apéndice; prólogo aprobado leído sin cambios (sin erratas).
  Detalle de cada cambio, recuento y dudas en `notas_traduccion/correccion_2026-12-14.md`.
- **56 correcciones**: ortotipografía 14 (puntos dentro de paréntesis independientes, cursivas de extranjerismos, una
  réplica de Borelli que se leía como narración de Hauval), calcos del francés y léxico 14 («creí deber», «En la
  conclusión de un meteoro», «se iba ilustrando», «desde ya»…), estilo 10, gramática y concordancia 8 («su *bardas*»,
  «las aguamaniles», «atraíllas», «por más que… aseguró»…), sentido cotejado con el francés 4 (p. ej. «progresivamente de
  una vez» → «toda entera»; «Ya no lo oía… más que los mil alborotos», que decía lo contrario del original), ortografía
  y erratas 3, coherencia 3 (tratamiento de «vosotros» en 02; nota sobre nombres propios en el apéndice).
- Cotejo de párrafos con `fuente/`: los recuentos cuadran en los once relatos; no se han hallado omisiones.
- Dudas para el responsable (no cambiadas): «la tarde de la tarde» (01), «rayos ultravioletas» del original (08),
  «demasiado rarísima» (10), más las ya abiertas en `renard.md` (el unificado, tío Francisco, vampiros marinos).
- Remaquetado: **286 páginas, sin cambio** (la cubierta de tapa blanda, lomo 0,715 in, sigue valiendo); fuentes
  incrustadas (Caladea, Carlito); sin avisos de «did not converge». DOCX y EPUB regenerados.

## Pendiente
- ~~Lectura de corrección completa~~: hecha el 14-12-2026 (ver arriba); quedan las dudas señaladas.
- Cubierta: elección por el responsable (propuesta única, ver «Cubierta, 3-12-2026»); luego `kdp.md` y entrada en
  `novedades/para-redes.md`.
- Revisar la sinopsis de contracubierta de `libro.toml` («diez historias» → «once»; quizá una línea sobre «El viaje
  inmóvil»).
- Comprobar en BNE / base ISBN que ningún relato tiene traducción española previa (la ficha lo deja en certeza media).

## Consultas al responsable
1. ~~Prólogo~~: aprobado el 3-12-2026 (con el párrafo añadido sobre «El viaje inmóvil»: confirmar).
2. ~~Volumen~~: XXI, aprobado el 3-12-2026.
3. **Título en portadilla**: ahora «La niebla del 26 de octubre» + segunda línea «y otras historias singulares».
   ¿Se añade subtítulo de búsqueda para KDP (*Relatos de horror científico… del autor de El peligro azul y Las manos de Orlac*)?
4. ~~«Le Voyage immobile»~~: se incluye (3-12-2026); traducido.
5. **ISBN**: «En trámite» (¿ISBN gratuito de KDP para tapa blanda, como en otros títulos?).
6. ~~Nota sobre el Comacchio~~: añadida al apéndice (3-12-2026). Se ha extendido una frase a «El viaje inmóvil»
   (comentarios racistas del narrador sobre el criado Jim): confirmar.

## Decisiones del responsable (3-12-2026)
- **Prólogo aprobado**. Volumen **XXI** de Límite Abisal.
- **Traducir «Le Voyage immobile»** e incluirlo.
- **Añadir al apéndice la nota** sobre los estereotipos antijudíos de «La gloria del Comacchio».
- **Cubierta no aprobada** (grabado de John Martin): debe generarse con la API de OpenAI (1 imagen).

## Cubierta nueva (3-12-2026)
- Propuesta única generada con la API de OpenAI (1 imagen): dos sabios al borde de la niebla, paisaje prehistórico y pterodáctilo.
- `cubierta/la-niebla-del-26-de-octubre_cubierta_kdp.pdf` (**12,965 × 9,250 in**, 286 págs., crema, lomo 0,715 in) y portada de ebook.
  Revisada visualmente; sinopsis corregida («once historias»). Retirado el grabado de John Martin. EPUB regenerado.
- CONSULTA: aprobar la cubierta; aprobar el párrafo añadido al prólogo sobre «El viaje inmóvil» y la frase del apéndice sobre Jim.
- `kdp.md` al día (286 págs.).
- **3-12-2026: cubierta aprobada** por el responsable (definitiva, generada con la API). Revisión humana de la traducción confirmada (declaración de IA).

## Ficha en KDP (28-12-2026)
- Borrador de tapa blanda creado y guardado (id `0DJSFSWH76R`), **sin enviar a publicar**: falta el visto bueno del responsable.
- ISBN gratuito de KDP: **9798158033667**, puesto en los créditos; interior, DOCX y EPUB regenerados (286 págs.).
- Interior y cubierta subidos; vista previa de KDP aprobada sin errores señalados.
- Sin serie (en KDP no existe «Límite Abisal»). Ebook: borrador creado y guardado el 28-12 (id `A1PMOT18SECS4P`): EPUB, DRM, KDP Select, 70 %,
  2,99 € · 2,99 $ · 2,49 £; vista previa revisada (once relatos en el índice). Sin enviar a publicar.
- **Publicada el 28-12-2026** por el responsable: tapa blanda B0HY3MGWKY y ebook B0HY3JX36K, en línea.
