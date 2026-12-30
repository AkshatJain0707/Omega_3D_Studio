# QA & Realism Gates

## Pre-build realism gates
1. **Asset audit:** Classify every object as `PROCEDURAL`, `ASSET` (faces/hands/bodies/animals/deities—never primitives), or `PRE-RENDERED` (distant landscape/foliage/clouds).
2. **Hybrid web realism:** Render static environments in Cycles; keep real-time only what moves. Match sun, exposure, horizon & tone mapping (do not double tone-map).
3. **Still before motion:** Approve 1 hero frame before animating.
4. **Evidence:** Deliver frame + reference side-by-side (when available) + 3 remaining tells + next fix.

## Hard delivery gates
- `validate_project.py` exits 0; frame count equals `round(duration * fps)`; same `t` = same frame.
- Subject inside frame unless scripted; audio synced, peak < -1 dBFS (~-14 LUFS web), mono fold-down survives.
- Every external asset has `route`, `source`, `licence`.
- Flash rate <= 3 Hz (`qa_suite.py`). Zero unexplained console/page/Blender errors.

## Critic scores (1-5 from rendered frames only)
`silhouette`, `scale`, `material truth`, `lighting`, `grounding`, `micro detail`, `composition & focus`, `motion weight`, `temporal stability`, `story clarity`, `sound`, `brief match`, `performance`. One line of frame evidence per score.


## Detailed gate protocol
### Asset gate
For each hero object, check source file existence, expected format, scale, orientation, topology, UVs, texture channels, rig compatibility, animation clips, embedded fonts and licence metadata. Reject missing or unverifiable files rather than silently using placeholders. For procedural assets, record generator version and seed.

### Image-sequence gate
Check exact expected frame count `round(duration * fps)`, sequential zero-padded names, image dimensions, colour profile, alpha policy, bit depth, corrupted files, duplicate frames, black frames and non-finite pixel values. Validate a random sample plus first/last frame and every cut boundary. A global mean-luma threshold cannot determine whether a frame is visually blank; use it only as a warning signal.

### Temporal gate
Inspect frame-difference curves and contact sheets. Look for one-frame pops, geometry intersections, object teleportation, camera jitter, flicker, texture swimming, denoiser boiling, unstable shadows, rolling-shutter-like artefacts and inconsistent motion blur. Use a fixed seed and deterministic sampling for comparisons.

### Photosensitive safety
Automated flash detection is only a screening tool. Evaluate luminance changes, saturated red transitions, large-area contrast changes and spatial extent using an applicable accessibility standard and a human review process. Do not describe a simple luma-reversal heuristic as a WCAG or broadcast compliance certification. Provide a reduced-flash edit where needed.

### Audio gate
Check channel count, sample rate, bit depth, duration, leading/trailing silence, clipping, true peak, loudness, DC offset, stereo correlation and mono fold-down. Listen on headphones and speakers. A positive correlation number alone does not prove a mix is safe or spatially convincing.

### Delivery gate
Reopen the final MP4/HTML/ZIP after writing. Verify file size, container/codec metadata, duration, frame rate, dimensions, expected files, relative paths and checksums. Include logs and identify tests not performed.

## Gate result vocabulary
`PASS` means the stated automated test passed. `WARN` means a heuristic flagged an issue or a human check remains. `FAIL` means a hard requirement was violated. `NOT RUN` means no evidence exists. Never collapse these states into a single green status.
