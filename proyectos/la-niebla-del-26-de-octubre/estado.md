# La niebla del 26 de octubre y otras historias singulares — Maurice Renard · Límite Abisal

**Fase:** texto traducido completo (borrador) y **maquetado provisional** (3-12-2026). Pendientes: lectura de corrección,
aprobación del prólogo, volumen, cubierta y ficha KDP. Envío a KDP: **semana del 27-12-2026 al 2-1-2027**.

## Decisiones del responsable
- 30-11-2026: aprueba el título (ficha `candidatos/2026-11-30_la-niebla-del-26-de-octubre.md`).
- 30-11-2026: envío a KDP la semana del 27-12-2026 al 2-1-2027 (`informes/2026-11-30_calendario.md`).
- 2-12-2026: precio aprobado: **17,95 €** tapa blanda.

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
| 06 | «La cita» (Le Rendez-vous, 1909) | 10.890 | 10.670 | traducido íntegro |
| 07 | «El singular destino de Bouvancourt» (1909) | 4.550 | 4.500 | traducido íntegro |
| 08 | «La muerte y la caracola» (La Mort et le Coquillage, 1909) | 1.300 | 1.320 | traducido íntegro |
| 09 | «Castillo encantado» (Château hanté, 1921) | 6.000 | 6.110 | traducido íntegro |
| 10 | «El rumor en la montaña» (La Rumeur dans la montagne, 1921) | 5.530 | 5.590 | traducido íntegro |
| — | *Opcional*: «Le Voyage immobile» (1909) | 14.460 | — | descargado, **no traducido** (CONSULTA) |

Total traducido: **≈ 69.200 palabras** (relatos) + prólogo (≈ 1.250) + apéndice (≈ 1.400).

- Orden del libro: el de la ficha, salvo que los dos relatos de Bouvancourt quedan en orden biográfico (04 su hazaña,
  07 su muerte), aunque en libro aparecieron al revés (1913 y 1909).
- `texto/00_prologo.md`: **BORRADOR** de prólogo firmado por «El Editor» (≈ 1.250 palabras). **Necesita aprobación.**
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

## Pendiente
- Lectura de corrección completa (ortografía, coherencia de nombres, cotejo de pasajes dudosos con el francés).
- Cubierta: elección por el responsable (propuesta única, ver «Cubierta, 3-12-2026»); luego `kdp.md` y entrada en
  `novedades/para-redes.md`.
- Revisar la sinopsis de contracubierta de `libro.toml` (redactada tras la lectura completa).
- Comprobar en BNE / base ISBN que ningún relato tiene traducción española previa (la ficha lo deja en certeza media).

## Consultas al responsable
1. **Prólogo** (`texto/00_prologo.md`): borrador para aprobar o corregir.
2. **Volumen**: en `libro.toml` figura «por asignar». Propuesta: **XXI** (el último numerado de Límite Abisal es
   *El peligro azul*, XX; *Lo que yace eternamente* es «Edición especial»).
3. **Título en portadilla**: ahora «La niebla del 26 de octubre» + segunda línea «y otras historias singulares».
   ¿Se añade subtítulo de búsqueda para KDP (*Relatos de horror científico… del autor de El peligro azul y Las manos de Orlac*)?
4. **«Le Voyage immobile»** (opcional, ≈ 14.500 palabras, +50 páginas): ¿se incluye? Llegaría a tiempo para el envío.
5. **ISBN**: «En trámite» (¿ISBN gratuito de KDP para tapa blanda, como en otros títulos?).
6. «La gloria del Comacchio»: estereotipos antijudíos propios del original (el usurero brujo Tubal). Se traducen sin
   cambios; ¿se añade una línea de contexto en el apéndice?

## Decisiones del responsable (3-12-2026)
- **Prólogo aprobado**. Volumen **XXI** de Límite Abisal.
- **Traducir «Le Voyage immobile»** e incluirlo.
- **Añadir al apéndice la nota** sobre los estereotipos antijudíos de «La gloria del Comacchio».
- **Cubierta no aprobada** (grabado de John Martin): debe generarse con la API de OpenAI (1 imagen).
