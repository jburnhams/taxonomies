Below is a glossary, then 68 cases. Use only the glossary. Do not use any tool.

For each case, say which glossary term it describes: give the id in backticks from the term's heading, without the backticks. If no term in this glossary covers it, answer `none`. Several cases are `none`. Where a case ends by pointing at one part of what it describes, answer for that part.

Reply with CSV and nothing else: a header line `id,answer`, then one line per case, all 68 of them.

# Glossary

### MCP (`mcp`)
- **Definition**: MCP is a protocol by which a harness discovers and calls tools, resources and prompts offered by separate servers.
- **Scope**: Includes the base protocol and its extensions (Apps, Events, Tasks). The full name is an alias (spec N8: the abbreviation is far commoner).
- **Aliases**: Model Context Protocol
- **Near miss**: An agent SDK's own tool interface: in-process, not a protocol between programs.
- **Kind**: thing
- **Related**: `mcp-server`, `mcp-app`

### plugin (`plugin`)
- **Definition**: A plugin is a package that adds skills, commands, hooks, agents or MCP servers to a harness in one install.
- **Scope**: Includes Claude Code plugins and VS Code-style extensions that add agent features.
- **Aliases**: extension, bundle
- **Near miss**: An MCP server: one source of tools, which a plugin may contain.
- **Kind**: thing
- **Related**: `skill`, `mcp-server`, `hook`

### model provider (`model-provider`)
- **Definition**: A model provider is a service that serves models through an API.
- **Scope**: Includes Anthropic, OpenAI, Google, NVIDIA NIM, OpenRouter, a local llama.cpp server.
- **Aliases**: provider, vendor, inference provider
- **Near miss**: A model family: Claude or Gemini names models, not the service.
- **Kind**: thing
- **Related**: `language-model`

### attendance (`attendance`)
- **Definition**: Attendance is a property of a run that says whether a person is watching it while it runs: interactive, mixed or unattended.
- **Scope**: Includes the attendance a harness is built for (agent-design records it per harness: Claude Code interactive, SWE-agent and mini-SWE-agent unattended; Keel aims at unattended), a run started by a `trigger` with nobody present, and a mixed run that a person may join mid-way. Excludes which actions need an approval (`permission-mode`) and who answers when one is asked (`approval`, `escalation`): an unattended run can still ask, but its question waits or goes elsewhere.
- **Aliases**: unattended, attended, interactive run, headless run, hands-off
- **Near miss**: A `permission-mode` such as auto mode: it decides which actions need asking, not whether anyone is there to ask. A background sub-agent: unattended only if no person watches the run that started it.
- **Kind**: thing
- **Related**: `run`, `permission-mode`, `approval`, `trigger`

### model capability (`model-capability`)
- **Definition**: A model capability is a property of a model that a task can depend on, such as replying as JSON that follows a schema, taking images or audio, calling tools, or accepting a context window of a given size.
- **Scope**: Includes what a model can do or accept, whether the provider documents it or a harness tests it. Excludes the model itself (`language-model`), the limit alone (`context-window` is one capability) and a harness's own feature, such as compaction, that works on any model.
- **Aliases**: model feature
- **Near miss**: A model provider's price or rate limit: a property of the service, not of what the model can do.
- **Kind**: property
- **Related**: `language-model`, `context-window`, `model-provider`

### benchmark (`benchmark`)
- **Definition**: A benchmark is an eval published for comparing agents or models across groups.
- **Scope**: Includes SWE-bench, Terminal-Bench, DAB.
- **Aliases**: leaderboard
- **Near miss**: A project's own eval suite: not published for comparison.
- **Kind**: thing
- **Broader**: `eval`

### model (`language-model`)
- **Definition**: A model is a neural network that a harness calls to produce text and tool calls.
- **Scope**: Includes a model identified by its provider's id (`gpt-5.4`, `claude-opus-5-5`) and its reasoning settings. Excludes the configured agent built on it and the area value `model` (label "model access").
- **Aliases**: LLM, large language model
- **Near miss**: A model provider: the company or service that serves the model.
- **Kind**: thing
- **Related**: `model-provider`

