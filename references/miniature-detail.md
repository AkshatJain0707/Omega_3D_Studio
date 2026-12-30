# Miniature and micro detail

## Detail pyramid (D1-D5 for hero)
- D1 (>25%): overall body/silhouette (mesh)
- D2 (5-25%): claws, buttons, panels (separate bevelled meshes)
- D3 (1-5%): screws, milgrain, stitches, rivets (instancing)
- D4 (<1%): scratches, pores, tool marks (normal/bump, roughness maps)
- D5 (specks): dust, fingerprints, fibres, droplets, lint (scatter, decals, roughness masks)

Density follows attention (dense at focal point, quieter elsewhere).

## Imperfections & scatter
- Edge wear (curvature/pointiness), cavity dirt (AO), upward dust (N.z x noise), scratches (roughness mostly), fingerprints (roughness-only decal), jitter repeated parts 2-8%.
- Power-law scatter: `size = min + range * random^4`, cluster with noise, place on surface & sink slightly, never intersect hero.
- Acceptance test: 100% crops in 3 places must show >=2 detail levels below main form, no flat untextured patch, no polygon edges.


## Screen-space budget
Detail must survive the final output resolution and intended viewing size. Estimate projected pixel coverage before modelling. If a scratch, pore or fibre projects below a pixel, represent its aggregate effect in roughness/normal/coverage or omit it. Do not add microdetail that produces moiré or temporal shimmer.

## Geometry versus shading decision
Use geometry when the feature changes silhouette, casts a meaningful shadow, refracts light or must be inspected close-up. Use normal/displacement/roughness maps when the feature is below silhouette scale and can be represented without aliasing. Use decals for localised wear and instancing for repeated parts.

## Scatter controls
Use seeded distributions, surface normals, exclusion masks, slope masks, density fields and collision/overlap checks. Avoid uniform random placement. Validate at final camera distance and motion; particles that look convincing in a still may flicker when moving.
