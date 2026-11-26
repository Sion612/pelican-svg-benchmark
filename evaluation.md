# Evaluation protocol / 评分规则（草案）

Freeze the criteria before assigning scores. The organizer has confirmed the exact prompt in [`prompt.md`](prompt.md) for all eight artifacts. This rubric is proposed, not a completed evaluation.

The prompt requires a pelican visibly riding a bicycle and complete, runnable SVG code. It does not require animation, scenery, particular dimensions, or a particular artistic style. Judge those choices for their effect on the requested illustration, without treating optional features as requirements.

| Dimension | Points | Criteria |
|---|---:|---|
| Prompt fidelity | 30 | Recognizable pelican and bicycle; visibly riding; all explicit prompt constraints satisfied. |
| Structural plausibility | 30 | Pelican anatomy and posture; wheels, frame, fork, drivetrain, pedals and handlebar geometry; feet and wings make plausible contact. |
| Visual quality | 25 | Composition, color, legibility, layering and cohesive illustration. More detail is not automatically better. |
| SVG implementation | 15 | Well-formed SVG, self-contained, correctly rendered; appropriate reuse and structure, no missing dependencies. |

Total: 100. XML parse failure, blank rendering, or major clipping should be disclosed separately, not hidden by subjective averages. Animation is reported separately unless explicitly required by the original prompt; it does not earn an automatic bonus. Record generation time, file size, and cost separately, when known; they are not included in the quality score.

Score each dimension using a 0–100% anchor: 0% absent/unusable, 25% major defects, 50% partial success, 75% strong with minor defects, 100% fully satisfies the criterion. Convert proportionally to the points above. Record a concrete observation for every significant deduction. If multiple judges are available, score independently, report individual totals and their mean, and note material disagreements.

| Entry | Fidelity /30 | Structure /30 | Visual /25 | SVG /15 | Total /100 | Notes |
|---|---:|---:|---:|---:|---:|---|
| 01 | — | — | — | — | — | Pending |
| 02 | — | — | — | — | — | Pending |
| 03 | — | — | — | — | — | Pending |
| 04 | — | — | — | — | — | Pending |
| 05 | — | — | — | — | — | Pending |
| 06 | — | — | — | — | — | Pending |
| 07 | — | — | — | — | — | Pending |
| 08 | — | — | — | — | — | Pending |

The gallery's label-hiding mode keeps the collection order. For independent blind scoring, assign randomized aliases outside the gallery and keep the mapping away from judges until scores are recorded. Do not claim that the current gallery alone provides randomized or tamper-proof blind evaluation.
