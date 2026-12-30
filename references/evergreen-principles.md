# Evergreen Principles: Optics, Matter, Perception and Motion

These principles are renderer-independent starting points. Their implementation varies by renderer and scale; validate the cue in the final shot.

## Light transport and perception
- A larger apparent emitter subtends a larger angle and produces softer penumbrae. A distant small emitter produces harder shadows.
- Reflective objects reveal their environment. A metal material with no coherent reflection environment can appear black or visually empty.
- Dielectric reflectance rises at grazing angles (Fresnel behaviour). Do not fake every highlight with extra point lights.
- Indirect illumination carries the colour of surrounding surfaces. Keep bounce light plausible and avoid excessive saturated colour bleed.
- Contact shadows are strongest near contact and soften with separation. Ambient occlusion is a local approximation, not a replacement for correct geometry or global illumination.
- A camera's exposure and display transform affect every material. Calibrate the scene as a system, not object-by-object in isolation.

## Matter and wear
- Real surfaces vary at multiple scales: broad colour variation, medium roughness variation, fine normal detail and localised wear.
- Wear follows construction and use. Edge abrasion belongs on exposed edges; dirt accumulates in creases and protected recesses; water follows gravity and surface tension.
- Repetition is perceptually obvious. Vary rotation, spacing, scale and clustering with deterministic seeds while preserving plausible construction logic.
- Microdetail must be subordinate to silhouette and material response. Too much noise reads as damage or dirt, not realism.

## Perception and composition
- Attention is drawn by contrast, sharpness, colour saturation, motion and semantic importance. Reserve the strongest cue for the intended focal point.
- Silhouette and value grouping should read before texture. Test a flat-grey render and a thumbnail.
- Scale requires contextual anchors: human figures, doors, fasteners, known dimensions or sourced scientific scale bars.
- Depth cues include occlusion, perspective, relative scale, atmospheric perspective, focus and motion parallax. Use several coherent cues rather than overusing shallow depth of field.

## Motion and physicality
- Heavy objects usually need more time to accelerate and decelerate than light objects, but perceived weight also depends on sound, contact, deformation and camera.
- Organic motion uses arcs, anticipation, follow-through and overlapping action. These are performance principles, not universal numerical constants.
- Foot plants and object contacts must be stable. A small sliding error can undermine an otherwise detailed scene.
- Stillness is not random jitter. Secondary motion should be motivated by breathing, balance, inertia, wind, vibration or environmental forces.

## Story and evidence
- Every shot should answer a question, reveal a relationship or change the viewer's understanding.
- Accuracy outranks spectacle in scientific and product work. Cite the source, state the scale and label artistic exaggeration.
- A render frame proves only what is visible in that frame. It does not prove physical simulation correctness, temporal stability or full-scene completeness.
