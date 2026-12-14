# Colocación de las láminas — *La guerra de los mundos*

Cómo funciona `@lamina` en la plantilla (`plantillas/libro.typ`, `lamina-pagina`): la lámina se **asocia al capítulo** en
el que aparece la línea (o a la parte, si va tras `# …`) y se imprime en la **página par anterior a la apertura del
capítulo**, sin folio. Da igual en qué línea del capítulo se ponga, y **solo cabe una por capítulo** (una segunda
sustituiría a la primera). Por eso:

- cada lámina va a un capítulo distinto; la línea `@lamina` se pone, como en Momias y Licántropos, **justo debajo del
  título `## …` del capítulo** (en los ficheros 11 y 31, debajo del `## I. …`, no del `# LIBRO …`);
- cuando dos ilustraciones de Harper caen en el mismo capítulo, una pasa al capítulo vecino cuyo asunto muestra (se indica
  en «Nota»). La frase del texto que ilustra cada una queda anotada para comprobar el pie.

Pies: frase de la traducción del texto de 1898 cuando existe (ya traducida en los ficheros de hoy) o del pie de Harper
traducido; en estilo de la casa, autor, frase entre comillas, publicación y año.

| Nº | Fichero (capítulo) | Línea a insertar bajo el título | Frase del texto que ilustra | Nota |
|---|---|---|---|---|
| 01 | `12_libro1_cap02.md` (II. La estrella fugaz) | `@lamina laminas/01_goble_ogilvy-en-el-hoyo.jpg \| Warwick Goble, «Y lo encontró, poco después del alba». *Pearson’s Magazine*, 1897.` | «Y lo encontró, poco después del alba, no lejos de los arenales.» | — |
| 02 | `13_libro1_cap03.md` (III. En el ejido de Horsell) | `@lamina laminas/02_goble_el-cilindro-se-abre.jpg \| Warwick Goble, «Por suerte, la sorda irradiación le detuvo». *Pearson’s Magazine*, 1897.` | Cap. II: «Pero, por suerte, la sorda irradiación le detuvo antes de que pudiera quemarse las manos con el metal todavía incandescente.» | La escena es del final del cap. II (que ya lleva la 01); abre el III, que sigue junto al cilindro. Alternativa: cap. IV (`14_…`, «El cilindro se abre»), que queda sin lámina. |
| 03 | `15_libro1_cap05.md` (V. El rayo calórico) | `@lamina laminas/03_goble_el-rayo-calorico.jpg \| Warwick Goble, «Por medio de un espejo parabólico». *Pearson’s Magazine*, 1897.` | Cap. VI: «…por medio de un espejo parabólico pulido de composición desconocida…» (en *Pearson’s*, «a huge parabolic reflector») | El dibujo muestra el primer disparo del rayo calórico, que es el asunto del cap. V; la frase está en el VI, que lleva la 04. |
| 04 | `16_libro1_cap06.md` (VI. El rayo calórico en el camino de Chobham) | `@lamina laminas/04_goble_el-policia-a-caballo.jpg \| Warwick Goble, «Un policía a caballo atravesó al galope la confusión». *Pearson’s Magazine*, 1897.` | «…un policía a caballo atravesó al galope la confusión con las manos entrelazadas sobre la cabeza, aullando.» | Es el frontispicio de Harper. Si se quiere como frontispicio, puede ir tras `# LIBRO PRIMERO` en el fichero 11 (la plantilla lo admite), y el cap. VI queda sin lámina. |
| 05 | `21_libro1_cap11.md` (XI. En la ventana) | `@lamina laminas/05_goble_formas-negras.jpg \| Warwick Goble, «Unas enormes formas negras, grotescas y extrañas». *Pearson’s Magazine*, 1897.` | «Por delante de aquella luz se movían afanosamente de acá para allá unas enormes formas negras, grotescas y extrañas.» | Apaisada, impresa girada (como en Harper). |
| 06 | `22_libro1_cap12.md` (XII. Lo que vi de la destrucción de Weybridge y Shepperton) | `@lamina laminas/06_goble_aniquilados.jpg \| Warwick Goble, «Nos habían barrido». *Pearson’s Magazine*, 1897.` | Cap. XI, relato del artillero: «Nos habían barrido.» / «—¡Barridos!» | La escena es del cap. XI (que lleva la 05); el XII es el del artillero y la batería de Shepperton. |
| 07 | `23_libro1_cap13.md` (XIII. Cómo me encontré con el coadjutor) | `@lamina laminas/07_goble_el-bote.jpg \| Warwick Goble, «Me las arreglé para bogar». *Pearson’s Magazine*, 1897.` | «En la barca no había remos, pero me las arreglé para bogar con las palmas…» | — |
| 08 | `24_libro1_cap14.md` (XIV. En Londres) | `@lamina laminas/08_goble_la-espuma-parda.jpg \| Warwick Goble, «Unos cuantos ociosos contemplaban una curiosa espuma parda». *Pearson’s Magazine*, 1897.` | «En el puente, unos cuantos ociosos contemplaban una curiosa espuma parda que bajaba a la deriva por el río en manchas.» | — |
| 09 | `25_libro1_cap15.md` (XV. Lo que había ocurrido en Surrey) | `@lamina laminas/09_goble_hacia-windsor.jpg \| Warwick Goble, «Los marcianos parecían avanzar hacia Windsor». *Pearson’s Magazine*, 1897.` | Cap. XIV (despacho del *Sunday Sun*): «Los marcianos parecen avanzar lentamente hacia Chertsey o Windsor.» | La frase está en el XIV (que lleva la 08); el XV cuenta el avance de los marcianos por el valle del Támesis. |
| 10 | `26_libro1_cap16.md` (XVI. El éxodo de Londres) | `@lamina laminas/10_goble_los-soberanos.jpg \| Warwick Goble, «Un montón de soberanos de oro». *Pearson’s Magazine*, 1897.` | «…a bearded, eagle-faced man lugging a small handbag, which split… and disgorged a mass of sovereigns…» (cap. aún sin traducir) | Ajustar el pie a la traducción. |
| 11 | `27_libro1_cap17.md` (XVII. El *Thunder Child*) | `@lamina laminas/11_goble_thunder-child.jpg \| Warwick Goble, «Un instante después, se vino abajo». *Pearson’s Magazine*, 1897.` | «In another moment he was cut down, and a great body of water and steam shot high in the air.» (sin traducir) | Ajustar el pie a la traducción. |
| 12 | `31_libro2_cap01.md` (Libro II, I. Bajo los pies) | `@lamina laminas/12_goble_uno-a-uno.jpg \| Warwick Goble, «Las fue recogiendo una a una». *Pearson’s Magazine*, 1897.` | «No usó el rayo calórico para destruirlas, sino que las fue recogiendo una a una.» | Bajo `## I. BAJO LOS PIES`: sale en la par que sigue a la página de la segunda parte. |
| 13 | `32_libro2_cap02.md` (II. Lo que vimos desde la casa en ruinas) | `@lamina laminas/13_goble_el-marciano.jpg \| Warwick Goble, «El verdadero marciano». *Pearson’s Magazine*, 1897.` | «Al comprenderlo, mi interés pasó a aquellas otras criaturas, los verdaderos marcianos.» | — |
| 14 | `34_libro2_cap04.md` (IV. La muerte del coadjutor) | `@lamina laminas/14_goble_el-gusano-negro.jpg \| Warwick Goble, «Era como un gusano negro que balanceara su cabeza ciega». *Pearson’s Magazine*, 1897.` | «Era como un gusano negro que balanceara de un lado a otro su cabeza ciega.» | — |
| 15 | `38_libro2_cap08.md` (VIII. Londres muerto) | `@lamina laminas/15_goble_silencio.jpg \| Warwick Goble, «Nada más que este silencio descarnado». *Pearson’s Magazine*, 1897.` | «Nothing but this gaunt quiet.» (sin traducir) | Ajustar el pie a la traducción. |
| 16 | `39_libro2_cap09.md` (IX. Escombros) | `@lamina laminas/16_goble_marcianos-muertos.jpg \| Warwick Goble, «Alcanzados por una muerte que debió de parecerles incomprensible». *Pearson’s Magazine*, 1897.` | Cap. VIII: «…overtaken by a death that must have seemed to them as incomprehensible as any death could be.» (sin traducir) | La escena cierra el cap. VIII (que lleva la 15). Apaisada, impresa girada. Alternativa: viñeta en el VIII, tras esa frase, con la versión enderezada: `![Warwick Goble, «…». *Pearson’s Magazine*, 1897.](laminas/16_goble_marcianos-muertos_horizontal.jpg)` |

Capítulos sin lámina: en el Libro I, I, IV, VII, VIII, IX y X; en el Libro II, III, V, VI, VII y X. No hay dibujos de Goble
en Harper para la noche de la tormenta ni la huida (caps. VII-X).

**Páginas**: 16 láminas = 16 páginas pares más, y casi siempre una página en blanco menos o más según dónde acabe el
capítulo anterior. Calcular el lomo con el recuento real del PDF (la estimación de `[cubierta_maestra]`, 230 págs., ya
contaba 16 láminas).

**Página de título interior**: el fichero 11 debe empezar con `% LA GUERRA DE LOS MUNDOS` antes de `# LIBRO PRIMERO` (no lo
he editado). Con láminas, la 01 no afecta a esa página.
