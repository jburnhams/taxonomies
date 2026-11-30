# Judge claude: raw reply

- **CLI**: Claude Code 2.1.332 (Claude Code), `claude -p --model opus --effort high --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --output-format json`, prompt on stdin.
- **Model**: `claude-opus-5-5`, effort high. No tools, no MCP servers, no web; 1 turn.
- **Run**: 2026-11-30T17:36:04Z to 2026-11-30T17:36:46Z (UTC), 42 s. Tokens: 7438 in (6787 cache write, 649 cache read, 2 uncached), 4434 out (2833 thinking); list-price equivalent $0.14, on the Claude plan.
- **Not removable**: Claude Code's own system prompt, which also carries the user's global `~/.claude/CLAUDE.md` and memory index (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `probes/judge-prompt.md` (kit commit `dc7b581`, seed 121), copied alone, read-only, into a fresh empty directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (16 rows, listed values only); no re-run.

## Reply (verbatim)

````
```
id,faithful,plain,ambiguous,rewrite,note
d06,yes,yes,2,,"Faithful paraphrase; the evidence type (a derivation, plus a swap experiment to estimate examination) takes a moment to see"
d05,no,yes,1,"[Off-policy evaluation from logs (Q7) / Evidence] Open Bandit Pipeline implements replay, the direct method, inverse propensity weighting, its self-normalised form, doubly robust and later estimators, slate estimators and standard bandit policies.","""So one set of logs can be used to compare estimators side by side"" is not in the passage; the draft also drops the later and slate estimators and the policies"
d01,yes,yes,1,"[Off-policy evaluation from logs (Q7) / Evidence] In KuaiRand, each recommended video had an equal chance of being replaced by one drawn at random from 7,583 videos, giving 1,186,059 randomly exposed interactions for 27,285 users, each with 12 feedback signals.","Content is faithful; ""logs give each video an equal chance"" misplaces the agent, since the platform did the swapping"
d15,no,yes,2,"[Implicit signals and their biases (Q2) / Evidence] A cursor logger that recorded a position only after a 40 ms pause collected 7,500,429 cursor events over 366,473 queries from 21,936 cookies between 12 May and 6 June 2010.","""On a live search engine"" is not in the passage, and ""sending"" replaces ""recording"""
d02,yes,yes,1,,Faithful; it describes a standard without reading like a definition exercise
d13,no,yes,1,"[Evaluating with tens of users (Q13) / Evidence] With the planned number of students and a prior between the two means, power was 0.57 for a binary outcome and 0.49 for a normal one, against the 0.80 expected.","The passage mentions neither Thompson sampling, uniform assignment nor simulation, and 0.80 was the expected power, not a measured uniform baseline"
d08,yes,yes,1,"[Off-policy evaluation from logs (Q7) / For us] On a uniform random 5-10% of decisions, choose among a small safe shortlist of three to six already eligible activities, for measurement only and kept apart from the explorer.","Draft drops ""safe"" and ""already"" from the shortlist, which matters for a children's app"
d12,no,yes,1,"[Educational recommenders and the next activity (Q11) / Evidence] With about 400 pupils in 11 schools, ZPDES and RiARiT reached harder money exercises sooner than the expert sequence within a single session.","""40-minute"" is not in the passage, which says only ""one session"""
d09,no,yes,1,"[Educational recommenders and the next activity (Q11) / Evidence] 215 undergraduates practised French verbs at a predicted success rate held in one of five bands between 0.4 and 0.9, or a random mix, and the band had no significant effect on how much they learned.","Motivation is not in the passage, and ""changed neither"" overstates ""no significant effect"""
d14,no,yes,2,"[Educational recommenders and the next activity (Q11) / Evidence] On ASSISTments logs, contextual Thompson sampling reached a mean reward of 0.198 against 0.172 for plain Thompson sampling and 0.164-0.170 for collaborative filtering.","""Linear"" and ""BKT skill gain"" reward are not in the passage; the draft also drops the collaborative-filtering baseline"
d16,no,yes,2,"[Educational recommenders and the next activity (Q11) / Evidence] A sequencing policy picked from logs with importance sampling, then deployed to 2,000 new players (500 per condition), completed about 0.38 more concepts (32%) than both random and the designers' expert order.","""11,300 players"" is not in the passage; mixes offline selection with a live test, so the evidence type needs thought"
d11,yes,yes,1,,Faithful; 4 of 5 matches the passage
d07,yes,no,2,"[What binds a recommender used by children in the UK (Q14) / Evidence] The ICO's code limits data to the parts of a service a child is actively and knowingly using, with a separate choice for each (standard 8).","""Allows only data for features"" is awkward; the evidence is regulation, which takes a moment to place"
d10,yes,yes,1,,Faithful; the median is quoted correctly (mean 178 px left out)
d04,yes,yes,2,,"Faithful rounding; a dataset description under Q13, so it takes a moment to see what it would change"
d03,yes,yes,1,,Faithful; omitting hints is fine
```
````
