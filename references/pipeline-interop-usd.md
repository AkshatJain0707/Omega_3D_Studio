# Real Data, 3DGS & Pipeline Interop
Terrain DEM: Copernicus 30 m / SRTM -> north-up 16-bit PNG -> kailash_landscape.py. Add micro detail strictly below DEM resolution.
Scientific: RCSB PDB / mmCIF / Cryo-EM; cite accession ID, label scale vs exaggerations.
3DGS Blender 5.3 gotchas: (1) import-only natively; (2) never Apply Transform on splat PointCloud; (3) watch sRGB vs Linear shift; (4) baked light / random normals -> swap to Diffuse+Translucent BSDF + shadow proxy for relighting.
Web glTF: Meshopt geometry + KTX2 (ETC1S colour/rough, UASTC normal), KHR_materials_dispersion/transmission/clearcoat/sheen/anisotropy/iridescence. Interchange: OpenUSD (.usd/.usdz) & Alembic (.abc).


## Interchange decisions
- **glTF/GLB:** runtime delivery of scenes, meshes, materials, cameras, skins and animation; not a full authoring interchange format.
- **OpenUSD:** scene composition, layering, variants, references and production interchange; define units, up-axis, resolver context and asset dependencies.
- **Alembic:** baked geometry/transform caches; not a substitute for editable rigs or material interchange.
- **USDZ:** packaging profile with ecosystem-specific constraints; validate on the actual target consumer.

## Texture compression
KTX2 with Basis Universal supercompression can reduce transfer and GPU memory cost when supported by the target pipeline. ETC1S is generally more aggressively compressed; UASTC generally preserves more quality at larger size. Select per texture role and inspect normal maps, masks and roughness for artefacts. Keep fallback textures when the target ecosystem requires them.

## 3D Gaussian Splatting
Treat splats as view-dependent captured appearance, not automatically relightable watertight geometry. Record capture conditions, reconstruction method, coordinate frame, colour handling and legal rights. Test transparency, depth sorting, clipping, collision, shadows, animation and export compatibility in the target renderer before committing to a hybrid pipeline.
