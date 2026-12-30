# Technical Decisions and Rationale

## Manifest-first architecture
A JSON manifest makes project timing and settings reviewable and allows scripts to share one source of truth. The validator remains intentionally stricter than a generic JSON parser by checking temporal continuity, camera vectors, audio bounds and asset provenance.

## Deterministic frame evaluation
A frame renderer that advances state with `deltaTime` can produce different output when frames are rendered out of order or skipped. Absolute-time evaluation makes frame capture reproducible. Stateful simulations must be baked and sampled from cache.

## WebGPU/WebGL separation
Three.js documentation describes `WebGPURenderer` as a universal renderer with a WebGL2 fallback, but also documents material and post-processing migration differences. Therefore this package treats WebGPU and WebGL capture as separate validated backends.

## Image sequences before muxing
Image sequences make failed frames replaceable and support high-bit-depth intermediate workflows. Video muxing is a separate stage, which simplifies retry and QA.

## Prototype audio versus measured binaural
A simple delay/level/filter model is useful for prototyping but does not model personalised HRTFs or full 3D localisation. The skill must disclose this distinction.

## QA as layered evidence
Manifest validation, image metrics, audio metrics, visual review and delivery integrity catch different fault classes. No single metric certifies the whole artifact.
