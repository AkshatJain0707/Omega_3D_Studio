# Research Source Register

**Research policy:** Prefer normative specifications, official project documentation, primary datasets and peer-reviewed papers. A release note is authoritative for release facts; a tutorial is not a normative API contract. Record the date checked and re-check before production. This register captures sources consulted for this package; it does not imply every optional feature was executed.

| Topic | Primary source | What it supports | Limit |
|---|---|---|---|
| Three.js WebGPU renderer | https://threejs.org/manual/pages/webgpurenderer.html | WebGPU renderer design, WebGL2 fallback, TSL/node materials, migration caveats and experimental status | Version-sensitive; check exact installed release |
| Three.js WebGL renderer | https://threejs.org/docs/pages/WebGLRenderer.html | WebGL2 renderer API and capabilities | Not a performance guarantee |
| Blender Cycles sampling | https://docs.blender.org/manual/en/5.0/render/cycles/render_settings/sampling.html | Path sampling and adaptive sampling concepts | Manual version may not match installed Blender |
| glTF 2.0 | https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html | Runtime asset delivery goals, scene representation and format scope | Extensions require separate compatibility checks |
| KHR_texture_basisu | https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_texture_basisu | KTX2/Basis Universal integration and fallback pattern | Check extension support in target viewer |
| Web Audio API | https://www.w3.org/TR/webaudio/ | PannerNode, listener and spatialisation model | Browser implementations and HRTF datasets vary |
| RCSB PDBx/mmCIF guide | https://pdb101.rcsb.org/learn/guide-to-understanding-pdb-data/beginner%E2%80%99s-guide-to-pdbx-mmcif | Modern PDBx/mmCIF structure and metadata model | Entry-specific experimental caveats remain |
| RCSB APIs | https://www.rcsb.org/docs/programmatic-access/web-apis-overview | Data API structure and identifiers | API schemas can evolve |

## Evidence labels
- **Normative:** specification requirements.
- **Official guidance:** project documentation/manuals.
- **Research evidence:** peer-reviewed paper or primary dataset.
- **Engineering recommendation:** practical default to be tested locally.
- **Unverified:** not safe to present as fact; remove or clearly caveat.

## Claims intentionally not hard-pinned
Do not hardcode a global WebGPU market-share percentage, exact release dates for future versions, unverified Three.js feature additions/removals, Blender point-cloud/3DGS capabilities, IAMF version/licensing details, AI model licence terms, or commercial pricing into the skill. Verify those against dated primary sources at project start.
