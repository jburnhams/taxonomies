Below is a glossary, then 88 cases. Use only the glossary. Do not use any tool.

In each sentence one word is in bold. Answer `right` if the sentence uses it as this glossary means it, or `wrong` if what the sentence says could not be true of the thing the glossary defines, or is true of another term instead.

Reply with CSV and nothing else: a header line `id,answer`, then one line per case, all 88 of them.

# Glossary

### MCP server (`mcp-server`)
- **Definition**: An MCP server is a program that offers tools, resources or prompts to harnesses over MCP.
- **Scope**: Includes local stdio servers and remote HTTP servers, and the connectors that claude.ai lists.
- **Aliases**: server, connector, MCP integration
- **Near miss**: A plugin: a package that may bundle MCP servers with skills and hooks.
- **Kind**: thing
- **Related**: `mcp`, `plugin`

### model (`language-model`)
- **Definition**: A model is a neural network that a harness calls to produce text and tool calls.
- **Scope**: Includes a model identified by its provider's id (`gpt-5.4`, `claude-opus-5-5`) and its reasoning settings. Excludes the configured agent built on it and the area value `model` (label "model access").
- **Aliases**: LLM, large language model
- **Near miss**: A model provider: the company or service that serves the model.
- **Kind**: thing
- **Related**: `model-provider`

### effort level (`effort-level`)
- **Definition**: An effort level is a setting of a model call, from a short ordered list from low to maximum, that sets how much reasoning and how many tokens the model spends on a request.
- **Scope**: Chosen separately from which model runs. Includes a CLI `/effort` setting, a provider's reasoning effort and the effort field of a deployment tier. Excludes a `run-budget`, a limit on what a whole run may spend, and a `risk-tier`, which sets scrutiny of an action.
- **Aliases**: reasoning effort
- **Near miss**: A `risk-tier`: sets how closely a change is checked, not how hard the model thinks.
- **Kind**: thing
- **Related**: `language-model`, `model-capability`, `run-budget`

### permission mode (`permission-mode`)
- **Definition**: A permission mode is a setting that fixes which actions need an approval.
- **Scope**: Includes Claude Code's default, plan, accept-edits and auto modes, Codex's approval modes. Excludes other uses of "mode" (Forge's `mode: implement`, Roo Code's personas), which are not this term.
- **Aliases**: approval mode, approval policy
- **Near miss**: Plan mode as a way of working: it also restricts tools, but its point is planning first. An approval policy file such as Cursor's `APPROVAL_POLICY.md`: it sets which pull requests need a person's review, not which of a run's actions need an approval (agent-design/risk.md §12g).
- **Kind**: thing
- **Related**: `approval`

### trace (`trace`)
- **Definition**: A trace is a record of a run as nested timed spans for monitoring.
- **Scope**: Includes OTel GenAI spans and their attributes. Excludes the model-visible conversation (`transcript`).
- **Aliases**: spans, telemetry trace
- **Near miss**: A transcript: what the model saw, not how long each part took.
- **Kind**: thing
- **Related**: `transcript`

### attendance (`attendance`)
- **Definition**: Attendance is a property of a run that says whether a person is watching it while it runs: interactive, mixed or unattended.
- **Scope**: Includes the attendance a harness is built for (agent-design records it per harness: Claude Code interactive, SWE-agent and mini-SWE-agent unattended; Keel aims at unattended), a run started by a `trigger` with nobody present, and a mixed run that a person may join mid-way. Excludes which actions need an approval (`permission-mode`) and who answers when one is asked (`approval`, `escalation`): an unattended run can still ask, but its question waits or goes elsewhere.
- **Aliases**: unattended, attended, interactive run, headless run, hands-off
- **Near miss**: A `permission-mode` such as auto mode: it decides which actions need asking, not whether anyone is there to ask. A background sub-agent: unattended only if no person watches the run that started it.
- **Kind**: thing
- **Related**: `run`, `permission-mode`, `approval`, `trigger`

