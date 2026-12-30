# Agent Architecture and Handoff Contracts

## Design principle
Agents are bounded specialists, not independent authors with conflicting state. A single project manifest and decision log are authoritative. Every agent consumes a versioned input package and returns a structured artifact, evidence, risks and proposed next state.

## Roles
1. **Executive Producer** — resolves scope, hard constraints, budget and delivery definition.
2. **Director** — owns story intent, emotional arc, shot purpose and performance direction.
3. **Researcher** — verifies references, scientific claims, versions and licensing evidence.
4. **Art Director** — owns style contract, shape language, palette and anti-goals.
5. **Asset Supervisor** — owns asset inventory, provenance, scale, naming and readiness.
6. **Technical Director** — chooses renderer, scene architecture, colour pipeline and performance strategy.
7. **Layout Artist** — owns staging, camera, screen direction and spatial continuity.
8. **Look-Development Artist** — owns shader/material/light calibration and reference matching.
9. **Animation Director** — owns acting, timing, contact, arcs and secondary motion.
10. **Sound Designer** — owns dialogue, ambience, foley, effects and spatial audio method.
11. **Render Supervisor** — owns render settings, queue, caching, logs and output integrity.
12. **Critic** — independently reviews visual/audio evidence and prioritizes defects.
13. **QA Engineer** — executes hard gates and regression checks.
14. **Delivery Manager** — packages release, provenance, checksums and report.

## Handoff envelope
Every handoff must include:
- `project_id`, `revision`, `agent_role`, `timestamp_utc`.
- Input artifact IDs and checksums.
- Task objective and constraints.
- Files created/modified.
- Decisions made and rationale.
- `PROPOSED/AUTHORED/EXECUTED/VERIFIED/BLOCKED/NOT_RUN` state.
- Evidence references (logs, screenshots, frame IDs, test results).
- Risks, unresolved questions and next owner.

## Authority and conflict resolution
- Producer controls scope and delivery priority.
- Director controls narrative intent.
- Art Director controls style consistency.
- Technical Director controls feasible implementation.
- Researcher controls factual-source quality, not creative taste.
- QA controls gate status; the builder cannot self-certify.
- User constraints override internal preferences unless unsafe or impossible.
- Conflicts are recorded in `decisions/`; never silently overwrite another role's decision.

## No-agent-theatre rule
Do not claim that agents ran concurrently, reviewed output or used tools unless separate execution actually occurred. If one model performs multiple roles sequentially, report it as a role-based workflow, not a multi-agent runtime.
