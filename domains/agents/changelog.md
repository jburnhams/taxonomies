# Agents taxonomy: changelog

Every change as a named operation (spec G4), newest day first. The approving agent is
named on each line (G1); Jonathan can reverse any of them.


## 2026-12-29

**3 requested terms approved (J28, weekly intake, branch `claude/term-intake-2026-12-29`).** Nothing breaking: status only.
- **approve** `effort-level`, `artifact`, `acceptance-policy`. Each was requested by an issue, was read clearly by a non-Claude reader in the 2026-12-21 name test and missed by no non-Claude reader, and is used in two or more docs in prompts or agent-design. Approved by: Claude (J28).

## 2026-12-25

- **record** the test of old entries against new ([`rounds/old-vs-new/`](./rounds/old-vs-new/results.md)): Category and Relations did not
  lower mistakes or disagreements. No entry changed. The fields stay on these 44 terms and are added nowhere else (J45).

## 2026-12-24

Second, blind reading of the 44 kernel terms by another model, and the 16 differences settled
([`second-reading.md`](./second-reading.md)). No label, ID, alias or definition changed, so nothing breaks for clients.

- **rematch** `mcp-app` from adopted to narrowed, and `transcript` from nothing found to narrowed. `compaction` stays narrowed, on
  the Agent Client Protocol's compaction instead of OpenTelemetry's flag. Now 5 adopted, 30 narrowed, 9 with nothing found.
  Proposed by: Claude, from Gemini's reading.
- **recategorise** `mcp-app` and `hook` as `program`, and `tool-surface` as `unsorted`. Proposed by: Claude, from Gemini's reading.

**Parents recorded for definitions that already named one (T4).** No label, ID or alias changed and no term covers more or less than before, so nothing breaks for clients.

- **redefine** (parent recorded) `retrieval` under `supply`, `blocking-monitor` under `second-model` and `content-bound-approval` under
  `approval`. Each parent leaves the entry's Related, since a pair is never both (T1). For `content-bound-approval` the action
  allowed is the run's use of the approved content. Proposed by: Claude. Approved by: Claude (J8).
- **redefine** (clarified, non-breaking) `kill-switch`: "a switch", not "a control", which here is the area `control`. Proposed by: Claude. Approved by: Claude (J8).
- **record** `agent` still starts "a model configured to act", so T4 still warns. It is not a kind of `language-model`, but the
  words are Jonathan's own (J14), so the change is his to make.

First trial of [`design/reuse.md`](../../design/reuse.md) (J38-J40) on the 44 kernel terms. No label, ID, alias or
definition changed, so nothing breaks for clients.

- **add** matches to outside sources ([`matches.sssom.tsv`](./matches.sssom.tsv)): 6 adopted (`effort-level`, `mcp`,
  `mcp-server`, `mcp-app`, `skill`, `context-window`), 28 narrowed, 10 with nothing found (`model-capability`, `transcript`,
  `artifact-starter`, `hook`, `orchestrator`, `steer`, `trigger`, `self-verification`, `attendance`, `harness-richness`).
  First reader only; a second, independent reader is still to do the same terms. Proposed by: Claude.
- **add** Category to all 44. `sandbox` and `artifact-starter` are `unsorted`: a sandbox is a place things run in, and
  "artifact starter" covers an empty file, a draft and a fitting method, which may be more than one concept.
  `agent-tool`, `model-provider` and `language-model` as `program` are the least certain. Proposed by: Claude.
- **relate** 39 typed links between terms; 28 mentions in Related fields are replaced by them. 45 mentions stay
  because no published relation in the list says what they mean. Proposed by: Claude.
- **redefine** (corrected, non-breaking) `attendance` and `harness-richness`: Kind is `property`, not `thing`, as their
  definitions already said. Proposed by: Claude. Approved by: Claude (J8).
- **record** for the next pass: the definition of `agent` starts "a model configured to act", which reads as if an agent were a
  kind of model. The records say it has a model as a part. T4 now warns of it.

## 2026-12-21

