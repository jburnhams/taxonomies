# Mapping Commons, SSSOM: Simple Standard for Sharing Ontological Mappings (schema)

- **Source**: Mapping Commons, *SSSOM: Simple Standard for Sharing Ontological Mappings* (schema).
- **Type**: Data standard
- **Access**: open (BSD 3-Clause)
- **URL**: https://github.com/mapping-commons/sssom
- **Read**: Read 2026-12-24 in part: the schema file and one example, at commit `9dd6a0e`.
- **Stored**: no copy kept; the version read is fixed by the release or commit above.
- **Used in**: [`design/reuse.md`](../../design/reuse.md)

## What is distinctive

A plain table format for matches between vocabularies, with who made each match, how and from which version.

## Notes

- `sssom:NoTermFound` "can be used in place of a subject_id or object_id when the corresponding entity could not be found", with the source searched beside it. That records an "invent" outcome.
- Required on every row: subject, predicate, object and `mapping_justification`.
- `sssom validate` (Python package `sssom`) checks a file.