### tool surface (`tool-surface`)
- **Definition**: A tool surface is a set of tools an agent is offered in a run.
- **Scope**: Includes deferred tools that can be loaded on demand. Excludes a UI surface where output is shown.
- **Aliases**: toolset, tool list, tool set
- **Near miss**: Keel's tool group: a named, reusable set used to grant tools; a run's tool surface may combine several.
- **Kind**: thing
- **Related**: `agent-tool`

### trace (`trace`)
- **Definition**: A trace is a record of a run as nested timed spans for monitoring.
- **Scope**: Includes OTel GenAI spans and their attributes. Excludes the model-visible conversation (`transcript`).
- **Aliases**: spans, telemetry trace
- **Near miss**: A transcript: what the model saw, not how long each part took.
- **Kind**: thing
- **Related**: `transcript`

### eval (`eval`)
- **Definition**: An eval is a set of tasks with scoring that measures how well an agent or model does a kind of work.
- **Scope**: Includes a project's own eval suites. Excludes checks inside a run (`self-verification`).
- **Aliases**: evaluation, evals, eval suite, test suite
- **Near miss**: Self-verification: the agent checking its own work during a run.
- **Kind**: thing
- **Related**: `benchmark`, `self-verification`

### pipeline (`pipeline`)
- **Definition**: A pipeline is a defined graph of runs joined by edges, so that one run's outcome starts the next.
- **Scope**: Includes Keel's pipelines and Forge's plan-to-implement chain.
- **Aliases**: workflow, chain
- **Near miss**: An orchestrator: an agent deciding at run time, not a defined graph.
- **Kind**: thing
- **Related**: `trigger`

### context window (`context-window`)
- **Definition**: A context window is a limit on how many tokens a model accepts on one request, its reply included.
- **Scope**: Includes the limit and the space it bounds, which content is loaded into or cut from. The text that fills it on one request is the `model-prompt`. Excludes the area value `context`, which is about how it is filled.
- **Aliases**: model context
- **Near miss**: Memory: kept across runs and loaded into the context window only when retrieved.
- **Kind**: thing
- **Related**: `system-prompt`, `compaction`, `model-prompt`

### handoff (`handoff`)
- **Definition**: A handoff is a happening in which a run or an agent passes its work to a person, another run or another agent instead of finishing it, and does not get it back.
- **Scope**: Includes Keel's `HandOff` ending, giving a task to a person to finish, and passing control inside a run to another agent that answers in its place (OpenAI Agents SDK `transfer_to_<agent>` tools, LangGraph swarm's `active_agent`, Microsoft Agent Framework's Handoff pattern).
- **Aliases**: hand-off, hand off, transfer, agent transfer
- **Near miss**: A sub-agent's report: returned to its spawner, which carries on. An `escalation`: passes one decision to a stricter check and the run carries on once it is answered.
- **Kind**: happening
- **Related**: `escalation`

### self-verification (`self-verification`)
- **Definition**: A self-verification is a happening in which an agent checks its own work before it ends.
- **Scope**: Includes running tests, completion gates the agent must pass, and re-reading its diff. Excludes another model reviewing it (`second-model`).
- **Aliases**: self-check, self-review
- **Near miss**: A completion gate run by code: the check is a rule; self-verification is when the agent itself checks.
- **Kind**: happening
- **Related**: `eval`

### artifact (`artifact`)
- **Definition**: An artifact is a piece of durable content that a run produces or is handed, with an identity, a media type and a record of where it came from.
- **Scope**: Includes drafts, renders and other derived forms as well as final documents. Excludes a `tool-result`, the transient message returned to the model, which may point to an artifact; a reference to an artifact is only a pointer to it. Excludes a Claude Artifact, which is one product's page, not the general thing. It is one thing a run produces; the `output` area sorts such products by what they are for, and its alias "artefact" names that area, not this term.
- **Near miss**: A tool result that carries a render's text back to the model: the message is transient; the stored render is the artifact.
- **Kind**: thing
- **Related**: `tool-result`, `recording`, `mcp-app`, `artifact-revision`

