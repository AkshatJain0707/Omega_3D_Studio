# Failure atlas: what looks CG, why, and the fix

- Waxy/plastic -> uniform roughness -> add roughness breakup + micro normal.
- Corroded metal -> noise too strong/fine -> cut bump & roughness range.
- Dead black gem/glass -> nothing bright to refract -> high-contrast transmission env + glint lights.
- Lawn-tuft moss -> identical straight strands -> branched units, domed clumps, colour zones.
- Bead-like gravel -> smooth spheres -> angular irregular meshes, flattened.
- Invisible droplets -> too small/opaque shadow -> composed beads + `Is Shadow Ray -> Transparent BSDF`.
- Floating object -> no contact darkening -> sink slightly, AO, check height.
- Repeating pattern -> tiled texture -> rotate/offset/blend 2 scales.
- Toy-like large scene -> DOF too shallow -> close aperture / check unit scale.
- Flat image -> equal lights -> dominant key + rim; verify greyscale separation.
- Flicker in video -> low samples/unstable seed -> more samples, temporal denoise, `qa_frames.py`.
- Popping detail -> LOD switch -> hysteresis or `r188` `lodDither()` crossfade.


## Expanded diagnostic tree
| Symptom | Likely causes | First diagnostic | Corrective action |
|---|---|---|---|
| Floating hero | wrong origin, no contact shadow, bad scale | inspect side view and ground plane | correct transforms, contact geometry and light |
| Waxy skin | excessive SSS, uniform roughness, weak specular breakup | neutral close-up with SSS disabled | calibrate SSS radius and zoned roughness |
| Black metal | missing/poor environment reflections | chrome ball under neutral HDRI | improve reflection environment and light cards |
| Fireflies | high-energy paths, caustics, low samples | raw Cycles crop | tune light paths/clamping carefully; increase samples where justified |
| Denoiser boiling | unstable temporal detail | compare raw/denoised frame sequence | adjust samples/denoiser or render higher quality |
| Texture swimming | wrong UVs, procedural coordinates tied to camera/object | track a surface point across frames | use stable object/world coordinates and correct mapping |
| Foot sliding | cycle duration/root speed mismatch | plot foot world position during stance | lock planted foot and match root displacement |
| Cloth clipping | collision thickness/substeps/scale | inspect cache and collider gaps | fix scale, collision margins and solver settings; rebake |
| Harsh aliasing | subpixel details, thin lines, insufficient sampling | final-resolution motion test | remove/aggregate detail, increase sampling, use stable AA |
| Flat product | equal key/fill/rim, no shape hierarchy | greyscale render | establish dominant key and controlled fill |
| Unreadable text | low contrast, small type, short hold | device-size review | enlarge, simplify, increase hold and caption contrast |
| Audio collapses in mono | phase cancellation or extreme decorrelation | mono fold-down | revise phase/delay and maintain centred critical content |

Change one causal variable at a time and preserve a before/after frame pair.