### run (`run`)
- **Definition**: A run is an execution of an agent configuration from its start to its ending.
- **Scope**: Includes a run's sub-agents (they are part of it). Excludes a person's longer interaction across many runs (`session`). The verb "run" is not this term.
- **Aliases**: execution, job, task run
- **Near miss**: A session in a chat UI, which may contain many runs.
- **Kind**: happening
- **Related**: `session`, `transcript`

### eval (`eval`)
- **Definition**: An eval is a set of tasks with scoring that measures how well an agent or model does a kind of work.
- **Scope**: Includes a project's own eval suites. Excludes checks inside a run (`self-verification`).
- **Aliases**: evaluation, evals, eval suite, test suite
- **Near miss**: Self-verification: the agent checking its own work during a run.
- **Kind**: thing
- **Related**: `benchmark`, `self-verification`

### prompt (`model-prompt`)
- **Definition**: A prompt is a body of text that a harness sends to a language model on one request: fixed instructions, tool definitions, conversation, tool results and injected text.
- **Scope**: Includes every part sent on the request, whoever wrote it, and the prompt as assembled for one sub-agent or one second-model call. Excludes the model's reply.
- **Aliases**: model prompt, model input
- **Near miss**: A system prompt: one fixed part of it. A context window: the limit it must fit inside, not the text.
- **Kind**: thing
- **Related**: `context-window`, `system-prompt`

### harness (`harness`)
- **Definition**: A harness is a program that runs one or more agents: it builds each model request, executes tool calls, enforces limits and keeps the transcript.
- **Scope**: Includes products and CLIs (Claude Code, Codex CLI, Gemini CLI, OpenCode, Goose), SWE-bench scaffolds and Keel itself. Excludes libraries for building one (`agent-sdk`) and the model provider's API.
- **Aliases**: scaffold, agent product, coding agent, agent runtime
- **Near miss**: An agent SDK such as Pydantic AI: it supplies the parts a harness is built from but is not itself a running program.
- **Kind**: thing
- **Related**: `agent`

### tool surface (`tool-surface`)
- **Definition**: A tool surface is a set of tools an agent is offered in a run.
- **Scope**: Includes deferred tools that can be loaded on demand. Excludes a UI surface where output is shown.
- **Aliases**: toolset, tool list, tool set
- **Near miss**: Keel's tool group: a named, reusable set used to grant tools; a run's tool surface may combine several.
- **Kind**: thing
- **Related**: `agent-tool`

### harness richness (`harness-richness`)
- **Definition**: Harness richness is a property of a harness that says how much it does around the model: minimal, moderate or maximal.
- **Scope**: Includes what the harness adds beyond a model loop with a shell: its tools, checks, memory, recovery and coordination, as agent-design grades each harness. Excludes what a run is allowed to do (`authority`) and which built-in context it loads (`built-in-scope`).
- **Aliases**: richness, scaffold richness, thin harness, thick harness, minimal scaffold
- **Near miss**: A `tool-surface`: the tools a model is offered is one part of richness, not the whole. The "minimalist scaffold" archetype of the papers: a harness whose richness is minimal, not a separate concept.
- **Kind**: thing
- **Related**: `harness`, `tool-surface`

### compaction (`compaction`)
- **Definition**: A compaction is a happening in which a harness replaces older parts of the context window with a shorter form to stay within its limit.
- **Scope**: Includes summarisation, anchored or incremental summaries, and clearing or cutting old tool results already in the context window when the harness does it to fit the limit. Excludes cutting a tool result as it arrives, which is a `truncation` on its own.
- **Aliases**: summarisation, context compression, auto-compact
- **Near miss**: Memory consolidation: between runs, for later runs, not to fit this one. A tool result cut to 30,000 characters when it is returned: that is a `truncation` and nothing older is replaced.
- **Kind**: happening
- **Related**: `context-window`, `truncation`

### trigger (`trigger`)
- **Definition**: A trigger is a configured source of events that starts a run or a pipeline without a person starting it.
- **Scope**: Includes schedules, webhooks, MCP events and run outcomes.
- **Aliases**: automation, schedule
- **Near miss**: A hook: runs a command inside a run, does not start one.
- **Kind**: thing
- **Related**: `pipeline`

