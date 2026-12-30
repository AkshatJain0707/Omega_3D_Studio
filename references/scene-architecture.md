# Scene Architecture and Asset Engineering

## Coordinate contract
Document world up-axis, forward-axis, handedness, unit scale, origin convention, camera convention and transform order. Apply the same contract across Blender, glTF, USD and web runtime. Convert once at import/export boundaries.

## Naming and hierarchy
Use stable IDs independent of display names. Suggested names: `CHR_`, `ENV_`, `PRP_`, `CAM_`, `LGT_`, `FX_`, `AUD_`, `MAT_`, `TEX_`. Group by semantic ownership and scene purpose, not arbitrary export order.

## Asset validation
For meshes: bounding box, scale, transforms, normals, topology, non-manifold edges where relevant, UV coverage, material slots, texture references, rig compatibility and polygon budget.
For textures: dimensions, format, colour space, channel packing, mipmaps, compression, alpha mode and intended sampling.
For animation: skeleton compatibility, rest pose, clip names, root-motion policy, units, frame rate and retarget assumptions.
For audio: sample rate, channel layout, peak, loudness, duration and metadata.

## Dependency graph
Record which shots depend on which assets, materials, rigs, simulations, fonts, sound cues and render passes. A change to a shared asset triggers regression review for every dependent shot.

## Geometry strategy
- Use real geometry when silhouette, shadow, close-up parallax or refraction requires it.
- Use normal/displacement detail when it affects shading but not silhouette.
- Use decals for localized wear and labels.
- Use instances for repeated elements.
- Use impostors/cards for distant or small elements only after view-dependent tests.
- Use proxies for blocking, never silently substitute them in final delivery.

## Scene performance
Measure draw calls, triangles, texture memory, shader complexity, overdraw, transparency sorting, CPU update cost, GPU frame time and peak memory. Optimize the actual bottleneck, not the most visible metric.
