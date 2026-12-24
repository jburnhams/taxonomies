# Agent Client Protocol (ACP) schema, version 1

- **Source**: *Agent Client Protocol (ACP)* schema, version 1.
- **Type**: Protocol specification
- **Access**: open (Apache 2.0)
- **URL**: https://github.com/agentclientprotocol/agent-client-protocol
- **Read**: Read 2026-12-24 in part: `schema/v1/schema.json` at commit `3a76634`.
- **Stored**: no copy kept; the version read is fixed by the release or commit above.
- **Used in**: [`design/reuse.md`](../../design/reuse.md), [`domains/agents/matches.sssom.tsv`](../../domains/agents/matches.sssom.tsv)

## What is distinctive

Joins an editor to a coding agent, so it names the control words other protocols lack.

## Notes

- `RequestPermissionRequest`: "Request for user permission to execute a tool call". Options are allow or reject, once or always.
- `SessionMode`: "A mode the agent can operate in".
- `SubagentUpdate`: "the enclosing parent session created and owns a child session".
