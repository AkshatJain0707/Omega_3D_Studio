# Look, PBR, Lighting & Motion

- Art direction in one sentence: "<subject> in <world>, lit like <idea>". Dominant + support + accent colour.
- No razor edges: bevel 0.5-2% of size. Build primary -> secondary -> tertiary (D1-D5).
- Always assign an env map (HDRI or `RoomEnvironment` PMREM); metals go black without one.
- Metalness is 0 or 1; albedo sRGB 0.03-0.90; colour sRGB, data linear; break up roughness with noise.
- Tone mapping: `AgX` (filmic), `Neutral` (true brand colour), `ACES` (punchy contrast).
- Lenses: 18-24 mm drama, 35 mm env, 50 mm neutral, 85-135 mm product/macro/face.
- Motion: ease in/out, anticipation -> arc -> overshoot -> settle, 2-6 f part offsets, `Timer` + `damp()`, pure-function-of-`t` springs for offline capture.
- Lighting recipes: Jewellery (dark BG, warm key, cool rim, strip, 6-12 glints, separate transmission env); Product (45 deg soft key, weak fill, dual rim); Night (low ambient, practicals, cool rim, haze); Golden hour (low sun, sky fill); Scientific (even soft key, gentle rim, clean fog).


## Physical and perceptual workflow
### Scale and units
Choose a unit convention before modelling (commonly metres for real-world scenes). Apply transforms intentionally, set camera clipping planes to scene scale, and keep simulation units consistent. A physically correct shader cannot rescue an incorrect object scale or camera distance.

### Lighting hierarchy
Use a motivated key to establish form, fill to control contrast, rim/separation only when composition needs it, and practicals to explain visible sources. Measure light ratios in linear scene-referred values; avoid treating arbitrary wattage as portable across renderers. Large emitters create softer shadows; small distant sources create harder shadows. Reflective materials need a legible environment, not merely a high metalness value.

### PBR discipline
Use metalness/roughness as a model, not a universal material truth. Dielectrics and conductors have different reflectance behaviour; layered materials require energy-aware layering. Separate colour data from scalar/vector data. Use physically meaningful IOR, absorption and thickness for transmissive objects. Test under neutral and target lighting.

### Motion design
Define curves in normalized time `u=(t-start)/(end-start)`. Clamp `u`, then apply easing. For spring motion, use an analytic time response or deterministic precomputed cache; do not integrate using browser frame deltas in an offline renderer. Maintain continuity in position/velocity where the shot requires it. Secondary motion should lag the primary driver and respect constraints.

### Look-dev order
1. Flat material / silhouette.
2. Grey lighting and value hierarchy.
3. Base colour and roughness.
4. Reflection and transmission environment.
5. Contact, AO and grounding.
6. Micro detail and wear.
7. Lens effects and post, used sparingly.

### Measurable review
Compare reference and render at matched framing and display transform. Evaluate silhouette, value grouping, specular size/shape, roughness scale, contact shadow, edge condition and focal hierarchy. Pixel metrics can identify broad gaps but do not measure perceptual realism.
