# Rater claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-30T11:23:01Z to 2026-11-30T11:24:07Z (UTC), 66 s. Tokens: 14846 in (14195 cache write, 649 cache read, 2 uncached), 6887 out (5876 thinking); list-price equivalent $0.25, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `prompt-claude.md` (kit commit `1868d58`, seed 71), copied alone, read-only, into a fresh empty directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (50 rows, listed values only); no re-run.

## Reply (verbatim)

```
id,area,use,evidence,note
h01,prediction,any,proposal,
h02,exploration,any,proposal,
h03,prediction,any,offline-data,"unsure: audiobook-specific kNN, but the claim is a model comparison"
h04,planning,elearning,live-test,"unsure: 2,000 players on a deployed game; could be small-study"
h05,selection,any,offline-data,
h06,values,elearning,proposal,
h07,prediction,any,offline-data,"unsure: show-specific traces; could be media"
h08,evaluation,any,proposal,
h09,exploration,any,account,
h10,evaluation,any,offline-data,
h11,selection,media,proposal,"unsure: zero-shot LLM reordering, could be prediction; never for children so media"
h12,signals,media,proposal,unsure: saves and follows are media features
h13,governance,any,proposal,unsure: children's code may bind child profiles in media too
h14,records,any,proposal,
h15,prediction,any,proposal,
h16,prediction,any,offline-data,
h17,planning,elearning,proposal,
h18,values,media,account,
h19,signals,any,offline-data,
h20,values,any,proposal,
h21,prediction,any,offline-data,unsure: review takes its studies' mostly offline method
h22,governance,elearning,proposal,
h23,evaluation,any,offline-data,
h24,prediction,any,live-test,quotes YouTube live gains
h25,representation,media,proposal,
h26,representation,any,proposal,
h27,prediction,any,live-test,unsure: result truncated; deployment implied
h28,signals,media,proposal,
h29,representation,media,proposal,
h30,planning,elearning,proposal,unsure: simulator comparison could be evaluation
h31,selection,any,proposal,
h32,signals,media,proposal,
h33,prediction,any,offline-data,
h34,prediction,elearning,proposal,
h35,planning,elearning,proposal,unsure: area of design doc question
h36,exploration,any,live-test,
h37,selection,any,proposal,
h38,prediction,any,offline-data,
h39,signals,any,live-test,unsure: position tower is ranker design; could be prediction
h40,signals,media,account,unsure: formula stated without data; source is offline-data
h41,evaluation,any,account,
h42,selection,elearning,proposal,
h43,evaluation,any,simulation,semi-synthetic MovieLens
h44,prediction,any,offline-data,"unsure: survey without numbers, could be account"
h45,governance,elearning,small-study,unsure: describes the bandit's inputs rather than a result
h46,representation,any,account,
h47,representation,media,proposal,
h48,exploration,any,simulation,
h49,planning,any,live-test,"unsure: REINFORCE candidate generator, could be evaluation or selection"
h50,evaluation,any,proposal,
```
