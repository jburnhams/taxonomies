"""T9 name test for the 2026-12-21 intake: new learning candidates (frames a and b) and new agents labels (frame c).
One label per fresh session, no definitions; guesses scored by Claude Opus against key ideas written here beforehand.
Run from scripts/: python3 t9new.py"""
import json, re, random
from concurrent.futures import ThreadPoolExecutor
import lib
KI = {
 "quadrilateral": "A flat shape with exactly four straight sides",
 "pentagon": "A flat shape with exactly five straight sides",
 "item generator": "Software that builds a practice question (item) from a template and checks the learner's answer",
 "template revision": "A saved, unchangeable, versioned snapshot of an exercise template",
 "template input": "Data declared as supplying words, pictures or values to an exercise template or generator",
 "word list": "A controlled table of words with attributes, used to build exercises",
 "scaffolding stage": "How much support a learner gets in a step: watching an example, aided, independent or stretch",
 "template role": "What an exercise template is scheduled for: practice, transfer, placement or diagnostic check",
 "template overlay": "A story or lesson combined with a reusable exercise template to supply its content",
 "parametric manipulative": "A teaching representation (clock, ten-frame, number line) drawn on the fly from numeric parameters, not a fixed picture",
 "artifact": "Durable content (a file, document, draft or render) produced by or handed to an agent run, with identity and provenance, not a transient message",
 "artifact revision": "One recorded step that derives a new version of an artifact from a known parent version",
 "starter": "The mechanism that supplies the first version of an artifact for an authoring run (blank, model draft, deterministic fit, existing document)",
 "acceptance policy": "The rule that decides which candidate artifact a run may expose as its outcome, and on what evidence",
 "kill switch": "A control that turns off an automated decision path at once and returns cases to the stricter path",
 "effort level": "A model-call setting from a short ordered list (low to max) for how much reasoning and tokens the model spends",
}
LABELS = {  # label -> frames
 **{l: "ab" for l in "quadrilateral pentagon".split()},
 **{l: "ab" for l in "item generator|template revision|template input|word list|scaffolding stage|template role|template overlay|parametric manipulative".split("|")},
 **{l: "c" for l in "artifact|artifact revision|starter|acceptance policy|kill switch|effort level".split("|")},
}
ALTS = {"starter": ["artifact starter", "starting artifact", "first-draft source"]}
for a, k in [("artifact starter", "starter"), ("starting artifact", "starter"), ("first-draft source", "starter")]: KI[a] = KI[k]
for a in ALTS["starter"]: LABELS[a] = "c"
T = {"a": "You are a fresh reader for a taxonomy name test. You have no glossary and no other context. The taxonomy is about learning and education: curricula, skills, and adaptive learning apps. Do not use any tools. Based only on the label, say in one or two sentences what the term most likely means.\n\nLabel: {label}\n\nReply with only your guess.",
     "b": "You are a fresh reader for a taxonomy name test. You have no glossary and no other context. The label below is a term used in teaching primary-school children (ages 4 to 11): phonics and early reading, maths, science, geography, art, music or computing. Do not use any tools. Based only on the label, say in one or two sentences what the term most likely means.\n\nLabel: {label}\n\nReply with only your guess.",
     "c": "You are a fresh reader for a taxonomy name test. You have no glossary and no other context. The taxonomy is about AI agents: models that act with tools, the harnesses that run them, prompts, and the checks and controls around them. Do not use any tools. Based only on the label, say in one or two sentences what the term most likely means.\n\nLabel: {label}\n\nReply with only your guess."}
READERS = ["claude", "neon", "opencode"]
jobs = [(r, l, f) for r in READERS for l, fs in LABELS.items() for f in fs]
def one(j):
    r, l, f = j
    a, rec, raw = lib.call(r, T[f].replace("{label}", l))
    return dict(reader=r, label=l, frame=f, guess=a.strip(), model=rec["model"], date_utc=rec["date_utc"], prompt_sha256=rec["prompt_sha256"])
with ThreadPoolExecutor(6) as ex: res = list(ex.map(one, jobs))
json.dump(res, open("../t9/guesses.json", "w"), indent=1, ensure_ascii=False)
random.seed(21); lines = []; key = {}; groups = {}
for x in res: groups.setdefault((x["label"], x["frame"]), []).append(x)
for (l, f), xs in groups.items():
    random.shuffle(xs); lines.append(f"## {l}|{f}\nKey idea: {KI[l]}")
    for n, x in enumerate(xs): L = "ABCDEFG"[n]; key[(l, f, L)] = x["reader"]; lines.append(f"{L}: {x['guess']}")
    lines.append("")
p = ("You score name-test guesses. Each label has a key idea, written beforehand, and guesses made from the label alone. Score each guess clear / partial / missed (clear: conveys the key idea; partial: related, narrower, broader or a plausible other sense; missed: a different meaning). Reason at most 15 words. Reply with only JSON: heading (as written after `## `) -> {letter: [score, reason]}.\n\n" + "\n".join(lines))
a, rec, raw = lib.call("claude-opus", p)
a = re.sub(r"^```(?:json)?|```$", "", a.strip(), flags=re.M).strip(); d = json.loads(a)
out = {}
for (l, f, L), r in key.items():
    v = d[f"{l}|{f}"][L]; out.setdefault(f"{l}|{f}", {})[r] = {"score": v[0], "why": v[-1]}
json.dump(out, open("../t9/scores.json", "w"), indent=1, ensure_ascii=False)
for k, v in out.items(): print(k, {r: x["score"] for r, x in v.items()})
