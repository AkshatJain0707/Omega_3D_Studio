# Materials and shading

Stack: base -> macro colour breakup -> roughness breakup -> form normal -> micro normal -> wear -> dirt -> dust -> wetness.
- **Gems:** flat-shaded facets, real IOR (diamond 2.42), closed mesh, high transmission bounces, high-contrast transmission env, tiny glint lights, Cycles dispersion (Blender 5.3+).
- **Glass:** real thickness (never single plane) + faint roughness smudges.
- **Liquids:** IOR, thickness absorption, meniscus where liquid meets wall.
- **Wet:** darker base, lower roughness, clearcoat, droplets on top, dry patches for contrast.
- **Skin:** SSS, pore normal, oily vs dry roughness zones.
- **Hair/fur:** strand curves (Blender) or instanced cards (web) with clumping/strays.
- **Fabric:** sheen, weave normal, loose silhouette fibres. **Foliage:** backlit translucency + per-leaf colour jitter.


## Material calibration checklist
- Define the physical material and reference context.
- Set base colour, metalness, roughness, IOR/transmission and thickness with a coherent model.
- Verify the shader under a neutral studio environment and the final scene lighting.
- Check grazing angles, highlight shape, shadow response and reflections.
- Add layered imperfections at the correct spatial frequency.
- Inspect both raw render and final display transform.

### Common material classes
**Painted metal:** dielectric paint layer over metal substrate; edge chips reveal substrate selectively. **Brushed metal:** anisotropic highlight direction follows machining. **Glass:** closed thickness, IOR and absorption; surface dirt is subtle. **Liquid:** thickness-dependent absorption and correct interface geometry. **Stone:** broad value/roughness variation, fracture scale and contact dirt. **Skin:** multi-scale roughness, subsurface transport and anatomically plausible specular zones. **Textile:** weave scale tied to fabric dimensions, directional sheen and seam construction.

Do not copy numerical shader values between renderers without checking their units and parameterisation.
