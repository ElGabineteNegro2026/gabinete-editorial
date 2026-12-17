# Láminas de *Carmilla*: colocación

Una lámina por capítulo como máximo. Cada línea `@lamina` va dentro del capítulo, justo después del título
(`## …`): la lámina sale en la página par, frente a la apertura del capítulo.

| Lámina | Capítulo | Escena | Línea |
|---|---|---|---|
| 01 | **IV. Sus hábitos. Un paseo** | Carmilla y Laura sentadas bajo los árboles cuando pasa el entierro de la hija del guardabosques | `@lamina laminas/01_fitzgerald_el-entierro.jpg \| M. Fitzgerald, Carmilla y Laura ven pasar el entierro, grabado de C. M. Jenkin, *The Dark Blue*, 1872.` |
| 02 | **VI. Una agonía extraña** | Laura, despierta, ve una figura de mujer de pie al pie de la cama | `@lamina laminas/02_friston_laura-en-la-cama.jpg \| D. H. Friston, una figura al pie de la cama, grabado de C. M. Jenkin, *The Dark Blue*, 1872.` |
| 03 | **XIV. El encuentro** | El general sale del vestidor, espada en mano, cuando Millarca se inclina sobre Bertha | `@lamina laminas/03_friston_el-general-y-millarca.jpg \| D. H. Friston, el general sorprende a Millarca junto al lecho de Bertha, grabado de C. M. Jenkin, *The Dark Blue*, 1872.` |

Notas:
- **02**: en *The Dark Blue* la lámina se publicó en el número de febrero (cap. VII-X), junto al sueño de la sangre del
  cap. VII, pero la imagen corresponde a la visión del cap. VI («una figura de mujer de pie a los pies de la cama, un
  poco a la derecha»), y así la rotula Bleiler. Alternativa, si se prefiere la colocación original: cap. VII, *Descenso*.
- **03** es **apaisada** (1,46:1). En página par sin rotar, a todo el ancho de la caja (≈ 11,2 cm), sale a ≈ 360 ppp y
  queda con aire arriba y abajo. Si la plantilla la rota para llenar la página, baja a ≈ 240 ppp: mejor sin rotar.
- En el `.md` del texto la barra va sin escapar: `@lamina ruta | pie` (aquí aparece como `\|` solo por la tabla).
