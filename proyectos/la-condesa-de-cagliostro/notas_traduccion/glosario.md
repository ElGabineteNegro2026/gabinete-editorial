# Glosario común · *La condesa de Cagliostro* (Maurice Leblanc, 1923-1924) · Archivo Lupin, Dossier VII (propuesto)

Abierto el 25-12-2026 (producción nocturna). Fuente: `fuente/NN.txt` (fr.wikisource, folletín de *Le Journal*). Cada traductor añade al final (con `cat >>`) lo que fije y afecte a otros capítulos.

## Normas generales
- Español de España, ágil, irónico, con ritmo de folletín; Lupin es brillante, teatral, guasón. Traducción **propia, hecha sobre el francés**, sin
  seguir versiones publicadas. Íntegra: no se omite, no se resume, no se explica.
- **Evitar calcos del francés**: nada de «él hizo», gerundios encadenados, «es… que», posesivos sobrantes, «un cierto», «después de lo cual», adverbios
  en *-mente* en cadena. Sin leísmo de cosa. Pretérito indefinido para el relato.
- **Nombres de pila en francés, nunca hispanizados**: Arsène Lupin, Gabriel, Yvonne, Jeanne, Louise, Édith, Angélique, Victoire…
- «Monsieur X» → **«el señor X»**, «Madame» → «la señora», «Mademoiselle» → «la señorita»; vocativo «señor», «señora», «señorita». «Maître Valandier»
  (notario) → «el notario Valandier» / «maese» solo si hay sorna; «le père X» / «la mère X» (popular) → «el tío X» / «la tía X»; «maître Goussot» (granjero) → «maese Goussot».
- Títulos nobiliarios en minúscula: el conde d’Origny, el duque de Sarzeau-Vendôme, la condesa…; «d’» y «de» franceses se conservan en apellidos.
- Ganimard, **inspector jefe** («inspecteur principal»); Dudouis, **jefe de la Sûreté** (*Sûreté*, con mayúscula y sin cursiva); «juge d’instruction» → «juez de instrucción»;
  «commissaire» → «comisario»; «brigadier» → «cabo»; «gendarmes» → «gendarmes»; «préfecture» → «la Prefectura»; «parquet» → «la fiscalía».
- **Ganimard y Lupin**: Lupin tutea a Ganimard cuando el original dice «tu»; respetar siempre tú/usted del original.
- Narrador en tercera persona, omnisciente y algo burlón.
- Calles en español con nombre francés: la calle de la Pompe, el bulevar Haussmann, la avenida…, la plaza…; «hôtel (particulier)» → «el palacete»; «concierge» →
  «el portero / la portera»; «cabinet de travail» → «el despacho»; «rez-de-chaussée» → «la planta baja»; «premier étage» → «el primer piso»; «sou» → «cinco céntimos» o «perra» según contexto;
  francos, luises. «automobile / auto» → «el automóvil / el auto». «pneumatique» → «carta neumática». «téléphone» → «teléfono».
- Herlock Sholmès (grafía de la serie). *813*, *La aguja hueca*, *El tapón de cristal*: títulos de la casa.
- Diálogo con raya pegada, una intervención por párrafo; lo que en francés va entre « » dentro del diálogo del narrador pasa a raya si es diálogo, o a « » si es
  cita o pensamiento. Punto **tras** la comilla de cierre («…».). Cartas y documentos: bloque `> `; firma `-->*Arsène Lupin*`. Versos: líneas que empiezan por `| `.
  Separador `***`. Puntos suspensivos «…». Cursiva solo para títulos, extranjerismos y énfasis del original.
- Notas del autor: las llamadas [1]-[7] del original se resuelven como nota al pie, `palabra^[texto. (*N. del A.*)]`, en la misma línea y sin corchetes dentro; texto de las notas en `fuente/00_liminar_y_notas.txt`.
  Notas de la casa, mínimas, «(*N. del T.*)».

