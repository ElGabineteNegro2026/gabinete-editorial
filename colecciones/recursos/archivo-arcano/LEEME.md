# Plantilla maestra de cubierta de Archivo Arcano (propuesta EJ-29, 9-12-2026)

Recursos fijos de la colección, tomados de la cubierta de *El libro de los cultos prohibidos* (diseño de la casa):
- `marco_portada.png` y `marco_contracubierta.png`: marco ornamental completo (arcos, enjutas, medallones), 402 × 655 pt.
- `arco_xl.npy`, `arco_xr.npy`: contorno interior del arco (para encajar el grabado sin tapar el marco).
- `lomo_simbolos.png`, `lomo_adorno.png`: adornos del lomo, sin filetes (los filetes se dibujan en vectorial).

Script: `scripts/cubierta_archivo_arcano.py proyectos/<slug>` (sección `[cubierta_maestra]` de `libro.toml`).
Sistema: marco y paleta (sepia y oro apagado) fijos; autores arriba en versales; título grande en crema; subtítulo en rojo;
grabado de dominio público teñido en oro dentro del arco; «ARCHIVO ARCANO · N» al pie; lomo igual en todos los tomos.

## Propuesta B, estilo Drácula (9-12-2026)
- `marco_dracula_ia.png`: marco dorado de filigrana generado con la API de OpenAI (gpt-image-2, 1 imagen; prompt en `PROMPTS.md`).
  `scripts/cubierta_archivo_arcano_dracula.py` lo recompone por tramos para cada tamaño (esquinas y florones sin deformar).
- Fondo de bucarán; autores en oro (Cinzel), título en marfil con desgaste suave, subtítulo en rojo, separadores dorados;
  ilustración generada con OpenAI a todo el ancho bajo el título; contracubierta con el mismo marco y un eco de la ilustración.
- 9-12-2026 (2.ª versión, indicaciones del responsable): marco más sobrio en **bronce envejecido** (`marco_bronce_ia.png`, OpenAI,
  1 imagen): doble filete, esquinas pequeñas con hoja y un florón arriba y abajo. Fondo de **imitación de piel negra**
  (`piel()` en `scripts/cubierta_archivo_arcano.py`) en lugar de bucarán. Textos y filetes en bronce dorado (#B48D5C).
