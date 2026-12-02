#!/usr/bin/env python3
"""Generate independent rater prompts for Stage 3c interaction-mechanic facet."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ITEMS = list(csv.DictReader((ROOT / "items-mechanic.csv").open()))

HEADER = """# Stage 3c Independent Classification Task

Classify each of the 36 unseen learning-exercise scenarios below into **ONE** `interaction-mechanic` value:

- `select-match`: pick, tap or pair from discrete presented options (multiple-choice, memory pairs, toggling fixed regions) without open building or ordering.
- `sort-classify`: assign items into two or more labelled categories, buckets, hoops or Venn sets.
- `sequence-order`: place items, numbers, events, timeline cards or steps into an ordered sequence.
- `construct-manipulate`: assemble, combine, partition or rearrange discrete virtual or physical pieces (blocks, counters, tangrams, arrays, word magnets) to form a target quantity, model or structure.
- `adjust-instrument`: continuously dial, slide, rotate or position a measurement or control instrument (clock hands, number-line slider, thermometer, turn dial).
- `trace-draw`: produce guided or freehand 2D strokes via stylus, finger, pencil or brush (handwriting, sketching, painting, dot-grid drawing).
- `encode-compose`: author, type or arrange structured symbolic or media output (typing/writing text, composing music loop grids, snapping code blocks).
- `speak-recite`: produce single-turn or rhythmic spoken or sung output (reading aloud, chanting, echoing melodies/phonemes) without multi-turn conversation.
- `dialogue-roleplay`: engage in multi-turn back-and-forth spoken or text conversation, character role-play or Socratic inquiry with a person or AI.
- `embodied-movement`: perform whole-body physical movement, dance, balance, rhythm clapping/stomping, sport actions or drama staging.
- `spatial-explore`: navigate and investigate a 3D, VR, AR or real-world outdoor environment (steering, walking, teleporting, spotting landmarks/habitats).
- `real-world-task`: carry out an everyday practical-life, crafting, cooking, gardening or physical tabletop board/card game routine in the physical world.

## Output format
Return **ONLY** valid CSV with this exact header and 36 rows (no markdown fences, no commentary):
`id,interaction-mechanic`

## Items
"""

for rater in ("claude", "openai", "gemini"):
    lines = [HEADER]
    for row in ITEMS:
        lines.append(f"- **{row['id']}**: {row['item']}")
    (ROOT / f"mechanic-prompt-{rater}.md").write_text("\n".join(lines) + "\n")
print(f"Wrote 3 prompts for {len(ITEMS)} items.")
