# Notas de corrección — *El tapón de cristal* (Archivo Lupin, Dossier V)

Lectura de corrección completa de los capítulos I-XIII (`texto/01`…`13`), 14-12-2026. Prólogo y apéndice (aprobados)
solo revisados para erratas evidentes. Cotejo con `fuente/capNN.txt` en todos los pasajes dudosos.

## Recuento

**138 correcciones** (77 puntuales + 61 de puntuación con comillas aplicadas de forma sistemática):

| Tipo | N.º |
|---|---|
| Calcos del francés (giros y construcciones) | 24 |
| Frases torpes: sintaxis y estilo (anacolutos, repeticiones, orden) | 22 |
| Claridad (sujeto o referente ambiguo, sentido equívoco) | 9 |
| Gramática: leísmo de 3.ª persona (7), *a* personal, subjuntivo, concordancia, tiempo verbal | 12 |
| Puntuación (incisos, signos de interrogación) | 3 |
| Coherencia de nombres («marqués de Albufex» → «d’Albufex», cap. III, ×3) | 3 |
| Léxico | 2 |
| Ortotipografía puntual (apóstrofo recto en *Chaussée-d’Antin*; cursiva de título en el prólogo) | 2 |
| Ortotipografía sistemática: punto tras la comilla de cierre (norma RAE, como en *813*): 37 «.»» → «».» y 24 puntos añadidos tras «?»», «!»», «…»» o «”» de fin de párrafo | 61 |

Por capítulo (puntuales): I 6 · II 2 · III 9 · IV 6 · V 6 · VI 8 · VII 5 · VIII 4 · IX 5 · X 5 · XI 9 · XII 3 · XIII 8 · prólogo 1.

## Comprobaciones
- **Nombres de pila**: ninguno hispanizado (Gilbert, Clarisse, Victoire, Jacques, Achille, Clémence, Léonard, Euphrasie,
  Adélaïde, Alexis, Louis, Stanislas, Antoine…). «Luis XIV» es histórico. Ver duda 1 (villa María Teresa).
- Comillas « » y “ ” dentro; rayas de diálogo e incisos (revisadas con script: ningún inciso sin cerrar); «…» sin «...»;
  sin comillas rectas ni guiones en diálogos; cursivas de extranjerismos (*square*, *sportsman*, *extra-dry*, *maître*…)
  completas; tildes diacríticas (sin «sólo», «éste»…); «sino/si no», «por que/porque», «deber de» bien empleados.
- **Párrafos por capítulo frente al francés**: coinciden en I, II, IV, VII, VIII y X. Las diferencias restantes están
  justificadas: III (nota del folletín omitida), V y VI (un párrafo del francés partido en dos, fundido en la traducción:
  discurso de Clarisse sobre su marido; cita de Clarisse dentro del parlamento del falso doctor), IX, XI, XII y XIII
  (supresiones de la edición Lafitte y notas/«fin» del folletín, ver `fuente/COTEJO_LIBRO_FOLLETIN.md`). **No hay
  pasajes omitidos.**

## Dudas (no se ha cambiado nada)
1. **«Villa María Teresa»** (*villa Marie-Thérèse*): topónimo traducido según las notas de traducción. No es un nombre
   de pila de personaje, pero choca con la norma del 3-12; ¿«villa Marie-Thérèse»? (reemplazo global, 10 apariciones).
2. **Prólogo** (firmado, CONSULTA): «Conservamos, como en los volúmenes anteriores, la forma francesa del nombre de
   Arsène Lupin y la de los demás personajes» es inexacto (*813* hispanizó «Rodolfo Kesselbach»). Propuesta: «Conservamos
   la forma francesa de los nombres de Arsène Lupin y de los demás personajes».
3. **Apéndice**: *La Aguja Hueca* (mayúsculas de título a la inglesa); la norma sería *La aguja hueca*. En el repositorio
   conviven ambas grafías; conviene fijar una para el catálogo.
4. Incoherencias **del original**, mantenidas: d’Albufex «se ha abierto las venas» (IX) / «se cortaba el cuello» (XI);
   Prasville entra con «cinco compañeros» y registran «sus cuatro compañeros» (II); «hotel Palace de los Embajadores»
   (telegrama) / gorra «Ambassadeurs Palace» (IX-X); teléfonos «822.19» y «565-34» (VI).
