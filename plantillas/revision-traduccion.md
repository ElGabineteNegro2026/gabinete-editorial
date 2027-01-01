# Revisión de la traducción (control de calidad)

Fase obligatoria de toda traducción de la casa (decisión del responsable, 4-12-2026), en cualquier lengua de partida:
francés, inglés, alemán, latín u otras. Se hace **después de traducir y antes de maquetar**. Un libro traducido no
pasa a «maquetado» sin el informe de revisión en `proyectos/<slug>/revision-traduccion.md`.
También hay una skill «revision-traduccion» que sigue este mismo método.

## 1. Tres pasadas, separadas

1. **Traducción** con cotejo estructural: el mismo número de párrafos por capítulo que el original.
2. **Pasada de estilo**, solo en español y sin mirar el original. Sirve para «desfrancesar», «desinglesar», etc.: aplica
   la lista de calcos de la lengua (abajo) a cada capítulo.
3. **Cotejo de control** frase a frase con el original, por muestreo:
   - el capítulo I, que es el que se ve en la vista previa de Amazon;
   - el capítulo más difícil: descripción, ironía, diálogo de época, jerga o verso;
   - además, **un capítulo de cada diez**.
   - En antologías: un relato completo por cada lengua de partida y, además, uno de cada cinco relatos.

**Umbral**: si un capítulo del muestreo tiene **más de 10 incidencias** (o una sola omisión o contrasentido grave),
se repite la pasada 2 en todo el libro y se vuelve a muestrear.

## 2. Original y glosario

- Guarda la **edición exacta** del original: URL con `oldid` de Wikisource, número de Gutenberg, ark de Gallica…
  Anótala en `estado.md`, aunque `fuente/` no se suba al repositorio.
- Mantén un **glosario** en `proyectos/<slug>/glosario.md`: nombres (los de pila, en la lengua original), términos
  inventados, topónimos, tratamientos (tú, usted, vosotros) y cursivas.

## 3. Categorías de incidencia

- **Contrasentido**: dice otra cosa que el original.
- **Ambigüedad o frase ininteligible**.
- **Omisión o añadido**.
- **Calco**: sintaxis o giros literales, falsos amigos.
- **Registro**: anacronismos, coloquialismos o arcaísmos fuera de lugar. Español peninsular.
- **Ritmo**: redundancias y repeticiones («llegar… llegar»), frases sobrecargadas.
- **Coherencia**: frente al glosario.
- **Normas de la casa**: ortotipografía de CLAUDE.md.

## 4. Calcos típicos por lengua

Son orientativos: amplía la lista con lo que aparezca.

- **Francés**
  - Giros: *faire justice de*, *n'est-ce pas* («¿verdad?» como coletilla), *voici/voilà* («he aquí» en exceso),
    *or* («Ahora bien»), *en tiers*, *une quinzaine*, *prendre pension*, *renouvelé des Grecs*, *être en droit de*,
    *dans toute sa gloire*.
  - Falsos amigos: *cligner*, *sujet*, *coucher*, *assister à*, *éventuellement*, *actuellement*, *sensible*, *misère*.
  - Sintaxis: dislocación con coma; «fue… que/donde»; posesivos y gerundios.
- **Inglés**
  - Sintaxis: pasiva («fue encontrado por»); posesivos con el cuerpo y las prendas («levantó su mano»); gerundio de
    posterioridad; *-mente* encadenados; mayúsculas en meses, días y gentilicios.
  - Giros: *make sense*, *in order to*, *could not help*, *it was not until*, *the fact that*; verbos frasales al pie
    de la letra.
  - Falsos amigos: *eventually*, *actually*, *sensible*, *realize*, *library*, *assist*, *attend*, *pretend*,
    *ignore*, *casualty*, *embarrassed*, *disgust*.
  - Diálogo: comillas inglesas en lugar de raya; «dijo él» repetido.
  - Época: no modernizar las fórmulas victorianas.
- **Alemán**: subordinadas sin reordenar; compuestos traducidos como «de… de… de»; partículas modales; *Sie*/*du*;
  falsos amigos (*also*, *bekommen*, *eventuell*, *aktuell*).
- **Latín y lenguas antiguas**: traducir del original y no de una versión intermedia; hipérbatos y ablativos
  absolutos calcados; nombres en su forma española tradicional.

Para estimar el alcance en todo el libro, cuenta las marcas con `grep -o -i` en `texto/*.md`.

## 5. Informe: `proyectos/<slug>/revision-traduccion.md`

1. **Veredicto**: fiel o no, publicable o no, y el problema dominante. Nota de fidelidad y de naturalidad (sobre 10).
2. **Capítulos cotejados** y edición del original.
3. **Incidencias**, en tablas *Original | Traducción | Corrección*, por categoría. En el informe se citan solo frases
   breves.
4. **Lo que está bien resuelto**.
5. **Recuento de marcas** en todo el libro.
6. **Estado**: incidencias corregidas en `texto/` (sí/no) y si se superó el umbral.

Las correcciones se aplican en el propio texto antes de maquetar: es trabajo en curso de la casa. Si el libro **ya
está publicado**, no se toca el texto: corregirlo implica maquetar de nuevo y volver a subirlo a KDP, y eso es una
CONSULTA al responsable.

En el informe semanal, indica para cada traducción la fase de revisión en que está y su veredicto.