- **add** `effort-level` as `candidate` (request #204, model calling). "reasoning effort" is an alias. Proposed by: Claude. Approved by: Claude (R3). Non-breaking.
- **add** `kill-switch` as `candidate` (request #203, control). Proposed by: Claude. Approved by: Claude (R3). Non-breaking.
- **add** `acceptance-policy` as `candidate` (request #198, verification). Proposed by: Claude. Approved by: Claude (R3). Non-breaking.
- **add** `artifact-revision` as `candidate` (request #197). Proposed by: Claude. Approved by: Claude (R3). Non-breaking.
- **add** `artifact-starter` as `candidate`, with "starter" as an alias (request #196). Label on J8 item 14 for Jonathan's veto. Proposed by: Claude. Approved by: Claude (R3). Non-breaking.
- **add** `artifact` as `candidate` (request #195). Proposed by: Claude. Approved by: Claude (R3). Non-breaking.

## 2026-12-18

- **add** `sleep-time-compute` as `candidate` (request #193, context area). Label on J8 item 13 for Jonathan's veto. Proposed by: Claude. Approved by: Claude (R3). Non-breaking.

## 2026-12-16

- **add** `model-capability` as `candidate` (request #189, model calling). Label on J8 item 12 for Jonathan's veto. Proposed by: Claude. Approved by: Claude (R3). Non-breaking.
- **record** request #190 (role need) as a `backlog` row for model calling; the plain phrase is "required model capability". Proposed by: Claude. Approved by: Claude (R3).

## 2026-12-14

- **record** requests #176 (async tool call) and #177 (workload credential) as `backlog` rows for tool use. Proposed by: Claude. Approved by: Claude (R3).

## 2026-12-07

- **redefine** `completion-gate` (request #101): alias "completion check" added and the scope says a gate in this sense is a code check, never a wait for a person (`ask-person`; Keel's schema identifier `gate` is that wait). Label and boundary unchanged, so non-breaking. Proposed by: Claude (agent-design's prose word for it since 2026-10-23). Approved by: Claude (R4).
- **record** requests #102 (acceptance criteria) and #103 (grader validation) as `backlog` rows for the verification area. Proposed by: Claude. Approved by: Claude (R3).

## 2026-12-03

- **record** the domain is renamed `prompts` → `agents` (J37, Jonathan): the design moved from
  `jburnhams/prompts` to `jburnhams/agent-design`, and the domain covers both. Folder
  `domains/agents/`; term IDs, labels and definitions unchanged. `tools/term.py lookup prompts ...`
  and `changes prompts ...` still work and say the new name. Breaking: clients that read
  `domains/prompts/...` directly (agent-design's `tools/sync-glossary.mjs`) or name the domain in
  issues and docs switch to `agents`. Approved by: Jonathan.
- **review** agent-design (`spec/`, `content/`, `README.md`, `AGENTS.md`) with the new
  `term.py audit`: the rename list prompts approved on 2026-11-27 (allow list, handoff, steer)
  applied to text that missed it, and "LLM judge" → "second model" (the common slip in the
  client `CLAUDE.md`); other alias hits are quotes, product names, API roles or different
  senses, left as written. Proposed by: Claude.

## 2026-12-02

- **add** `attendance` and `harness-richness` (kernel) and `elicitation-responder` (control),
  all `candidate`, answering requests `issue-81`, `issue-82` and `issue-85` from
  agent-design's glossary-links pass. Labels on J8 item 11 for Jonathan's veto; the
  asker's "responder" is an alias (J35). Proposed by: Claude.
- **backlog** idempotent tool (`issue-86`), task handle (`issue-84`) and MCP elicitation
  (`issue-83`): tool use is not built; three open rows in `backlog.md`. Proposed by: Claude.

## 2026-11-30

- **add** `content-bound-approval` (issue #49), `candidate`, control area (target
  `incoming-text`, response `gate`): an approval that names its content by digest or
  exact version; alias "pin". First drafted as `pin`; Jonathan chose the label
  "content-bound approval" before merge (J8 item 10). Proposed by: Claude; label by
  Jonathan.
- **record** issues #50 (shadow mode) and #51 (workflow script) answered `backlog` (R3):
  verification, operations and coordination have no stage yet; two open rows added to
  `backlog.md`. Approved by: Claude (G1).
- **record** intake (`term.py intake --write`) and answers (R1) for the three requests
  from the 2026-11-30 prompts weekly pass, by hand at Jonathan's ask ("See new
  requests"); each issue commented and closed. Approved by: Claude (G1).

## 2026-11-28

- **record** correction to the `context-window` split below: a split is breaking by
  R5, so it carries a Breaking line, which the first entry left out (`term.py changes`
  already flagged it). Breaking: write "prompt" for the text sent to a model on one
  request, and "context window" only for its token limit. Uses such as "loaded into the
  context window" still read right and need no change. Approved by: Claude (G1).
- **record** intake answers (R1) for all nine open requests, by hand at Jonathan's ask
  ("process prompts requests / issues"); each issue commented and closed. Approved by:
  Claude (G1).
- **split** `context-window` (issue #20): new `candidate` `model-prompt`, labelled
  "prompt", for the text sent to a model on one request; alias "prompt" and "what fills
  it" move to it, and `context-window` keeps the limit. Not breaking for prompts docs;
  new writing uses "prompt" for the text. Named in the PR for Jonathan's veto (R5,
  touches label choice J8 item 5). Approved by: Claude (G1, `context-window` is
  `candidate`).
- **add** `retrieval` (issue #21), `candidate`, context area: a supply that brings kept
  items into the prompt by any of the five modes in agent-memory-learning.md §5.
  Proposed by: Claude.
- **redefine** `handoff` (issue #29): widened to an agent passing control to another
  agent inside a run; aliases "transfer", "agent transfer". Every earlier use still
  fits (R4), so not breaking. Approved by: Claude (G1); named in the PR for Jonathan's veto.
- **record** issues #23-#28 (swarm, topology, fan-out, board, vote, debate) answered
  `backlog` (R3): the coordination area has no stage yet; their `backlog.md` rows stay
  open, and the #29 row moves to "Answered by intake". Approved by: Claude (G1).
- **record** intake (`term.py intake --write`): nine open `term-request` issues logged
  in `requests.md` as `open` (#20, #21, #23-#29). Not answered here: that is the
  Tuesday intake's (R7). Approved by: Claude (G1).
- **add** 8 open rows to `backlog.md` for the coordination stage, opened by the
  prompts agent swarms deep dive (`agent-swarms.md` at prompts `1a3c84b`): swarm,
  topology, fan-out, join, board, vote, debate (issues #23-#28, R3), and agent-to-agent
  control passing (#29, a `clarify` on `handoff` for the intake first). Proposed by:
  Claude, after Jonathan asked the deep dive to "make use of and update taxonomies".

## 2026-11-27

- **decide** stage-3 facet set A (`target`, `response`), by Jonathan on the decision card,
  process step 4. **adopt** stage 3 (process step 10): `scope.md` status `in use`; the 10
  values, 16 terms and the seven revised entries `approved`. Approved by: Claude (G1), on
  Jonathan's choice; Jonathan can veto.
- **record** stage-3 round 1 (run on omarchy by the coordinator, `cc4b0e8`): Fleiss' κ
  target 0.83, response 0.80; non-Claude pair 0.75, 0.70; pass (J23). Name test 94% and
  97%, all seven revised entries right. **rename** value `grade` → "set a level" (ID
  kept); **redefine** `replay` (near miss for trace replay). `stage-3/rounds/round-1/review.md`:
  every ending condition holds apart from Jonathan's facet choice. Approved by: Claude (G1).
- **add** stage 3 (control area), `draft`: `stage-3/sample3.py`, `items.csv` (104 items
  at prompts `e7d4fb2`), `samples.md`, `count3.py`, `harvest.md`; facet set A (`target`,
  `response`) with sets B and C and a bare test in `facets.md`; 10 `candidate` value
  entries; the round-1 kit and name test in `stage-3/rounds/round-1/`; `scope.md` stage
  row and competency questions 21-27. Proposed by: Claude, after Jonathan said "Yes
  please" to stage 3.
- **add** `backlog.md` (method v1.1 M8, proposed as J33): 16 rows taken by stage 3, 8
  open. Proposed by: Claude, after Jonathan asked for new terms to be added as each
  decided concept opens more.
- **add** 16 `candidate` terms from the backlog: `escalation`, `risk-tier`,
  `risk-driver`, `allow-list`, `authority`, `blocking-monitor`, `run-budget`,
  `loop-detection`, `retry`, `replay`, `resume`, `suspension`, `completion-gate`,
  `prompt-injection`, `trust-gate`, `system-reminder`. T1-T6 clean apart from the listed
  `operations` flag. Approved by: Claude (G1).
- **redefine** `compaction` (R1: scope against `truncation`), `approval` (R4: a second
  model can approve), `permission-mode` (R5: near miss for approval policy files),
  `sandbox` (R6: near miss for worktree isolation). **split** `steer` (R2: aliases
  "system reminder", "reminder", "system-reminder" to the new `system-reminder`).
  **redefine** `handoff` (R3: alias "escalation" to the new `escalation`) and
  `precedence` (R7: alias "authority" to the new `authority`). All seven back to
  `candidate` for the stage-3 name test; [`stage-3/revision.md`](./stage-3/revision.md)
  has the reasons and the G6 list. Approved by: Claude (G1); Jonathan can veto.

## 2026-11-26

- **add** domain `prompts`: `scope.md` (draft, staged per method v1.1 M1), `harvest.md`,
  `samples.md` with `sample.py` and `items-all.csv` (192 items at prompts `a531474`),
  `facets.md` (sets A-C, bare-facet test). No glossary entries yet: they follow
  Jonathan's choice of facets (process step 4). Drafted by: Claude.
- **add** 18 `candidate` entries for set A's values to `glossary.md`; decider `model`
  renamed `working-model` before first use (label clash with area `model`). Drafted by:
  Claude; redone if Jonathan picks another set.
- **add** round-1 kit `rounds/round-1/` for three raters (Claude, OpenAI, Gemini Pro).
- **decide** facet set A (area, decider, moment): chosen by Jonathan on 2026-11-26.
- **decide** J14: `agent` = a model configured to act; Claude Code, Codex etc. are harnesses; sub-agent and reviewer are roles. Chosen by Jonathan on 2026-11-26.
- **add** 36 kernel `candidate` entries (agent, harness, agent SDK, model, model provider,
  run, session, transcript, trace, tool, tool surface, tool result, MCP, MCP server, MCP
  App, skill, plugin, hook, sub-agent, orchestrator, system prompt, context window,
  context file, compaction, memory, steer, approval, permission mode, sandbox, handoff,
  trigger, pipeline, eval, benchmark, self-verification, code review). Drafted and
  approved as candidates by: Claude; label choices 4-8 listed for Jonathan's veto.
- **rename** area values `model` "model" → "model access" and `tool` "tool" → "tool use";
  IDs unchanged. Area and decider aliases that named kernel concepts moved to them. The
  round-1 prompts were generated before this (commit `91d01cf`) and show the old labels;
  answers use IDs, so scoring is unaffected.
- **move** items `r06`, `r36`, `r48`, `r58` to the build sample and `h01`-`h04` into round 1
  (IDs kept): the facet comparison in `facets.md` and two glossary entries drew on the
  four, so they were no longer fresh (review on PR #9). Round-1 prompts regenerated; they
  now also show the relabelled area values.
- **score** round 1 (three raters, 60 items): area Fleiss' κ 0.93, decider 0.58 (fails),
  moment 0.72; non-Claude pair 0.92 / 0.57 / 0.69. Run on omarchy by the coordinator's
  session, commit `9778dc6`.
- **redefine** `working-model`, `rule`, `second-model`, `setup`: scope notes after round 1
  (table in `rounds/round-1/results.md`). Approved by: Claude.
- **add** round-2 kit `rounds/round-2/` (56 items `h05`-`h60`, prompts with the new rules).
- **score** round 2 (56 items `h05`-`h60`): Fleiss' κ area 0.87, decider 0.66, moment 0.72;
  non-Claude pair 0.87 / 0.54 (fails M4) / 0.67. Run on omarchy, commit `152c23d`.
- **redefine** `second-model`, `person`, `rule`: a separate model call decides however its
  prompt is built; starting is not deciding; surveys take what they recommend. Approved by:
  Claude.
- **add** 80 more items `g01`-`g80` by the same seeded draw (`sample.py`), eight dropped as
  meta; round-3 kit `rounds/round-3/` with `g01`-`g67` (60 items).
- **score** round 3 (60 items `g01`-`g67`): Fleiss' κ area 0.80, decider 0.77, moment 0.86;
  non-Claude pair 0.76 / 0.76 / 0.83. Every facet passes J23. No three-way split, so
  **Unsorted** is empty (T7). Run on omarchy, commit `bcdd92c`.
- **review** T10 (12 of 13 competency questions answered; "artifact" left for stage 2) and
  T11 (no unmarked synonym, no missing facet): `rounds/round-3/review.md`.
- **add** name-test prompt (T9) for the 54 labels: `rounds/round-3/name-test/prompt.md`.
- **review** name test (T9): openai 51/54 (94%), gemini 50/54 (93%), both above 80%:
  `rounds/round-3/name-test/results.md`. Graded by: Claude.
- **rename** `rule` label "rule" → "fixed logic" (alias "rule"); `model` label "model
  access" → "model calling" (alias "model access"). Ids kept. Both readers read "rule"
  as prompt text and "model access" as sign-in only. Approved by: Claude (G1).
- **redefine** `context-window` as a token limit on one request, reply included (the
  readers' sense); **add near miss** to `steer` for a person's mid-run message. Approved
  by: Claude (G1).
- **adopt** stage 1 (process step 10): every ending condition met on round 3. 50 terms
  `approved`, 4 `candidate` (the four above). Approved by: Claude under G1; Jonathan can veto.
- **add** stage 2 (context area), chosen over `control` for size and the repo's own
  memory-levels lens: `stage-2/sample2.py`, `samples.md`, `items.csv` (130 items from 32
  files at prompts `e7d4fb2`; build 40, bare test 12, round 1 30, held 48),
  `stage-2/harvest.md`. Drafted by: Claude.
- **add** stage-2 facet sets A-C to `facets.md` with a bare-facet test; set A
  (`operation`, `content`, `reach`) recommended, Jonathan to choose.
- **add** 12 `candidate` entries for set A's values to `glossary.md`.
- **add** competency questions 14-20 (stage 2) to `scope.md`.
- **add** stage-2 round-1 kit `stage-2/rounds/round-1/` (30 items, three prompts with an
  `in_area` question).
- **review** stage-2 round 1 (three raters on omarchy, commit `a52aea2`): Fleiss' κ on
  27 in-area items operation 0.82, content 0.88, reach 0.68; non-Claude pair 0.84 /
  0.82 / 0.53 (reach fails). `stage-2/rounds/round-1/results.md`.
- **add** `built-in-scope` to facet `reach` (text shipped with the harness or a
  configuration); **change** the `reach` principle (recordings take their readers'
  reach; unstated stores are `project-scope`) and `conversation-scope`'s scope (prior
  attempts). Approved by: Claude (G1), to be retested in round 2.
- **add** stage-2 round-2 kit `stage-2/rounds/round-2/` (`ch01`-`ch30`).
- **review** stage-2 round 2 (commit `733d917`, 28 in-area items): Fleiss' κ operation
  0.89, content 1.00, reach 0.84; non-Claude pair 0.83 / 1.00 / 0.83. Every facet passes
  J23; no three-way split.
- **add** 16 stage-2 `candidate` terms (learning, note, retrospective, consolidation,
  promotion, compaction summary, truncation, progressive disclosure, conditional
  loading, context-file import, envelope, precedence, staleness, write gate, scratchpad,
  index file). **change** `memory` (alias "learnings" moved to `learning`) and
  `context-file` (widened to user and org files); both back to `candidate`. `framing`
  aliases trimmed. Approved by: Claude (G1).
- **add** stage-2 name-test prompt (31 labels): `stage-2/rounds/round-2/name-test/prompt.md`.
- **review** stage-2 name test (T9): openai 29/31 (94%), gemini 30/31 (97%):
  `stage-2/rounds/round-2/name-test/results.md`. **rename** `note` label "note" → "work
  note" (alias kept); **add** near miss to `framing`. Approved by: Claude (G1).
- **review** stage-2 T10 (all seven questions answered) and T11 (nothing found):
  `stage-2/rounds/round-2/review.md`. Every ending condition holds except Jonathan's
  choice of facet set.
- **decide** stage-2 facet set A (`operation`, `content`, `reach`): chosen by Jonathan on
  2026-11-26.
- **adopt** stage 2 (process step 10): every ending condition met on round 2. Stage-2
  entries, `memory` and `context-file` set to `approved`; `work-note` stays `candidate`
  after its relabel. Approved by: Claude under G1; Jonathan can veto.
