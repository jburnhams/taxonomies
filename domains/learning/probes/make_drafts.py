#!/usr/bin/env python3
"""Write probes/drafts.csv: written probe items for the values still short after round 3 (M9 step 2).

Each draft restates one passage of learning-research, quoted verbatim in `source_passage`; the
script fails if a passage is not in the file it names. Usage, from this folder, with
learning-research checked out at c1a68ff:

    python3 make_drafts.py /path/to/learning-research > drafts.csv

`kind` is `target` (written for `target`) or `near` (a near miss written to sit next to
`target` and belong elsewhere). Neither column is shown to the judges or the raters.
"""
import csv, sys
LR=sys.argv[1].rstrip("/") + "/"
H={"L1":"[Memory and practice effects for children of about 3 to 7 (L1) / Evidence] ",
   "L1F":"[Memory and practice effects for children of about 3 to 7 (L1) / For Flashtap] ",
   "L3":"[Instruction, scaffolding and feedback (L3) / Evidence] ",
   "L6":"[Sequencing and review scheduling (L6) / Evidence] ",
   "L8":"[Motivation and engagement for young children (L8) / Evidence] ",
   "L8F":"[Motivation and engagement for young children (L8) / For Flashtap] ",
   "L10":"[Child safety, privacy, screen time and accessibility (L10) / Evidence] ",
   "L10F":"[Child safety, privacy, screen time and accessibility (L10) / For Flashtap] "}
DOC={"L1":"learning-memory-practice.md","L3":"learning-instruction-feedback.md","L6":"learning-sequencing-scheduling.md",
     "L8":"learning-motivation.md","L10":"learning-safety-privacy.md"}
