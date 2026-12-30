# Visual Effects, Particles and Procedural Motion

## Effects brief
Every effect must have a physical or narrative cause, scale, lifetime, emission region, velocity field, interaction rules, lighting response and termination state.

## Particle design
Define count, size distribution, density, lifetime, velocity, acceleration, drag, turbulence, collision, shading and LOD. Use seeded distributions. Avoid uniform particle clouds unless the phenomenon calls for them.

## Volumetrics
Define medium density, anisotropy, extinction, scattering, phase function, light interaction and depth. Keep volume scale consistent with scene units. Check noise, banding and shadow cost.

## Procedural motion
Use continuous deterministic functions for offline capture. For looping systems, ensure position, velocity and state continuity at the loop boundary. Avoid visible repetition through layered frequencies and controlled phase offsets.

## FX QA
Inspect silhouette impact, depth ordering, temporal stability, clipping, alpha sorting, motion blur, exposure, colour and whether the effect obscures the primary subject.
