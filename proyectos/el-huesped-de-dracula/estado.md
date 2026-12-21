# El huésped de Drácula y otros relatos sobrenaturales — Bram Stoker · Cámara Sellada

**Fase:** **listo para KDP salvo ISBN** (30-11-2026); envío **adelantado a la semana del 13 al 19 de diciembre** (decisión del responsable, 9-12-2026).

## Decisiones del responsable
- 30-11-2026: entrega el manuscrito en Word (`fuente/El_huesped_de_Dracula_6x9.doc`, no se sube al repositorio) y lo
  programa para la semana del 20 al 26 de diciembre. Cubierta: con la API de OpenAI (ChatGPT).

## Hecho (30-11-2026)
- Texto pasado a `texto/` (6 relatos, ≈ 33.600 palabras), en el orden del manuscrito.
  - Puntos suspensivos normalizados («....» → «…»); 4 guiones de diálogo → raya; una raya de cierre que faltaba.
  - «La squaw», primer párrafo: frase incompleta («conocida y frecude nuestros días. Esta antigua ciudad no mucho para
    los viajeros…») → «conocida y frecuentada de nuestros días. Esta antigua ciudad no significaba mucho para los viajeros…».
  - «Bram Stocker» (portadilla del manuscrito) → «Bram Stoker».
- El manuscrito traía el prólogo solo con la lista de relatos y el apéndice vacío: **prólogo** (`texto/00_prologo.md`,
  borrador, CONSULTA) y **apéndice** (cronología, notas sobre los relatos, sobre esta edición) redactados.
- Interior: `interior/el-huesped-de-dracula_interior_6x9.pdf`, **104 páginas**; fuentes incrustadas; revisados portadilla,
  créditos, prólogo con firma, aperturas, apéndice e índice. DOCX y EPUB generados.

## Pendiente
- CONSULTAS: número de volumen en Cámara Sellada; confirmar que la traducción es de la casa; aprobar el prólogo; precio
  (propuesta 12,99 € tapa blanda / 2,99 € ebook); cubierta definitiva.
- Lectura de corrección completa (el manuscrito tenía al menos una frase rota) y ficha `kdp.md`.

## Calendario (30-11-2026)
- **Envío a KDP: semana del 20 al 26 de diciembre de 2026.** Ver `informes/2026-11-30_calendario.md`.

## Cubierta (30-11-2026)
- 2 ilustraciones generadas con la API de OpenAI (2 imágenes de pago), ampliadas ×2 en local. Créditos en `cubierta/CREDITOS.md`.
- Compuestas en el estilo de Cámara Sellada con `scripts/cubierta.py`: **12,510 × 9,250 in** (104 páginas, crema, lomo 6,60 mm).
  - Propuesta 1 (viajero con farol ante la tumba, la mujer dormida sobre ella, el lobo entre los pinos):
    `cubierta/el-huesped-de-dracula_cubierta_kdp.pdf` y `…_portada_ebook.jpg`.
  - Propuesta 2 (cementerio del pueblo abandonado con campanario, la luna, el lobo en la ladera):
    `cubierta/el-huesped-de-dracula_cubierta_kdp_p1.pdf` y `…_portada_ebook_p1.jpg`.
- El volumen aparece como «X» hasta que el responsable fije el número. CONSULTA: elegir propuesta.

## Decisiones del responsable (30-11-2026)
- **Traducción de la casa** → créditos «Traducción: El Gabinete Negro».
- **Volumen XVII** de Cámara Sellada.
- **Prólogo aprobado.**
- **Precio**: 12,99 € tapa blanda y 2,99 € ebook.
- **Cubierta definitiva: propuesta 2** (cementerio del pueblo abandonado). La 1 queda como `_p1`, descartada.

## Hecho tras las decisiones (30-11-2026)
- Interior regenerado con «Volumen XVII»: 104 páginas, fuentes incrustadas. DOCX y EPUB (con portada) regenerados.
- Cubierta definitiva: `cubierta/el-huesped-de-dracula_cubierta_kdp.pdf` (12,510 × 9,250 in, «VOL.XVII») y
  `cubierta/el-huesped-de-dracula_portada_ebook.jpg`.
