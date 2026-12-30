# Research and Technical Foundations — 30 December 2026

This document separates stable concepts from version-sensitive implementation. Do not treat a date or version number in an old note as proof that a feature exists in the current installation. Recheck official release notes and API docs before a production upgrade.

## Three.js renderer architecture
The official Three.js WebGPU manual describes `WebGPURenderer` as the modern renderer, with a WebGL 2 backend fallback when WebGPU is unavailable. It also describes TSL and node-based materials as the shader path for the WebGPU renderer. Migration caveats include unsupported direct reuse of legacy `ShaderMaterial`, `RawShaderMaterial`, `onBeforeCompile()` modifications and `EffectComposer` passes. The same manual describes WebGLRenderer as maintained for WebGL 2-only applications and says larger new features are focused on WebGPURenderer. These distinctions justify separate backend tests rather than assuming source compatibility.

Primary source: https://threejs.org/manual/pages/webgpurenderer.html

## Blender Cycles sampling
Cycles uses path tracing. More samples generally reduce Monte Carlo noise but cost render time. The Blender 5.0 manual describes adaptive sampling as stopping work on pixels that have met the noise threshold. Sample count is therefore not a universal quality setting: choose it from representative crops, noise threshold, denoiser behaviour, scene complexity and render budget. Always inspect fine detail and temporal sequences for denoising artefacts.

Primary source: https://docs.blender.org/manual/en/5.0/render/cycles/render_settings/sampling.html

## Runtime asset interchange
The Khronos glTF 2.0 specification positions glTF as an API-neutral runtime asset delivery format, designed for compact transfer and efficient processing. It is complementary to authoring formats and does not preserve every authoring feature. Use GLB/glTF for runtime assets, not as a universal substitute for USD/Alembic production interchange.

Primary source: https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html

### KTX2 and Basis Universal
The Khronos `KHR_texture_basisu` extension permits KTX2 images with Basis Universal supercompression and describes runtime transcoding to platform-supported GPU texture formats. It supports more efficient asset transmission and reduced GPU memory footprint, but quality/size trade-offs must be evaluated per texture role. Test normal, roughness, metallic and mask maps, not only base colour.

Primary source: https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_texture_basisu

## Spatial audio
The W3C Web Audio API defines `PannerNode` spatialisation relative to an `AudioListener`, with a 3D coordinate model. HRTF panning uses head-related transfer functions and can provide more perceptually spatialised cues than equal-power panning, at greater computational cost. Browser/device HRTF datasets vary; a generic PannerNode is not personalised head tracking or a guarantee of externalisation.

Primary source: https://www.w3.org/TR/webaudio/

## Scientific structure data
RCSB describes PDBx/mmCIF as the modern extensible representation for macromolecular structure data. The legacy PDB format is no longer extended to support new content and has representational limitations. Preserve identifiers and metadata, including chain/entity, model, experimental method and unresolved regions. Never invent atomic detail or a mechanism to fill gaps.

Primary source: https://pdb101.rcsb.org/learn/guide-to-understanding-pdb-data/beginner%E2%80%99s-guide-to-pdbx-mmcif

## Research workflow for future additions
For every new technology claim, record: primary source, publication/release date, exact version, tested environment, scope, known limitations, licence/terms and the date rechecked. Label statements as normative requirement, official guidance, peer-reviewed evidence or engineering recommendation. Remove claims that cannot be traced to a source.