5. Leísmo de cortesía con *usted* («le conozco», «verle», «¿le esperamos?») mantenido (admitido por la RAE); el leísmo de
   3.ª persona sí se ha corregido a «lo».

## Maqueta (14-12-2026)
`maquetar.py`: **268 páginas** (sin cambios: la cubierta de 12,920 × 9,250 in sigue valiendo), 69.232 palabras; 5 fuentes
incrustadas (`pdffonts`); sin avisos «did not converge». DOCX y EPUB regenerados. `kdp.md`: precio 14,95 € (DC-6) correcto.

## Lista de correcciones puntuales (cap. | tipo | antes → después)
- 00 | ortotipografia | El tapón de cristal no es una novela política → *El tapón de cristal* no es una novela política
- 01 | estilo | Gilbert subió el primero. Tras buscar a tientas, introdujo primero → Gilbert subió delante. Tras buscar a tientas, introdujo primero
- 01 | estilo | luego el criado se vino abajo, agarrado por las piernas por Lupin, que le arrancó → luego el criado se vino abajo, derribado por Lupin, que lo había agarrado por las piernas y le arrancó
- 01 | estilo | que esto casi está. → que esto ya casi está.
- 01 | puntuacion | Sin embargo, se cercioraron enseguida, en la habitación no había nadie, → Sin embargo —se cercioraron enseguida—, en la habitación no había nadie,
- 01 | calco | alcanzar la orilla, igual que Gilbert. → alcanzar la orilla, junto con Gilbert.
- 01 | calco | —¡Ah, eso nunca! —rechinó Gilbert, → —¡Ah, eso nunca! —masculló Gilbert entre dientes,
- 02 | sintaxis | ¡Así que sabe que dirigiéndose aquí!… → ¡Así que sabe que, si se dirige aquí…!
- 02 | estilo | la fecha espantosa que, sin darse cuenta, fijaba a la justicia para cumplir su obra de venganza: la fecha en que, → la fecha espantosa que, sin darse cuenta, le asignaba a la justicia para cumplir su obra de venganza, la fecha en que,
- 03 | estilo | con un deslizamiento ininterrumpido, con una maniobra solapada, apartaba unos libros y, lenta, segura, se acercaba a un puñal cuya hoja brillaba entre las hojas de papel dispersas. → con un deslizamiento ininterrumpido, solapado, apartaba unos libros y, lenta, segura, se acercaba a un puñal cuya hoja brillaba entre los papeles dispersos.
- 03 | coherencia | El segundo era el marqués de Albufex, → El segundo era el marqués d’Albufex,
- 03 | coherencia | —El señor marqués de Albufex. → —El señor marqués d’Albufex.
- 03 | coherencia | ¿Entonces no es el marqués de Albufex? → ¿Entonces no es el marqués d’Albufex?
- 03 | calco | —rechinó—. Juegan conmigo → —masculló entre dientes—. Juegan conmigo
- 03 | sintaxis | dijo Lupin, que intentó bromear, pero que en el fondo no se le pasaba la rabia. → dijo Lupin, que intentaba bromear, aunque en el fondo no se le pasaba la rabia.
- 03 | claridad | Pasaron diez minutos. Llamaron a su puerta. → Pasaron diez minutos. Llamaron a la puerta del palco vecino.
- 03 | léxico | sin preocuparse de acomodadoras ni de revisores. → sin preocuparse de acomodadoras ni de porteros.
- 03 | ortotipografia | Chaussée-d'Antin → Chaussée-d’Antin
- 04 | sintaxis | Un hombre honrado trabaja, se desloma, y a mí eso es una afición que quizá tuve de crío, pero que me quitaron. → Un hombre honrado trabaja, se desloma, y esa afición quizá la tuve yo de crío, pero me la quitaron.
- 04 | sintaxis | Fuera de eso, se ocupó, y no quiso ocuparse más que de Daubrecq. → Por lo demás, no se ocupó, ni quiso ocuparse, más que de Daubrecq.
- 04 | estilo | el de un reloj del que no te separa el obstáculo de una puerta. → el de un reloj del que a uno no lo separa el obstáculo de una puerta.
- 04 | claridad | ¡Aquel enemigo de Daubrecq, que era a la vez adversario suyo, estaba a punto de desenmascararlo! ¡Se cruzaba en sus planes! → ¡Estaba a punto de desenmascarar a aquel enemigo de Daubrecq, que era a la vez adversario suyo! ¡Iba a desbaratar sus planes!
- 04 | claridad | El niño no lloró, pero la voz era tan dulce y tan benévola que se iba relajando, → El niño no lloró, pero la voz de Lupin era tan dulce y tan benévola que el pequeño se iba relajando,
- 04 | calco | ¡Ahora nosotros dos, mamá! → ¡Y ahora, mamá, usted y yo!
- 05 | calco | Pues no está solo esa lista, no está solo ese famoso trozo de papel → Porque no existe solo esa lista, no existe solo ese famoso trozo de papel
- 05 | calco | puso su firma con letras de sangre. No está solo eso. Hay ciertas → puso su firma con letras de sangre. No hay solo eso. Hay ciertas
- 05 | calco | —Habría tenido todos los valores si hubiera sido como yo me lo imaginaba, → —Habría tenido valor para todo si hubiera sido como yo me lo imaginaba,
- 05 | estilo | y, bajo su mando de usted, el robo de la villa → y, bajo el mando de usted, el robo de la villa
- 05 | claridad | —Sí. Como Gilbert gozaba de toda su confianza, vigilaba a Gilbert y por él conoció → —Sí. Como Gilbert gozaba de toda su confianza, Vaucheray lo vigilaba, y por él conoció
- 05 | estilo | se alojaba con su hijo en casa de una amiga suya cuya casa se alzaba en el mismo linde del bosque de Saint-Germain. → se alojaba con su hijo en casa de una amiga cuya villa se alzaba en la misma linde del bosque de Saint-Germain.
- 06 | calco | Las mismas cosas andaban por la mesa: → Las mismas cosas seguían esparcidas por la mesa:
- 06 | calco | De la Sûreté, mejor, los encontrarás en la Permanencia… → De la Sûreté, mejor, los encontrarás en el retén de guardia…
- 06 | calco | ¡Ah, no, no, tú no me has mirado bien! → ¡Ah, no, no, tú no sabes con quién hablas!
- 06 | gramatica | Lupin devolvía el pequeño Jacques a su madre. → Lupin devolvía al pequeño Jacques a su madre.
- 06 | sintaxis | Era a él al adversario al que se quería alcanzar; → Era a él, al adversario, a quien se quería alcanzar;
- 06 | sintaxis | y se agarró a un hombre grueso de rostro rubicundo → y agarraron a un hombre grueso de rostro rubicundo
- 06 | gramatica | todo eso le obsesionaba, → todo eso lo obsesionaba,
- 06 | calco | Inmóvil, espantosa de dolor, ella balbuceó: → Inmóvil, terrible en su dolor, ella balbuceó:
- 07 | concordancia | si no tiene usted inconveniente en contármelos, → si no tiene usted inconveniente en contárnoslos,
- 07 | gramatica | por mucha prisa que se dieron, no pudieron → por mucha prisa que se dieran, no pudieron
- 07 | gramatica | —¿Y si le desenmascara? → —¿Y si lo desenmascara?
- 07 | gramatica | no han dejado de deslumbrarle. → no han dejado de deslumbrarlo.
- 07 | puntuacion | Lupin fue de la misma opinión pero, como no quería → Lupin fue de la misma opinión, pero, como no quería
- 08 | calco | Hay que no tener corazón para atar así → Hace falta no tener corazón para atar así
- 08 | claridad | Cuando volvió a su puesto, en la sala de los tormentos, junto a la cama de Daubrecq, ya no quedaba más que uno de los tres hijos. → Cuando volvió a su puesto, en la sala de los tormentos ya no quedaba, junto a la cama de Daubrecq, más que uno de los tres hijos.
- 08 | sintaxis | En ese caso, no hay más que hacer que escabullirme… → En ese caso, no me queda más remedio que escabullirme…
- 08 | calco | —Ya pasó —murmuró—, me siento en buen estado. → —Ya pasó —murmuró—, ya me encuentro bien.
- 09 | calco | —¡Y de verdad! —explica Le Ballu—, todavía me pregunto → —Y la verdad —explica Le Ballu— es que todavía me pregunto
- 09 | estilo | Muy atormentado por aquel despacho, pasó una noche peor. → Muy atormentado por aquel mensaje, pasó una noche peor.
- 09 | claridad | con un arrebato y una amargura que él no pareció advertir, y dijo: → con un arrebato y una amargura que él no pareció advertir. Lupin respondió:
- 09 | sintaxis | Al día siguiente estuvo bastante débil. Pero el otro, que era miércoles, como su médico → Al día siguiente estuvo bastante débil. Pero el miércoles, como su médico
- 09 | calco | —¡Ah, bandido! —rechinaba Lupin, → —¡Ah, bandido! —mascullaba Lupin,
- 10 | calco | Desde hace casi ocho días que me rodea usted con su vigilancia asidua, me decía: → Desde hace casi ocho días, mientras usted me rodeaba con su vigilancia asidua, me decía:
- 10 | gramatica | Ahora ella le escuchaba, ¡y con qué terror! → Ahora ella lo escuchaba, ¡y con qué terror!
- 10 | claridad | ¡Y Prasville salta! ¡Ja, ja! → ¡Y Prasville salta por los aires! ¡Ja, ja!
- 10 | calco | Les hago, pues, dirigir por el mozo del hotel Franklin un despacho que los cita en San Remo. → Hago, pues, que el mozo del hotel Franklin les dirija un despacho que los cita en San Remo.
- 10 | calco | Pero enseguida, recuperada por la realidad, imploró: → Pero enseguida, devuelta a la realidad, imploró:
- 11 | calco | me había hecho constatar la desaparición → me había permitido comprobar la desaparición
- 11 | léxico | que la palabra Marie tenía la clave del enigma. → que la palabra Marie encerraba la clave del enigma.
- 11 | calco | deja rodar desde hace meses sobre su mesa, → deja tirado desde hace meses sobre su mesa,
- 11 | gramatica | había acabado por vencerle. → había acabado por vencerlo.
- 11 | gramatica | apenas le escuchaba, absorta → apenas lo escuchaba, absorta
- 11 | calco | Siempre es eso que se ahorra. → Siempre son unas horas menos de sufrimiento.
- 11 | estilo | y se tendió dócilmente en el canapé y cerró los ojos. → se tendió dócilmente en el canapé y cerró los ojos.
- 11 | estilo | La ejecución tiene que tener lugar dentro de unas horas. → La ejecución debe tener lugar dentro de unas horas.
- 11 | calco | de tabaco de Maryland, que andaba por esa mesa. → de tabaco de Maryland, que estaba tirado en esa mesa.
- 12 | tiempo verbal | No terminó. Resonaba una segunda detonación. → No terminó. Resonó una segunda detonación.
- 12 | claridad | Un hombre vino a llamar a la suya. → Un hombre llamó a la puerta de su cuarto.
- 12 | puntuacion | —¿Sin embargo, usted había tomado las medidas necesarias? → —Sin embargo, ¿usted había tomado las medidas necesarias?
- 13 | calco | Y es detrás de ese tapón de cristal detrás del que usted y yo corremos desde hace meses, y es ese tapón de cristal el que yo desenterré → Y ese es el tapón de cristal tras el que usted y yo corremos desde hace meses, y ese es el tapón de cristal que yo desenterré
- 13 | gramatica | esos escrúpulos le honran. → esos escrúpulos lo honran.
- 13 | gramatica | Como el talismán ya no le protege, → Como el talismán ya no lo protege,
- 13 | sintaxis | todas las pruebas posibles contra él, con qué meterte en la cárcel en el acto. → todas las pruebas posibles contra él, con las que meterte en la cárcel en el acto.
- 13 | claridad | Con esas cartas irás derecho, ¡rediez! → Con esas cartas andarás derechito, ¡rediez!
- 13 | estilo | sentí dos cosas, muy profundamente. Primero, que sentía por ella → comprendí dos cosas, muy profundamente. Primero, que sentía por ella
- 13 | estilo | ¡Qué jarro de agua fría!… Aquello enfrió las cosas entre nosotros… → ¡Qué jarro de agua fría!… Aquello nos distanció…
- 13 | calco | —¿Qué está usted diciendo? —balbuceó Prasville. / —No estoy diciendo: estoy hablando. → —¿Qué cuento es ese? —balbuceó Prasville. / —No es ningún cuento: hablo en serio. («Qu'est-ce que vous chantez ? — Je ne chante pas, je parle»)
