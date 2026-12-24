# Model Context Protocol schema, version 2026-07-28

- **Source**: *Model Context Protocol* schema, version 2026-07-28.
- **Type**: Protocol specification
- **Access**: open (moving from MIT to Apache 2.0)
- **URL**: https://github.com/modelcontextprotocol/modelcontextprotocol
- **Read**: Read 2026-12-24 in part: `schema/2026-07-28/schema.ts` at commit `fb2bcf7`, searched for our kernel terms.
- **Stored**: no copy kept; the version read is fixed by the release or commit above.
- **Used in**: [`design/reuse.md`](../../design/reuse.md), [`domains/agents/matches.sssom.tsv`](../../domains/agents/matches.sssom.tsv)

## What is distinctive

Defines a tool, its call and its result as data, so the terms are exact.

## Notes

- `Tool`: "Definition for a tool the client can call", with a name, a description and an input schema. The same three parts as our `agent-tool`, for one source of tools.
