# Independent Critic and Iteration System

## Critic independence
The critic should receive the brief, style contract, reference pack and render evidence. It should not rely on the builder's self-assessment. If a separate critic model/person is unavailable, label the review as same-agent review.

## Review dimensions
- Brief match and narrative clarity.
- Subject identity, silhouette and proportions.
- Staging, composition and visual hierarchy.
- Scale and spatial grounding.
- Material response and lighting.
- Animation weight, contact and continuity.
- Facial acting and lip sync.
- Audio clarity and spatial credibility.
- Style consistency and cultural accuracy.
- Technical integrity and platform fit.

## Evidence format
`finding_id | shot/frame/timecode | observed evidence | severity | likely cause | recommended fix | regression test | owner`.

Avoid vague comments such as “make it more cinematic”. Translate every critique into a visible change and a way to verify it.

## Prioritization
Rank by user impact, frequency, risk, confidence in diagnosis and cost to fix. Fix root causes before symptoms. A material that looks wrong in every shot is a shared look-dev issue, not 12 separate shot notes.

## Iteration protocol
1. Freeze baseline and capture contact sheet.
2. Identify up to three highest-impact defects.
3. State expected visual change and regression check.
4. Change one causal variable group at a time.
5. Re-render affected frames plus adjacent continuity frames.
6. Compare against baseline and inspect for regressions.
7. Close finding only with evidence.
8. Stop when hard gates pass, remaining issues are accepted, or further work has diminishing returns.

## Scoring
If using a 1–5 score, define anchors for each dimension. A score must cite frame evidence. Never average away a critical defect. One S1 defect outweighs a high average score.
