# Failure Diagnostics and Recovery Playbook

## Symptom-first diagnosis
For each failure capture exact symptom, first occurrence, affected frames/shots, logs, environment, recent change and reproducibility.

## Common classes
- Blank render: camera clipping, visibility flags, failed shader compile, wrong render target, missing assets or alpha issue.
- Black metal: absent/incorrect environment, colour management or reflection setup.
- Flicker: unstable sampling, temporal denoising, animated noise, z-fighting, shadow bias or changing exposure.
- Sliding feet: no world-space contact lock, incorrect root motion or bad retarget.
- Cloth explosion: scale, collision thickness, solver stability, initial overlap or cache mismatch.
- Audio drift: sample-rate mismatch, frame-rate conversion, mux timestamp or duration mismatch.
- Web crash: GPU limits, unsupported extension, memory leak, shader compile or context loss.
- Missing textures: broken relative paths, case sensitivity, unsupported format or colour-space metadata.

## Recovery protocol
1. Preserve failing project and logs.
2. Reproduce with the smallest scene/time range.
3. Disable one subsystem at a time.
4. Identify the root cause, not just the symptom.
5. Apply a minimal fix.
6. Re-run the original failure and adjacent regression tests.
7. Record cause, fix and prevention.
