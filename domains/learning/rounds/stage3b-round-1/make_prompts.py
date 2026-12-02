#!/usr/bin/env python3
"""Generate independent rater prompts for Stage 3b delivery/interaction facets."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ITEMS = list(csv.DictReader((ROOT / "items-delivery.csv").open()))

HEADER = """# Stage 3b Independent Classification Task

Classify each of the 30 unseen learning-exercise scenarios below on **three facets**:

## 1. `feedback-style` (pick ONE)
- `immediate-corrective`: direct right/wrong signal (tick, chime, highlight, buzzer or try-again cue) without extended explanation.
- `explanatory-hint`: targeted pedagogical hint, worked demonstration or misconception-specific explanation shown after an attempt.
- `natural-consequence`: the simulated world, physical model or sensory environment reacts directly to the learner's action so they observe the outcome and self-correct without an explicit error message.
- `conversational-coaching`: interactive turn-by-turn spoken or text dialogue (human or AI) that recasts, asks follow-up questions or nudges the learner forward.
- `open-reflective`: non-evaluative showcase, playback or reflective prompt with no right/wrong verdict.

## 2. `social-mode` (pick ONE)
- `solo`: completed independently by one learner without another person actively participating.
- `adult-co-play`: done together with a parent, carer or teacher actively participating alongside the learner.
- `peer-pair`: done by two learners collaborating, taking turns or playing head-to-head.
- `small-group`: done by three or more learners participating together.

## 3. `learning-setting` (pick ONE)
- `screen-seated`: seated or stationary interaction with a 2D or 3D screen (tablet, laptop, desktop or board) without physical manipulatives or whole-body movement.
- `tabletop-hands-on`: hands-on manipulation of real physical objects, paper, blocks, art materials or instruments at a desk or table (with or without a companion camera/screen).
- `indoor-movement`: whole-body physical movement, dancing, balance, drama or active games in an indoor open floor space.
- `outdoor-nature`: outdoor exploration, fieldwork, gardening, nature observation or outdoor physical play.
- `vr-space`: immersive virtual reality or spatial augmented reality inside a headset.

## Output format
Return **ONLY** valid CSV with this exact header and 30 rows (no markdown fences, no commentary):
`id,feedback-style,social-mode,learning-setting`

## Items
"""

for rater in ("claude", "openai", "gemini"):
    lines = [HEADER]
    for row in ITEMS:
        lines.append(f"- **{row['id']}**: {row['item']}")
    (ROOT / f"delivery-prompt-{rater}.md").write_text("\n".join(lines) + "\n")
print(f"Wrote 3 prompts for {len(ITEMS)} items.")
