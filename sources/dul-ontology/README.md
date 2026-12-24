# Aldo Gangemi, DOLCE+DnS Ultralite (DUL), version 4.5

- **Source**: Aldo Gangemi, *DOLCE+DnS Ultralite (DUL)*, version 4.5.
- **Type**: Upper ontology
- **Access**: open (CC BY 4.0)
- **URL**: http://www.ontologydesignpatterns.org/ont/dul/DUL.owl
- **Read**: Read 2026-12-24 in part: classes and relations used in `design/reuse.md`, with their domains, ranges and comments.
- **Stored**: no copy kept; the version read is fixed by the release or commit above.
- **Used in**: [`design/reuse.md`](../../design/reuse.md)

## What is distinctive

A small upper ontology that covers social and information things (descriptions, plans, roles, parameters) as well as physical ones.

## Notes

- `Event` excludes `Object` and `Quality`.
- `hasPart` joins any two entities; `hasMember` starts from a `Collection`; `describes` starts from a `Description`; `isParameterFor` joins a `Parameter` to a `Concept`.
- `PlanExecution` is a `Situation`, not an `Event`; `DesignedArtifact` is physical. So neither fits our run or artifact.
