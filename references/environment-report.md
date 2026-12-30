# Environment and Reproducibility Report

Record this report for each production run. Do not rely on package defaults or the operator's memory.

## Required fields
- Project ID and manifest SHA-256
- Operating system/version and architecture
- Python version and dependency lock/hash
- Node.js and npm versions; package-lock hash
- Three.js exact version
- Playwright and Chromium exact versions
- Blender version/build hash, render engine, GPU backend and add-ons (if used)
- FFmpeg/ffprobe version and enabled codecs
- GPU model, driver, VRAM and API path
- Output resolution, frame rate, frame range, colour management and image format
- Samples, adaptive threshold, denoiser and simulation cache hashes (if used)
- Audio sample rate, channel layout, codec and loudness/true-peak measurement tool
- Source asset checksums and licence manifest
- Command lines and exit codes
- Output checksums and QA report path

## Reproducibility tiers
1. **Bitwise deterministic:** identical bytes expected in a controlled software/hardware environment.
2. **Frame deterministic:** identical scene state and pixel output expected for the same frame on the same renderer/device; GPU differences may remain.
3. **Perceptually reproducible:** small pixel differences are accepted but composition, timing, motion and visual intent remain consistent.
4. **Simulation reproducible:** cached simulation and solver versions are preserved; a rerun may differ if solver/runtime changes.

State which tier applies. Never promise cross-GPU bitwise equality for floating-point rendering.
