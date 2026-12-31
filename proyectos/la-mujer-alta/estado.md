# La mujer alta. Cuentos de terror españoles del siglo XIX · Cámara Sellada

**Fase:** **aprobado, a falta de ISBN** (EJ-17, 30-12-2026). Texto limpio de los 12 cuentos; interior de 186 páginas;
propuesta única de cubierta a la espera de aprobación.

## Decisiones del responsable
- 2-12-2026: aprueba el título (ficha `candidatos/2026-12-02_la-mujer-alta.md`) como novedad de enero. Envío a KDP: semana del 10-16 de enero de 2027.
- 2-12-2026: precio aprobado, **14,95 €** tapa blanda y **2,99 €** ebook.

## Calendario
- **Envío a KDP: semana del 3 al 9 de enero de 2027** (adelantado por el responsable el 31-12-2026; no crear el borrador antes del domingo 3).

## Hecho (7-12-2026)
- **Selección** (12 cuentos, ≈ 54.900 palabras), en `texto/01_…md` a `texto/12_…md`; el cuento que da título abre el libro y
  los demás van en orden de publicación:

| N.º | Cuento | Autor | Primera publicación |
|---|---|---|---|
| 1 | La mujer alta | Pedro Antonio de Alarcón | 1881 (fechado en agosto; *Narraciones inverosímiles*, 1882) |
| 2 | El clavo | Pedro Antonio de Alarcón | 1853 (*Cuentos amatorios*, 1881) |
| 3 | La ajorca de oro | Gustavo Adolfo Bécquer | *El Contemporáneo*, 1861 |
| 4 | El Cristo de la calavera | Gustavo Adolfo Bécquer | *El Contemporáneo*, 1862 |
| 5 | El miserere | Gustavo Adolfo Bécquer | *El Contemporáneo*, 1862 |
| 6 | El gnomo | Gustavo Adolfo Bécquer | *La América*, 1863 |
| 7 | El beso | Gustavo Adolfo Bécquer | *La América*, 1863 |
| 8 | El indulto | Emilia Pardo Bazán | *La Revista Ibérica*, 1883 |
| 9 | Un destripador de antaño | Emilia Pardo Bazán | *La España Moderna*, 1890 |
| 10 | ¿Dónde está mi cabeza? | Benito Pérez Galdós | 1892 |
| 11 | El dúo de la tos | Leopoldo Alas, «Clarín» | *Cuentos morales*, 1896 |
| 12 | El talismán | Emilia Pardo Bazán | *Cuentos sacroprofanos*, 1899 |

- Comprobado que no se repite ningún relato publicado por la casa: quedan fuera las leyendas de Bécquer de *Noche de
  difuntos* y de *La cruz del diablo y otras leyendas sobrenaturales* (tienda, id 888: «La cruz del diablo», «El monte
  de las ánimas», «Los ojos verdes», «Maese Pérez el organista», «El rayo de luna») y los cuentos de Pardo Bazán de
  *La resucitada*. **Corrección del coordinador (7-12-2026)**: se retiró «La cruz del diablo», que ya está en el libro 888,
  y se sustituyó por «El beso» (Bécquer, *La América*, 1863), tomado de Gutenberg n.º 10814 y revisado a mano. Descartados por extensión:
  «El amigo de la muerte» (Alarcón) y «La velada del helecho» (Gómez de Avellaneda); «La pata de palo» (Espronceda),
  sin fuente fiable a mano; «Vampiro» y «La resucitada» (Pardo Bazán), por ser ya del siglo XX.
- **Texto**: es.wikisource + Gutenberg n.º 10814 (cotejo de dos leyendas de Bécquer y fuente de «El beso»); ortografía y puntuación de
  diálogos actualizadas, erratas corregidas; detalles en `fuente/FUENTE.md`.
- **Prólogo** (`texto/00_prologo.md`, ≈ 1.300 palabras) y **apéndice** (`texto/99_apendice.md`: los autores, notas a
  cada cuento, sobre esta edición): **borradores**; la primera línea con «#» no se imprime.
- `libro.toml`: créditos con título y primera publicación de cada cuento, ISBN «En trámite», **volumen XIX
  provisional**, papel crema, sinopsis y cita de contracubierta propuestas.
- **Interior**: `interior/la-mujer-alta_interior_6x9.pdf`, **186 páginas** (par), fuentes incrustadas (Caladea,
  Carlito), sin avisos de «did not converge». Revisados portadilla, créditos, manifiesto, prólogo con firma, aperturas
  de cuento, páginas interiores, apéndice, página de reseña e índice.
- **Ebook**: `ebook/la-mujer-alta_kindle_create.docx` y `ebook/la-mujer-alta.epub` (con portada).
- **Cubierta**: 1 imagen generada con la API de OpenAI (`gpt-image-2`, 7-12-2026; ampliada ×2), la mujer alta en el
  hueco de una puerta de una calle de Madrid de madrugada. `cubierta/la-mujer-alta_cubierta_kdp.pdf` y `.jpg`
  (tapa blanda, crema, 186 págs., lomo 11,81 mm, **12,715 × 9,250 in**; recalculada sin generar imagen nueva) y `cubierta/la-mujer-alta_portada_ebook.jpg`.
  Créditos en `cubierta/CREDITOS.md`.
- **Ficha KDP**: `kdp.md`.

## CONSULTAS al responsable
1. **Prólogo firmado por «El Editor»** (`texto/00_prologo.md`): aprobar o pedir cambios.
2. **Volumen XIX** de Cámara Sellada (tras XVII *El huésped de Drácula* y XVIII *Bajo la luz roja*): confirmar.
3. **Cubierta**: aprobar la propuesta única o pedir cambios.
4. **Ebook y dominio público** (ver `kdp.md` § 6): los textos no son traducción; KDP puede no admitir el ebook como
   «diferenciado» (35 % y sin Select). Propuesta: probar tal cual y, si lo rechaza, añadir «Edición anotada» al
   subtítulo del ebook.
5. **Selección**: 12 cuentos, 5 autores; la ficha de candidato citaba también a Espronceda, que no entra (ver arriba).

## Pendiente
- ISBN de KDP (cuando lo dé el responsable) → `isbn` en `libro.toml` y regenerar el interior.
- Tras las aprobaciones: quitar la línea de borrador del prólogo y del apéndice y regenerar.
- Dejar el título en `novedades/para-redes.md` cuando se acerque el lanzamiento.
