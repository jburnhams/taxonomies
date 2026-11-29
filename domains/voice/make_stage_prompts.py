#!/usr/bin/env python3
"""Write the rater prompts for one area stage's round (voice stages 2 and 3).

Usage: python3 domains/voice/make_stage_prompts.py stage-2|stage-3 round-1
One prompt per rater, values and definitions in a seeded order per rater (spec T8).
Items are the round's `items.csv` (the round-1 set of the stage's samples).
"""
import csv, random, re, sys
from pathlib import Path

D = Path(__file__).resolve().parent
STAGES = {
    "stage-2": dict(area="evaluation", seeds={"claude": 81, "openai": 82, "gemini": 83},
        facets=[("component", "Which part of an evaluation is it about?"),
                ("judge", "Who or what gives the verdict?"),
                ("reference", "What is the output set against?")],
        rules="""- in_area: `yes` if the item is about judging how close the output is (`evaluation`, defined below): listening tests, LLM judges, automatic metrics, held-out sets, splits, leakage, how a test is run and what a result may decide. `no` if another area fits better: a model or method that produces the voice is `generation` (even when its paper reports scores, unless the item's point is the scores' method); watermarks, privacy and licences are `governance`; a quality check on Jonathan's own takes before training is `preparation`. If `no`, still answer the other three with the closest values.
- component: the part of an evaluation that would have to change to change the item. What is judged (the items, held-out sets, splits, leakage, test cases, the real takes used as references): `test-material`. Whether a judge or metric can be trusted (agreement with people, biases, blind spots, calibration): `judge-quality`. How the judgement is asked for and reported (question wording, scale, pairing and order, ties, numbers of raters and items, statistics): `procedure`. What a result is allowed to decide (accept a take, compare checkpoints, choose a teacher, a milestone, the primary outcome, a reported claim): `use`. A bias found in a judge is `judge-quality`; a rule that corrects for it (show both orders) is `procedure`.
- judge: the judge whose verdict the item is about. Jonathan himself: `jonathan`. Other people: `listeners`. A language model or audio language model asked in words: `llm-judge`. A program or model that computes a score (including MOS predictors such as UTMOS, speaker verifiers, authorship embeddings used as scores): `automatic-metric`. Only if the item holds whoever judges (a held-out set or leakage rule, a statistics rule): `any-judge`.
- reference: what the output is compared with. Nothing, judged on its own (MOS, naturalness predictors, AI-text detectors, a classifier that only describes the output): `alone`. Another system's or checkpoint's output (A/B between systems, Elo, CMOS): `other-output`. Real human speech or writing, usually Jonathan's (speaker similarity to his take, the hidden reference, authorship against his messages, A/B against his real take, held-out real data): `real-reference`. What the output was asked to be (the requested style, an accent word list, an instruction, the words of the text): `request`. If the item names no comparison at all, `alone`."""),
    "stage-3": dict(area="generation", seeds={"claude": 91, "openai": 92, "gemini": 93},
        facets=[("method", "What does it change to make the output more his?"),
                ("origin", "Whose data does it learn from or copy?")],
        rules="""- in_area: `yes` if the item is about the models and methods that produce the voice (`generation`, defined below): teachers, students, voice cloning, fine-tuning, adapters, preference training, synthetic data and augmentation, prompting with examples, retrieval. `no` if another area fits better: a metric, judge or test is `evaluation`; watermarks, privacy and licences are `governance`; markup and style vocabularies are `representation`; checks and labels on his own takes are `preparation`; size, speed and cost for their own sake are `operations`. If `no`, still answer the other two with the closest values.
- method: what the item changes to make the output more his. What the model is given at run time with no training (a reference clip, zero-shot cloning, a style instruction, few-shot examples, retrieval, a style profile, refinement with a critic, search at inference): `input`. Training on target outputs (fine-tuning, adapters, LoRA, partial fine-tuning, training from scratch, distillation): `weights`. Training on choices or scores (DPO, preference optimisation, RL with a reward, learning from edits): `preference`. Making or mixing training data (synthetic data, augmentation, voice conversion, ratios, model collapse, what is kept out of the pool): `data`. The model's design (vocoder, codec, speech tokens, speaker encoder, style inputs, size): `architecture`. A model paper takes the method the item says the model is used with: a zero-shot teacher is `input`; a model the item fine-tunes is `weights`.
- origin: whose speech or text the method uses to sound like Jonathan, when used as the item says. Judge the method, not the paper's test set: a model tested on other speakers or authors but given his reference clip, his takes or his messages is `real-data` (zero-shot cloning, a benchmark of cloning from a reference clip, few-shot prompts with his texts, fine-tuning on his takes, his takes rearranged). A model's own outputs used only as the losing side of a pair or as failed drafts leave it `real-data`. So do his choices or edits on generated outputs, even when both sides are model-made: the choice is his. A model or architecture paper whose test corpus (LJ Speech, LibriTTS, VCTK) is not its point takes the data it would be trained on or given here, his: `real-data`. Judge the speech or text the method copies, not labels or captions added to it. Made by a model, including others' speech converted into his timbre: `synthetic-data`. The method itself learns from other people's corpora, speakers, authors or raters (pretraining as the point, others' expressive speech, one other speaker's corpus used to learn a style, others' speech with machine-written captions, generic preference data or rewards that are not about him): `others-data`. The item is about combining them (ratios, real plus synthetic, keeping some real data, how much of a fixed total is the target speaker's): `mixed-data`."""),
}


