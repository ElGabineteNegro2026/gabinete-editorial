# Producción nocturna (desde el 16-12-2026)

**Decisión del responsable (16-12-2026):** las traducciones y la producción pesada se hacen **a partir de las 23:00, hora
peninsular** (22:00 UTC en invierno), para no agotar el límite de uso de la cuenta durante el día. De día, solo tareas
ligeras (ISBN, consultas, cubiertas con imágenes ya hechas, revisiones puntuales).

Orden: **por semana de envío a KDP** y, en paralelo, *El libro de los amantes muertos* (San Valentín). Cada noche se
retoma la primera tarea no terminada de esta cola. Al terminar una tarea, se marca aquí con la fecha y se actualiza el
`estado.md` del proyecto.

## Cola

| # | Tarea | Proyecto | Envío KDP | Estado |
|---|---|---|---|---|
| 1 | Traducción completa (francés, ≈ 85.000 palabras), láminas de Castaigne, prólogo, apéndice, maqueta, cubierta | *El fantasma de la Ópera* (AA VIII, solo tapa dura) | **27 dic.-2 ene.** (adelantado el 16-12) | **bloqueada** (16/17-12): sin red para descargar el original; glosario preparado |
| 1b | **Revisión y corrección de la traducción** (con licencia; ≈ 22.000 palabras) frente al original de 1894 (Gutenberg n.º 389), criterios de `proyectos/el-libro-de-los-objetos-malditos/notas_revision/criterios.md`; frontispicio de Beardsley (1894) para pasar de 79 págs.; maqueta y cubierta con la medida final. Texto solo en `gabinete-coordinacion/privado/el-gran-dios-pan/` (copiarlo a `texto/` antes de empezar) | *El gran dios Pan* (Límite Abisal I, reedición) — **en paralelo, es corta** | resubida (sin cupo) | **hecha** (16-12, de día, con autorización del responsable): revisión, maqueta 82 págs. y tapa dura 126 págs.; ver `estado.md` |
| 2 | Sumario y traducción (≈ 79.000 palabras; en, fr, de), ≈ 14 láminas, prólogo, apéndice, maqueta, cubierta | *El libro de los amantes muertos* (AA XI) — **en paralelo** | 31 ene.-6 feb. | **en curso** (16/17-12): sumario de trabajo, glosario; «Amour dure» traducido (≈ 14.500 palabras); resto sin original (red) |
| 3 | Maqueta, apéndice, `kdp.md` y cubierta (el texto está hecho) | *The Ghost Pirates* (BCC 5) | 17-23 ene. | **en curso** (16/17-12): maqueta, apéndice y `kdp.md` (adelantada por el bloqueo de la tarea 1) |
| 4 | Prólogo, apéndice, cotejo de 02, 03, 06 y 07 con Gallica, cubierta (según EJ-47) | *El ojo invisible* (CS) | 17-23 ene. | pendiente de EJ-47 |
| 5 | Traducción (francés, ≈ 60.000 palabras), prólogo, apéndice, maqueta, cubierta | *Las confidencias de Arsène Lupin* (Lupin VI) | 24-30 ene. | pendiente |
| 6 | Sumario y traducción (≈ 85.000 palabras) + documentos españoles + láminas | *El libro de las brujas* (AA IX) | 24-30 ene. | pendiente |
| 7 | Sumario y traducción (≈ 80.000 palabras) + láminas | *El libro de los pactos con el diablo* (AA X) | 31 ene.-6 feb. | pendiente |
| 8 | Siguientes, por el orden de `gabinete-coordinacion/calendario.md` (febrero-marzo) | — | — | — |

## Normas para cada noche
- Lanzar como mucho 3-4 agentes a la vez (por tramos de capítulos), con glosario común por libro en
  `proyectos/<slug>/notas_traduccion/glosario.md`.
- Commit y push a `main` al terminar cada tramo (y a la rama de la sesión).
- Si se agota el límite de uso, reanudar los agentes al restablecerse, pero solo dentro del horario nocturno
  (23:00-08:00, hora peninsular); si ya es de día, dejarlo para la noche siguiente.
- Al acabar la noche, una sola notificación al responsable con lo hecho.

## Registro
- 16-12-2026: cola creada. La producción nocturna la lanza la rutina programada del Editor Jefe en claude.ai (creada por el responsable el 16-12-2026, cada noche desde las 23:00, hora peninsular).