### skill (`skill`)
- **Definition**: A skill is a packaged folder of instructions and files that an agent loads when the description in its manifest matches the task.
- **Scope**: Includes Anthropic Agent Skills and the same format in other harnesses. Excludes the everyday sense of a capability.
- **Aliases**: Agent Skill, SKILL.md
- **Near miss**: A slash command: run when a person types it, not chosen by the model from a description.
- **Kind**: thing
- **Related**: `plugin`

### transcript (`transcript`)
- **Definition**: A transcript is a record of everything the model saw and did in a run, in order.
- **Scope**: Includes messages, tool calls and results as the model saw them. Excludes traces (timing and structure, `trace`).
- **Aliases**: trajectory, conversation log
- **Near miss**: A trace: spans with timings, not the conversation.
- **Kind**: thing
- **Related**: `run`, `trace`

### steer (`steer`)
- **Definition**: A steer is a message that a harness or second model adds during a run to redirect the agent.
- **Scope**: Includes nudges, loop warnings, a reminder of a rule the agent is drifting from, and a trajectory judge's feedback, whatever channel carries them.
- **Aliases**: nudge
- **Near miss**: An approval prompt: asks a person, does not redirect the model. A person's message typed while the agent works (which some harnesses call steering): it is the person's input, `person` deciding, not a steer. A `system-reminder` that only reports a fact, such as which tool calls were lost to a restart: it informs, and the agent decides what to do.
- **Kind**: thing
- **Related**: `system-reminder`, `loop-detection`

### compaction (`compaction`)
- **Definition**: A compaction is a happening in which a harness replaces older parts of the context window with a shorter form to stay within its limit.
- **Scope**: Includes summarisation, anchored or incremental summaries, and clearing or cutting old tool results already in the context window when the harness does it to fit the limit. Excludes cutting a tool result as it arrives, which is a `truncation` on its own.
- **Aliases**: summarisation, context compression, auto-compact
- **Near miss**: Memory consolidation: between runs, for later runs, not to fit this one. A tool result cut to 30,000 characters when it is returned: that is a `truncation` and nothing older is replaced.
- **Kind**: happening
- **Related**: `context-window`, `truncation`

### harness (`harness`)
- **Definition**: A harness is a program that runs one or more agents: it builds each model request, executes tool calls, enforces limits and keeps the transcript.
- **Scope**: Includes products and CLIs (Claude Code, Codex CLI, Gemini CLI, OpenCode, Goose), SWE-bench scaffolds and Keel itself. Excludes libraries for building one (`agent-sdk`) and the model provider's API.
- **Aliases**: scaffold, agent product, coding agent, agent runtime
- **Near miss**: An agent SDK such as Pydantic AI: it supplies the parts a harness is built from but is not itself a running program.
- **Kind**: thing
- **Related**: `agent`

### system prompt (`system-prompt`)
- **Definition**: A system prompt is a block of fixed text that a harness puts before the conversation to configure an agent.
- **Scope**: Includes generated blocks (environment, tool guidance). Excludes repo instructions loaded from files (`context-file`).
- **Aliases**: base prompt, system message, instructions
- **Near miss**: A context file: written by a repo's owners and loaded per repo, not part of the harness.
- **Kind**: thing
- **Related**: `context-window`

### tool result (`tool-result`)
- **Definition**: A tool result is a message that a harness returns to the model after a tool call.
- **Scope**: Includes errors, truncated output and refs to large results stored elsewhere.
- **Aliases**: tool output, observation
- **Near miss**: The tool's side effect (a file written): the result is only what the model is told.
- **Kind**: thing
- **Related**: `agent-tool`

### sandbox (`sandbox`)
- **Definition**: A sandbox is an isolated environment that limits what a run's tool calls can reach.
- **Scope**: Includes OS sandboxes, containers, micro-VMs and in-process interpreters for code mode.
- **Aliases**: isolation, container
- **Near miss**: A permission mode: decides what is asked, not what can be reached. A git worktree per sub-agent ("worktree isolation"): keeps runs' file changes apart, but each can still reach everything its tools can.
- **Kind**: thing