- Ficha KDP: `kdp.md`. Entrada en `novedades/para-redes.md`.
- **Fase: listo para KDP salvo ISBN** (y lectura de corrección recomendable: el manuscrito tenía al menos una frase rota).

## Corrección final (3-12-2026)
Lectura completa del texto en español (prólogo, 6 relatos, apéndice). **≈ 360 cambios**, todos de corrección (no de estilo):
- **≈ 255 correcciones puntuales**, sobre todo restos de OCR y erratas: «corno» → «como», «la mayor palie» → «parte»,
  «hablan devorado» → «habían», «suele sucedemos» → «sucedernos», «intentar alcanzamos» → «alcanzarnos», «medio de1a» →
  «de la», «Enrique 11» → «Enrique II», «su ministrarle» → «suministrarle», «a superseguidor», «Porfin», «monsruosa»,
  «radian te», «ter-reno», comas y espacios sueltos («Sin, embargo», «alguna de,, las», «¡ Perro!», «Bicétre..»).
- **Frases rotas o incompletas reparadas** (cotejadas con el original inglés cuando ha sido posible):
  «No destrozada su vida; lucharía y me debatida» → «No destrozaría su vida; lucharía y me debatiría» (*Ratas*);
  «descubrimos que la influencia restrictiva de un tercero, y aprovechamos…» → «…de un tercero era tal que aprovechábamos…»,
  «El viejo tilo con gran tronco… profundo pozo… Todo había contribuido» → «El viejo tilo, con su gran tronco…, y el
  profundo pozo…: todo había contribuido» (*La squaw*); «Sin embargo, ahora le molestaban» → «ahora no le molestaban» y
  «soñó mucho cuando le despertó… su aspecto…, durante…» (*La casa del juez*); «Tras ausentarme…, no podía seguir
  viviendo…, comprendí» (*Manos rojas*); «en un dolor chato y desierto» → «en un llano chato y desierto» y la última frase
  sobre Bunyan y el Drury Lane (*Valle de la sombra*); diálogo fundido en *Ratas* («—Han ido a trabajar. ¿Y vosotros?»,
  que eran dos voces); réplica de dos párrafos unida en *La squaw*; narración separada de los diálogos en *Manos rojas*.
- **Calcos**: «revertir a su idioma» → «volver», «Fiordo de Forth» → «estuario del Forth», «pretenderé» → «fingiré»,
  «responsable por» → «de», «un hecho de vida o muerte» → «un asunto», «pluma fuente» → «estilográfica», «pedido» → «petición»,
  «al piso» → «al suelo», «llevada a un ad absurdum» → «llevada *ad absurdum*».
- **Concordancias y gramática**: «de su monturas», «muchos largos, brazos», «energías… concentrados», «la gente joven, cree»,
  «uno de los cuatro que permaneció», «hicimos ver… lo que la habían asustado», «estoy seguro que» → «seguro de que», dequeísmos y
  tildes diacríticas (qué, cómo, dónde, adónde, mí).
- **Ortotipografía**: rayas de diálogo (`-preguntaron`, `——contestó`), punto tras raya de inciso (`—dijo—. La voy…`),
  signos de apertura ¡ ¿ que faltaban, comillas latinas sin cerrar («ocuparse de él», telegrama de Drácula, ahora con firma
  a la derecha), pensamientos entre « », comilla de seguir (») en los parlamentos de varios párrafos (*Manos rojas*),
  cursivas en extranjerismos y títulos (*maître d’hôtel*, *Walpurgis Nacht*, *mauvais sujets*, *chiffoniers*, *Principia*,
  *El progreso del peregrino*…), apóstrofos tipográficos.
