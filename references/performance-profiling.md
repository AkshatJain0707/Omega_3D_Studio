# Performance Profiling and Optimization

## Measure first
Capture CPU frame time, GPU frame time, memory, draw calls, triangle count, shader compile time, texture upload time, network transfer and simulation cost. Use repeatable camera paths and representative scenes.

## Bottleneck classes
- CPU-bound: scene traversal, scripting, draw submission, animation updates.
- GPU-bound: shading, overdraw, expensive post, high resolution, transparency.
- Memory-bound: textures, geometry, caches, render buffers.
- I/O-bound: asset streaming, disk cache, render output.
- Synchronization-bound: readbacks, shader compilation, blocking operations.

## Optimization order
1. Remove unnecessary work.
2. Reduce excessive resolution or hidden geometry.
3. Instance repeated objects.
4. Compress and mipmap textures appropriately.
5. Reduce shader complexity and transparent overdraw.
6. Optimize update loops and resource lifecycle.
7. Apply LOD only with stable transitions and visual checks.

## Acceptance
Record baseline and optimized metrics on the same hardware and camera path. Do not claim an optimization improved performance without measurement. Preserve visual quality thresholds.
