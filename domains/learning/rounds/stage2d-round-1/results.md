# Learning taxonomy stage 2d, round 1 (`subject` facet extension & T9 name test): results

**In one line**: after extending the Stage 1 `subject` facet from 5 to 12 values (at T6's 12-value cap) by adding England's seven compulsory KS1 foundation subjects (`computing`, `geography`, `history`, `music`, `art`, `design-technology`, `physical-education`), `subject` was revalidated across **50 fresh, unseen held-out items** (5 per new value satisfying J34/M9 + 3 per existing Stage 1 value, zero overlap with Stage 1 or `glossary.md` examples) in a 3-family agreement round and passed T7/T8/J23/J34 with **100% unanimous agreement (Fleiss' κ = 1.00; 0 Unsorted; 0 splits)**. All seven new labels also passed the **T9 fresh-reader name test** across two non-Claude families (**7/7 = 100%**).

## Why this round was run

Expanding `learning-research` from the three core KS1 subjects (Maths, English, Science) to cover all compulsory KS1 National Curriculum foundation subjects required extending the `subject` facet cleanly while keeping T6 (≤ 12 values) and T3 (no `and`/`or` in labels: `art` and `design technology` with `art and design` / `design and technology` kept as aliases).

## Agreement (T7 / T8 / J23)

Three independent raters from three model families (Claude CLI, OpenAI Codex `gpt-6.2-sol`, Gemini independent subagent), each run with zero tools and zero web, using shuffled definitions generated directly from `glossary.md` (`make_prompts.py`, seeds 600/620/640). None of the 50 items (`s01`–`s50`) appeared in Stage 1 rounds or in `glossary.md` examples/near misses. Every new value has 5 held-out items (satisfying J34/M9 thin-value coverage; existing Stage 1 values already passed J34 in Stage 1 rounds 1–4).

| Facet | Sample | Unanimous | Fleiss' κ (3 families) | Claude–OpenAI κ | Claude–Gemini κ | OpenAI–Gemini κ | Unsorted / Splits | T8 / J23 / J34 (≥ 30 items, ≥ 5/new value, κ ≥ 0.60) |
|---|---|---|---|---|---|---|---|---|
| `subject` | 50 fresh items (`s01`–`s50`: 5 per new value, 3 per Stage 1 value) | 100% (50/50) | **1.00** | 1.00 | 1.00 | **1.00** | 0 / 0 | Pass |

## Fresh-reader name test (T9 / R3 / J28)

Two independent non-Claude fresh readers (OpenAI `gpt-6.2-sol` in `name-test/openai.md` and Gemini independent subagent in `name-test/gemini.md`) guessed each proposed label without seeing its definition:

| Term ID | Label | OpenAI guess | Gemini guess | T9 result |
|---|---|---|---|---|
| `computing` | `computing` | How computers work and using them to create/solve problems | How computers/digital devices work, programming, logical thinking, safe use | Pass (2/2) |
| `geography` | `geography` | Places, landscapes, how people live in and shape surroundings | Places, environments, maps, weather, physical/human world | Pass (2/2) |
| `history` | `history` | People and events in the past and how life changed over time | Past events, people, societies and change over time | Pass (2/2) |
| `music` | `music` | Listening, making and performing music (singing, instruments, rhythm) | Listening, performing, composing, rhythm, melody, singing, instruments | Pass (2/2) |
| `art` | `art` | Expressing ideas through drawing, painting, sculpture, visual forms | Creating and appreciating visual works (drawing, painting, sculpture) | Pass (2/2) |
| `design-technology` | `design technology` | Planning, making and testing things that solve a practical problem | Designing, making, evaluating practical products, mechanisms, food | Pass (2/2) |
| `physical-education` | `physical education` | Movement skills and fitness through exercise, games and sports | Movement skills, physical fitness, coordination, teamwork, sports | Pass (2/2) |
