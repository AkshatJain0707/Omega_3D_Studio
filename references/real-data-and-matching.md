# Real data and photo matching

1. Elevation data (Copernicus DEM / SRTM): credit source, crop north-up square, 16-bit greyscale PNG.
2. `width = crop_km * 10`, `relief = height_range_m / 100`.
3. `blender -b -P scripts/kailash_landscape.py -- --dem crop.png --dem-width <w> --dem-relief <r>`
4. Photo matching: estimate viewpoint, lens, sun direction; match silhouette -> values -> colour -> texture; verify with `python scripts/compare.py photo.jpg render.png sheet.png`.


## Scientific terrain/data integrity
Retain original downloaded data and metadata. Record provider, dataset/product identifier, version, CRS, horizontal/vertical datum, resolution, no-data handling, scale factor, units, crop bounds and processing script. Reproject deliberately; never resample repeatedly. Keep a separate elevation-to-mesh scale factor and label any vertical exaggeration. Do not claim that generated microdetail is measured terrain.

## Molecular/scientific visualisation integrity
Record PDB accession or computed model identifier, chain/entity, ligand/cofactor IDs, biological assembly, experimental method/resolution where applicable, model confidence if predicted, and retrieval date. Use PDBx/mmCIF for modern entries when legacy PDB limitations matter. Preserve atom/residue identifiers and distinguish missing/unresolved residues from absent biological sequence. Any inferred mechanism must be labelled as a hypothesis, not a directly observed trajectory.
