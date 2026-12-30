# Blender Backend

- Use for Cycles path tracing, dispersion, caustics, rigs, cloth, fluid, hair, volumetrics, and static backplates.
- Pinned: **5.3.1** (native 3DGS + dispersion) / **5.2 LTS** (XPBD cloth/hair, long projects).
- Run: `blender -b -P templates/blender_scene.py -- project.json out_dir`
- Set `seed`, `fps`, frame range, `AgX` (`AgX - Medium High Contrast`). Layered actions removed `action.fcurves`; use `object.keyframe_insert`.
- Preview 32-64 samples, final 128-512 + adaptive sampling + denoise + 180 deg motion blur (`shutter=0.5`). Render PNG/EXR sequences, never straight to video. Test 1 frame/shot + 2 s flicker test first.
- Security: read model-written Python before running; use a sandbox or throwaway profile.


## Blender production protocol
1. Record `blender --version`, build hash, OS, GPU backend and enabled add-ons.
2. Start from a clean file or controlled startup file. Set scene units, frame rate, resolution percentage, frame range, colour management, world, camera and render engine explicitly.
3. Set Cycles device, samples, adaptive noise threshold, denoiser, light paths, clamp settings and seed. Settings depend on scene; do not prescribe one sample count as universally correct.
4. Render one representative frame per shot, then a short 2–3 second motion segment. Inspect noise, fireflies, denoising loss, displacement, caustics, hair, motion blur and memory before full render.
5. Render image sequences (PNG for delivery, OpenEXR for high-dynamic-range compositing). Resume only when output naming and frame ranges are unambiguous.
6. Use `bpy` data APIs and test scripts against the exact Blender version. Avoid assuming internal animation/action APIs are stable across releases.
7. Mux audio/video after rendering; verify sync and metadata with ffprobe.

### Cycles sampling and denoising
Cycles traces paths; more samples generally reduce Monte Carlo noise but increase render time. Adaptive sampling can stop sampling pixels once a noise threshold is met. Denoising is a trade-off: compare denoised and raw crops around fine hair, text, thin geometry, caustics and texture. Record the denoiser and settings. Do not use sample count alone as quality evidence.

### Simulation determinism
Bake cloth, fluid, particles and rigid-body simulations for repeatable rendering. Record cache paths, frame ranges, solver settings and cache hashes. Ensure the render farm has the cache and all dependencies. Re-simulate after topology, scale, collision or solver changes.

### Colour management
Use a single declared view transform/look/exposure pipeline. Keep texture inputs tagged correctly (colour textures generally display-referred; normal, roughness, metallic and displacement data are non-colour). Avoid applying display transforms twice in compositing or hybrid backplates.