### pipeline (`pipeline`)
- **Definition**: A pipeline is a defined graph of runs joined by edges, so that one run's outcome starts the next.
- **Scope**: Includes Keel's pipelines and Forge's plan-to-implement chain.
- **Aliases**: workflow, chain
- **Near miss**: An orchestrator: an agent deciding at run time, not a defined graph.
- **Kind**: thing
- **Related**: `trigger`

### agent (`agent`)
- **Definition**: An agent is a model configured to act, with a prompt and tools, in a loop that runs its tool calls and returns the results to it.
- **Scope**: Includes the orchestrator of a run and every sub-agent (Keel: one model context inside a run). Excludes the product or program that runs the loop, which is a `harness`; "coding agent" in the research docs usually names a harness and is an alias there only when it means the configured model.
- **Aliases**: agent loop, AI agent
- **Near miss**: Claude Code: it is a harness that runs agents; calling it "an agent" is the product sense.
- **Kind**: thing

### model provider (`model-provider`)
- **Definition**: A model provider is a service that serves models through an API.
- **Scope**: Includes Anthropic, OpenAI, Google, NVIDIA NIM, OpenRouter, a local llama.cpp server.
- **Aliases**: provider, vendor, inference provider
- **Near miss**: A model family: Claude or Gemini names models, not the service.
- **Kind**: thing
- **Related**: `language-model`

### model capability (`model-capability`)
- **Definition**: A model capability is a property of a model that a task can depend on, such as replying as JSON that follows a schema, taking images or audio, calling tools, or accepting a context window of a given size.
- **Scope**: Includes what a model can do or accept, whether the provider documents it or a harness tests it. Excludes the model itself (`language-model`), the limit alone (`context-window` is one capability) and a harness's own feature, such as compaction, that works on any model.
- **Aliases**: model feature
- **Near miss**: A model provider's price or rate limit: a property of the service, not of what the model can do.
- **Kind**: property
- **Related**: `language-model`, `context-window`, `model-provider`

### MCP App (`mcp-app`)
- **Definition**: An MCP App is an interactive view that an MCP server supplies as a `ui://` resource for the host to render.
- **Scope**: Includes views defined by SEP-1865. Excludes artefacts a model writes itself (generated HTML pages).
- **Aliases**: MCP Apps, ui:// view
- **Near miss**: A Claude Artifact: written by the model, not served by an MCP server.
- **Kind**: thing
- **Related**: `mcp`

### artifact revision (`artifact-revision`)
- **Definition**: An artifact revision is a recorded operation that derives a new version of an artifact from a known parent version, or creates the first version.
- **Scope**: Includes whole-artifact replacement, a text patch, structured edits and a deterministic proposal. Records the operation, the parent, the resulting digest and any state needed to replay it. A revert can be another revision. Excludes the checks on the new version and the decision to accept it, which are separate (`acceptance-policy`).
- **Near miss**: A `replay`: a framework running a step again to rebuild state, not the change that step recorded.
- **Kind**: happening
- **Related**: `artifact`, `artifact-starter`, `acceptance-policy`, `replay`, `content-bound-approval`

### MCP (`mcp`)
- **Definition**: MCP is a protocol by which a harness discovers and calls tools, resources and prompts offered by separate servers.
- **Scope**: Includes the base protocol and its extensions (Apps, Events, Tasks). The full name is an alias (spec N8: the abbreviation is far commoner).
- **Aliases**: Model Context Protocol
- **Near miss**: An agent SDK's own tool interface: in-process, not a protocol between programs.
- **Kind**: thing
- **Related**: `mcp-server`, `mcp-app`

### sub-agent (`sub-agent`)
- **Definition**: A sub-agent is an agent started by another agent to do part of its task and report back.
- **Scope**: Includes Claude Code's Task sub-agents, workers, forks and delegated runs that return a result to their spawner. Excludes a separate run started by a trigger.
- **Aliases**: subagent, worker, child agent, delegate
- **Near miss**: A second model that checks an action: it decides rather than does work (`second-model`).
- **Kind**: role
- **Broader**: `agent`
- **Related**: `orchestrator`

