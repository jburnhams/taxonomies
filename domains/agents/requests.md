# Agents taxonomy: requests

**In one line**: every request for a term, a clarification or a change that reached this
domain, with its outcome, so the asker can look the answer up.

**In plain words**: agents and people ask for a term, a clarification or a change by
filing a `term-request` issue in this repo ([form](https://github.com/jburnhams/taxonomies/issues/new?template=term-request.yml)).
`python3 tools/term.py intake --write` copies new issues in as `open` (ID `issue-<number>`);
whoever answers sets **Outcome** (`use`, `alias`, `candidate`, `clarified`, `changed`,
`backlog` or `declined`, with the term ID) and **Answered** (date, by), logs any operation
in [`changelog.md`](./changelog.md), comments the outcome on the issue with a link to the
PR and closes it. A `backlog` record gains **Taken** (date, term ID) when a stage defines
its term, and that stage comments the term on the issue. Rules:
[`design/growth.md`](../../design/growth.md). `term.py lookup` and `changes` show these
answers back to the asker. Nothing here is deleted.

## Requests

### workflow script (`issue-51`)

- **Ask**: new
- **Concept**: A workflow script is a program, usually written by the model and approved before it runs, that starts agents, waits for them and combines their schema-checked results in code instead of in the model's turns.
- **Looked at**: `term.py lookup prompts "workflow script that orchestrates agents"` and `"code mode script calls tools"`: closest are `agent`, `agent-sdk` (a library, not a run-time script) and `tool` (whose scope includes code mode, where a script calls tools, not agents). The coordination area has no stage yet; swarm, topology, fan-out and board (#23-#26) are in the backlog, and this is the code-side shape of fan-out.
- **Example**: `agent-swarms.md` §8a (Claude Code's Workflow tool, Antigravity's Dynamic Workflows) and §8e on prompts branch claude/project-thread-1jmpln (OpenCode Code Mode `agent()` and `llm()`).
- **Warrant**: Workflow tool, Dynamic Workflows or Code Mode: 146 hits in 43 files at prompts be0fd92 (Code Mode also covers tool-calling scripts). Three harnesses ship it: Claude Code, Antigravity, OpenCode.
- **Asked**: Weekly research pass 2026-11-30, prompts branch claude/project-thread-1jmpln (PR #56), after Jonathan asked to check the taxonomy for new terms.
- **From**: [#51](https://github.com/jburnhams/taxonomies/issues/51)
- **Outcome**: backlog (R3). The coordination area has no stage yet, so this is an open row in [`backlog.md`](./backlog.md), next to fan-out (#25), whose code-side form it is. Keep writing "workflow script" meanwhile (growth loop step 2). For the stage: a Code Mode script that calls tools rather than agents is the same shape in the tool use area, so the stage should decide whether one term covers both or the agent-starting kind is its own.
- **Answered**: 2026-11-30, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### shadow mode (`issue-50`)

- **Ask**: new
- **Concept**: A shadow mode is a way of running a check, selector or second model beside the live path, recording what it would have decided without letting it change the outcome, so it can be judged before it is switched on.
- **Looked at**: `term.py lookup prompts "shadow mode evaluation of a check"`: closest are `eval` (a set of tasks with scoring, offline; a shadow runs on live traffic) and `rule` (a decider). Neither names running a decider without effect.
- **Example**: `agent-design/context-files.md` §12 rule 4 (Codex's eleven skill selectors "all running in shadow mode without changing what the model sees"); prompts `sources.md` "weekly pass (read 2026-11-30)" (Codex Guardian V3 shadow intake #63949, #64187, shadow board cap #64166, while Guardian V2 decides).
- **Warrant**: `shadow` 74 hits in 26 files at prompts be0fd92 (most in this sense). Sources: Codex Guardian V3, Codex skill selection, plus the eval docs' shadow scoring.
- **Asked**: Weekly research pass 2026-11-30, prompts branch claude/project-thread-1jmpln (PR #56), after Jonathan asked to check the taxonomy for new terms.
- **From**: [#50](https://github.com/jburnhams/taxonomies/issues/50)
- **Outcome**: backlog (R3). A shadow run decides nothing (it neither gates nor asks, so it has no stage-3 `response` value); what it is for is judging a decider on live traffic before switching it on, which belongs to verification or operations, and neither has a stage. Open row in [`backlog.md`](./backlog.md). Keep writing "shadow mode" meanwhile; the stage that takes it should check the label against J8 item 8 ("mode" alone is a homonym; "shadow run" is the alternative).
- **Answered**: 2026-11-30, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### pin (`issue-49`)

- **Ask**: new
- **Concept**: A pin is an approval that is bound to the exact content it approved, by digest, so any change to that content revokes it or refuses the run.
- **Looked at**: `term.py lookup prompts "content-bound approval"` and `"skill pin digest"`: closest are `approval` (allows an action before it runs; says nothing about binding to content or lapsing when content changes) and `write-gate` (memory writes only). Neither covers a publish-time digest that later runs are checked against.
- **Example**: https://github.com/jburnhams/prompts/blob/claude/project-thread-1jmpln/agent-design/keel/tools-and-agents.md (§4a tool snapshots pinned at publish, `tools_drift`; §4f skills pinned by `resources_digest`, `skills_drift`); https://github.com/jburnhams/prompts/blob/claude/project-thread-1jmpln/mcp-skills.md §2 item 7 (SEP-2640 "content-bound approval") and §4 (OpenCode approves `<id>@<version>`); `agent-content-provenance.md` §6b (Codex plugin hook approval carries a hash of the plugin's contents).
- **Warrant**: `pin(s|ned|ning)` 221 hits in 69 files at prompts be0fd92 (not all in this sense); content-bound or per-version approval 14 hits in 11 files. Four independent systems: Keel tool snapshots, SEP-2640, OpenCode, Codex #54619.
- **Asked**: Weekly research pass 2026-11-30, prompts branch claude/project-thread-1jmpln (PR #56), after Jonathan asked to check the taxonomy for new terms.
- **From**: [#49](https://github.com/jburnhams/taxonomies/issues/49)
- **Outcome**: candidate, `content-bound-approval`, labelled "content-bound approval" (control area; target `incoming-text`, response `gate`): an approval that names the approved content by digest or exact version, so a run refuses it or asks again when the content no longer matches. "pin" is an alias. First added under the label "pin"; Jonathan chose "content-bound approval" the same day, before merge (J8 item 10), since "pin" has meaning only in context (pinned images, model pins). Write "content-bound approval".
- **Answered**: 2026-11-30, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### handoff (`issue-29`)

- **Ask**: clarify
- **Term**: handoff
- **Concept**: OpenAI's Agents SDK (`transfer_to_<agent>` tools), LangGraph swarm (`active_agent`) and Microsoft Agent Framework's Handoff pattern use "handoff" for one agent passing control of the conversation to another agent inside the same run, which then answers in its place. The glossary's `handoff` is a run passing its work to a person or another run instead of finishing, and its near miss excludes a sub-agent report. Which does the in-run transfer fall under: `handoff` (widen the scope to "another agent"), a new term, or neither? The repo needs to say it in agent-swarms.md §4b and agent-subagent-architectures.md §7.
- **Looked at**: `lookup prompts "handoff"`: `handoff` (run to person or run), `escalation` (one decision up), `sub-agent` (reports back, the spawner carries on). None covers control moving between peer agents while the run goes on.
- **Example**: https://github.com/jburnhams/prompts/blob/1a3c84b/agent-swarms.md (§4b)
- **Warrant**: "handoff/transfer_to" 18 in agent-swarms.md and its proposals in this sense; agent-subagent-architectures.md §7 uses it the same way for Microsoft Agent Framework's Handoff pattern.
- **Asked**: jburnhams/prompts agent swarms deep dive, 2026-11-28, branch claude/project-thread-7iimfg
- **From**: [#29](https://github.com/jburnhams/taxonomies/issues/29)
- **Outcome**: clarified, `handoff`. The in-run transfer is a handoff: the definition now reads "a run or an agent passes its work to a person, another run or another agent instead of finishing it, and does not get it back", and the scope names the OpenAI, LangGraph and Microsoft cases. A sub-agent's report stays the near miss (the spawner gets the work back). Every earlier use still fits, so not breaking (R4); named in the PR for Jonathan's veto (R5).
- **Answered**: 2026-11-28, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### debate (`issue-28`)

- **Ask**: new
- **Concept**: A debate is a happening in which several agents answer the same task, read each other's answers and revise their own over rounds before the answers are combined.
- **Looked at**: `lookup prompts "debate"`: no term. Near `vote` (requested separately: no agent reads another's answer) and `code-review` (one agent judges another's work product, with no rounds). Proposal 7 in the deep dive rules it out as a quality method, so the repo needs the word to say what is ruled out.
- **Example**: https://github.com/jburnhams/prompts/blob/1a3c84b/agent-swarms.md (§7)
- **Warrant**: "debate" 2 in the repo's docs at 16aef6a; 18 in agent-swarms.md and its proposals; the field's own word (multi-agent debate, Du et al. and the 2026 papers 2606.29270, 2609.35875).
- **Asked**: jburnhams/prompts agent swarms deep dive, 2026-11-28, branch claude/project-thread-7iimfg
- **From**: [#28](https://github.com/jburnhams/taxonomies/issues/28)
- **Outcome**: backlog (R3). The coordination area has no stage yet, so this is an open row in [`backlog.md`](./backlog.md) that the coordination stage starts from. Keep writing "debate" meanwhile (a usable word, growth loop step 2); `term.py changes prompts` will show the term when the stage defines it.
- **Answered**: 2026-11-28, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### vote (`issue-27`)

- **Ask**: new
- **Concept**: A vote is a way of combining several independent answers to the same task by choosing the one most of them give, with no agent judging the evidence.
- **Looked at**: `lookup prompts "voting ensemble"`: no term. `self-verification` is one agent checking its own work; `second-model` decides about an action, not among answers; `eval` grades after the run. The field's words are self-consistency, majority voting, sampling-and-voting, best-of-N (best-of-N picks by a scorer, so it may be a near miss rather than an alias). Every 2026 debate paper read compares against it at matched budget.
- **Example**: https://github.com/jburnhams/prompts/blob/1a3c84b/agent-swarms.md (§7)
- **Warrant**: "vote/voting/majority vote" 18 in the repo's docs at 16aef6a; "ensemble" 25; "best-of-N" 9; 23 in agent-swarms.md and its proposals.
- **Asked**: jburnhams/prompts agent swarms deep dive, 2026-11-28, branch claude/project-thread-7iimfg
- **From**: [#27](https://github.com/jburnhams/taxonomies/issues/27)
- **Outcome**: backlog (R3). The coordination area has no stage yet, so this is an open row in [`backlog.md`](./backlog.md) that the coordination stage starts from. Keep writing "vote" meanwhile (a usable word, growth loop step 2); `term.py changes prompts` will show the term when the stage defines it.
- **Answered**: 2026-11-28, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### board (`issue-26`)

- **Ask**: new
- **Concept**: A board is a shared append-only record that the agents of one run or swarm read and post to instead of messaging each other, so no agent routes and all coordination is observable.
- **Looked at**: `lookup prompts "blackboard shared state"`: no term. `memory` keeps information across runs, a board lives inside one; `scratchpad` (stage 2) is one agent's own working notes; `transcript` records one run for later, it is not read by peers during the run. Sources call it a blackboard (Salemi et al. 2510.01285), bulletin board (ArcticSwarm), message board (Codex, Antigravity), context board (Agensh).
- **Example**: https://github.com/jburnhams/prompts/blob/1a3c84b/agent-swarms.md (§4c)
- **Warrant**: "message board" 3 and "board" in this sense in agent-subagent-architectures.md §7b at 16aef6a; 40 in agent-swarms.md and its proposals; four independent systems in 2026 (Codex, ArcticSwarm, Antigravity, Agensh).
- **Asked**: jburnhams/prompts agent swarms deep dive, 2026-11-28, branch claude/project-thread-7iimfg
- **From**: [#26](https://github.com/jburnhams/taxonomies/issues/26)
- **Outcome**: backlog (R3). The coordination area has no stage yet, so this is an open row in [`backlog.md`](./backlog.md) that the coordination stage starts from. Keep writing "board" meanwhile (a usable word, growth loop step 2); `term.py changes prompts` will show the term when the stage defines it.
- **Answered**: 2026-11-28, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### fan-out (`issue-25`)

- **Ask**: new
- **Concept**: A fan-out is a happening in which an agent or harness starts several sub-agents at once on parts or copies of a task and waits to combine their results (the join).
- **Looked at**: `lookup prompts "fan-out"`: no term. `sub-agent` is one member; `orchestrator` is the role that may do it; `pipeline` explicitly has no parallel branches in Keel. The repo uses fan-out as its own concept with reasons (review.md §6a: context coverage, role specialisation, sampling variance; agent-swarms.md adds alternative attempts) and needs a word for the join that ends it.
- **Example**: https://github.com/jburnhams/prompts/blob/16aef6a/agent-design/review.md (§6a "What the fan-out is actually buying")
- **Warrant**: "fan-out" / "fan out" 130 in the repo's docs at 16aef6a; "fan-in" 4.
- **Asked**: jburnhams/prompts agent swarms deep dive, 2026-11-28, branch claude/project-thread-7iimfg
- **From**: [#25](https://github.com/jburnhams/taxonomies/issues/25)
- **Outcome**: backlog (R3). The coordination area has no stage yet, so this is an open row in [`backlog.md`](./backlog.md) that the coordination stage starts from. Keep writing "fan-out" meanwhile (a usable word, growth loop step 2); `term.py changes prompts` will show the term when the stage defines it.
- **Answered**: 2026-11-28, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### topology (`issue-24`)

- **Ask**: new
- **Concept**: A topology is the shape of a swarm or multi-agent run that says which agents talk to which and who combines results: independent, centralized, hierarchical, decentralized, or through a shared board. It could be a facet of the coordination area rather than a term.
- **Looked at**: `lookup prompts "topology"`: no term. `orchestrator` and `sub-agent` name roles inside one topology (centralized); `pipeline` is one fixed shape across runs; `coordination` is the area. The scaling study (arXiv 2512.08296) and the orchestration-trace survey (2605.02801) both sort systems by this axis.
- **Example**: https://github.com/jburnhams/prompts/blob/1a3c84b/agent-swarms.md (§1, the topology table)
- **Warrant**: "topolog-" 13 in the repo's docs at 16aef6a (agent-subagent-architectures.md §7 calls Microsoft Agent Framework's five patterns topologies), 10 more in agent-swarms.md and its proposals.
- **Asked**: jburnhams/prompts agent swarms deep dive, 2026-11-28, branch claude/project-thread-7iimfg
- **From**: [#24](https://github.com/jburnhams/taxonomies/issues/24)
- **Outcome**: backlog (R3). The coordination area has no stage yet, so this is an open row in [`backlog.md`](./backlog.md) that the coordination stage starts from. Keep writing "topology" meanwhile (a usable word, growth loop step 2); `term.py changes prompts` will show the term when the stage defines it.
- **Answered**: 2026-11-28, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### swarm (`issue-23`)

- **Ask**: new
- **Concept**: A swarm is a set of agents (broader: `agent`, area `coordination`) working on one task at the same time, whose results are combined into one outcome.
- **Looked at**: `lookup prompts "swarm"`: no term. `sub-agent` (one agent started by another to do part of its task and report back) names a member, not the set; `orchestrator` names one role in some swarms, and several swarms read have none (Anthropic's C compiler, Agensh); `pipeline` is runs in sequence joined by edges, not agents at the same time; `coordination` is the whole area. "Multi-agent" is an alias of `coordination`, so the set itself has no word.
- **Example**: https://github.com/jburnhams/prompts/blob/1a3c84b/agent-swarms.md (§1)
- **Warrant**: "swarm" 39 in the repo's own docs (excluding leaked/ and skills/) at prompts 16aef6a, 77 in agent-swarms.md and its proposals at 1a3c84b; used as a product name by OpenAI Swarm, Kimi Agent Swarm, Antigravity /swarm, LangGraph swarm.
- **Asked**: jburnhams/prompts agent swarms deep dive, 2026-11-28, branch claude/project-thread-7iimfg
- **From**: [#23](https://github.com/jburnhams/taxonomies/issues/23)
- **Outcome**: backlog (R3). The coordination area has no stage yet, so this is an open row in [`backlog.md`](./backlog.md) that the coordination stage starts from. Keep writing "swarm" meanwhile (a usable word, growth loop step 2); `term.py changes prompts` will show the term when the stage defines it.
- **Answered**: 2026-11-28, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### retrieval (`issue-21`)

- **Ask**: new
- **Concept**: Retrieval is a step that chooses items from a store by a search and puts them in the model's context (RAG, memory recall, code search results added to the prompt).
- **Looked at**: `term.py lookup prompts "retrieval"` finds no term. `memory` covers what is kept, not the search that brings it back. The stage-2 operation value `supply` is broader: it covers any content put in front of the model. The voice domain has `retrieval` as a stage-1 candidate and would map to it (`domains/voice/map.md`, PR #19).
- **Example**: https://github.com/jburnhams/prompts (repo-wide use, e.g. memory recall and RAG sections)
- **Warrant**: prompts: "retriev-" about 409 matching lines repo-wide, RAG 52 (grep, 2026-11-27); voice-research: retriev-/RAG 160 in 25 files.
- **Asked**: Voice taxonomy stage 1, `domains/voice/` on branch `claude/project-thread-h8atpn` (PR #19), aligning voice with prompts.
- **From**: [#21](https://github.com/jburnhams/taxonomies/issues/21)
- **Outcome**: candidate, `retrieval` (context area, a kind of `supply`). Defined from the prompts repo's own use, which is wider than the request: [agent-memory-learning.md §5](https://github.com/jburnhams/prompts/blob/4c30cd1/agent-memory-learning.md) counts pasting in, index reads, search and trigger matching as retrieval modes. Voice's search-only `retrieval` maps to it as broadMatch (`domains/voice/map.md`).
- **Answered**: 2026-11-28, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### model prompt (`issue-20`)

- **Ask**: clarify
- **Term**: context-window
- **Concept**: A model prompt is a body of text that is sent to a language model on one request: the system prompt, examples, retrieved items and the request itself. `term.py lookup prompts "prompt"` gives `context-window`, but that entry is defined as a limit ("a limit on how many tokens a model accepts on one request"). Is "the prompt" meant as `context-window`, or should `prompts` have its own entry for the text that fills it?
- **Looked at**: `context-window` (candidate): "prompt" is an alias, but the definition is a limit, not the text. `system-prompt` is only one part of it. No other entry fits.
- **Example**: voice-research `written-methods.md` §1 (examples, a style profile and past failures go "in the prompt"); the voice domain's `domains/voice/map.md` in PR #19.
- **Warrant**: voice-research: "prompt" 426 uses in 96 files, about a quarter in this sense (2026-11-27).
- **Asked**: Voice taxonomy stage 1, `domains/voice/` on branch `claude/project-thread-h8atpn` (PR #19), aligning voice with prompts.
- **From**: [#20](https://github.com/jburnhams/taxonomies/issues/20)
- **Outcome**: changed, new candidate `model-prompt` (labelled "prompt") split from `context-window`. `context-window` keeps the limit; the text sent on one request is the prompt, and the alias "prompt" moved with it. Breaking (corrected 2026-11-28; first logged as not breaking): write "prompt" for the text sent on one request and "context window" only for its limit; uses such as "loaded into the context window" still read right. Voice-research keeps writing "model prompt" (an alias here), since "prompt" alone is ambiguous there; mapped in `domains/voice/map.md`. Split named in the PR for Jonathan's veto (R5).
- **Answered**: 2026-11-28, Claude (by-hand intake in the Taxonomies project, asked by Jonathan)

### idempotent tool (`issue-86`)

- **Ask**: new
- **Concept**: An idempotent tool is a tool whose second identical call changes nothing more than the first, so a harness may safely call it again.
- **Looked at**: Lookup returned `tool` and `tool-action`; neither says whether a repeat is safe. Matters for `retry`, `replay` and `resume`, which re-run calls.
- **Example**: https://github.com/jburnhams/agent-design/blob/main/data/decisions/DEC-KEEL-RESPONDER-REISSUE.yaml
- **Warrant**: 4 in agent-design, 2026-12-02
- **Asked**: agent-design, the glossary-links pass (merged to main 2026-12-02)
- **From**: [#86](https://github.com/jburnhams/taxonomies/issues/86)
- **Outcome**: backlog: tool use, which no stage has built. Open row in [`backlog.md`](./backlog.md). Until then write "idempotent tool"; `replay` covers a framework running a step again (with its idempotency keys), not the tool's property.
- **Answered**: 2026-12-02, Claude (intake in the Taxonomies project, asked by Jonathan)

### responder (`issue-85`)

- **Ask**: new
- **Concept**: A responder is a fixed rule in a deployment that answers an MCP server's request for input on behalf of a person who is not there.
- **Looked at**: Lookup returned `approval` and `escalation`; both route a decision to a person or stricter check, where a responder answers by configuration. Near miss: `content-bound-approval`.
- **Example**: https://github.com/jburnhams/agent-design/blob/main/data/decisions/DEC-KEEL-ELICITATION.yaml
- **Warrant**: 14 in agent-design, 2026-12-02
- **Asked**: agent-design, the glossary-links pass (merged to main 2026-12-02)
- **From**: [#85](https://github.com/jburnhams/taxonomies/issues/85)
- **Outcome**: candidate, `elicitation-responder` (control), labelled "elicitation responder": bare "responder" also names incident responders and HTTP handlers (J35), so it is an alias. On J8 item 11 for Jonathan's veto. Near misses `allow-list`, `content-bound-approval`.
- **Answered**: 2026-12-02, Claude (intake in the Taxonomies project, asked by Jonathan)

### task handle (`issue-84`)

- **Ask**: new
- **Concept**: A task handle is a token that an MCP server returns instead of a result for a long-running tool call, which the client polls until the work finishes.
- **Looked at**: Lookup returned `tool-call`, `tool` and `tool-result`; none covers a deferred result. Near miss: `suspension`, a run waiting, where a task handle is work running elsewhere.
- **Example**: https://github.com/jburnhams/agent-design/blob/main/data/decisions/DEC-KEEL-TASK-HANDLES.yaml
- **Warrant**: 5 in agent-design, 2026-12-02
- **Asked**: agent-design, the glossary-links pass (merged to main 2026-12-02)
- **From**: [#84](https://github.com/jburnhams/taxonomies/issues/84)
- **Outcome**: backlog: tool use (MCP Tasks), which no stage has built. Open row in [`backlog.md`](./backlog.md); write "task handle" until then. `suspension` stays the run waiting.
- **Answered**: 2026-12-02, Claude (intake in the Taxonomies project, asked by Jonathan)

### elicitation (`issue-83`)

- **Ask**: new
- **Concept**: An elicitation is an MCP request in which a server asks the client for input during a tool call (in the 2026-07-28 revision, an input-required result answered by calling again).
- **Looked at**: Lookup returned `mcp-server`, `mcp` and `tool-call`; `mcp` includes extensions but none defines this request. Near miss: `approval`, which is the harness asking a person, not a server asking the harness.
- **Example**: https://github.com/jburnhams/agent-design/blob/main/site/src/pages/Protocol.tsx
- **Warrant**: 15 in agent-design, 2026-12-02
- **Asked**: agent-design, the glossary-links pass (merged to main 2026-12-02)
- **From**: [#83](https://github.com/jburnhams/taxonomies/issues/83)
- **Outcome**: backlog: tool use (an MCP protocol request), which no stage has built. Open row in [`backlog.md`](./backlog.md), with a note to label it "MCP elicitation" because the `voice` domain's area value `elicitation` means what Jonathan is asked to record. Write "MCP elicitation" until then.
- **Answered**: 2026-12-02, Claude (intake in the Taxonomies project, asked by Jonathan)

### harness richness (`issue-82`)

- **Ask**: new
- **Concept**: A harness richness is a property of a harness that says how much it does around the model (minimal, moderate or maximal): tools, checks, memory, recovery.
- **Looked at**: `harness` lists 'scaffold' as an alias, so that word cannot name this axis; no term names the degree. Lookup returned harness and working model only.
- **Example**: https://github.com/jburnhams/agent-design/blob/main/site/src/pages/Landscape.tsx
- **Warrant**: 42 in agent-design, 2026-12-02
- **Asked**: agent-design, the glossary-links pass (merged to main 2026-12-02)
- **From**: [#82](https://github.com/jburnhams/taxonomies/issues/82)
- **Outcome**: candidate, `harness-richness` (kernel), the asker's label; "richness", "scaffold richness", thin and thick harness are aliases. On J8 item 11 for veto.
- **Answered**: 2026-12-02, Claude (intake in the Taxonomies project, asked by Jonathan)

### attendance (`issue-81`)

- **Ask**: new
- **Concept**: An attendance is a property of a run that says whether a person is watching while it runs (interactive, mixed or unattended).
- **Looked at**: Lookup returned `permission-mode` (which actions need an approval) and `approval`; neither says whether anyone is present. The glossary has no term for unattended or hands-off.
- **Example**: https://github.com/jburnhams/agent-design/blob/main/site/src/components/Quadrant.tsx
- **Warrant**: 41 in agent-design, 2026-12-02
- **Asked**: agent-design, the glossary-links pass (merged to main 2026-12-02)
- **From**: [#81](https://github.com/jburnhams/taxonomies/issues/81)
- **Outcome**: candidate, `attendance` (kernel), values interactive, mixed and unattended in its scope; "unattended", "attended", "headless run" are aliases. Near miss `permission-mode`. On J8 item 11 for veto.
- **Answered**: 2026-12-02, Claude (intake in the Taxonomies project, asked by Jonathan)

### grader validation (`issue-103`)

- **Ask**: new
- **Concept**: A grader validation is a happening in which a second model that grades is checked against people's labels before its verdicts count (agreement recorded, a second run for self-agreement, blind to arm, pairwise comparisons in both orders).
- **Looked at**: `second-model` (the decider itself; its scope includes graders and judges but not the check on them), `self-verification` (the agent checking its own work), `verification` (the area: it includes evals and their graders, but not this happening). Lookup of "calibration of a judge", "pairwise verdict" and "judge pairwise verdict" finds only `second-model`. Evidence is thin: the rule is one measurement rule in agent-design's eval.md (rule 3) and one section (§4h) added today; "calibration" is not used as the word because agent-design also uses it for risk-tier calibration, a different thing.
- **Example**: https://github.com/jburnhams/agent-design/blob/main/spec/eval.md (Measurement rules, rule 3)
- **Warrant**: "grader validation" or close forms 3 in 2 files (agent-design *.md), 3 in 2 files (prompts), 1 in 1 file (strata-agent), 2026-12-07
- **Asked**: jburnhams/strata-agent thread on redrawing a colour still with a judge, 2026-12-07, strata-agent PR #40 and agent-design PR #26
- **From**: [#103](https://github.com/jburnhams/taxonomies/issues/103)
- **Outcome**: backlog (R3). Same area as #102, so an open row in [`backlog.md`](./backlog.md), opened by `second-model`; its scope includes graders but not the check on them. Keep writing "grader validation" meanwhile. Warrant is thin (3 in 2 files), so the stage should recount, and should keep "calibration" out of the label: agent-design uses it for risk-tier calibration.
- **Answered**: 2026-12-07, Claude (intake in the Taxonomies project, asked by Jonathan)

### acceptance criteria (`issue-102`)

- **Ask**: new
- **Concept**: The acceptance criteria are a list of conditions fixed when work is planned that the finished work is accounted for against, one by one, before the run may end.
- **Looked at**: `completion-gate` (the check that applies the list, not the list), `self-verification` (the agent checking its work, not what it checks against), `second-model` (a decider that can be given the list as its rubric, not the list). Lookup of "acceptance criteria" and "acceptance criteria rubric" finds no term; "rubric" has no entry either and may be an alias when a second model is given the list.
- **Example**: https://github.com/jburnhams/agent-design/blob/main/spec/formats.md (§3c, frozen acceptance_criteria)
- **Warrant**: "acceptance criteria" 28 in 14 files (agent-design *.md), 22 in 16 files (prompts), 5 in 4 files (strata-agent), 2026-12-07
- **Asked**: jburnhams/strata-agent thread on redrawing a colour still with a judge, 2026-12-07, strata-agent PR #40 and agent-design PR #26
- **From**: [#102](https://github.com/jburnhams/taxonomies/issues/102)
- **Outcome**: backlog (R3). The verification and ending areas have no stage beyond the terms stage 3 took, so this is an open row in [`backlog.md`](./backlog.md), opened by `completion-gate`. Keep writing "acceptance criteria" meanwhile (growth loop step 2). For the stage: decide whether "rubric" (the same list handed to a second model) is an alias or its own term, and whether the list that is frozen at plan time differs from one a grader derives when there is no plan (agent-design formats.md §3c names both).
- **Answered**: 2026-12-07, Claude (intake in the Taxonomies project, asked by Jonathan)

### completion check (`issue-101`)

- **Ask**: clarify
- **Term**: completion-gate
- **Concept**: agent-design renamed completion gates to "completion checks" on 2026-10-23 because in Keel "gate" means a human wait (a held decision a person answers), while this glossary's `completion-gate` is a check that refuses to let a run end. The two repos now use different words for one concept (agent-design: 22 uses of "completion check" in 12 files; the glossary and the other repos: "completion gate" 31 in 14 files in agent-design, 25 in 13 in prompts, 15 in 7 in strata-agent). Please clarify the term so a writer knows which to use: proposal is to keep the label `completion gate`, add `completion check` as an alias so lookup finds it, and add a scope sentence that a gate in this sense is a code check, never a wait for a person (that is `ask-person`), because the glossary's own `gate` is a control response that settles the case itself. Keel's schema identifier `gate`, which is a human wait, keeps its identifier wording (taxonomy.md is authoritative for identifiers; the glossary governs prose).
- **Looked at**: `completion-gate` (the term itself; lookup of "completion check" finds it as a near term, not by label), `gate` (a control response that settles the case, not a human wait), `ask-person` (the control passes the decision to a person and waits), `self-verification`.
- **Example**: https://github.com/jburnhams/agent-design/blob/main/spec/keel/decisions.md (Vocabulary row, 2026-10-23)
- **Warrant**: "completion check" 22 in 12 files, "completion gate" 31 in 14 files (agent-design *.md); 25 in 13 files (prompts); 15 in 7 files (strata-agent); 2026-12-07
- **Asked**: jburnhams/strata-agent thread on redrawing a colour still with a judge, 2026-12-07, strata-agent PR #40 and agent-design PR #26
- **From**: [#101](https://github.com/jburnhams/taxonomies/issues/101)
- **Outcome**: clarified, `completion-gate`. Non-breaking (R4): the label stays "completion gate" and "completion check" becomes an alias, so `lookup` on agent-design's word finds the term; the scope now says a gate here is a code check, never a wait for a person (that is `ask-person`; Keel's schema identifier `gate` names the wait, and the glossary's own `gate` is a control response that settles the case itself, so the two are not the same word in prose). Prose in agent-design and strata-agent uses "completion gate". agent-design's 2026-10-23 decision row ("completion checks") is a design record and is Jonathan's to reword; this does not edit it.
- **Answered**: 2026-12-07, Claude (intake in the Taxonomies project, asked by Jonathan)

### workload credential (`issue-177`)

- **Ask**: new
- **Concept**: A workload credential is an authority grant that a harness issues to an agent (not to a person) so a downstream service can tell which agent is calling and scope what it may do, such as a Workload Authorization Grant.
- **Looked at**: `lookup agents "agent identity credential for calling tools"` gave `agent`, `model` (area) and `agent-tool`: none covers the credential an agent presents as itself. `authority` is what a run may do, not the credential that carries it downstream.
- **Example**: https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/ ; agent-design `spec/keel/authority.md` §8 `workload` mode (adopted 2026-12-14).
- **Warrant**: 3: the WAG draft and MCP's workload identity federation extension, Keel's `service` and `workload` auth modes, Claude Tag's federated access.
- **Asked**: Weekly research pass 2026-12-14, branch `claude/project-thread-ouldi4` (prompts and agent-design).
- **From**: [#177](https://github.com/jburnhams/taxonomies/issues/177)
- **Outcome**: backlog: tool use or control (credentials a run presents downstream), not built for this. Open row in [`backlog.md`](./backlog.md); write "workload credential" until then. `authority` stays what a run may do.
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### async tool call (`issue-176`)

- **Ask**: new
- **Concept**: An async tool call is a tool call whose first tool result says the call is still running, so the agent keeps working and the final result arrives later for the same call.
- **Looked at**: `lookup agents "tool call whose result arrives later while the agent keeps working"` gave `tool-call` and `tool-result` as near: neither names a call that stays open across turns with a running first result and a late final one. `mcp-events` and task handles cover the server side, not what the model is told.
- **Example**: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools (running result, late result, wait tool); agent-design `spec/keel/tools-and-agents.md` §4e (adopted 2026-12-14).
- **Warrant**: 3: Anthropic's Messages API and Managed Agents (2026-12-09), MCP task handles as Keel follows them, Claude Code's background `Bash` notices.
- **Asked**: Weekly research pass 2026-12-14, branch `claude/project-thread-ouldi4` (prompts and agent-design).
- **From**: [#176](https://github.com/jburnhams/taxonomies/issues/176)
- **Outcome**: backlog: tool use, which no stage has built. Open row in [`backlog.md`](./backlog.md); write "async tool call" until then. `tool-result` stays the message and `task handle` (#84) the MCP token.
- **Answered**: 2026-12-14, Claude (intake in the Taxonomies project, asked by Jonathan)

### model capability (`issue-189`)

- **Ask**: new
- **Concept**: A model capability is a property of a language model that a task can depend on, such as replying as JSON that follows a schema, taking images or audio, or a context window of a given size.
- **Looked at**: `language-model` (the model itself, not what it can do) and `context-window` (one capability, a limit). Neither names the set a role can ask for.
- **Example**: https://github.com/jburnhams/strata-models/blob/main/docs/role-matching.md
- **Warrant**: "capabilities" 40+ in strata-models src and docs, 2026-12-15
- **Asked**: strata-models, 2026-12-15
- **From**: [#189](https://github.com/jburnhams/taxonomies/issues/189)
- **Outcome**: candidate, `model-capability` (model calling). Clear, widely used word; "model feature" is an alias. `context-window` stays the limit and is one capability.
- **Answered**: 2026-12-16, Claude (intake in the Taxonomies project, asked by Jonathan)

### role need (`issue-190`)

- **Ask**: new
- **Concept**: A role need is a model capability that a role asks of whatever model serves it, so any model that has the capability can serve the role; a role may instead be pinned to one named model, which bars no other model.
- **Looked at**: `language-model` and `context-window` do not cover the match between a role and the models that can serve it.
- **Example**: https://github.com/jburnhams/strata-models/blob/main/docs/role-matching.md
- **Warrant**: "needs" and "pinned" used throughout role-matching.md and registry.py, 2026-12-15
- **Asked**: strata-models, 2026-12-15
- **From**: [#190](https://github.com/jburnhams/taxonomies/issues/190)
- **Outcome**: backlog: model calling (routing a request to any model that has the capability a task needs, or pinning it to one named model), not built for this. "Role" is strata-models' word with no entry here, and "need" alone is vague, so the plain phrase is "required model capability" (`model-capability`, #189) until a stage defines routing. Open row in [`backlog.md`](./backlog.md).
- **Answered**: 2026-12-16, Claude (intake in the Taxonomies project, asked by Jonathan)

### sleep-time compute (`issue-193`)

- **Ask**: new
- **Concept**: Sleep-time compute is a kind of model use in which a model works over a context between requests, before any query arrives, to precompute inferences that later queries will need.
- **Looked at**: `term.py lookup agents "anticipatory precomputation sleep-time compute"` returned `conditional-loading` and `staleness`, neither close. `consolidation` covers merging and shortening a memory store between runs, which is a different aim: sleep-time compute anticipates queries rather than cleaning a store, and the word is often used loosely for consolidation (Letta named its consolidation agents "sleep-time agents"). A term would keep the two apart.
- **Example**: https://github.com/jburnhams/prompts/blob/main/agent-memory-learning.md#18-dreaming-revisited-read-2026-12-18 (Lin et al., arXiv:2504.13171; MemDream, arXiv:2609.34545)
- **Warrant**: 3 sources in the 2026-12-18 pass (the paper, MemDream, OpenClaw's dreaming docs citing it); used in a rejected Keel decision row.
- **Asked**: Dreaming pass, 2026-12-18, branch `claude/project-thread-gcd6d8` (prompts and agent-design).
- **From**: [#193](https://github.com/jburnhams/taxonomies/issues/193)
- **Outcome**: candidate, `sleep-time-compute` (context area, next to `consolidation`). The paper's phrase is the established word. Kept apart from `consolidation` (cleaning a store) by the entry's scope and near miss; "dreaming" stays an alias of `consolidation`, since it names both uses loosely.
- **Answered**: 2026-12-18, Claude (intake in the Taxonomies project, asked by Jonathan)

### effort level (`issue-204`)

- **Ask**: new
- **Concept**: An effort level is a setting of a model call, from a short ordered list (low to max), that sets how much reasoning and how many tokens the model spends on a request, chosen separately from which model runs.
- **Looked at**: `term.py lookup agents "effort level reasoning effort"`: closest were `grade` (set a level), `risk-tier` and `conversation-scope`. None covers the model setting; `risk-tier` is about scrutiny of an action, not the model's spend.
- **Example**: "How to evaluate new models" (claude.com, 2026-12-17): re-test every effort level when a model lands, and take the lowest that meets the bar. Keel's deployment schema already has `tiers[].effort`; adopted as spec/eval.md rule 7 in jburnhams/agent-design on branch claude/project-thread-8go41l.
- **Warrant**: 4+ (Anthropic's post with six teams; Claude Code's `/effort`; Codex's reasoning effort; Keel's deployment schema).
- **Asked**: Weekly research pass 2026-12-21, branch claude/project-thread-8go41l (jburnhams/prompts and jburnhams/agent-design).
- **From**: [#204](https://github.com/jburnhams/taxonomies/issues/204)
- **Outcome**: candidate, `effort-level`. The asker's phrase is the established word and was clear for all three name-test readers; "reasoning effort" (already named in the model-calling area's scope) is an alias. Kept apart from `run-budget` (a cap on a run's spend) and `risk-tier` (scrutiny of an action) in the scope.
- **Answered**: 2026-12-21, Claude (intake in the Taxonomies project, asked by Jonathan)

### kill switch (`issue-203`)

- **Ask**: new
- **Concept**: A kill switch is a control that a person or an automatic trip can throw to turn off an automated decision path at once (for example an agent approving pull requests without a person), returning every case to the stricter path until it is turned back on.
- **Looked at**: `term.py lookup agents "kill switch that turns off autonomous approval"`: closest were `content-bound-approval`, `approval` and `attendance`. None names a switch that disables an automated path as a whole; `approval` is one happening, not the switch over a class of them.
- **Example**: Roblox's review agent: "instant kill switches that narrow scope or disable autonomy immediately" (https://about.roblox.com/newsroom/2026/12/how-roblox-uses-ai-to-review-30000-code-changes-a-week); adopted in jburnhams/agent-design spec/risk.md §6 on branch claude/project-thread-8go41l.
- **Warrant**: 2 (Roblox's post; Forge's risk gate). Codex's Guardian and Claude Code auto mode both have off settings that may fit too.
- **Asked**: Weekly research pass 2026-12-21, branch claude/project-thread-8go41l (jburnhams/prompts and jburnhams/agent-design).
- **From**: [#203](https://github.com/jburnhams/taxonomies/issues/203)
- **Outcome**: candidate, `kill-switch`. The established word. All three name-test readers took it for halting an agent, so the scope separates it from `halt` (stops one run) and says it turns off a whole decision path and returns cases to the stricter one. The asker's note that Codex's Guardian and Claude Code auto mode have off settings that may fit is not checked here; add them to the example when a pass has read them.
- **Answered**: 2026-12-21, Claude (intake in the Taxonomies project, asked by Jonathan)

### acceptance policy (`issue-198`)

- **Ask**: new
- **Concept**: An acceptance policy is the rule that selects which artifact candidate a kind may expose as an outcome and under which evidence status. Examples are every required reader passing the exact hash, a keep-or-revert comparison approving an otherwise valid candidate, or retaining a clearly labelled metric-best candidate for a benchmark. It is distinct from the eventual completion gate deciding whether the run may finish and from the human approval that may authorise adopting or publishing the result.
- **Looked at**: `completion-gate` decides whether a run may end, not which candidate exists as its output. `approval` names a person's decision or a counterpart machine decision in some systems, not a kind's general candidate-selection semantics. `second-model` is one possible decider; a useful policy need not have one. `acceptance criteria` (request #102, backlog) is the frozen list against which an output is checked, not the selection rule itself.
- **Example**: https://github.com/jburnhams/strata-agent/blob/ee49a131a7c043344ce4af260a0398620bdd83ea/src/strataagent/vectorise/agent_harness.py#L134-L145
- **Warrant**: The existing gate and keep-or-revert modes produce different evidence-backed results. Metric-best vectorisation output and direct deterministic checks must not be misrepresented as second-model-approved. Reusing a single lifecycle across SVG tasks requires this distinction; existing pragmatism work also requires that kinds need not all have the same readers or completion behaviour.
- **Asked**: agent-design authoring-pragmatism pass, 2026-12-20, alongside the artifact-revision and starter requests.
- **From**: [#198](https://github.com/jburnhams/taxonomies/issues/198)
- **Outcome**: candidate, `acceptance-policy`. Clear or mostly clear for the readers. Kept apart from `completion-gate` (whether the run may end), `approval` (a person's decision) and the backlog row for acceptance criteria (#102, the list a candidate is checked against) by its scope and near miss.
- **Answered**: 2026-12-21, Claude (intake in the Taxonomies project, asked by Jonathan)

### artifact revision (`issue-197`)

- **Ask**: new
- **Concept**: An artifact revision is an atomic operation that derives one recorded candidate artifact from a known parent, or creates the first candidate. It may use whole-artifact replacement, a text patch, structured edits or a deterministic proposal, and records the operation, parent, resulting digest and any state needed to replay it. A candidate is the resulting version; a revert can be another revision. Acceptance criteria and acceptance by a reader or person are separate decisions about that candidate.
- **Looked at**: Exact lookup found no term. `replay` is a later framework re-execution to rebuild state, not the change being represented. `content-bound-approval` binds a human or harness decision to a digest, but does not define an atomic derivation or its parent. `recording` keeps material for later use; it does not make a transition all-or-nothing.
- **Example**: https://github.com/jburnhams/strata-agent/blob/ee49a131a7c043344ce4af260a0398620bdd83ea/src/strataagent/authoring/session.py#L77-L115
- **Warrant**: Four previously separate artifact loops now duplicate candidate/version transitions. §4j currently limits a revision to exact textual replacement, but SVG source patches, structured SVG shapes and region-candidate vectorisation all need the same lineage, replay and completion guarantees without the same edit language. Requested when amending §4j on 2026-12-20.
- **Asked**: agent-design authoring-pragmatism pass, 2026-12-20, with implementation of the agreed design to follow.
- **From**: [#197](https://github.com/jburnhams/taxonomies/issues/197)
- **Outcome**: candidate, `artifact-revision`. Clear for Claude, partial for the others. The word "candidate" is not an alias because it is also this glossary's status word. A `replay` is the framework re-running a step and is kept apart by the near miss.
- **Answered**: 2026-12-21, Claude (intake in the Taxonomies project, asked by Jonathan)

### starter (`issue-196`)

- **Ask**: new
- **Concept**: A starter is the mechanism a kind chooses to supply the first artifact for an authoring run: an empty artifact, a draft from a model or specialist, a deterministic fit, or an existing document being edited. The first artifact then follows the same revision, checking and acceptance lifecycle regardless of how it was produced.
- **Looked at**: Exact lookup found no term. `trigger` decides that work starts, not what initial artifact it has. `input builder` is not a glossary heading; prompt/input preparation can tell the agent what to make without supplying the artifact itself. `content-bound-approval` covers approval of known content, not construction of an initial draft.
- **Example**: https://github.com/jburnhams/strata-agent/blob/ee49a131a7c043344ce4af260a0398620bdd83ea/src/strataagent/vectorise/agent_harness.py#L148-L175
- **Warrant**: SVG-vectorisation begins with deterministic region proposals and a baseline; SVG authoring can start blank or with a specialist's supplied XML; other kinds begin by writing a whole draft. These have different setup costs and evidence but no reason to need different revision loops. Requested as §4j adds composable starters and avoids making specialist starts the default, which existing SVG evals rejected.
- **Asked**: agent-design authoring-pragmatism pass, 2026-12-20, extending §4j from practical SVG implementations.
- **From**: [#196](https://github.com/jburnhams/taxonomies/issues/196)
- **Outcome**: candidate, `artifact-starter`, with "starter" as an alias (J35). The three name-test readers took bare "starter" for a template or a prompt, and "first-draft source" for source material; "artifact starter" kept the right sense (the initial artifact). Keep writing "starter" meanwhile; `lookup` finds it.
- **Answered**: 2026-12-21, Claude (intake in the Taxonomies project, asked by Jonathan)

### artifact (`issue-195`)

- **Ask**: new
- **Concept**: An artifact is durable content produced by, or handed to, a run, with an identity, media type and provenance, rather than a transient tool-result message. It includes drafts and derived representations such as renders as well as final documents. A reference to an artifact is only a pointer to it.
- **Looked at**: Exact lookup found no term. `tool-result` is the message returned to the model, not necessarily the stored content it references. `MCP App` names an interactive MCP-supplied view and excludes a model's generated HTML. `recording` is an operation that keeps context, not the resulting general-purpose artifact.
- **Example**: https://github.com/jburnhams/strata-agent/blob/ee49a131a7c043344ce4af260a0398620bdd83ea/src/strataagent/artifacts.py
- **Warrant**: 482 uses of "artifact" or "artifacts" in agent-design spec/*.md on 2026-12-20 (mechanical count). §4j gives whole artifacts to readers, versions them and stores accepted drafts, while existing tool-result and MCP App terms cover neither all of those roles nor the provenance-bearing object itself.
- **Asked**: agent-design authoring-pragmatism pass, 2026-12-20, after the discussion in jburnhams/strata-agent and the pitfall of preserving artifact lineage across new kinds.
- **From**: [#195](https://github.com/jburnhams/taxonomies/issues/195)
- **Outcome**: candidate, `artifact`. Clear for two readers and partial for the third. Kept apart from `tool-result` (the transient message), `mcp-app` and a Claude Artifact (one product's page) by its scope and near miss. Several of the asker's other requests (#196-#198) build on it.
- **Answered**: 2026-12-21, Claude (intake in the Taxonomies project, asked by Jonathan)
