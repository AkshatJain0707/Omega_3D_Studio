# OMEGA Studio v3.0

**Production intelligence, technical execution and verification framework for cinematic 2D/3D, interactive scenes, scientific visualization and spatial audio.**

OMEGA Studio v3.0 is a substantial expansion of v2.1. It adds an explicit truth-state model, specialist agent contracts, production maturity levels, deep domain manuals, structured handoff/QA/asset schemas, and a more rigorous release and reproducibility process.

## What changed
- Stronger master skill with 17 operational sections.
- 26 deep specialist reference modules.
- Agent role boundaries and handoff contract.
- Shot design, scene architecture, lighting, materials, animation, simulation, facial performance and voice direction.
- Scientific integrity and cultural/devotional review protocols.
- Interactive web, render queue, compositing, audio engineering and profiling.
- Asset provenance, dependency governance, failure diagnosis and release reproducibility.
- JSON schemas for project, asset, QA finding and agent handoff records.
- Explicit distinction between proposed, authored, executed and verified work.

## Quick start
1. Read `SKILL.md`.
2. Copy `examples/teaser.project.json` and adapt it.
3. Create an asset register using `schemas/asset-record.schema.json`.
4. Validate the project: `python scripts/validate_project.py examples/teaser.project.json`.
5. Run only the backend smoke test appropriate to the installed environment.
6. Follow the production gates in `references/production-workflow.md`.
7. Record findings using `schemas/qa-finding.schema.json`.
8. Package only after the release checklist passes.

## Core directories
- `references/` — detailed production and specialist manuals.
- `schemas/` — machine-readable project and governance contracts.
- `scripts/` — validation, render, QA, compare and packaging utilities.
- `templates/` — starter scenes.
- `examples/` — example manifest.
- `evals/` — smoke and benchmark cases.
- `research/` — source register and technical decisions.
- `tests/` — automated unit tests.

## Truthful execution
A source file being authored is not a rendered output. A successful process exit is not proof of visual quality. A QA heuristic is not a standards certification. OMEGA requires separate evidence for authored, executed and verified states.

## Compatibility and research
Treat version notes as a dated snapshot. Before production, verify official release notes and APIs for the exact installed versions. Review every asset, font, model, model weight, texture, HDRI, sound and plugin licence independently.

## Limitations
This package is a production framework and starter implementation. It does not itself install Blender, browser engines, GPU drivers, asset libraries, commercial models or cloud render capacity. Full autonomous multi-agent execution requires actual agent runtimes and tool permissions; role documents alone do not create agents.