def main(stage, rnd_name):
    S = STAGES[stage]
    here = D / stage / "rounds" / rnd_name
    gl = (D / "glossary.md").read_text()
    entries = {m.group(2): m.group(0).strip() for m in re.finditer(r"^### (.+?) \(`([\w-]+)`\)\n.*?(?=^##|\Z)", gl, re.M | re.S)}
    fa = (D / "facets.md").read_text()
    values = {}
    for fid, _ in S["facets"]:
        m = re.search(rf"^### \w+ \(`{fid}`\)\n.*?^- \*\*Values\*\*: (.*?)$", fa, re.M | re.S)
        values[fid] = re.findall(r"`([\w-]+)`", m.group(1))
    clean = lambda e: "\n".join(l for l in e.split("\n") if not re.match(r"- \*\*(Status|Warrant|History|Example|Matches|Facet)\*\*", l)).strip()
    items = (here / "items.csv").read_text().strip()
    n = items.count("\n")
    cols = "id,in_area," + ",".join(f for f, _ in S["facets"]) + ",note"
    for name, seed in S["seeds"].items():
        r = random.Random(seed)
        qs, defs = [], []
        for fid, q in S["facets"]:
            vs = values[fid][:]; r.shuffle(vs)
            qs.append(f"- **{fid}**: {q} Values: " + ", ".join(f"`{v}`" for v in vs))
            defs += vs
        r.shuffle(defs)
        body = f"""# Rater prompt: voice taxonomy, {stage.replace('-', ' ')} ({S['area']} area), {rnd_name.replace('-', ' ')}

You are classifying {n} items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repo they come from.

Each item comes from a research repo about cloning one person's voice (Jonathan's), spoken and written: making a small local text-to-speech model that sounds like him, and a writing assistant that writes like him. An item is either one source the repo has read (its title and one-line summary) or one finding or conclusion from a topic or design doc. Columns: `id`, `item`, `from` (the source folder or doc). These items were picked because they mention the {S['area']} area; some are about another area.

For every item, answer every question with exactly one value. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself says (the source's finding, or the doc's point), not the whole document it comes from. The `from` column is part of the item: `papers/`, `specs/` and `repos/` are sources; `spoken-*.md` and `written-*.md` are topic docs; `voice-design/` is the design. The text in [brackets] at the start of a finding names its doc and heading.
{S['rules']}
- If an item names several things, classify the first one named.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
{cols}
```

## The area

{clean(entries[S['area']])}

## The questions and their values

- **in_area**: Is the item about the {S['area']} area? Values: `yes`, `no`
{chr(10).join(qs)}

## Definitions of the values

""" + "\n\n".join(clean(entries[v]) for v in defs) + "\n\n## Items\n\n```csv\n" + items + "\n```\n"
        (here / f"prompt-{name}.md").write_text(body)
        print(stage, name, len(body.split()), "words")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
