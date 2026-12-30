# Roles, Review Contracts and Critic Loop

## Production roles
### Director
Owns the brief, audience, narrative arc, shot purpose, style contract and approval criteria. Does not prescribe implementation prematurely.

### Technical director
Owns pipeline selection, scale conventions, renderer compatibility, performance budgets, version pinning and risk management.

### Asset/scene builder
Owns geometry, materials, rigs, shaders, lighting, animation and scene assembly. Records provenance and parameters. Does not self-certify final quality.

### Sound designer
Owns the sound map, source assets, spatialisation method, loudness, sync and fallback mix. Labels prototype versus measured binaural output.

### Critic
Reviews only the brief, acceptance criteria and render evidence. Does not infer unseen implementation. Reports specific visible faults and fixes.

### QA/release owner
Runs deterministic checks, inspects logs, verifies package integrity and records what was not tested.

## Critic input packet
Provide: the brief, style contract, target platform, reference board, shot list, representative contact sheet, full-resolution crops and motion samples. Include renderer/version and output transform only when needed to diagnose a visible issue. Do not provide the builder's self-score as evidence.

## Scorecard (1–5)
Score: brief match, silhouette/readability, scale, composition/focus, lighting, material truth, grounding, detail hierarchy, motion weight, continuity, temporal stability, sound, accessibility and technical reliability. Every score must include a one-sentence evidence note and frame/time reference. Use `N/A` only with a reason.

## Issue format
`ID | shot/time | object | visible evidence | likely cause | proposed fix | regression test | severity`

Severity: P0 delivery blocker; P1 major viewer-visible failure; P2 polish; P3 optional refinement. Prioritise issues that affect multiple shots or core comprehension.

## Critic loop
1. Review blockout before detail.
2. Review hero still before full animation.
3. Review a temporal sample around each cut and high-motion event.
4. Group root causes; do not create one fix per symptom if one cause explains several symptoms.
5. Limit each round to three high-impact changes.
6. Render affected shots plus adjacent continuity frames.
7. Compare to baseline and reject regressions.
8. Stop when all critical issues are resolved or the remaining issues are documented with rationale.

## Critic prompt
"Inspect only the supplied brief, reference and render evidence. Do not praise. Identify the five most consequential mismatches. For each, cite the exact shot/time and visible evidence, state a likely cause (mark uncertainty), propose one bounded correction and define a regression test. Do not claim a feature exists unless it is visible or verified in logs."
