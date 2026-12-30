# Material Response Laboratory

## Test matrix
For every hero material render:
1. Neutral diffuse reference.
2. Grazing-angle response.
3. Direct specular highlight.
4. Soft environment reflection.
5. Macro crop.
6. Final-scene lighting.
7. Motion test to detect texture swimming and temporal aliasing.

## Material identity checklist
- Base colour: correct hue/value, not used to fake lighting.
- Metalness: physically meaningful, not a generic shine slider.
- Roughness: spatially varied at multiple scales, with no uniform plastic response.
- Normal: correct tangent basis and intensity.
- Clearcoat/sheen/transmission/SSS: use only when the material needs that lobe.
- Thickness: meaningful for glass, liquids and subsurface effects.
- Wear: follows handling, exposure, gravity, contact and maintenance history.
- Edge treatment: bevels and micro highlights match real manufacturing scale.

## Calibration examples
Glass: model thickness, IOR, absorption and roughness; check refraction and edge highlights.
Water: model surface normal, depth absorption, reflections, refraction, meniscus and contact.
Skin: distinguish epidermal colour, subsurface scattering, pores, oil zones and fine hair.
Fabric: combine weave, anisotropic response, folds, seam construction and fibre silhouette.
Metal: design the reflected environment; use micro-scratches aligned to manufacturing/handling.
Stone: combine macro strata, grain, cavity dirt, chips, roughness and scale-consistent wear.

## Failure diagnosis
If the material reads wrong, first test lighting and scale. Then isolate shader lobes. Do not add more noise until the underlying response is correct.
