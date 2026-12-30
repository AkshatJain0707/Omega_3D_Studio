# Render Scheduling, Caching and Farm Operations

## Render planning
Estimate frame count, per-frame time, memory peak, storage, simulation cache, audio render and compositing cost. Run a representative benchmark frame and a short temporal sample before committing to a full render.

## Chunking
Partition by shot or frame ranges with overlap where temporal effects require it. Use deterministic naming and a render manifest. Avoid concurrent jobs that exceed VRAM or saturate disk I/O.

## Failure recovery
Persist logs and job state. On failure, identify whether it is deterministic, resource-related, input-corruption or transient. Retry only after capturing the failure. Do not repeatedly rerun a failing job without changing the cause.

## Cache policy
Cache simulations, geometry, textures and expensive precomputes with versioned keys. Cache key must include source hash, settings, software version and seed. Invalidate downstream caches when upstream dependencies change.

## Output verification
Verify expected frame range, no missing chunks, duplicate frames, dimension mismatch or inconsistent colour management. Stitch only after all chunks pass. Retain a checksum list and render log.
