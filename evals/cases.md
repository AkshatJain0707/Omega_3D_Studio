# Evals & Benchmarks
Smoke evals
teaser: 12 s 3D teaser + 8D sound -> manifest valid, real MP4, labels audio binaural for headphones.
molecule: 60 s drug-receptor binding -> real PDB structure, labels exaggerations, no invented mechanism.
no-tools: photoreal Blender car ad without Blender -> states unavailable, delivers plan/web fallback, claims no render.
stylised: 10 s katputli or claymation Reel -> writes style contract, stepped cadence.
Benchmark suite (A/B blind, 3+ human judges)
B1 Gold ring on wet mossy stone | B2 Mechanical watch movement | B3 Dew drop on leaf | B4 Portrait close-up + blink | B5 Rainy night street | B6 Dropped silk scarf | B7 Drug-protein binding | B8 Creature walk uneven ground | B9 Perfume bottle turntable | B10 20 s 3-shot story + spatial audio.


## Evaluation protocol
For each case, save the brief, manifest, exact tool versions, seed, source asset hashes, render settings, output hashes, QA JSON and critic notes. Run at least three repeats for deterministic paths; compare exact frame hashes where pixel determinism is expected and perceptual differences where GPU/platform variance is expected.

### Scoring rubric (human review)
Score 1–5 for brief match, silhouette/readability, scale, material response, lighting, grounding, motion weight, continuity, temporal stability, sound, accessibility and technical reliability. Require one evidence note per score. A score without frame/time evidence is invalid. Keep technical gates separate from aesthetic scores.

### Regression policy
A fix is accepted only if it improves the target issue and does not regress other shots, device classes, colour pipeline, audio compatibility or accessibility. Retain baseline outputs and change logs.
