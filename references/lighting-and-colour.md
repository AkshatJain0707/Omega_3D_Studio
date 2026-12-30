# Lighting, Exposure and Colour Management

## Lighting design
Define key, fill, rim, practicals, bounce, negative fill, environment and motivated effects. State each source's purpose. Large sources generally produce softer shadows; source size, distance, angle and environment all affect the result. Reflective objects reveal the environment, so lighting a metal object means designing what it reflects.

## Exposure discipline
Lock exposure for controlled animation unless an intentional exposure change is scripted. Record exposure method, camera response, white balance, tone mapping and display transform. Do not mix values from incompatible exposure systems without conversion.

## Colour spaces
Distinguish scene-linear data from display-referred images. Colour textures are typically interpreted as sRGB or another declared colour space; normal, roughness, metallic, masks and displacement are data and must not receive colour transforms. Document texture channel packing and alpha interpretation.

## Material-light interaction
A material cannot be judged under one arbitrary light. Test under a neutral studio rig, the final motivated rig and a high-contrast grazing-light rig. Metals require an environment to reflect; dielectric Fresnel response must remain plausible; roughness breakup should not destroy material identity.

## Shot matching
Match exposure, white balance, contrast, black level, highlight roll-off, saturation, key direction, shadow softness and atmospheric density across cuts. Use scopes and reference stills; do not rely on memory.

## Post-processing order
Apply colour management consistently. Add bloom, glare, grain, chromatic aberration, vignette, lens distortion and halation only when motivated and at restrained levels. Maintain a clean pre-grade render for diagnosis.
