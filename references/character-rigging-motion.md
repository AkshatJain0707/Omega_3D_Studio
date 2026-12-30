# Character, Rigging, Facial & Motion Bible

- Require sculpted/textured/rigged GLB assets for organic heroes; never primitive stand-ins.
- Rig checks: 1 unit = 1 m, feet at 0, FK/IK switch + foot-roll/lock, clavicle shrug (>45 deg), extreme pose weight checks.
- 24 fps walk cycle: f1 Contact -> f4 Down (lowest weight) -> f7 Passing -> f10 Up -> f13 opposite Contact. Heavy = 30-36 f, light = 16-20 f.
- FACS core: authentic smile = AU12 + AU6; concern = AU1 + AU4; surprise = AU1+2 + AU5 + AU26.
- Eye life: saccades (1-2 f every 0.4-2 s), asymmetric blink (2 f down, 3-4 f up, trigger on head turns), shared convergence, lead eyes -> head (2-4 f) -> shoulders (3-6 f).
- Compact 9-viseme set: M/B/P, F/V, TH/L, A/I, E, O, U/W, S/Z/T/D, Rest. Lead audio by 1-2 frames.


## Rig validation
Test neutral, extreme reach, crouch, twist, shoulder raise, hand contact, foot plant and facial extremes. Inspect deformation around shoulders, elbows, wrists, hips, knees, neck and jaw. Validate joint orientation, roll, naming, scale, rest pose, root motion and retargeting assumptions.

## Locomotion and contact
A walk cycle is a timing template, not a universal frame recipe. Derive stride length and cycle duration from character speed and body proportions. During stance, the planted foot should remain stable in world space; during swing, use a clear lift/arc/landing. Add weight shift, pelvis motion, counter-rotation, arm swing and secondary motion without violating balance.

## Facial performance
FACS action units describe visible muscle actions, not a complete emotion classifier. Combine action units with context, gaze, head pose, timing and asymmetry. Avoid mapping a single expression to a fixed emotional meaning. Visemes are mouth-shape categories and must be adapted to language/phoneme timing; do not assume a small English viseme set covers every language.

## Eye and attention
Coordinate gaze targets, convergence, blink, saccades and head lead. Keep eye aim anatomically plausible and avoid mechanical synchrony. Build performance from intention and listening beats rather than random blink timers.