## Personajes y nombres (en francés, sin hispanizar)
- **Raoul d’Andrésy** (veinte años; el nombre de Arsène Lupin lo calla y se avergüenza de él al principio); **Clarisse d’Étigues**; el barón **Godefroy d’Étigues**; su primo **de Bennetot**; **Beaumagnan**; el príncipe d’Arcole;
  **Joséphine Balsamo**, condesa de Cagliostro (Josine; «la Cagliostro» cuando el original dice «la Cagliostro»); **Léonard**; **Brigitte Rousselin**; Dominique; la señora de Belmonte; la Pellegrini. Cagliostro, Joséphine de Beauharnais, María Antonieta (reina de Francia: forma española, como personaje histórico).
- Étretat, Bénouville, la Haie d’Étigues, Caux (el país de Caux), Jumièges, Fécamp, Saint-Wandrille, Le Mesnil-sous-Jumièges, Lillebonne, Gueures, Doudeville, Mantes: topónimos en francés; el Sena, Normandía, Ruan, París, en español.

## Trato
- Raoul y Clarisse: usted o tú **según el original** (ojo: cambia de una escena a otra). Raoul y Joséphine Balsamo: ídem. Los conjurados entre sí, de usted. Beaumagnan a Joséphine, según el original.

## Términos
- la bande → la banda; les associés / les conjurés → los asociados / los conjurados; le chandelier à sept branches → **el candelabro de siete brazos**; une des sept branches → **uno de los siete brazos**; anneau → anillo; coffret → cofrecillo;
  la borne → **el mojón**; la roche → la roca; le coffre-fort → **la caja fuerte**; les Congrégations → las Congregaciones; le trésor des moines → el tesoro de los monjes; *Ad lapidem currebat olim regina* → en latín, en cursiva;
  la péniche → **la gabarra**; la barque → la barca; la falaise → el acantilado; l’escalier du curé → la escalera del Cura; le phare → el faro; berline → la berlina.
- «l’infernale créature» → **«la criatura infernal»**; «ma chérie» → «amor mío», «querida»; «mordious», «crebleu» y juramentos: vivos, no literales.

## Títulos y ficheros (`## …` como encabezado de cada fichero)
00b liminar: va al principio de `01_cap01.md`, tras el título, en cursiva y separado por `***`.
01 `01_cap01.md` I. ARSÈNE LUPIN TIENE VEINTE AÑOS · 02 II. JOSÉPHINE BALSAMO, NACIDA EN 1788 · 03 III. UN TRIBUNAL DE INQUISICIÓN · 04 IV. LA BARCA QUE SE HUNDE · 05 V. UNO DE LOS SIETE BRAZOS ·
06 VI. POLICÍAS Y GENDARMES · 07 VII. LAS DELICIAS DE CAPUA · 08 VIII. DOS VOLUNTADES · 09 IX. LA ROCA TARPEYA · 10 X. LA MANO MUTILADA · 11 XI. EL VIEJO FARO · 12 XII. DEMENCIA Y GENIO ·
13 XIII. LA CAJA FUERTE DE LOS MONJES · 14 XIV. «LA CRIATURA INFERNAL» · 15 `15_epilogo.md` EPÍLOGO

## Reparto
Tramo A: caps. I-IV · Tramo B: V-VII · Tramo C: VIII-X · Tramo D: XI-XIV y epílogo. Notas en `notas_traduccion/tramo_<letra>.md`.