- **Uniformidad**: Malcolmson (16 «Malcomson»/«MalcoImson»), Núremberg (7, como en prólogo y apéndice), Haussmann, Bicêtre,
  Claude Lorrain, Filón y Spinoza, Isthmian City, Banco Drinkwater, Glasgow, «tictac».
- **Ortografía académica actual**, como dice el apéndice («se ha actualizado la ortografía conforme a las normas actuales»):
  sin tilde en *solo* adverbio ni en los demostrativos (75 casos; el texto mezclaba «sólo» y «solo») y «rio» (4).
- Apéndice: «el narrador, que sin duda es Jonathan Harker» → «que casi con seguridad es»; «Escrito a partir de los recuerdos
  de un viaje a París» (no documentado) → «Ambientado en el París de 1850».
- **Maqueta**: 104 → **106 páginas** (fuentes incrustadas; sin avisos de convergencia). DOCX y EPUB (con portada) regenerados.
  **La cubierta no se ha tocado**: el lomo pasa de 6,60 a 6,73 mm (0,265 in) y el ancho total de 12,510 a **12,515 in**;
  hay que recomponerla (`scripts/cubierta.py`) antes de subirla a KDP.

### CONSULTAS para el responsable
1. **Origen de la traducción (importante antes de KDP).** El manuscrito tiene errores típicos de un texto **escaneado con OCR de
   un libro impreso** («corno», «palie», «hablan», «sucedemos», «de1a», «Enrique 11», «arnanillados»), y «En el valle de la
   sombra» está en un español de otra mano (americanismos: «pedido», «piso», «chato», «pluma fuente»). Si alguno de los relatos
   procede de una traducción publicada, tiene derechos del traductor y el crédito «Traducción: El Gabinete Negro» no sería exacto.
   Conviene confirmar el origen relato por relato.
2. **Autoría de «En el valle de la sombra».** El texto transcurre en Edimburgo (Nuevo Pueblo, estuario del Forth, Fife, tren a
   Glasgow, «a la manera escocesa»); la atribución a Stoker y la fecha (*The Grand Magazine*, 1907) deberían comprobarse con la
   fuente inglesa, que no está en `fuente/`.
3. Pasajes reconstruidos sin el original a mano (revisar si se dispone del inglés): «llano chato y desierto» y la frase final sobre
   Bunyan («…mero simulacro, atrezo del que el propio Drury Lane se reiría con escarnio») en *Valle de la sombra*; «los veteranos
   maniatados» (el manuscrito decía «arnanillados») en *Ratas*.
4. Se han dejado como estaban, por ser opciones del traductor: «Frankfurt del Main», «Nuevo Méjico», «Walpurgis Nacht» (en
   alemán correcto sería *Walpurgisnacht*) y la frase «—Ya tiene allí demasiadas preocupaciones —añadió» (*La casa del juez*),
   que parece no corresponder al original.

## Cubierta recompuesta (3-12-2026)
- Con 106 páginas: lomo 6,73 mm, **12,515 × 9,250 in** (papel crema). Misma propuesta definitiva; revisada visualmente.

## Decisión del responsable (3-12-2026)
- **La traducción es de la casa** (respuesta a la consulta sobre el origen): se mantiene «Traducción: El Gabinete Negro». Fase: listo salvo ISBN.
- 9-12-2026: el responsable adelanta el envío a la semana del 13 al 19 de diciembre. Al crear el título, KDP da el ISBN → regenerar el interior.

## 16-12-2026 · ISBN
- **ISBN de la tapa blanda: 9798153266534** (KDP, dado por el responsable). Interior regenerado (106 págs., igual que antes: la cubierta no cambia); fuentes incrustadas. **Fase: listo para KDP.**

## 16-12-2026 · Enviado
- Tapa blanda creada en KDP: **ASIN B0HWFS35JP** (dato del responsable). Ebook: sin ASIN todavía.

## 21-12-2026 · Ebook
- ASIN del ebook dado por el responsable: **B0HX4C5LH5** (tapa blanda B0HWFS35JP, 16-12-2026).
