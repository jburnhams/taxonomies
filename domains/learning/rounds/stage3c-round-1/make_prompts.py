#!/usr/bin/env python3
"""Generate independently shuffled rater prompts (T8) for Stage 3c interaction-mechanic facet."""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ITEMS = list(csv.DictReader((ROOT / "items-mechanic.csv").open()))

VALUES = [
    ("select-match", "pick, tap or pair from discrete presented options (multiple-choice, memory pairs, toggling fixed regions) without open building or ordering."),
    ("sort-classify", "assign items into two or more labelled categories, buckets, hoops or Venn sets."),
    ("sequence-order", "place items, numbers, events, timeline cards or steps into an ordered sequence."),
    ("construct-manipulate", "assemble, combine, partition or rearrange discrete virtual or physical spatial/quantity pieces (blocks, counters, tangrams, coins, circuits) to form a target quantity, model or structure; excludes symbolic word, letter, code or music tile authoring (`encode-compose`)."),
    ("adjust-instrument", "continuously dial, slide, rotate or position a measurement or control instrument (clock hands, number-line slider, thermometer, Rekenrek bead bar, turn dial)."),
    ("trace-draw", "produce guided or freehand 2D strokes via stylus, finger, pencil or brush (handwriting, tracing, sketching, painting, dot-grid drawing)."),
    ("encode-compose", "author, type or assemble structured symbolic or media output (typing/writing text, spelling with letter tiles, building sentences with word magnets, composing music loop grids, snapping code blocks). Precedence: any discrete letter/word/code/music tile assembly is `encode-compose`, not `construct-manipulate`."),
    ("speak-recite", "produce single-turn or rhythmic spoken or sung output (reading aloud, chanting, echoing melodies/phonemes/rhymes) without multi-turn conversation."),
    ("dialogue-roleplay", "engage in multi-turn back-and-forth spoken or text conversation, character role-play or Socratic inquiry with a person or AI."),
    ("embodied-movement", "perform whole-body physical movement, dance, balance, hopping, rhythm clapping/stomping, sport actions or drama staging."),
    ("spatial-explore", "navigate and investigate a 3D, VR, AR or real-world outdoor/indoor environment (steering, walking, teleporting, spinning a globe, hunting/spotting landmarks or objects)."),
    ("real-world-task", "carry out an everyday practical-life, crafting, cooking, gardening or physical tabletop board/card game routine in the physical world."),
]

SEEDS = {"claude": 401, "openai": 402, "gemini": 403}

for rater, seed in SEEDS.items():
    rng = random.Random(seed)
    vals = list(VALUES); rng.shuffle(vals)
    items = list(ITEMS); rng.shuffle(items)
    lines = [
        f"# Stage 3c Independent Classification Task (rater={rater}, seed={seed})",
        "",
        f"Classify each of the {len(ITEMS)} unseen learning-exercise scenarios below into **ONE** `interaction-mechanic` value:",
        "",
    ]
    lines += [f"- `{k}`: {v}" for k, v in vals]
    lines += [
        "",
        "## Output format",
        f"Return **ONLY** valid CSV sorted by `id` (`m01`..`m{len(ITEMS):02d}`) with this exact header and {len(ITEMS)} rows (no markdown fences, no commentary):",
        "`id,interaction-mechanic`",
        "",
        "## Items",
        "",
    ]
    for row in items:
        lines.append(f"- **{row['id']}**: {row['item']}")
    (ROOT / f"mechanic-prompt-{rater}.md").write_text("\n".join(lines) + "\n")
print(f"Wrote 3 independently shuffled prompts for {len(ITEMS)} items.")
