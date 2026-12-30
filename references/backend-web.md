# Web Backend

- **Interactive web:** `WebGPURenderer` + TSL (`three@0.187.0`, WebGL 2 fallback). Scaffold: `templates/webgpu_scene.html`.
- **Headless MP4 capture / legacy EffectComposer:** `WebGLRenderer` (`preserveDrawingBuffer: true`). Template: `templates/web_scene.html`. Never mix the two post stacks.
- **Contract:** `window.ready` (boolean/Promise), `window.DURATION`, `window.renderAt(t)`. Capture frame-by-frame via `node scripts/render_web.mjs <scene.html> <project.json> <out_dir>`.
- **WebGPU post order:** scene MRT pass -> AO -> SSR -> TRAA -> DOF/motion blur -> bloom -> tone map -> grain/vignette. Halve any effect the viewer can name.
- **Budgets (start):** ~100 draw calls mobile, 150-300 desktop, DPR <= 2, Meshopt + KTX2 GLBs, `InstancedMesh`/`BatchedMesh`, dispose on teardown.
- **Out of scope:** path tracing, fluid/cloth solvers, dispersive caustics -> use Blender or hybrid.


## Browser capture architecture
The offline capture contract is: `window.PROJECT`, `window.DURATION`, `window.ready` (boolean or Promise), and `window.renderAt(seconds)`. `renderAt(t)` must set every animated property from absolute time `t`; it must not integrate elapsed wall-clock time. The capture runner waits for `ready`, calls `renderAt(i/fps)`, waits for GPU completion where supported, and saves the frame. Do not run a separate `setAnimationLoop` during deterministic capture.

### Security and path handling
Serve only files under an explicit project root. Resolve and normalize request paths, reject traversal and symlink escapes, disable directory listing, bind to loopback, and shut down the server/browser in `finally` blocks. Do not expose a dev server to a public network. Restrict allowed MIME types and log failed requests.

### Rendering correctness
- Use one pinned Three.js package version for core and addons; do not mix CDN versions.
- `WebGPURenderer` supports a WebGL 2 fallback in current documentation, but custom `ShaderMaterial`, `RawShaderMaterial`, `onBeforeCompile` and legacy `EffectComposer` passes are not drop-in equivalents. Port to node materials/TSL and the node post stack where required.
- Keep WebGL2 capture and WebGPU interactive pipelines as separate tested paths. Never claim that a WebGPU scene has been tested just because a WebGL fallback works.
- Set output colour space, tone mapping, exposure, pixel ratio, viewport, shadow settings and texture colour spaces explicitly.
- Update camera projection and renderer size on resize. Dispose geometries, materials, textures, render targets and event listeners on teardown.

### Performance profiling
Record CPU frame time, GPU frame time where available, draw calls, triangles, texture memory, shader compile time, first-contentful render and sustained frame time. Profile representative low-, mid- and high-tier devices. Use instancing for repeated meshes, texture atlases where sensible, compressed glTF assets and LOD with hysteresis. Set budgets from measured devices rather than universal draw-call folklore.

### Browser compatibility test matrix
At minimum test Chromium desktop, Firefox desktop and Safari/WebKit where relevant; then one integrated GPU and one mobile device. Record OS, browser build, GPU, API path, fallback state, console errors and visual differences. Test context loss and resize.
