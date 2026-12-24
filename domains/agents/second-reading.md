# The 44 agents terms, read a second time

**In one line**: a second model agreed with the first on what sort of thing a term is (37 of 44), and less often on whether an
outside definition means the same (32 of 44). The 16 terms they differed on are settled below.

**In plain words**: Claude had looked each term up in outside sources and said "same", "close" or "nothing". Gemini
(`agy/gemini-helium`) then did it again on 2026-12-24 without being shown those answers, through strata-taxonomy's `check-terms`. Where the
two differed, the source was opened again and the better-supported answer kept. The tables record the reasons, so that
anyone who disagrees can see what to argue with.

| | Same answer | Cohen's kappa |
|---|---|---|
| Adopt, narrow or invent | 32 of 44 | 0.41 |
| Category | 37 of 44 | 0.81 |

After settling: 5 adopted, 30 narrowed, 9 invented (it was 6, 28 and 10). Claude settled them, and Claude was also the first reader, so this
is not a third opinion. Wikidata turned away further requests, so its entries for capability, callback and webhook are known only through the
second reader's account. The full second reading is kept with the app, not here.

## Does an outside definition mean the same?

| Term | First | Second | Settled | Why |
|---|---|---|---|---|
| `mcp-app` | adopt | narrow | **narrow** | The MCP Apps specification defines the UI resource and, apart from it, the view the host renders. Ours is the view. |
| `transcript` | invent | narrow | **narrow** | OpenTelemetry's input messages are the chat history in the order the model was sent it: one call's worth of ours. |
| `effort-level` | adopt | narrow | adopt | OpenTelemetry: "the reasoning or thinking effort level requested", with low, medium and high as its examples. No setting is one and not the other. |
| `mcp-server` | adopt | narrow | adopt | The Wikidata item is about this very thing. Its one-line description is loose, and its parent is wrong for a local server, which the row already says. |
| `skill` | adopt | narrow | adopt | The reader found no rule about loading when relevant. The specification has one, under "Progressive disclosure". |
| `context-window` | adopt | narrow | adopt | Both are the most tokens a model can take at once. |
| `compaction` | narrow | invent | narrow | The flag matched at first only says that one happened, so it no longer counts. The Agent Client Protocol does have a compaction, with an ID, a status and a summary. |
| `handoff` | narrow | invent | narrow | OpenTelemetry's `pass_control`, where "the target takes control of the remaining work", is a handoff from agent to agent. |
| `sub-agent` | narrow | invent | narrow | The Agent Client Protocol says what one is while announcing it: a child session that a parent created and owns. |
| `model-capability` | invent | narrow | invent | Wikidata's "capability" is any ability to act. It is wider than everything, and tells us nothing about models. |
| `hook` | invent | narrow | invent | Hooking is a technique and a callback is code handed to other code. Neither is a command that a user configures. |
| `trigger` | invent | narrow | invent | A webhook is one way for an event to arrive. Many start no run, so it is not a kind of trigger. |

## What sort of thing is it?

| Term | First | Second | Settled | Why |
|---|---|---|---|---|
| `mcp-app` | information | program | **program** | The host runs the view, and the view sends it requests. |
| `hook` | plan | program | **program** | What is configured is a command, and it is the command that runs. |
| `tool-surface` | information | unsorted | **unsorted** | It is a set of tools. No category covers a collection. |
| `trigger` | plan | unsorted | plan | A schedule or a subscription is a description of when to start. |
| `model-provider` | program | unsorted | program | Our definition says the service, not the company behind it. |
| `artifact-starter` | unsorted | role | unsorted | Its definition says "a mechanism" and its scope lists files. It may be two concepts, which a new category would only hide. |
| `sandbox` | unsorted | program | unsorted | A container or a micro-VM is where programs run, not a program. |

## What the disagreements were about

Nearly all of them come from two things the rule did not say, so each reader guessed:

1. **When is it the same?** The second reader marked a term down when the outside sentence left out a detail of ours, even though both
   picked out the same things.
2. **How wide is too wide?** The second reader counted very general words ("capability") as a wider match.

[`design/reuse.md`](../../design/reuse.md) §1 now answers both (J44, adopted 2026-12-24).