### MCP App (`mcp-app`)
- **Definition**: An MCP App is an interactive view that an MCP server supplies as a `ui://` resource for the host to render.
- **Scope**: Includes views defined by SEP-1865. Excludes artefacts a model writes itself (generated HTML pages).
- **Aliases**: MCP Apps, ui:// view
- **Near miss**: A Claude Artifact: written by the model, not served by an MCP server.
- **Kind**: thing
- **Related**: `mcp`

### harness richness (`harness-richness`)
- **Definition**: Harness richness is a property of a harness that says how much it does around the model: minimal, moderate or maximal.
- **Scope**: Includes what the harness adds beyond a model loop with a shell: its tools, checks, memory, recovery and coordination, as agent-design grades each harness. Excludes what a run is allowed to do (`authority`) and which built-in context it loads (`built-in-scope`).
- **Aliases**: richness, scaffold richness, thin harness, thick harness, minimal scaffold
- **Near miss**: A `tool-surface`: the tools a model is offered is one part of richness, not the whole. The "minimalist scaffold" archetype of the papers: a harness whose richness is minimal, not a separate concept.
- **Kind**: thing
- **Related**: `harness`, `tool-surface`

### agent SDK (`agent-sdk`)
- **Definition**: An agent SDK is a library for building harnesses and agents in code.
- **Scope**: Includes the Claude Agent SDK, OpenAI Agents SDK, LangGraph, Pydantic AI, Google ADK. Excludes the harness built with it.
- **Aliases**: SDK, agent framework, framework
- **Near miss**: The Claude Agent SDK spawns the Claude Code CLI: the SDK is the library, the CLI is the harness.
- **Kind**: thing
- **Related**: `harness`

