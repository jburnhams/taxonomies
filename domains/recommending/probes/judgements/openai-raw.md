# Judge openai: raw reply

- **CLI**: codex-cli 0.172.0, `codex exec --skip-git-repo-check --sandbox read-only --ephemeral --ignore-user-config --ignore-rules -m gpt-6.2-astra -c model_reasoning_effort=high -c web_search=disabled --json -o answer -`, prompt on stdin.
- **Model**: `gpt-6.2-astra`, reasoning effort high. Read-only sandbox, user config and MCP servers not loaded, web search off; the event log shows no tool calls.
- **Run**: 2026-11-30T17:36:04Z to 2026-11-30T17:36:52Z (UTC), 48 s. Tokens: 20853 in (11392 cached), 1800 out (723 reasoning), on the ChatGPT plan.
- **Not removable**: Codex's own system prompt, and the user's global `~/.codex/AGENTS.md` (about this machine's repos, nothing about taxonomies).
- Prompt: the whole of `probes/judge-prompt.md` (kit commit `dc7b581`, seed 121), copied alone, read-only, into a fresh empty directory and run from there, as the only input. API keys removed from the environment (billed to the plan).
- CSV well formed on the first run (16 rows, listed values only); no re-run.

## Reply (verbatim)

```
id,faithful,plain,ambiguous,rewrite,note
d06,no,yes,3,"[Implicit signals and their biases (Q2) / Evidence] Weighting each logged click by the inverse of the chance that the user looked at that position gives an unbiased ranking loss, and a small experiment that swaps results can estimate those chances.","The passage says a swap experiment can estimate the chances. The draft says it did and makes it hard to tell which claim the experiment supports."
d05,no,no,2,"[Off-policy evaluation from logs (Q7) / Evidence] Open Bandit Pipeline implements several ways to evaluate a policy from logs, including replay, the direct method, inverse propensity weighting and its self-normalised form, and doubly robust estimation.",The passage lists the methods the software implements. It does not describe comparing them on the same logs.
d01,no,yes,1,"[Off-policy evaluation from logs (Q7) / Evidence] Each recommended video in KuaiRand had an equal chance of being replaced by a random pick from 7,583 videos, yielding 1,186,059 randomly exposed interactions across 27,285 users, with 12 feedback signals per interaction.","The placement of “each” makes the 12 signals sound like a count per user. The passage counts them per interaction."
d15,no,yes,1,"[Implicit signals and their biases (Q2) / Evidence] Over just under four weeks, the logger recorded 7,500,429 cursor events across 366,473 queries and recorded a cursor position only after a 40 ms pause.",The pause governed when the logger recorded a position. The passage gives no transmission timing.
d02,yes,no,1,"[Event and content standards (Q12) / Evidence] xAPI sends a Statement to a Learning Record Store saying who did what to which activity or object, optionally with a result and context, and communities agree in profiles on the identifiers to use for verbs and activity types.",The details match the passage. The list of fields and the phrase “free IRIs” make the sentence read like a definition.
d13,no,yes,1,"[Evaluating with tens of users (Q13) / Evidence] At the planned number of students and with the prior set between the two means, power for a binary outcome was 0.57 against an expected 0.80.",The passage gives 0.80 as an expectation and specifies the prior. It does not report a simulated uniform-assignment group with measured power of 0.80.
d08,yes,yes,1,,The heading and the instruction to choose activities make clear that this is the repo's proposed measurement rule.
d12,no,yes,1,"[Educational recommenders and the next activity (Q11) / Evidence] In one session with about 400 pupils in 11 schools, ZPDES and RiARiT reached harder money exercises sooner than the expert sequence.",The passage says the study lasted one session and gives no duration in minutes.
d09,no,yes,1,"[Educational recommenders and the next activity (Q11) / Evidence] Among 215 Flemish undergraduates practising French verbs, learning gains did not differ significantly across the five predicted-success bands and the group that got a random mix.",The passage reports no significant effect on learning. The draft turns that into a claim of no effect and adds a result about motivation.
d14,no,no,2,"[Educational recommenders and the next activity (Q11) / Evidence] On the ASSISTments logs, the highest mean reward reported was 0.198, compared with 0.172 for plain Thompson sampling.",The passage gives the scores but does not identify the leading method as linear Thompson sampling or define its reward as BKT skill gain.
d16,no,yes,2,"[Educational recommenders and the next activity (Q11) / Evidence] In a test with 2,000 new players, players completed about 0.38 more concepts with the adaptive sequence chosen by importance sampling than with either a random sequence or the designers' order.","The passage gives the deployment size but does not mention 11,300 earlier players or identify the game as a fractions game."
d11,yes,yes,1,,Four of five matches 80% and the draft makes clear that the students chose a search method for the final task.
d07,yes,yes,1,,The draft preserves both the limit on data collection and the requirement to give children separate choices.
d10,yes,yes,1,,The participant and task counts match and the draft correctly identifies 143 pixels as the median distance.
d04,yes,yes,2,,The rounded counts are accurate. The missing exposure and viewing records imply a limit on evaluation that the reader has to infer.
d03,no,yes,1,"[Event and content standards (Q12) / Evidence] Caliper can record when someone starts, completes or skips an assessment item, but a recommender would need the extensions field to record what it offered and the probability of making that offer.","The passage lists Started, Completed and Skipped under one AssessmentItemEvent type. The draft describes them as event types."
```
