# Animation Performance, Physics and Continuity

## Motion specification
For each action define intent, start state, end state, duration, anticipation, acceleration, peak speed, deceleration, follow-through, settle, contacts and secondary motion. Store curves and key event frames.

## Timing and spacing
Timing is duration; spacing is distance travelled between frames. Smooth curves are not automatically good animation. Use holds, accents and asymmetry to communicate weight and intention. Heavy objects generally need deliberate acceleration and settling; lightweight objects react quickly but still require believable drag and collision.

## Contact and grounding
For feet, hands, wheels and props, track contact intervals and world-space anchors. Check foot sliding, penetration, floating, sudden snap, impossible centre of mass and unmotivated balance changes. Ground contact requires matching shadow and deformation cues.

## Character acting
Direct thought before movement. Define objective, obstacle, tactic and reaction. Eye direction often leads head movement, which leads torso/shoulder response; do not apply this as a universal mechanical delay. Use pauses and asymmetry to avoid robotic cadence.

## Simulation
Record solver, version, frame range, substeps, collision quality, cache path, seed and bake state. Simulate at the final intended scale. Re-bake when upstream geometry, mass, constraints or frame rate changes. Keep a stable cache baseline.

## Motion QA
Review at full speed, half speed and frame-by-frame around impacts. Inspect contact sheet, motion trails where useful, silhouette at key poses, velocity curve and camera movement. Check temporal noise, denoiser boiling and sub-frame pops.
