# OpenTelemetry, Semantic Conventions for Generative AI

- **Source**: OpenTelemetry, *Semantic Conventions for Generative AI*.
- **Type**: Telemetry standard (status: development)
- **Access**: open (Apache 2.0)
- **URL**: https://github.com/open-telemetry/semantic-conventions-genai
- **Read**: Read 2026-12-24 in part: `model/gen-ai/registry.yaml` and `spans.yaml` at commit `984cd33`, and the Traces section of the OpenTelemetry overview at `0600e6c`.
- **Stored**: no copy kept; the version read is fixed by the release or commit above.
- **Used in**: [`design/reuse.md`](../../design/reuse.md), [`domains/agents/matches.sssom.tsv`](../../domains/agents/matches.sssom.tsv)

## What is distinctive

The widest agreed vocabulary for what an agent run emits. It names attributes and seldom defines the concept behind them.

## Notes

- `gen_ai.transfer.mode` separates `return_to_caller` ("the initiator waits for the target to finish and then resumes") from `pass_control` ("the target takes control of the remaining work"): our sub-agent and handoff.
- `gen_ai.request.reasoning.level`: "the reasoning or thinking effort level requested for a GenAI model". Our `effort-level` adopts it.
- False friend: `gen_ai.evaluation.*` is a score for one response, not our `eval`.
- The attributes may change while the status is "development".
