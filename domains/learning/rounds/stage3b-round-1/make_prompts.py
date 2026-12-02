#!/usr/bin/env python3
"""Generate independently shuffled rater prompts (T8) for Stage 3b delivery/interaction facets."""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ITEMS = list(csv.DictReader((ROOT / "items-delivery.csv").open()))

FEEDBACK_VALS = [
    ("immediate-corrective", "direct right/wrong signal (tick, chime, highlight, buzzer or try-again cue) without extended explanation."),
    ("explanatory-hint", "targeted pedagogical hint, worked demonstration or misconception-specific explanation shown after an attempt."),
    ("natural-consequence", "the simulated world, physical model or sensory environment reacts directly to the learner's action so they observe the outcome and self-correct without an explicit error message."),
    ("conversational-coaching", "interactive turn-by-turn spoken or text dialogue (human or AI) that recasts, asks follow-up questions or nudges the learner forward."),
    ("open-reflective", "non-evaluative showcase, playback or reflective prompt with no right/wrong verdict."),
]

SOCIAL_VALS = [
    ("solo", "completed independently by one learner without another person actively participating."),
    ("adult-co-play", "done together with a parent, carer or teacher actively participating alongside the learner."),
    ("peer-pair", "done by two learners collaborating, taking turns or playing head-to-head."),
    ("small-group", "done by three or more learners participating together."),
]

SETTING_VALS = [
    ("screen-seated", "seated or stationary interaction with a 2D or 3D screen (tablet, laptop, desktop or board) without physical manipulatives or whole-body movement."),
    ("tabletop-hands-on", "hands-on manipulation of real physical objects, paper, blocks, art materials or instruments at a desk or table (with or without a companion camera/screen)."),
    ("indoor-movement", "whole-body physical movement, dancing, balance, drama or active games in an indoor open floor space."),
    ("outdoor-nature", "outdoor exploration, fieldwork, gardening, nature observation or outdoor physical play."),
    ("vr-space", "immersive virtual reality or spatial augmented reality inside a headset."),
]

SEEDS = {"claude": 301, "openai": 302, "gemini": 303}

for rater, seed in SEEDS.items():
    rng = random.Random(seed)
    fb = list(FEEDBACK_VALS); rng.shuffle(fb)
    soc = list(SOCIAL_VALS); rng.shuffle(soc)
    st = list(SETTING_VALS); rng.shuffle(st)
    items = list(ITEMS); rng.shuffle(items)

    lines = [
        f"# Stage 3b Independent Classification Task (rater={rater}, seed={seed})",
        "",
        f"Classify each of the {len(ITEMS)} unseen learning-exercise scenarios below on **three facets**:",
        "",
        "## 1. `feedback-style` (pick ONE)",
    ]
    lines += [f"- `{k}`: {v}" for k, v in fb]
    lines += ["", "## 2. `social-mode` (pick ONE)"]
    lines += [f"- `{k}`: {v}" for k, v in soc]
    lines += ["", "## 3. `learning-setting` (pick ONE)"]
    lines += [f"- `{k}`: {v}" for k, v in st]
    lines += [
        "",
        "## Output format",
        f"Return **ONLY** valid CSV sorted by `id` (`d01`..`d{len(ITEMS):02d}`) with this exact header and {len(ITEMS)} rows (no markdown fences, no commentary):",
        "`id,feedback-style,social-mode,learning-setting`",
        "",
        "## Items",
        "",
    ]
    for row in items:
        lines.append(f"- **{row['id']}**: {row['item']}")
    (ROOT / f"delivery-prompt-{rater}.md").write_text("\n".join(lines) + "\n")
print(f"Wrote 3 independently shuffled prompts for {len(ITEMS)} items.")
