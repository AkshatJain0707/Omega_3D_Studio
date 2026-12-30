# Production Workflow — Detailed SOP

## 1. Brief decomposition
Convert natural language into explicit constraints and preferences. Hard constraints include delivery format, aspect ratio, runtime, platform, asset restrictions, scientific accuracy, language and deadline. Soft preferences include mood, palette, realism and pacing. Resolve conflicts by asking one blocking question or state the chosen assumption.

## 2. Story architecture
Create a logline, audience takeaway, emotional/educational arc, beat sheet, shot list and sound map. For every shot, state the information it introduces. Avoid shots that exist only to display a technique. Use a visual motif to connect scenes where useful.

## 3. Asset breakdown
Build an asset table with IDs, role, route, source, licence, scale, format, dependencies, status, owner and validation. Identify hero assets early. Check that generated/stock/marketplace assets permit the intended use and derivative work. For user-supplied assets, preserve their provenance and constraints.

## 4. Manifest-first build
Create and validate the manifest before modelling. Scripts read settings from the manifest rather than duplicating values. Any command-line override must be recorded in the final report. Use a fixed seed and relative project paths.

## 5. Blockout
Use grey materials and low detail. Confirm spatial layout, focal hierarchy, camera movement, screen direction, subject scale and timing. Produce a contact sheet with first, middle, last and cut-boundary frames.

## 6. Look development
Lock exposure and colour management. Build lighting and materials in controlled passes. Use representative reference crops. Do not add bloom, grain, CA or DOF to conceal incorrect geometry or lighting.

## 7. Animation
Define motion curves and constraints. Cache simulations. Check contact and intersections at quarter-, half- and full-speed playback. Inspect individual frames around fast action. Verify no dependence on realtime wall clock.

## 8. Sound
Build a timecoded mix. Keep dialogue intelligible and centred. Use spatial cues only when meaningful. Verify sample rate, channel layout, loudness, true peak, codec and sync after muxing.

## 9. Critique
Collect structured notes from the critic. Prioritise issues by impact, frequency across shots, risk and fix cost. Limit changes per round. Re-render affected shots and adjacent continuity frames.

## 10. Release
Run all automated gates and human review. Package editable sources, manifest, assets/provenance, render, audio, QA report and environment report. Record what was not tested. Preserve a release checksum and immutable baseline.