### tool (`agent-tool`)
- **Definition**: A tool is a capability an agent can call by name with arguments, defined by a name, a description and an input schema.
- **Scope**: Includes built-in tools (Read, Edit, Bash), tools from MCP servers, and generated tools (Keel's Complete). Excludes the area value `tool` (label "tool use").
- **Aliases**: function, function tool
- **Near miss**: A skill: instructions and files the agent reads, not a callable function (though a skill may bring tools).
- **Kind**: thing
- **Related**: `tool-surface`, `tool-result`

### artifact starter (`artifact-starter`)
- **Definition**: An artifact starter is a mechanism that supplies the first artifact for an authoring run.
- **Scope**: Includes an empty artifact, a draft from a model or a specialist, a deterministic fit and an existing document being edited. The first artifact then goes through the same revision, checking and acceptance as any other. Excludes the prompt or input that tells the agent what to make without supplying an artifact.
- **Aliases**: starter
- **Near miss**: A `trigger`: decides that work starts, not what the first artifact is.
- **Kind**: thing
- **Related**: `artifact`, `artifact-revision`

### effort level (`effort-level`)
- **Definition**: An effort level is a setting of a model call, from a short ordered list from low to maximum, that sets how much reasoning and how many tokens the model spends on a request.
- **Scope**: Chosen separately from which model runs. Includes a CLI `/effort` setting, a provider's reasoning effort and the effort field of a deployment tier. Excludes a `run-budget`, a limit on what a whole run may spend, and a `risk-tier`, which sets scrutiny of an action.
- **Aliases**: reasoning effort
- **Near miss**: A `risk-tier`: sets how closely a change is checked, not how hard the model thinks.
- **Kind**: thing
- **Related**: `language-model`, `model-capability`, `run-budget`

### hook (`hook`)
- **Definition**: A hook is a user-configured command that a harness runs at a named point in a run.
- **Scope**: Includes pre- and post-tool-use hooks and session-start hooks. Excludes the harness's own built-in checks (`rule`).
- **Aliases**: lifecycle hook, callback
- **Near miss**: Middleware in an SDK: code in the same process, set by the developer rather than the user.
- **Kind**: thing
- **Related**: `plugin`

### trigger (`trigger`)
- **Definition**: A trigger is a configured source of events that starts a run or a pipeline without a person starting it.
- **Scope**: Includes schedules, webhooks, MCP events and run outcomes.
- **Aliases**: automation, schedule
- **Near miss**: A hook: runs a command inside a run, does not start one.
- **Kind**: thing
- **Related**: `pipeline`

### code review (`code-review`)
- **Definition**: A code review is a happening in which a change is checked for faults before it is merged.
- **Scope**: Includes review by people, by review bots and by reviewer sub-agents. Excludes the agent checking its own work (`self-verification`).
- **Aliases**: PR review, review
- **Near miss**: Self-review: the same agent, the same run.
- **Kind**: happening
- **Related**: `self-verification`

### sub-agent (`sub-agent`)
- **Definition**: A sub-agent is an agent started by another agent to do part of its task and report back.
- **Scope**: Includes Claude Code's Task sub-agents, workers, forks and delegated runs that return a result to their spawner. Excludes a separate run started by a trigger.
- **Aliases**: subagent, worker, child agent, delegate
- **Near miss**: A second model that checks an action: it decides rather than does work (`second-model`).
- **Kind**: role
- **Broader**: `agent`
- **Related**: `orchestrator`

### context file (`context-file`)
- **Definition**: A context file is a file of instructions for agents that a harness finds by a fixed rule and loads into the context window.
- **Scope**: Includes AGENTS.md, CLAUDE.md, GEMINI.md, .cursorrules and nested per-folder files in a repo, a user's global file (`~/.claude/CLAUDE.md`), and an org policy file. Excludes memory files a run writes for itself (`memory`).
- **Aliases**: AGENTS.md, CLAUDE.md, instruction file, rules file, conventions file
- **Near miss**: A skill: loaded only when its description matches, not whenever the repo is open.
- **Kind**: thing
- **Related**: `system-prompt`

### artifact revision (`artifact-revision`)
- **Definition**: An artifact revision is a recorded operation that derives a new version of an artifact from a known parent version, or creates the first version.
- **Scope**: Includes whole-artifact replacement, a text patch, structured edits and a deterministic proposal. Records the operation, the parent, the resulting digest and any state needed to replay it. A revert can be another revision. Excludes the checks on the new version and the decision to accept it, which are separate (`acceptance-policy`).
- **Near miss**: A `replay`: a framework running a step again to rebuild state, not the change that step recorded.
- **Kind**: happening
- **Related**: `artifact`, `artifact-starter`, `acceptance-policy`, `replay`, `content-bound-approval`

### agent (`agent`)
- **Definition**: An agent is a model configured to act, with a prompt and tools, in a loop that runs its tool calls and returns the results to it.
- **Scope**: Includes the orchestrator of a run and every sub-agent (Keel: one model context inside a run). Excludes the product or program that runs the loop, which is a `harness`; "coding agent" in the research docs usually names a harness and is an alias there only when it means the configured model.
- **Aliases**: agent loop, AI agent
- **Near miss**: Claude Code: it is a harness that runs agents; calling it "an agent" is the product sense.
- **Kind**: thing

### prompt (`model-prompt`)
- **Definition**: A prompt is a body of text that a harness sends to a language model on one request: fixed instructions, tool definitions, conversation, tool results and injected text.
- **Scope**: Includes every part sent on the request, whoever wrote it, and the prompt as assembled for one sub-agent or one second-model call. Excludes the model's reply.
- **Aliases**: model prompt, model input
- **Near miss**: A system prompt: one fixed part of it. A context window: the limit it must fit inside, not the text.
- **Kind**: thing
- **Related**: `context-window`, `system-prompt`

### session (`session`)
- **Definition**: A session is a continuing interaction between a person and a harness that can span several runs.
- **Scope**: Includes a Claude Code terminal session and a chat thread. Excludes the MCP protocol session removed in the `2026-07-28` MCP revision (a hidden label here, not a concept).
- **Aliases**: conversation, thread, chat
- **Near miss**: A run: one execution, which a session may contain several of.
- **Kind**: happening
- **Related**: `run`

### MCP server (`mcp-server`)
- **Definition**: An MCP server is a program that offers tools, resources or prompts to harnesses over MCP.
- **Scope**: Includes local stdio servers and remote HTTP servers, and the connectors that claude.ai lists.
- **Aliases**: server, connector, MCP integration
- **Near miss**: A plugin: a package that may bundle MCP servers with skills and hooks.
- **Kind**: thing
- **Related**: `mcp`, `plugin`

### memory (`memory`)
- **Definition**: A memory is a body of information that an agent system keeps across runs so that later runs can use it.
- **Scope**: Includes curated notes, learnings, episodic logs and their stores. Excludes the context window of one run.
- **Aliases**: long-term memory, agent memory
- **Near miss**: A transcript: a record of one run, which becomes memory only if something extracts from it.
- **Kind**: thing
- **Related**: `context-window`

### orchestrator (`orchestrator`)
- **Definition**: An orchestrator is an agent that starts sub-agents and owns the run's ending.
- **Scope**: Includes Keel's top-level agent and Claude Code's coordinator mode.
- **Aliases**: coordinator, lead agent, parent agent, main agent
- **Near miss**: A dispatcher or pipeline: fixed code that routes work, not an agent.
- **Kind**: role
- **Broader**: `agent`
- **Related**: `sub-agent`

### approval (`approval`)
- **Definition**: An approval is a happening in which a person, a rule or a second model allows an action before it runs.
- **Scope**: Includes permission prompts, an `allow-list` applied by code and an auto-mode classifier's allow.
- **Aliases**: permission prompt, confirmation, consent
- **Near miss**: A review of finished work: after the fact, `code-review`. A reviewer approving a pull request: allows a change to merge, not an action to run.
- **Kind**: happening
- **Related**: `permission-mode`, `allow-list`, `blocking-monitor`, `escalation`

### run (`run`)
- **Definition**: A run is an execution of an agent configuration from its start to its ending.
- **Scope**: Includes a run's sub-agents (they are part of it). Excludes a person's longer interaction across many runs (`session`). The verb "run" is not this term.
- **Aliases**: execution, job, task run
- **Near miss**: A session in a chat UI, which may contain many runs.
- **Kind**: happening
- **Related**: `session`, `transcript`

### permission mode (`permission-mode`)
- **Definition**: A permission mode is a setting that fixes which actions need an approval.
- **Scope**: Includes Claude Code's default, plan, accept-edits and auto modes, Codex's approval modes. Excludes other uses of "mode" (Forge's `mode: implement`, Roo Code's personas), which are not this term.
- **Aliases**: approval mode, approval policy
- **Near miss**: Plan mode as a way of working: it also restricts tools, but its point is planning first. An approval policy file such as Cursor's `APPROVAL_POLICY.md`: it sets which pull requests need a person's review, not which of a run's actions need an approval (agent-design/risk.md §12g).
- **Kind**: thing
- **Related**: `approval`

# Cases

a14: Having finished the edit, it runs the tests and reads over its diff before saying it is done.
a46: Seventy billion parameters that turn tokens into more tokens.
a59: One reply is given 0.7 for politeness.
a56: What hands over a blank canvas, or a rough fit of the photo, as version 1.
a44: The vendor allows a hundred requests a minute.
a05: The program slips in a line: "You have opened this file five times. Try something else."
a02: Overnight, a job goes through last week's finished logs and rewrites the notes that next week's jobs will open with. The rewriting.
a52: Each message, command and output, in sequence, as the weights were shown them.
a41: Picking "high" and not "medium" for how hard it thinks.
a30: A seat map that the airline's connector supplies and the chat program draws in a frame, where you can click a seat.
a38: The vendor's own opening text, the same in every project: "You are a careful engineer..."
a25: One product is a hundred-line loop and a shell; another adds planning, checking, notes and helpers. What differs between them?
a09: The switch that says writes must be put to somebody first and reads need not be.
a34: A directory with advice on making slides and some templates, opened only if somebody wants slides.
a26: Twelve functions are offered at the start and forty more can be looked up when wanted. All fifty-two.
a51: A week of back and forth with the same person, taking in eleven such goes.
a48: What you install and open in a terminal; it sends the requests and carries out the commands that come back.
a12: A file saying that changes to billing code need two people's sign-off before they go into main.
a10: All commands go off inside a box with no network and one visible folder.
a19: The one that sent out the five copies and writes the final answer.
a57: Sixty of our own tickets with a marking scheme, gone through whenever we think of changing models.
a21: The cron line that sets off the nightly dependency check.
a22: A shell line the user set up to tidy each file as soon as the program has saved it.
a32: The published rules that such a process and its callers both follow when they exchange messages.
a61: It meets a risky command, asks the security team's stricter checker, waits for the answer and carries on.
a07: The program adds a line: "The calendar connection dropped and three calls were lost."
a03: A text file the assistant wrote on Monday, which Tuesday's job opens to see what the user likes.
a15: The build server refuses to merge until the linter passes.
a62: It is set to "never ask" while its owner watches each line scroll past. The "never ask" part.
a54: A saved drawing with a digest, a file type and a note of which job made it.
a06: While it works, its owner types: "Use Postgres instead."
a08: A list in the settings lets `git status` go ahead and nobody is asked. The moment it is let through.
a37: Rules that the IT department put on every laptop, picked up automatically whichever project is open.
a29: The customer record that vanished from the live database when the call went through.
a50: One go, from being asked to being finished, helpers' work and all.
a60: After a crash the framework carries out the first nine steps again to get back to where it was.
a13: The team lead reads the change, spots a missing null check and sends it back before it goes into main.
a23: A function that the product's own developers wrote inside its code, called ahead of each request.
a33: One install that brings three sets of guidance, two start-up commands and a calendar connection.
a04: A log of 90,000 characters is clipped to its first 30,000 on its way back from the shell. The clipping.
a36: Markdown at the top of a repository, always read at the start: "use tabs; run make test".
a58: Five hundred GitHub issues with a public league table.
a35: `/deploy`, typed by whoever wants a release.
a66: It writes up what it has found so far for the help desk, and somebody there finishes the case.
a16: A cheap classifier decides a shell command is harmless and lets it go ahead. The letting.
a55: The logged change "replace paragraph 4", which turned version 6 into version 7.
a20: When planning succeeds, implementing begins; when that succeeds, reviewing begins. All of it is laid down beforehand in a file.
a63: It is set to "never ask" while its owner watches each line scroll past. The owner watching.
a67: The paragraph that a helper sends back to the one that started it.
a28: The line "no tickets found", which the model reads after its search.
a27: `search_tickets`, which takes a query string and a limit.
a24: Nobody will look at it until the morning. Which fact about the job is this?
a18: Five copies each search one folder and send back a paragraph. One of the five.
a65: A subscription that opens a job whenever an issue is given a certain label.
a53: A picture in which request 3 took 2.1 seconds and sits inside step 2.
a17: The triage bot gives the customer to the billing bot, which answers from then on.
a39: Everything posted in the 17th request: opening text, function descriptions, messages so far.
a68: Whether a program that sends requests has its own notes, checks and recovery, or leaves all that out.
a45: An endpoint that answers for forty different sets of weights, some of them other people's.
a47: A pip package with classes for loops and for registering functions.
a31: A process on a laptop that lets any compatible assistant read the calendar.
a64: A model that looks at each proposed command and answers yes or no, and does nothing else.
a01: Just before the next request the program swaps the first forty messages for a two-page digest, as they would no longer fit.
a42: A cap of five dollars on the whole job.
a49: These weights, those instructions and six functions, going round until the job is done.
a43: It accepts photographs; its cheaper sibling does not.
a40: 200,000 tokens: the most it will take at once.
a11: Each helper gets its own checkout, so that their edits do not collide.
