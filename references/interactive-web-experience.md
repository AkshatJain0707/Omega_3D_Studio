# Interactive Web Experience Engineering

## Interaction contract
Define user goals, controls, input modalities, states, feedback, error states, loading states, reset behaviour, persistence and accessibility. Every control must have an observable action and keyboard equivalent.

## Runtime architecture
Separate scene data, simulation state, rendering, input, audio and UI. Use explicit lifecycle methods: initialize, load, update, render, resize, pause, resume, dispose. Dispose GPU resources, event listeners, audio nodes and observers on teardown.

## Performance
Measure frame time, CPU time, GPU time, draw calls, triangles, texture memory, shader compilation and network transfer. Use adaptive quality only when the fallback is tested and the user can still understand the experience.

## Device resilience
Test viewport resizing, device pixel ratio, touch, mouse, keyboard, orientation, context loss, unsupported WebGPU, slow network and reduced-motion preference. Provide meaningful loading progress and a static fallback.

## Reliability
Do not depend on unpinned CDN content for a reproducible release. Pin package versions, integrity-check assets and keep a local/offline option when required. Treat imported HTML/JS as untrusted.