# id, kind, target, head, draft, cites (where in learning-research), passage file, passage (verbatim)
D=[
# practice: targets
("d01","target","practice","L1","Recalling an answer beats studying it again (g = 0.50 over 159 effects), but when first recall is 50% or below it helps only with feedback: 0.73 with it, 0.03 without.","papers/rowland-2014-testing-effect Tables 1-3","L1","Testing beats restudy, g = 0.50 over 159 effects; 0.73 with feedback, 0.03 without feedback when initial recall is 50% or below"),
("d02","target","practice","L1","Across 317 experiments, spaced practice beat massed practice at every retention interval, and the best gap grew with how long the learning had to last.","papers/cepeda-2006-distributed-practice","L1","317 experiments: spaced beat massed at every retention interval; the best gap grows with the interval"),
("d03","target","practice","L1","Gaps that grow from one review to the next did no better than gaps that stay fixed.","cepeda-2006 Table 8; roediger-2006 p. 191","L1","Expanding gaps no better than fixed (cepeda-2006 Table 8; roediger-2006 p. 191)."),
("d04","target","practice","L1","Mixing kinds of problem in Grade 7 maths homework gave d = 0.42 a day later and 0.79 a month later, though accuracy during practice was the same.","papers/rohrer-2015-interleaved-rct","L1","interleaved maths homework, Grade 7, d = 0.42 at 1 day and 0.79 at 30 days with equal practice accuracy"),
# practice: near misses (sequencing, learner-model, instruction)
("d05","near","practice","L6","A model that predicts when each word will be forgotten (half-life regression) cut its prediction error by at least 45% against a Leitner box.","papers/settles-2016-half-life-regression","L6","half-life regression cut error by at least 45% against Leitner"),
("d06","near","practice","L6","The best rate of review for an item is proportional to its chance of being forgotten, with observational support from Duolingo.","papers/tabibian-2019-memorize","L6","optimal review rate proportional to the chance of forgetting, observational support from Duolingo"),
("d07","near","practice","L3","When a multiple-choice question is not followed promptly by the right answer, learners come to believe its wrong options.","papers/roediger-2006-test-enhanced Table 4","L3","Without prompt feedback, multiple-choice lures are learned"),
("d08","near","practice","L6","Reinforcement-learning policies that choose the next activity won in 11 of 14 studies of flashcard-style tasks with a memory model, and in none of 8 with interdependent content.","papers/doroudi-2019-rl-sequencing","L6","winning with flashcard-style tasks plus memory models (11 of 14) and losing for interdependent content (0 of 8)"),
# engagement: targets
("d09","target","engagement","L8","Tangible rewards promised for taking part lowered interest in a task more in children (-0.43) than in college students (-0.21), over 128 experiments.","papers/deci-1999-rewards-meta","L8","128 experiments; engagement-contingent tangible rewards -0.43/-0.46 in children vs -0.21 in college students"),
("d10","target","engagement","L8","In learning games, playing alone with no competition did best (g = 0.45) and competing in solo play did worst (-0.06).","papers/clark-2016-digital-games-meta","L8","solo with no competition 0.45, competitive solo -0.06"),
("d11","target","engagement","L8","Young children cannot judge what they know, so a child's choice should be between two good options, not a choice of how hard.","papers/metcalfe-2005-proximal-learning","L8","young children cannot judge what they know (Grade 1 children skip unknown items; [papers/metcalfe-2005-proximal-learning](papers/metcalfe-2005-proximal-learning/)), so choice should be between two good options, not of difficulty"),
("d12","target","engagement","L8F","Before adding streaks, test whether the all-time score changes how much a child chooses to play; no leaderboard and no comparison with other learners.","learning-motivation.md, For Flashtap 1","L8","test whether it changes free-choice play (H5) before adding streaks; no leaderboard or comparison with other learners"),
# engagement: near misses (instruction, governance)
("d13","near","engagement","L3","Feedback raises achievement by 0.79 on average, but 32% of its effects are negative, and praise adds only 0.12-0.14.","papers/hattie-2007-feedback","L3","Feedback: average 0.79 but 32% of effects negative; task, process and self-regulation work, praise 0.12-0.14"),
("d14","near","engagement","L8","The ICO's standard 5 forbids data-driven features that make it hard for a child to stop.","specs/ico-childrens-code pp. 55-57","L8","ICO standard 5 forbids data-driven features that make it hard to stop"),
("d15","near","engagement","L3","For pre-readers, words should be spoken beside the pictures, not shown as on-screen text (modality effect d = 1.00).","papers/mayer-2014-multimedia","L3","modality 1.00, coherence 0.86, redundancy 0.10 ([papers/mayer-2014-multimedia](papers/mayer-2014-multimedia/)): spoken words with pictures, not on-screen text, for pre-readers"),
# governance: targets
("d16","target","governance","L10","Profiling is to be off by default unless it is \"completely intrinsic\" to the service, a phrase the ICO reads narrowly, or there is a compelling reason.","specs/ico-childrens-code p. 83","L10","profiling off by default unless \"completely intrinsic\" (read narrowly, p. 83) or a compelling reason"),
("d17","target","governance","L10","WCAG 2.2 needs a single-pointer alternative to dragging and touch targets of at least 24 by 24 px (44 at AAA).","specs/wcag-2.2","L10","WCAG 2.2 SC 2.5.7 single-pointer alternative to dragging; 2.5.8 targets at least 24 x 24 px (44 at AAA)"),
("d18","target","governance","L10","WHO advises no screen time under 2 and at most an hour a day at 2-4, strong recommendations resting on very low-quality evidence.","specs/who-2019-under-5-screen","L10","WHO: no screen time under 2, at most 1 hour a day at 2-4, \"less is better\"; strong recommendations on very low-quality evidence"),
("d19","target","governance","L10","Only 16% of countries guarantee data privacy in education by law, and 89% of 163 pandemic-era products could track children.","reviews/unesco-gem-2023-technology","L10","only 16% of countries guarantee data privacy in education by law; 89% of 163 pandemic-era products could track children"),
# governance: near misses (engagement, instruction)
("d20","near","governance","L8","Free apps were more distracting than paid ones, through adverts and rewards for every tap.","papers/meyer-2021-apps-four-pillars","L8","free apps more distracting, through adverts and rewards for every tap"),
("d21","near","governance","L8F","Cheers name what was right, and no tap that is not an answer earns a reward.","learning-motivation.md, For Flashtap 2","L8","Cheers name what was right; no reward for a tap that is not an answer."),
("d22","near","governance","L8","GraphoGame worked when an adult was with the child, not when the child played alone.","reviews/unesco-gem-2023-technology p. 78","L8","GraphoGame worked with an adult, not alone"),
# adult: targets
("d23","target","adult","L1","In 1,354 adults, the best gap before a review was about 20% of the retention interval for a few weeks, falling to 5-7% for a year, and too short cost more than too long.","papers/cepeda-2008-spacing-ridgeline","L1","Best gap about 20% of the retention interval for a few weeks, falling to 5-7% for a year; too short costs more than too long (1,354 adults"),
("d24","target","adult","L1","College students who kept retrieving a word pair after first recalling it remembered about 80% a week later, against 33-36% when it was dropped.","papers/karpicke-2008-retrieval","L1","Repeated retrieval after the first correct recall: about 80% at a week vs 33-36% when items were dropped (college students"),
("d25","target","adult","L1","Undergraduates learning painters' styles classified new paintings better after interleaved study than blocked (61% vs 35%), yet most believed blocking had worked better.","papers/kornell-2008-spacing-induction (In one line)","K","Undergraduates learning 12 painters' styles from 6 paintings each classified new paintings better when the paintings were interleaved with other painters' than when one painter's came in a block (61% vs 35% in the first test block, d = 0.99), yet most of them believed blocking had worked better"),
("d26","target","adult","L6","A queue model of a Leitner box predicted, and a test with Mechanical Turk workers confirmed, that adding new items too fast piles them up in the first deck and mastery falls towards zero.","papers/reddy-2016-unbounded-learning","L6","a Leitner queue model predicts, and a Mechanical Turk test confirmed, that introducing new items too fast piles them in deck 1 and mastery falls towards zero"),
# adult: near misses (mixed-age, unstated)
("d27","near","adult","L8","Verbal rewards raised college students' interest (+0.43) but not children's (+0.11, not significant).","papers/deci-1999-rewards-meta","L8","verbal rewards +0.43 for college, +0.11 (not significant) for children"),
("d28","near","adult","L1","Of the 317 spacing experiments, 85% were with young adults and 29 comparisons with preschool children, and none tested children over long intervals.","papers/cepeda-2006-distributed-practice","L1","85% young adults, 29 preschool comparisons, no long-interval child data"),
("d29","near","adult","L6","Half-life regression without per-word features gave 12.0% more next-day activity across 3.3 million Duolingo learners.","papers/settles-2016-half-life-regression","L6","the version without per-word features gave +12.0% next-day activity across 3.3M learners"),
("d30","near","adult","L6","FSRS-6 has 21 parameters, and its default first stabilities run from 0.21 to 8.30 days.","repos/fsrs-algorithm-wiki","L6","FSRS-6 has 21 parameters, default first stabilities 0.21-8.30 days"),
# second batch (review, 2026-11-29): two more near misses, so near misses are half (16 of 32)
("d31","near","engagement","L3","In ICAP's order, interactive beats constructive, constructive beats active and active beats passive, and tapping one answer is active.","papers/chi-2014-icap","L3","ICAP: Interactive > Constructive > Active > Passive; tapping one answer is Active"),
("d32","near","governance","L8","Competence, autonomy and relatedness support a learner's own wish to play, and controlling settings undermine it.","papers/ryan-2000-sdt","L8","Competence, autonomy and relatedness support intrinsic motivation; controlling contexts undermine it"),
]
SRC={"K":"papers/kornell-2008-spacing-induction/README.md","R":"papers/reddy-2016-unbounded-learning/README.md"}
w=csv.writer(sys.stdout,lineterminator="\n")
w.writerow(["id","kind","target","draft","from","cites","source_passage"])
bad=0
for i,k,t,h,d,c,pf,p in D:
    f=SRC.get(pf) or DOC[pf]
    if p not in open(LR+f).read(): print("MISSING",i,file=sys.stderr); bad+=1
    w.writerow([i,k,t,H[h]+d,DOC[h.rstrip("F")],(c if pf in DOC else c)+("" if pf in DOC else f"; quoted from {f}"),p])
print(len(D), "drafts,", bad, "missing", file=sys.stderr)
sys.exit(1 if bad else 0)
