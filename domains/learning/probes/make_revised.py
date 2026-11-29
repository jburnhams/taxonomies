#!/usr/bin/env python3
"""Write probes/revised.csv: the one revision of every draft on the three judges' notes (M9 step 3).

Each row keeps its draft's id with `w` for `d`, its kind, target, doc and cites. A rewrite
follows the judges' rewrites closely; where the judges found the passage too short for a fact
the doc does give (the score, the 317 experiments), the passage is widened instead, and the
script fails if a passage is not in learning-research. Usage, from this folder:

    python3 make_revised.py /path/to/learning-research > revised.csv
"""
import csv, sys
from pathlib import Path

HERE = Path(__file__).parent
LR = Path(sys.argv[1])
H = {r["id"]: r["draft"][: r["draft"].index("] ") + 2] for r in csv.DictReader(open(HERE / "drafts.csv"))}
# id: (draft text after the heading, widened passage or None to keep the draft's)
R = {
    "d01": ("Recalling an answer beat studying it again (g = 0.50 over 159 effects); when first recall was 50% or below, the effect was 0.73 with feedback and 0.03 without.", None),
    "d02": ("Across 317 experiments, spreading practice out beat doing it all at once however long the learning had to last, and the longer the wait before the test, the longer the best gap between practice sessions.", None),
    "d03": ("Gaps that grow from one review to the next did no better than gaps that stay fixed.", None),
    "d04": ("Grade 7 pupils were just as accurate during practice when their maths homework mixed kinds of problem, but did better on tests a day later (d = 0.42) and 30 days later (d = 0.79).", None),
    "d05": ("Half-life regression cut prediction error by at least 45% against a Leitner box.", None),
    "d06": ("The best rate of review for an item is proportional to its chance of being forgotten, with observational support from Duolingo.", None),
    "d07": ("Without prompt feedback on a multiple-choice question, learners learn its wrong options.", None),
    "d08": ("Reinforcement-learning sequencing won on flashcard-style tasks with a memory model (11 of 14 studies) and lost on interdependent content (0 of 8).", None),
    "d09": ("In a review of 128 experiments, tangible rewards for taking part lowered interest more in children (-0.43 and -0.46) than in college students (-0.21).", None),
    "d10": ("Playing a learning game alone with no competition had an effect of 0.45, against -0.06 for competitive solo play.",
            "games g = 0.33 over non-game teaching, ages 6-25; single sessions 0.08 vs multiple 0.44; solo with no competition 0.45, competitive solo -0.06"),
    "d11": ("Young children cannot judge what they know (in Grade 1 they skip items they do not know), so a child's choice should be between two good options, not a choice of how hard.", None),
    "d12": ("The all-time score is a tally-style reward: before adding streaks, test whether it changes how much children play when they can choose, and have no leaderboard or comparison with other learners.",
            "The all-time score per learner is a contingent, tally-style reward: test whether it changes free-choice play (H5) before adding streaks; no leaderboard or comparison with other learners."),
    "d13": ("The average effect of feedback was 0.79, but 32% of effects were negative; feedback on the task, process and self-regulation worked, and praise gave only 0.12-0.14.", None),
    "d14": ("The ICO's standard 5 forbids data-driven features that make it hard for a child to stop.", None),
    "d15": ("For pre-readers, words should be spoken with the pictures rather than shown as on-screen text, resting on the multimedia findings for modality (1.00), coherence (0.86) and redundancy (0.10).", None),
    "d16": ("Profiling is to be off by default unless it is \"completely intrinsic\" to the service, a phrase the ICO reads narrowly, or there is a compelling reason.", None),
    "d17": ("WCAG 2.2 requires a way to do every drag with a single pointer without dragging, and targets of at least 24 by 24 px (44 at AAA).", None),
    "d18": ("WHO advises no screen time under 2 and at most an hour a day at 2-4, as strong recommendations resting on very low-quality evidence.", None),
    "d19": ("Only 16% of countries guarantee data privacy in education by law, and 89% of 163 pandemic-era products could track children.", None),
    "d20": ("Free apps were more distracting, through adverts and rewards for every tap.", None),
    "d21": ("Cheers say what the child got right, and only a tap that answers the question can earn a reward.", None),
    "d22": ("GraphoGame worked with an adult, not alone.", None),
    "d23": ("For 1,354 adults, the best gap before a review was about 20% of the time until the test when it was a few weeks away and 5-7% when it was a year away, and too short a gap cost more than too long.", None),
    "d24": ("College students who kept retrieving items after first recalling them correctly remembered about 80% a week later, against 33-36% when the items were dropped.", None),
    "d25": ("Undergraduates learning painters' styles classified new paintings better when each painter's paintings were mixed with other painters' than when they came in a block (61% vs 35% in the first test block), yet most believed the block had worked better.", None),
    "d26": ("A model of a Leitner box predicted that adding new items too fast piles them up in the first deck and drives mastery towards zero, and a test with Mechanical Turk workers confirmed it.", None),
    "d27": ("Verbal rewards had an effect of +0.43 for college students and +0.11 (not significant) for children.", None),
    "d28": ("Of the 317 spacing experiments, 85% were with young adults, only 29 comparisons involved preschool children, and none tested children over long intervals.",
            "317 experiments: spaced beat massed at every retention interval; the best gap grows with the interval; 85% young adults, 29 preschool comparisons, no long-interval child data"),
    "d29": ("Half-life regression without per-word features gave 12.0% more next-day activity across 3.3 million learners.", None),
    "d30": ("FSRS-6 uses 21 parameters, and its default starting estimates of memory stability run from 0.21 to 8.30 days.", None),
    "d31": ("Tapping one answer counts only as active in ICAP, above passive but below constructive and interactive.", None),
    "d32": ("Feeling capable, having a say and feeling connected to others help learners want to do an activity for its own sake, and controlling conditions weaken that.", None),
}
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["id", "from_draft", "kind", "target", "draft", "from", "cites", "source_passage"])
bad = 0
for r in csv.DictReader(open(HERE / "drafts.csv")):
    text, wide = R[r["id"]]
    p = wide or r["source_passage"]
    f = r["cites"].split("; quoted from ")[-1] if "; quoted from " in r["cites"] else r["from"]
    if p not in (LR / f).read_text():
        print("MISSING", r["id"], file=sys.stderr); bad += 1
    w.writerow(["w" + r["id"][1:], r["id"], r["kind"], r["target"], H[r["id"]] + text, r["from"], r["cites"], p])
print(len(R), "revised,", bad, "missing", file=sys.stderr)
sys.exit(1 if bad else 0)
