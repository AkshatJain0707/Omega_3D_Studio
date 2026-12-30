# Performance Budget and Profiling

## Establish a target device class
Record OS, browser/runtime, GPU, memory, display resolution, thermal state and target frame rate. Define a minimum acceptable frame rate and load-time budget from the actual product requirement.

## Measure the full frame
Separate CPU simulation, JS main-thread work, GPU rendering, post-processing, texture upload, shader compilation and network loading. Measure cold start and steady state. Use representative scenes, not empty test geometry.

## Optimisation order
1. Remove unnecessary objects, lights and passes.
2. Reduce overdraw and expensive transparency.
3. Use instancing/batching for repeated geometry.
4. Use appropriate LOD and culling.
5. Compress meshes and textures for delivery.
6. Reduce shader complexity and expensive screen-space effects.
7. Lower pixel ratio or render scale only after visual trade-off review.

## Memory and lifecycle
Track geometry, texture, render-target and cache allocations. Dispose resources on scene teardown. Avoid duplicate texture loads. Test context loss and reload. Keep GPU memory budgets per target device and leave headroom for browser/UI use.

## Reporting
Report median and p95 frame time, cold-start time, memory estimate, draw calls, triangle count and device. A single FPS counter is not sufficient evidence.
