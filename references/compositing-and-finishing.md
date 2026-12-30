# Compositing, Editing and Finishing

## Pass strategy
Plan required passes before rendering: beauty, diffuse/specular as needed, emission, transmission, volume, depth, normals, motion vectors, cryptomatte/object masks and shadow. Avoid requesting passes with no planned use.

## Compositing discipline
Keep operations scene-linear where appropriate and transform to display-referred only at the defined output stage. Document premultiplication, alpha interpretation, bit depth and colour space. Watch edge fringes, denoising halos, depth discontinuities and temporal instability.

## Editorial finishing
Check cut continuity, black/white levels, safe margins, title readability, caption sync, transitions, audio sync and final frame. Watch the full piece at intended playback speed, not only the timeline.

## Mastering
Keep a high-quality mezzanine master where practical. Create platform-specific encodes from the master. Record codec, profile, bitrate/CRF, pixel format, audio codec, sample rate, loudness target and true peak.

## Final QC
Inspect beginning, middle, end, every cut, high-motion moments, bright/dark scenes, text and audio peaks. Reopen the encoded file to verify the actual delivered file rather than only the source sequence.