### code review (`code-review`)
- **Definition**: A code review is a happening in which a change is checked for faults before it is merged.
- **Scope**: Includes review by people, by review bots and by reviewer sub-agents. Excludes the agent checking its own work (`self-verification`).
- **Aliases**: PR review, review
- **Near miss**: Self-review: the same agent, the same run.
- **Kind**: happening
- **Related**: `self-verification`

### handoff (`handoff`)
- **Definition**: A handoff is a happening in which a run or an agent passes its work to a person, another run or another agent instead of finishing it, and does not get it back.
- **Scope**: Includes Keel's `HandOff` ending, giving a task to a person to finish, and passing control inside a run to another agent that answers in its place (OpenAI Agents SDK `transfer_to_<agent>` tools, LangGraph swarm's `active_agent`, Microsoft Agent Framework's Handoff pattern).
- **Aliases**: hand-off, hand off, transfer, agent transfer
- **Near miss**: A sub-agent's report: returned to its spawner, which carries on. An `escalation`: passes one decision to a stricter check and the run carries on once it is answered.
- **Kind**: happening
- **Related**: `escalation`

### skill (`skill`)
- **Definition**: A skill is a packaged folder of instructions and files that an agent loads when the description in its manifest matches the task.
- **Scope**: Includes Anthropic Agent Skills and the same format in other harnesses. Excludes the everyday sense of a capability.
- **Aliases**: Agent Skill, SKILL.md
- **Near miss**: A slash command: run when a person types it, not chosen by the model from a description.
- **Kind**: thing
- **Related**: `plugin`

### approval (`approval`)
- **Definition**: An approval is a happening in which a person, a rule or a second model allows an action before it runs.
- **Scope**: Includes permission prompts, an `allow-list` applied by code and an auto-mode classifier's allow.
- **Aliases**: permission prompt, confirmation, consent
- **Near miss**: A review of finished work: after the fact, `code-review`. A reviewer approving a pull request: allows a change to merge, not an action to run.
- **Kind**: happening
- **Related**: `permission-mode`, `allow-list`, `blocking-monitor`, `escalation`

### tool result (`tool-result`)
- **Definition**: A tool result is a message that a harness returns to the model after a tool call.
- **Scope**: Includes errors, truncated output and refs to large results stored elsewhere.
- **Aliases**: tool output, observation
- **Near miss**: The tool's side effect (a file written): the result is only what the model is told.
- **Kind**: thing
- **Related**: `agent-tool`

### artifact (`artifact`)
- **Definition**: An artifact is a piece of durable content that a run produces or is handed, with an identity, a media type and a record of where it came from.
- **Scope**: Includes drafts, renders and other derived forms as well as final documents. Excludes a `tool-result`, the transient message returned to the model, which may point to an artifact; a reference to an artifact is only a pointer to it. Excludes a Claude Artifact, which is one product's page, not the general thing. It is one thing a run produces; the `output` area sorts such products by what they are for, and its alias "artefact" names that area, not this term.
- **Near miss**: A tool result that carries a render's text back to the model: the message is transient; the stored render is the artifact.
- **Kind**: thing
- **Related**: `tool-result`, `recording`, `mcp-app`, `artifact-revision`

### self-verification (`self-verification`)
- **Definition**: A self-verification is a happening in which an agent checks its own work before it ends.
- **Scope**: Includes running tests, completion gates the agent must pass, and re-reading its diff. Excludes another model reviewing it (`second-model`).
- **Aliases**: self-check, self-review
- **Near miss**: A completion gate run by code: the check is a rule; self-verification is when the agent itself checks.
- **Kind**: happening
- **Related**: `eval`

### agent SDK (`agent-sdk`)
- **Definition**: An agent SDK is a library for building harnesses and agents in code.
- **Scope**: Includes the Claude Agent SDK, OpenAI Agents SDK, LangGraph, Pydantic AI, Google ADK. Excludes the harness built with it.
- **Aliases**: SDK, agent framework, framework
- **Near miss**: The Claude Agent SDK spawns the Claude Code CLI: the SDK is the library, the CLI is the harness.
- **Kind**: thing
- **Related**: `harness`