## Fijado por el tramo A (tras el cap. I)
- **Raoul y Clarisse**: el original salta de *vous* a *tu* en la misma escena y se respeta réplica a réplica (en la noche y en los arrebatos, tú; en la charla, usted). *Mon chéri* (Clarisse) → **«mi amor»**; *ma chère bien-aimée* → «amor mío»; *ma bien-aimée* → «amada mía»; *mon Raoul* → «Raoul mío».
- **El barón y su primo Oscar de Bennetot se tutean**. Los conjurados, de usted a Beaumagnan y al grupo.
- «la créature infernale» → «la criatura infernal»; *Morte la bête, mort le venin* → **«Muerto el perro, se acabó la rabia»**.
- le château → **el castillo**; le domaine → la finca; le verger → **el huerto** (de frutales); boudoir → gabinete; le coupé → **el cupé**; bureau à cylindre → escritorio de persiana; hobereau → hidalgo rural / hidalgüelo; les fermiers → los arrendatarios; le personnel → la servidumbre; guillemots → araos; galet (el de la barca) → **el canto**; la porte d’Aval → la puerta de Aval; l’Aiguille → la Aguja; le Havre → El Havre; Quatre-Chemins, sin traducir.
- Conjurados: el marqués de Rolleville, Mathieu de la Vaupalière (el barón: «La Vaupalière»), d’Auppegard, d’Ormont, Roux d’Estiers, el conde de Brie (ausente). «d’» en minúscula salvo a comienzo de frase; el barón d’Étigues, el príncipe d’Arcole (con «d’»).
- Pensamientos («se dit Raoul», «pensa-t-il»), aunque el original ponga raya: entre « ».

## Fijado por el tramo A (al acabar el cap. IV)
- **Joséphine Balsamo**: usted a todos y usted con Beaumagnan; él la trata de usted y pasa al **tú** solo en los accesos de rabia (como el original). **Raoul y Joséphine: usted** en I-IV.
- **El barón y los nobles vecinos** (d’Ormont, Rolleville, Roux d’Estiers) se tutean en privado: plural, **vosotros**. En la sesión solemne y con Beaumagnan, **ustedes**.
- **Los cuatro enigmas** (texto fijo): *In robore fortuna* · La losa de los reyes de Bohemia · La fortuna de los reyes de Francia · El candelabro de siete brazos.
- El signo de la miniatura: *signe noir* → **«la marca negra»**; *grain de beauté* → **«un lunar»**, en el pecho, a la derecha.
- La dedicatoria de la foto (cap. IV): **«Que mi salvador reciba mi gratitud, pero que no intente volver a verme»**. El cap. VI la cita con otras palabras («Ne cherchez pas à me revoir»): traducir allí lo que dice, «No intente volver a verme».
- la grange → **el granero** (con «el desván» para *grenier*); la civière / le brancard → **las parihuelas**; le galet → el canto; l’anneau de fer → **la anilla** de hierro (no «anillo»); godailler → «cinglar»; la falaise → el acantilado; l’aiguille de Belval → la aguja de Belval; maison de fous → casa de locos; cachets → sellos; le carnet (de Saint-Hébert) → el cuaderno; réquisitoire → alegato; ensorceleuse → hechicera; sorcière → bruja.
- Víctimas: Denis Saint-Hébert y Georges d’Isneauval. «La Joconde» → la *Gioconda*; Léonard de Vinci → Leonardo da Vinci (no confundir con Léonard, el cómplice); emperatriz Eugenia, Napoleón I y III, Luis XVI, zar Alejandro I, en español; Joseph Balsamo, Alexandre Dumas, Joséphine de Beauharnais, en francés.
- **Corrección del glosario**: el título del cap. II lleva puntos suspensivos en el original: «JOSÉPHINE BALSAMO, NACIDA EN 1788…».

## Fijado por el tramo D (XIII, XIV y epílogo; antes de traducir)
- **Barcos, en francés y cursiva**: la *Nonchalante* (femenino, la gabarra), el *Ver-Luisant* (masculino). «les frères Corbut» → los hermanos Corbut; «la patronne» (Léonard, Dominique) → **la patrona**; «les associés / complices» → cómplices.
- El viejo faro: *le clos* → **el cercado**; *la barrière* → **la cancela**; la berline → la berlina. *Le coffre-fort des moines* → la caja fuerte de los monjes; *la pierre de la Reine* → la piedra de la Reina; la borne → el mojón.
- Agnès Sorel, sin traducir; *la Dame de Beauté* → la Dama de la Belleza. *La Grande Ourse* → la Osa Mayor; Alcor. Abadía y *manoir* de Jumièges / Le Mesnil → la abadía, **la casa solariega**. Le Mesnil-sous-Jumièges: «en Le Mesnil», «al Mesnil» NO → «a Le Mesnil».
- *Le sieur X* → «el tal X» / «un tal X». La marca negra del pecho: igual que en el tramo A.
- *La Vierge de Bernardino Luini* → la Virgen de Bernardino Luini. *Ma bonne Joséphine* (Raoul, guasón) → «mi buena Joséphine».
- Léonard y la Cagliostro **se tutean**; Dominique la trata de usted y ella lo tutea a él.

