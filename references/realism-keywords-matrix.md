# Realism Keyword -> Concrete Implementation Matrix (110+ Keywords)

A keyword renders NOTHING without (1) implementation, (2) parameters, (3) visible frame check.

1. **Radiometry & Light:** inverse-square (`decay: 2`), Kelvin contrast (key `3200 K` / fill `7500 K`), motivated practicals (emissive + co-located light), negative fill (matte flag `0.02`), gobo/cookie breakup, grazing light (`10-25 deg`), chiaroscuro (`8:1-16:1`), GI bounce bleed, contact AO (`+1-3 mm` sink), separate transmission env (`LightPath -> Is Transmission Ray`).
2. **Optics & Camera:** telephoto compression (`85-200 mm`), wide drama (`18-24 mm`), plumb verticals (`shift_y`), macro shallow DoF (unit-scaled f-stop), 7-blade polygon bokeh, Petzval swirl, `180 deg` motion blur (`shutter=0.5`), edge-only lateral CA (`0.001-0.003`), red-orange halation (`>1.1`), veiling glare, rack focus, anamorphic `2x` oval bokeh.
3. **BRDF & Surface:** EON rough diffuse (`diffuseRoughness 0.5-1.0`, Three.js r187+), clearcoat dual-lobe, anisotropic brushed flow (`0.6-0.95`), thin-film iridescence (`150-900 nm`), RGB SSS (skin `1-3 mm`, wax `8-15 mm`), velvet sheen, Fresnel F0 (`0.04` dielectric), energy conservation, multi-scale normal breakup.
4. **Imperfections & Wear:** bevels (`0.5-2%`), curvature edge wear, AO cavity dirt, gravity drip streaks (Z-stretched vertical noise), upward-normal dust, roughness-only fingerprints (`+0.18-0.35`), micro-scratches, verdigris/rust patina, parting lines/weld beads, power-law scatter (`min + range * rand^4`).
5. **Organics & Portraits:** wet cornea meniscus (`IOR 1.376`, `rough 0.01`), recessed iris parallax, limbal ring + sclera veins, zoned facial roughness (T-zone `0.32`, cheeks `0.58`, lips `0.22`), vellus peach fuzz, backlit leaf translucency (`0.25-0.45`).
6. **Fabrics & Leather:** warp/weft weave normal (`150-400/m`), silhouette flyaway fuzz, topstitching & seam pucker, wet darkening (`albedo * 0.45`, `rough * 0.5`), leather Voronoi grain + crease cracks.
7. **Liquids, Glass & Gems:** Beer-Lambert absorption (`attenuationColor`), Abbe dispersion (diamond `IOR 2.42, Abbe 55`), capillary meniscus, transparent liquid shadows (`Is Shadow Ray`), 3-6 Gerstner waves, Voronoi shoreline foam web.
8. **Atmosphere:** Rayleigh/Mie sky (`sun 0.53 deg`), aerial perspective haze, Tyndall god rays (`anisotropy 0.6-0.85`), heat haze UV shimmer, dust motes in key beam.
9. **Architecture & Scale:** warped sedimentary strata, slope-based snow (`TrueNormal.z + breakup`), talus scree (`32-38 deg`), human scale anchors (stairs `17.5 cm`, door `2.1 m`, curb `15 cm`), recessed mortar + brick jitter.
10. **Motion, Film & Audio:** saccades (`1-2 f` every `0.4-2 s`), asymmetric blink (`2 f` down / `3-4 f` up), breathing (`0.2-0.3 Hz`), luminance-weighted film grain (`0.015-0.035`), gate weave (`+-0.2 px`), ITD (`0-0.65 ms`), pinna elevation notches, Doppler, RT60 (`0.25-6 s`).


## How to use this matrix responsibly
The numeric values above are starting ranges, not universal physical constants. Translate each effect to the renderer's units and inspect it at final output scale. For every selected effect, add a row to the shot/asset implementation log:
`effect | target object | renderer/API | parameter | expected cue | frame/time check | performance cost | fallback`.

### Additional implementation families
- **Geometry:** bevel width, weighted normals, subdivision level, displacement bounds, silhouette error, topology density.
- **Lighting:** source angular size, inverse-square falloff, key/fill ratio, shadow bias, bounce count, volumetric density and anisotropy.
- **Surface:** roughness frequency bands, normal strength, anisotropy direction, clearcoat weight, transmission thickness, absorption distance.
- **Temporal:** subframe evaluation, shutter interval, motion-vector validity, temporal denoise history, deterministic cache and LOD hysteresis.
- **Compositing:** scene-linear operations before display transform; grain/glow/chromatic effects after deliberate colour-space conversion; avoid double tone mapping.
- **Interactive:** frame-time budget, GPU memory, shader compilation, input latency, reduced motion and context-loss recovery.
