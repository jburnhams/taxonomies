#!/usr/bin/env python3
"""Draw the samples for one area stage of the voice taxonomy (method v1.1 M1, M2).

Usage: python3 domains/voice/sample_area.py evaluation|generation ../voice-research > domains/voice/stage-N/items.csv

Reuses stage 1's item unit (sample.py). Population of an area stage:
- every finding in the area's own docs (AREA_DOCS), and
- every other finding whose doc heading names the area (HEAD_KW), and
- every source whose title or "In one line" names the area (SRC_KW).
Matching words, not meaning, lets in some items from other areas; raters answer `in_area`
first and those items are left out of the stage's scores (as in prompts stage 2).
Seeded draw as in stage 1, so every set has the same mix of sources and findings.
"""
import csv, importlib.util, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("s1", HERE / "sample.py")
s1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s1)

SEED = 20261128
AREAS = {
    "evaluation": dict(
        stage="stage-2", prefix="e",
        docs={"spoken-evaluation.md", "written-evaluation.md"},
        head=r"\b(evaluat\w*|judg\w*|metrics?|listening|MOS|held[- ]out|splits?|leak\w*|benchmarks?|baselines?|similarity|verif\w*)\b",
        src=r"\b(evaluat\w*|judg\w*|metrics?|MOS|MUSHRA|listening test|benchmark\w*|assessment|naturalness predict\w*|similarity|verif\w*|WER|detect\w*|rater|raters|preference test|good practices)\b"),
    "generation": dict(
        stage="stage-3", prefix="g",
        docs={"spoken-teachers.md", "spoken-student.md", "spoken-synthetic-augmentation.md", "written-methods.md"},
        head=r"\b(teachers?|students?|clon\w*|fine[- ]tun\w*|adapt\w*|LoRA|synthe\w*|augment\w*|generat\w*|preference|DPO|RL\b|reward|retriev\w*|few[- ]shot|prompting|distill\w*|voice conversion)\b",
        src=r"\b(TTS|text[- ]to[- ]speech|speech synthesis|synthesi\w*|clon\w*|fine[- ]tun\w*|adapt\w*|LoRA|voice conversion|codec|vocoder|generat\w*|preference optim\w*|DPO|RLAIF|reward|retriev\w*|personali[sz]\w*|style transfer|few[- ]shot|in-context|distill\w*|language model\w* (writing|assistant))\b"),
}
SETS = [("", 40), ("t", 12), ("r", 40), ("h", 40), ("f", 40)]  # build, bare-facet test, round-1 test, held (round 2), fresh (round 3)


def population(area, root):
    a = AREAS[area]
    head, src = re.compile(a["head"], re.I), re.compile(a["src"], re.I)
    srcs = [x for x in s1.sources(root) if src.search(x[1])]
    fnd = []
    for x in s1.findings(root):
        h = re.match(r"\[([^\]]*)\]", x[1])
        if x[2] in a["docs"] or (h and head.search(h.group(1).split(" / ", 1)[-1])):
            fnd.append(x)
    return srcs, fnd


def main(area, path):
    a = AREAS[area]
    srcs, fnd = population(area, Path(path))
    rnd = random.Random(SEED)
    pools = [srcs, fnd]
    for p in pools:
        rnd.shuffle(p)
    dealt = [x for _, _, x in sorted(((i + 0.5) / len(p), k, x) for k, p in enumerate(pools) for i, x in enumerate(p))]
    w = csv.writer(sys.stdout)
    w.writerow(["id", "item", "kind", "from"])
    i = 0
    for pre, n in SETS:
        for k in range(n):
            if i >= len(dealt):
                break
            kind, text, frm = dealt[i]
            w.writerow([f"{a['prefix']}{pre}{k + 1:02d}", text, kind, frm])
            i += 1
    print(f"{area}: {i} of {len(dealt)} drawn ({len(srcs)} sources, {len(fnd)} findings)", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "../voice-research")