### context file (`context-file`)
- **Definition**: A context file is a file of instructions for agents that a harness finds by a fixed rule and loads into the context window.
- **Scope**: Includes AGENTS.md, CLAUDE.md, GEMINI.md, .cursorrules and nested per-folder files in a repo, a user's global file (`~/.claude/CLAUDE.md`), and an org policy file. Excludes memory files a run writes for itself (`memory`).
- **Aliases**: AGENTS.md, CLAUDE.md, instruction file, rules file, conventions file
- **Near miss**: A skill: loaded only when its description matches, not whenever the repo is open.
- **Kind**: thing
- **Related**: `system-prompt`

### tool (`agent-tool`)
- **Definition**: A tool is a capability an agent can call by name with arguments, defined by a name, a description and an input schema.
- **Scope**: Includes built-in tools (Read, Edit, Bash), tools from MCP servers, and generated tools (Keel's Complete). Excludes the area value `tool` (label "tool use").
- **Aliases**: function, function tool
- **Near miss**: A skill: instructions and files the agent reads, not a callable function (though a skill may bring tools).
- **Kind**: thing
- **Related**: `tool-surface`, `tool-result`

### context window (`context-window`)
- **Definition**: A context window is a limit on how many tokens a model accepts on one request, its reply included.
- **Scope**: Includes the limit and the space it bounds, which content is loaded into or cut from. The text that fills it on one request is the `model-prompt`. Excludes the area value `context`, which is about how it is filled.
- **Aliases**: model context
- **Near miss**: Memory: kept across runs and loaded into the context window only when retrieved.
- **Kind**: thing
- **Related**: `system-prompt`, `compaction`, `model-prompt`

### session (`session`)
- **Definition**: A session is a continuing interaction between a person and a harness that can span several runs.
- **Scope**: Includes a Claude Code terminal session and a chat thread. Excludes the MCP protocol session removed in the `2026-07-28` MCP revision (a hidden label here, not a concept).
- **Aliases**: conversation, thread, chat
- **Near miss**: A run: one execution, which a session may contain several of.
- **Kind**: happening
- **Related**: `run`

### system prompt (`system-prompt`)
- **Definition**: A system prompt is a block of fixed text that a harness puts before the conversation to configure an agent.
- **Scope**: Includes generated blocks (environment, tool guidance). Excludes repo instructions loaded from files (`context-file`).
- **Aliases**: base prompt, system message, instructions
- **Near miss**: A context file: written by a repo's owners and loaded per repo, not part of the harness.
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

### benchmark (`benchmark`)
- **Definition**: A benchmark is an eval published for comparing agents or models across groups.
- **Scope**: Includes SWE-bench, Terminal-Bench, DAB.
- **Aliases**: leaderboard
- **Near miss**: A project's own eval suite: not published for comparison.
- **Kind**: thing
- **Broader**: `eval`

### memory (`memory`)
- **Definition**: A memory is a body of information that an agent system keeps across runs so that later runs can use it.
- **Scope**: Includes curated notes, learnings, episodic logs and their stores. Excludes the context window of one run.
- **Aliases**: long-term memory, agent memory
- **Near miss**: A transcript: a record of one run, which becomes memory only if something extracts from it.
- **Kind**: thing
- **Related**: `context-window`

### plugin (`plugin`)
- **Definition**: A plugin is a package that adds skills, commands, hooks, agents or MCP servers to a harness in one install.
- **Scope**: Includes Claude Code plugins and VS Code-style extensions that add agent features.
- **Aliases**: extension, bundle
- **Near miss**: An MCP server: one source of tools, which a plugin may contain.
- **Kind**: thing
- **Related**: `skill`, `mcp-server`, `hook`

### steer (`steer`)
- **Definition**: A steer is a message that a harness or second model adds during a run to redirect the agent.
- **Scope**: Includes nudges, loop warnings, a reminder of a rule the agent is drifting from, and a trajectory judge's feedback, whatever channel carries them.
- **Aliases**: nudge
- **Near miss**: An approval prompt: asks a person, does not redirect the model. A person's message typed while the agent works (which some harnesses call steering): it is the person's input, `person` deciding, not a steer. A `system-reminder` that only reports a fact, such as which tool calls were lost to a restart: it informs, and the agent decides what to do.
- **Kind**: thing
- **Related**: `system-reminder`, `loop-detection`

### artifact starter (`artifact-starter`)
- **Definition**: An artifact starter is a mechanism that supplies the first artifact for an authoring run.
- **Scope**: Includes an empty artifact, a draft from a model or a specialist, a deterministic fit and an existing document being edited. The first artifact then goes through the same revision, checking and acceptance as any other. Excludes the prompt or input that tells the agent what to make without supplying an artifact.
- **Aliases**: starter
- **Near miss**: A `trigger`: decides that work starts, not what the first artifact is.
- **Kind**: thing
- **Related**: `artifact`, `artifact-revision`

### hook (`hook`)
- **Definition**: A hook is a user-configured command that a harness runs at a named point in a run.
- **Scope**: Includes pre- and post-tool-use hooks and session-start hooks. Excludes the harness's own built-in checks (`rule`).
- **Aliases**: lifecycle hook, callback
- **Near miss**: Middleware in an SDK: code in the same process, set by the developer rather than the user.
- **Kind**: thing
- **Related**: `plugin`

### sandbox (`sandbox`)
- **Definition**: A sandbox is an isolated environment that limits what a run's tool calls can reach.
- **Scope**: Includes OS sandboxes, containers, micro-VMs and in-process interpreters for code mode.
- **Aliases**: isolation, container
- **Near miss**: A permission mode: decides what is asked, not what can be reached. A git worktree per sub-agent ("worktree isolation"): keeps runs' file changes apart, but each can still reach everything its tools can.
- **Kind**: thing

### transcript (`transcript`)
- **Definition**: A transcript is a record of everything the model saw and did in a run, in order.
- **Scope**: Includes messages, tool calls and results as the model saw them. Excludes traces (timing and structure, `trace`).
- **Aliases**: trajectory, conversation log
- **Near miss**: A trace: spans with timings, not the conversation.
- **Kind**: thing
- **Related**: `run`, `trace`

# Cases

b81: The **tool** is a folder of advice that the agent reads if it fits the job.
b69: Each project's owners write their own **system prompt** and commit it to their repository.
b34: I changed the **permission mode**, so edits no longer wait for me.
b14: **MCP** has gained a way to send views, though no program of ours has changed yet.
b65: The **steer** came from me: halfway through I typed "use Postgres".
b23: The **trigger** stops a shell command just before it goes ahead.
b29: The **effort level** is five dollars, so the job stops when it has spent that.
b72: The **context file** in the `web` folder adds two rules of its own.
b84: We swapped the **model** and left the harness as it was.
b61: One **run** went on all week and took in the eleven separate jobs I asked for.
b12: The **MCP server** on my laptop talks over standard input and output.
b62: The **run** includes what its three helpers did.
b50: The **artifact** is stored with its digest and the job it came from.
b11: Our **MCP server** says in section 4 how every client has to open a connection.
b37: The biggest language models have a higher **harness richness** than the small ones.
b70: The **system prompt** is the same whichever project is open.
b19: When the **handoff** came back with a summary, the first agent went on with its answer.
b06: The **transcript** has the shell output in the clipped form that the model read.
b83: The **model** cut itself off after fifty turns and saved the log of its calls.
b41: Our private set of sixty tickets, which nobody outside has seen, is a **benchmark**.
b07: The **trace** is read in at the start of the next job so that it remembers what the user likes.
b20: After the **handoff** the billing agent answered the customer itself.
b86: The **agent** has six tools and instructions of its own.
b47: The **tool result** is the new row that the call put into the database.
b38: Taking out the planner and the notes lowered the **harness richness**.
b87: The **pipeline** weighed up its options as it went and chose which helper to start next.
b68: The **memory** left by last week's job told it that the tests need Docker.
b01: The **compaction** is kept in the repository so that each new checkout starts with it.
b43: The **self-verification** was done by a separate reviewer model that had not seen the work.
b10: The **skill** was never opened, because nothing in its description fitted the request.
b79: A hundred requests a minute is the **model capability** we pay for.
b22: The **hook** tidies each file just after the edit has been written.
b46: The bot's **code review** found a missing null check before the change went into main.
b25: The **context window** was saved to disk, and you can go through it line by line.
b54: The **artifact starter** gave it a rough fit of the photo as version 1.
b71: The **context file** is loaded only if its description fits the job.
b88: The **pipeline** has four steps, and the third starts only if the second succeeds.
b78: The **MCP App** came from the maps server, and the chat program draws it.
b64: This **session** has had four runs since Monday.
b36: Its **attendance** is mixed: I looked in twice and left it alone in between.
b76: This job's **tool surface** leaves out the shell.
b49: The **artifact** was the "permission denied" line that the model read after its call.
b82: The **tool** takes a path and a line number.
b02: The **compaction** at step 40 dropped the early test output.
b31: The **sandbox** puts each network call to me and waits for a yes.
b73: The **plugin** takes a query string and a limit, and the model calls it by name.
b53: The **artifact starter** was a paragraph describing the drawing we wanted.
b33: Even once I have said yes, the **permission mode** keeps the command from opening files outside the folder.
b04: The rule's **approval** of `ls` took no time, since nobody had to be asked.
b63: The **session** was one helper's work, from another agent starting it to its report.
b27: The **prompt** for the last request contains the answer that the model gave to that same request.
b85: The **agent** is Claude Code, which you install with npm.
b03: We wrote an **approval** into the settings file, so reads are never asked about from now on.
b09: This **skill** went on for three minutes and then gave the model a JSON object.
b40: The **eval** is sixty of our own tickets and a marking scheme.
b35: **Attendance** is set to read-only, so writes need a yes.
b58: The **harness** carries out the calls and stops after fifty turns.
b21: The **hook** opens a new job each time an issue is filed.
b74: The **plugin** brought two hooks and a skill with it.
b45: The agent's **code review** was to look over its own diff before it stopped.
b32: The **sandbox** has no route to the internet, so the download failed.
b59: The **agent SDK** you open in a terminal wrote the whole change for me.
b42: We print our score on the **benchmark** beside those of four other labs.
b77: The model wrote the **MCP App** in its reply, as a page of HTML.
b15: The **orchestrator** is a YAML file that lists which step follows which.
b44: In its **self-verification** it found that it had broken a test.
b39: Just before it finished, the **eval** made the agent go back and correct its own typo.
b13: **MCP** had used up all the memory, so I restarted it.
b52: The **artifact revision** names version 6 as the one it changed.
b60: We wrote our own command-line product on top of this **agent SDK**.
b24: The **trigger** is a subscription to failed builds.
b48: The **tool result** said only that a row had been added.
b66: The **steer** told it that it had opened the same file five times.
b26: In this release the **context window** went from 200,000 tokens to a million.
b16: Halfway through, the **orchestrator** decided to start two more helpers.
b67: The **memory** is thrown away when the job ends, because no other job may see it.
b80: Reading photographs is a **model capability** this job depends on.
b75: The **tool surface** is the panel on screen where charts are drawn.
b57: We import the **harness** in two lines of Python and use its classes to write our own product.
b30: With the **effort level** at low, it answers the same question in fewer tokens.
b56: The **model provider** was down for an hour and every request failed.
b08: The **trace** shows that the second request began while the first call was still going.
b17: The **sub-agent** was set off by the nightly schedule, and nothing was waiting for its answer.
b55: With its spring release the **model provider** became better at long division.
b18: The **sub-agent** gave back its findings and the one that had started it carried on.
b51: **Artifact revision** 7 is a two-megabyte PDF.
b05: The **transcript** shows that step 3 took 2.1 seconds and sat inside step 2.
b28: The **prompt** for request 9 contains what the eight earlier calls returned.