## Fijado por el traductor de X-XII (al empezar)
- **Raoul y Joséphine: tú** en X, XI y XII (como en VII-IX). **Raoul y Clarisse: usted** en XII y en la carta del XI. **Joséphine a Clarisse: usted**, con paso al **tú** cuando se enfurece. **Beaumagnan y Joséphine, en XI: tú** los dos; ella vuelve al usted al final del capítulo. Beaumagnan a Raoul, en XI: tú. Léonard y Joséphine: ella de tú.
- la Nonchalante → **la *Nonchalante*** (nombre en francés y cursiva, artículo en redonda). coffret → cofrecillo; *en bois des Îles* → **de madera de las Islas**; bague → **sortija**, anneau → anillo; le mot de l’énigme → **la palabra clave del enigma**; la borne → el mojón (de granito); les pierres précieuses → las piedras preciosas.
- la grotte (des Corbut) → **la gruta**; le père Corbut → el tío Corbut; la veuve / la mère Rousselin → la viuda Rousselin / la tía Rousselin; four à chaux → **horno de cal**; le vieux phare → **el viejo faro**; les persiennes → las contraventanas; casse-tête (de Joséphine) → **la cachiporra**; stylet → estilete; camion (1870) → carro, camionneur → carretero.
- *Ad lapidem currebat olim regina* → glosa: **«Hacia la piedra corría antaño la reina»**. *Alcor* («prueba»), estrella de la **Osa Mayor**. le manoir d’Agnès Sorel → **la casa solariega de Agnès Sorel**; el rey Carlos VII; Le Mesnil-sous-Jumièges.
- «Pas un cheveu de votre tête» / «un seul de ses cheveux» → **«un solo cabello»** (promesa de Raoul, se repite).

## Fijado por el tramo B2 (caps. VII-IX)
- **Raoul y Joséphine: tú** en VII, VIII y IX (son amantes desde el final del VI). Excepción única: en la subasta (VII) ella dice «vous» delante de extraños → usted.
- La gabarra: **la *Nonchalante*** (nombre en cursiva, artículo en redonda); los Delâtre, el matrimonio de barqueros; la trappe → la trampilla; «les délices de Capoue» → las delicias de Capua.
- Brigitte Rousselin, **la vedette** de la revista («la commère»); su madre, **la viuda Rousselin**; Valentine, la doncella; le bandeau de pierreries → **la diadema de piedras**; cabochon → cabujón; les bagues / les sept anneaux → las sortijas / **los siete anillos**.
- le coffret en bois des Îles → el cofrecillo **de madera de las Islas** (como en X-XII); la borne de granit → **el mojón de granito**; les (dix mille) pierres précieuses → las (diez mil) piedras preciosas; tirelire → hucha; le mot de la formule → la palabra de la fórmula; le mot de l’énigme → la palabra clave del enigma (como en X-XII).
- **le milliard → «los mil millones»**; «le Milliard des Congrégations» (nota [4]) → «los mil millones de las Congregaciones».
- le chevalier des Aubes → **el caballero des Aubes**; el cardenal de Bonnechose; **el hermano Nicolas**; Jaubert, el criado; la Compagnie / Société de Jésus → la Compañía de Jesús.
- Abadías: Fécamp, Saint-Wandrille, Jumièges, Valmont, Gruchet-le-Valasse, Montivilliers, Saint-Georges-de-Boscherville. «La côte des Deux-Amants» → la cuesta de los Deux-Amants. la forêt de X → el bosque de X.
- Fórmulas de Raoul: «J’ai dit» → «He dicho»; «Je réponds de tout» → «Respondo de todo».
