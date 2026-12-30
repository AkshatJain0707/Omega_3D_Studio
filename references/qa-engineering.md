# QA Engineering and Acceptance Testing

## Test pyramid
1. Unit tests: pure functions, manifest parsing, timing math, easing and utility functions.
2. Integration tests: asset loading, renderer initialization, audio graph and export.
3. Smoke tests: one frame, one shot, short audio and one end-to-end package.
4. Regression tests: baseline frame comparisons, timing, logs and checksums.
5. Human acceptance: story clarity, style fidelity, acting, material truth and emotional effect.

## Test classes
- Schema and semantic validation.
- File existence, path containment and asset provenance.
- Frame count, dimensions, naming and decode integrity.
- Pixel statistics and non-finite values.
- Duplicate/near-duplicate frames.
- Temporal flicker and discontinuity.
- Audio duration, sync, peak, loudness, channel layout and mono compatibility.
- Browser console errors and runtime exceptions.
- Accessibility and reduced-motion checks.
- Package integrity and reproducibility.

## Threshold design
Every automated threshold must state its rationale and false-positive/false-negative limitations. A metric is a screening signal, not proof of aesthetic quality. Do not present a luma heuristic as an accessibility certification or a sharpness ratio as a universal image-quality score.

## Defect severity
- `S0`: unsafe, unlawful, corrupt or unusable deliverable.
- `S1`: core brief failure, missing hero asset, major factual error or broken playback.
- `S2`: visible continuity, motion, audio or rendering defect affecting comprehension.
- `S3`: localized polish issue.
- `S4`: optional enhancement.

Release requires no open S0/S1 defects. S2 acceptance requires explicit user approval or a documented waiver. S3/S4 can be listed as known issues.

## QA report
Include test ID, test version, command, environment, expected result, actual result, status, evidence path, timestamp and limitation. Status vocabulary: PASS, FAIL, WARN, NOT_RUN.
