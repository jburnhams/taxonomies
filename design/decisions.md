# Decisions for Jonathan

**In one line**: nineteen choices that the process and spec depend on and that only
Jonathan can make; the six needed before the first domain were decided on 2026-11-25,
and thirteen can wait.

**Status**: fourteen decided (J1, J2, J5-J8 on 2026-11-25, J14 and J23 on 2026-11-26, J27-J32 on 2026-11-27), twelve open; seven more proposed
(J20-J22, J24-J26 and J33, method v1.1), 2026-11-26 and 2026-11-27.
[`process.md`](./process.md) and [`spec.md`](./spec.md) follow the decisions, and follow
the recommendation for each open row so they read as a whole. Rejecting an open
recommendation means editing the rule or step named in its row. These include the five
open questions in [`README.md`](./README.md#open-questions) and the nine proposals in
[`source-check-2026-11-25.md`](./source-check-2026-11-25.md); this page supersedes both
lists.

Each row gives the recommendation, the stored source it rests on (paths are in
[`spec.md`](./spec.md#sources-cited)), and where it lands.

## Decided 2026-11-25 to 2026-11-27 (in the project threads)

| # | Decision | Jonathan's answer | Was recommended | What changed |
|---|---|---|---|---|
| J1 | Adopt this process and spec as the method | **Adopt as version 1**, revise after the first domain | same | spec and process status now "version 1, adopted" |
| J2 | Where a domain's taxonomy files live | **Centrally, in this repo**, `domains/<name>/`; each domain repo links to it | in each repo's `taxonomy/` (Evans p. 2) | spec §1 and process step 11. Trade-off recorded in spec §1: the vocabulary sits one link from the work, so T12 (alias drift) is the check that agents use it |
| J5 | Agreement target | **κ ≥ 0.6 on every facet** | same (Wan et al. §5.3.2, Table 2) | none; already in spec T8 |
| J6 | Who the two raters are | **Two model families** (for example Claude and another vendor's model) | Jonathan plus a model | spec T8 and process steps 8 and the light version. With no human rater, T9 (fresh reader) and Jonathan's veto are the human checks |
| J7 | Sample sizes | **Build from 30-60 items, test on 30 fresh items per round**; light version under ~30 items | same; still no stored source (Tullis and Wood 2004 in `to-fetch.md`) | none |
| J8 | Who has the final say | **Agents approve, Jonathan can veto**: an agent approves changes that pass T1-T6 with a logged reason; Jonathan is the named owner, reviews the changelog, can reverse anything and settles disputes | Jonathan approves every change | spec G1, G2 and the `scope.md` Owner field; process steps 1, 3, 6, 10, 12 and the tables. Departs from Z39.19 §11.3.1.1 (editor reviews each term); the veto and logged reasons keep it checkable |
| J14 | What "agent" means in the prompts glossary | **A model configured to act** (prompt and tools, in a loop; Keel's sense). Products such as Claude Code and Codex are harnesses; sub-agent and reviewer are roles | same (proposal 6) | `domains/prompts/glossary.md` kernel entries; OntoClean §8.3 |
| J23 | Pass rule with three raters | **Fleiss' κ ≥ 0.6 on every facet across all three, and Cohen's κ ≥ 0.6 between the two raters not from the family that drafted the definitions** (method v1.1 M4) | same | spec T8 when v1.1 is folded in; `domains/prompts/scope.md` already uses it |
| J27 | Where term requests live (growth R1) | **GitHub issues in this repo** (label `term-request`, form in `.github/ISSUE_TEMPLATE/`), logged in `domains/<name>/requests.md` with an outcome and date; the intake comments the outcome and closes the issue | a `term-requests.md` file in each domain repo | `design/growth.md`, `tools/term.py intake`, the client `CLAUDE.md` files; file inbox removed from prompts and ux-research |
| J28 | When an agent may approve a requested term (R3) | **At the next review once T1-T6 pass, one other-family fresh reader guesses it (T9) and two docs use it**; facet values wait for a round | same | `design/growth.md` R3; spec G1, G3 when folded in |
| J29 | Approving breaking operations (R4, R5) | **An agent approves rename, merge, deprecate; split, move or boundary change of an approved facet value needs a round on that facet first**; every breaking operation in an in-use domain named for Jonathan's veto | same | R5; spec G4, G5 when folded in |
| J30 | Glossary versions for clients (R6) | **Changelog dates**; breaking lines end `Breaking: ...`; domain repos catch up at their next pass (amends G6 across repos) | same | R6; spec §6, G6, T12 when folded in |
| J31 | When intake runs (R7) | **At each review, at the start of any thread on a domain, and a weekly scheduled task on Tuesday mornings** | same | R7; the scheduled task in the Taxonomies project |
| J35 | Does warrant (how often docs use a word) decide a label when the word is ambiguous? | **No.** "The taxonomy process shouldn't overweight bad terms just because docs already say it" (2026-11-30, on request #49, where "pin" was proposed over "content-bound approval" while admitting its other senses) | the frequent word, with its other senses in a near miss | spec N2; growth R3; `domains/prompts/glossary.md` J8 item 10 |
| J32 | The client `CLAUDE.md` lines | **Keep as merged** (look up, request on a miss, clarify or change, catch up each pass), with the request now an issue | same | prompts and ux-research `CLAUDE.md` |
| J37 | The prompts domain's name, once the design left `jburnhams/prompts` | **Rename it `agents`** (2026-12-03): "prompts should now be called agents"; it covers the research in `jburnhams/prompts` and the design in `jburnhams/agent-design` | not asked; raised by Jonathan | `domains/prompts/` moved to `domains/agents/`; `tools/term.py` maps the old name to the new one; links in other domains' scope and map files; the domain changelog logs the rename as breaking for clients |
| J38 | Do we look for outside definitions before writing our own? | **Yes: adopt, narrow, invent, for every new and existing term** (2026-12-24, "agreed to all"; the aim in his words: "reusing existing datasets and systems so we dont risk reinventing and doing a worse job than experts already have") | same | `design/reuse.md` §1; T14; `domains/agents/matches.sssom.tsv` |
| J39 | May entries record a category, typed relations and outside matches? | **Yes, tried on the 44 kernel terms of agents first** (2026-12-24) | same | `design/reuse.md` §§1-3; spec §4, T13-T15 |
| J40 | Technical concepts or everyday words first? | **Technical concepts** (2026-12-24) | same | `design/reuse.md` §6 |
| J41 | What counts as a country in a quiz? | **UN members and the 2 observers, plus the 4 countries of the UK** (2026-12-24, "Agreed to all") | the usual school list | `design/places.md` |
| J42 | Whose borders do maps draw? | **De facto ones, with disputed places marked** (2026-12-24, "Agreed to all") | what Etch draws | `design/places.md` |
| J43 | Which flag shapes are drawn against? | **True proportions; 4:3 only for tiles. Etch holds the flags** (2026-12-24, "Agreed to all") | a child should learn the real shape | `design/places.md` |
| J44 | When does an outside definition count as the same, and how wide is too wide? | **The same when no example fits one but not the other; a general word is not a wider match** (2026-12-24, "Adopt it") | same | `design/reuse.md` §1; [`second-reading.md`](../domains/agents/second-reading.md); the `check-terms` prompt in strata-taxonomy |

## Proposed 2026-11-26 (prompts domain, method v1.1)

Raised while starting the prompts domain. Each is argued in
[`method-v1.1.md`](./method-v1.1.md); `domains/prompts/` follows the recommendation
while it is open. J14 was decided the same day (table above).

| # | Decision | Recommended | Rests on | Lands in |
|---|---|---|---|---|
| J20 | Build a large domain in stages (kernel and areas, then one area at a time) inside one context | Yes (M1) | Colon Classification rules 05112-05114 (a facet formula per main class); Evans pp. 2, 31; Denton §2.3 step 1; Clio §2 | process steps 1-2; spec §2 Stages field |
| J21 | Write down the item unit and population, and draw by a stored, seeded script | Yes (M2) | Denton §2.3 step 1; Wan et al. §5.2.2 | process step 2 |
| J22 | Test sample at least 30 and at least 5 per value of the largest facet | Yes (M3); 60 for prompts stage 1 | prior knowledge ⚠ (Tullis and Wood 2004 not stored); spec T8 "every value used" | process step 2; spec T8 |
| J24 | With three raters, two-of-three is the round's label; three-way splits go to Unsorted | Yes (M5) | Wan et al. §4.2 (voting or deliberation); Z39.19 §11.2.2 | spec T7, T8 |
| J25 | Rules for a rater run through an agent CLI (empty folder, read-only, record CLI and model) | Yes (M6) | spec T8 ("using only"); reasoning | process step 8 |
| J26 | An item is a heading plus its opening text; raters sort the mechanism | Yes (M7) | Denton §2.3 step 4; the prompts bare-facet test | process steps 2, 5 |
| J33 | Each stage keeps a term backlog, revises earlier entries by G4 operations, and retests what it changed | Yes (M8), asked for by Jonathan 2026-11-27 | Z39.19 §11.3.1, §11.3.1.1, §11.3.1.3; Denton §2.3 step 7 | process steps 3, 10; spec §1 |
| J34 | A facet value with fewer than five test items gets probe items: quoted first, then written (half near misses), refined and shortlisted by three LLM judges blind to the facets (two of three must pass a draft), rated as an indicative probe round | **Adopted 2026-11-29** by Jonathan: "should be standard", then on the interview card "Add Claude as a third judge" | spec T8 ("every value used"); M3; reasoning | process step 8; spec T8 |
| J36 | A round opts in to a `round.json` manifest that `tools/check_round.py` checks (run records, claims against counts, word-overlap leakage, name tests scored against a stated key idea with a disposition, revised terms), and raters run through `tools/run_rater.py` | **Proposed 2026-12-03, awaiting Jonathan** (option A on #89: keep the label, harden the process) | reasoning from reviews of taxonomies #77, #78, #88, #89; Wan et al. §5.2.2, §5.3.2 | process steps 8, 9; spec T9; M6 |
| J45 | How far do we cut back Category and Relations, now that they did not help readers? | **Proposed 2026-12-25, awaiting Jonathan**: other domains get a parent and outside matches only; the fields stay on the 44 agents terms, where the reasoner uses them, and are added nowhere else. J38 (look outside first) is not affected | [the test](../domains/agents/rounds/old-vs-new/results.md): 4.2% mistakes with them, 3.4% without; J40 says to cut back | `design/reuse.md` §§2, 3, 6; spec §4 |

## Can wait until it comes up

| # | Decision | Recommended | Rests on | Lands in |
|---|---|---|---|---|
| J3 | File format | Strict markdown fields, SKOS names; generate SKOS/YAML only if a tool needs it (was open question 5) | Gruber §1 (names plus prose first); SKOS §§5, 7, 10 (field names); Z39.19 §11.1.2 (fix the format before collecting terms) | spec §1 |
| J4 | Singular or plural labels | Singular; close open question 2 | Schober Table 1, 2.3; Z39.19 §6.5.1.1 allows it; Noy and McGuinness §6.2: pick one and keep it | spec N4 |
| J9 | Whose needs win | Jonathan's first, then the agents' (proposal 8) | Hjørland §4.2c: "can never be neutral" | spec §2, process step 1 |
| J10 | When to run the process | Only when a domain is being worked in, inside that work; review monthly while active (proposal 9) | Gabriel 2023 App. E.2 (Alexander's 1971 preface); Gabriel 1996 pp. 57-60 | process steps 0, 12; spec G7 |
| J11 | No evaluative words in names | Adopt as N7 (proposal 3) | Ranganathan 1937 pp. 62-72, Canon of Reticence; Seppälä 9.4 | spec N7, T3 |
| J12 | Abbreviations | Full form preferred, abbreviation as alias unless the full form is rarely used (proposal 4) | Z39.19 §6.6.3; Schober 3.4; Hofmeister abstract; Lawrie abstract | spec N8 |
| J13 | Find facets by comparison, and test the bare facet list early | Adopt both as process steps 4 and 5 (proposals 1 and 2) | Star 1998 pp. 218-224; Kwasnik p. 41 | process steps 4, 5 |
| J15 | Default mapping between contexts | `closeMatch`; `exactMatch` only for real identity (proposal 7) | SKOS §10.4 S45 (`exactMatch` is transitive), §10.1 | spec C3 |
| J16 | Replace "confidence" with a status | `candidate` / `approved` / `deprecated` | Z39.19 §11.1.6 (candidate terms), §11.3.2.1a (retained terms). Alexander's asterisks are not stored | spec G3 |
| J17 | Rules whose best source is not stored | Keep them marked ⚠ and in force; check each when the source is fetched (Nickerson 2013, Kundisch 2022, Cohen 1960, Berlin 1992, biology codes, *A Pattern Language*) | `to-fetch.md`; the ⚠ lines in `spec.md` and `process.md` | both |
| J18 | A name for the system | None proposed yet (was open question 4). It should follow N4 to N8 | spec N rules | — |
| J19 | Build the checker script | Yes, after J1 and J3: a small script for T1 to T6 and T12, run in each domain repo | Z39.19 §11.4.6 (error checking a system "should" do) | spec §10, process step 11 |

## What changed from the first draft

- **Kappa target 0.7 → 0.6** (J5). Reading TnT-LLM's agreement tables showed expert
  human annotators below 0.7 on one of two taxonomies.
- **Depth cap dropped** (spec S5). "At most three levels" rested on Berlin 1992, which is
  not stored; it is replaced by Noy and McGuinness's sibling and new-level rules.
- **Confidence levels → status** (J16). Alexander's asterisks are not stored; Z39.19's
  candidate terms are, and they do the same job.
- **Governance and tests are now written out** (spec §§9-10). Z39.19 §11 (construction,
  testing, maintenance), not read in the first pass, supplies most of them: candidate
  terms, history notes, merge and split, deprecation, and the error checks.
