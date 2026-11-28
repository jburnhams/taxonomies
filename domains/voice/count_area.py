#!/usr/bin/env python3
"""Count candidate words for an area stage (process step 3).

Usage: python3 domains/voice/count_area.py evaluation|generation ../voice-research
Prose counted as in harvest.md: root topic docs, voice-design/*.md (not inputs/), and source
READMEs (not stored copies such as README.upstream.md). "area" = the area's own docs
(sample_area.AREA_DOCS); "all" = everything above. Case-insensitive; uses / files.
"""
import re, sys
from pathlib import Path

WORDS = {
    "evaluation": ["MOS", "CMOS", "SMOS", "MUSHRA", "ACR", r"listening tests?", r"listeners?", r"raters?",
                   r"pairwise|A/B|forced[- ]choice", r"judg\w*", r"metrics?", r"WER|CER", r"speaker similarity|SIM-?o?\b|SECS",
                   r"UTMOS\w*|DNSMOS|NISQA|Audiobox", r"held[- ]out", r"leak\w*", r"splits?", r"hidden reference",
                   r"baselines?", r"system[- ]level", r"(utterance|sentence|clip|per[- ]clip)[- ]?level|per[- ]clip|per[- ]take",
                   r"bias\w*", r"position bias|both orders|display order", r"self[- ]preference", r"calibrat\w*",
                   r"agreement|kappa|κ|correlat\w*|SRCC|Spearman|Pearson", r"primary (outcome|test)", r"milestones?",
                   r"significan\w*|confidence intervals?|statistic\w*", r"real takes?", r"Elo|ELO", r"authorship|LUAR|stylometr\w*",
                   r"detect\w*", r"instruction[- ]following|InstructTTSEval", r"identification|hit rates?", r"rationales?",
                   r"test cases?|test sets?|test sentences?", r"benchmarks?", r"accent (test|similarity|list)", r"ownership|sounds like (me|you|him)"],
    "generation": [r"teachers?", r"students?", r"zero[- ]shot", r"voice clon\w*|clon\w*", r"fine[- ]tun\w*", r"LoRA|adapters?|PEFT",
                   r"from scratch", r"distill\w*", r"synthetic", r"augment\w*", r"voice conversion|\bVC\b", r"pseudo[- ]labels?",
                   r"vocoders?|codecs?", r"speech tokens?|tokeni[sz]er", r"speaker encoder|speaker embedding", r"reference clips?",
                   r"style instructions?|instructions?", r"preference\w*", r"DPO|GRPO|RLAIF|\bRL\b|reinforcement", r"rewards?",
                   r"inference[- ]time|search", r"retriev\w*|RAG", r"few[- ]shot|in[- ]context|examples?", r"style profiles?|profiles?",
                   r"refine\w*|critic\w*", r"prompting|model prompts?", r"real[- ]to[- ]synthetic|ratio", r"model collapse|collapse",
                   r"mix(ed)? training|mixed", r"local|on[- ]device", r"cloud", r"edits?", r"bake[- ]off"],
}


def prose(root):
    for f in sorted(root.glob("*.md")) + sorted((root / "voice-design").glob("*.md")):
        if f.name not in {"changelog.md", "to-fetch.md", "sources.md"} and "agenda" not in f.name:
            yield f
    for kind in ("papers", "specs", "repos"):
        yield from sorted((root / kind).glob("*/README.md"))


def main(area, path):
    root = Path(path)
    sys.path.insert(0, str(Path(__file__).parent))
    from sample_area import AREAS
    docs = AREAS[area]["docs"]
    texts = {str(f.relative_to(root)): f.read_text() for f in prose(root)}
    print("| Word | area docs | all | files |\n|---|---|---|---|")
    for w in WORDS[area]:
        rx = re.compile(r"\b(?:" + w + r")\b", re.I)
        n_area = sum(len(rx.findall(t)) for k, t in texts.items() if k in docs)
        hits = [len(rx.findall(t)) for t in texts.values()]
        print(f"| {w.replace('|', ', ')} | {n_area} | {sum(hits)} | {sum(1 for h in hits if h)} |")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "../voice-research")
