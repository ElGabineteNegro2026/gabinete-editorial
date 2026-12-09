# Plantilla maestra de cubierta de Archivo Arcano (propuesta EJ-29, 9-12-2026)

Recursos fijos de la colección, tomados de la cubierta de *El libro de los cultos prohibidos* (diseño de la casa):
- `marco_portada.png` y `marco_contracubierta.png`: marco ornamental completo (arcos, enjutas, medallones), 402 × 655 pt.
- `arco_xl.npy`, `arco_xr.npy`: contorno interior del arco (para encajar el grabado sin tapar el marco).
- `lomo_simbolos.png`, `lomo_adorno.png`: adornos del lomo, sin filetes (los filetes se dibujan en vectorial).

Script: `scripts/cubierta_archivo_arcano.py proyectos/<slug>` (sección `[cubierta_maestra]` de `libro.toml`).
Sistema: marco y paleta (sepia y oro apagado) fijos; autores arriba en versales; título grande en crema; subtítulo en rojo;
grabado de dominio público teñido en oro dentro del arco; «ARCHIVO ARCANO · N» al pie; lomo igual en todos los tomos.
