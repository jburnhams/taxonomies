# Working in taxonomies

Research into classification and naming, and a method for agreeing a taxonomy per
domain. Layout and reading order are in [`README.md`](./README.md).

- **Layers**: `sources/<slug>/` (one folder per source: README with citation, type,
  access, URL, what was read and when, stored files, notes), then topic docs at the root
  (`NN-topic.md`, each opening with a one-line answer and a plain explanation), then
  `design/`.
- **Stored copies never go in this repo**: it is public. PDFs, saved pages and extracted
  text go in the private [`jburnhams/taxonomies-sources`](https://github.com/jburnhams/taxonomies-sources)
  repo at `<slug>/<file>` (same folder names), with the path added to
  `sources/stored-files.txt` here and the README's **Stored** line linking to the folder.
  Link a stored file as `https://github.com/jburnhams/taxonomies-sources/blob/main/<slug>/<file>`.
  Notes and short quotes stay here.
- **Every source** read or cited gets a folder and a row in `sources.md`. Paywalled or
  unreachable ones go in `to-fetch.md`; move them out when read.
- **Evidence**: say whether a claim was read in the source or comes from prior
  knowledge; mark the latter for checking.
- **Changelog**: every change adds an entry to `changelog.md` in the same commit, grouped
  under `## YYYY-MM-DD`, newest first.
- **Design changes** are Jonathan's decisions: the design is a proposal until he adopts it.
- **Vocabulary**: the method's own words (facet, round, rater, warrant, near miss, ...)
  are defined once in [`domains/taxonomies/glossary.md`](./domains/taxonomies/glossary.md),
  in use since 2026-11-26. Use each entry's heading word, not its aliases, when writing
  `design/` and any domain's files; a concept with no entry gets a `candidate` entry
  there. Its facets ([`facets.md`](./domains/taxonomies/facets.md)) sort every rule:
  `check` says whether a script, a judgement or Jonathan settles it.
- **Reuse first** (J38-J40): look in the outside sources in [`design/reuse.md`](./design/reuse.md) before defining a
  term, and record the match, or where you looked, in the domain's `matches.sssom.tsv`. Categories and typed relations
  stay on the 44 kernel terms of `domains/agents/` and are added nowhere else (J45). `tools/check_ontology.py` needs Java and `pip install owlready2==0.51`.
- **Requests**: domain repos ask for terms through [`tools/term.py`](./tools/term.py)
  (`lookup`, `changes`) and `term-request` issues in this repo. When working on a
  domain, run `python3 tools/term.py intake --write` first and answer each `open` record in
  `domains/<name>/requests.md` by the rules in [`design/growth.md`](./design/growth.md)
  (adopted, J27-J32): an outcome, the date, any operation in the domain changelog (with
  `Breaking: ...` on breaking ones), then a comment on the issue with the outcome, and close it.
- **Rounds** (proposed, method v1.1 M10): run each rater with [`tools/run_rater.py`](./tools/run_rater.py)
  (it keeps the CLI to the prompt and writes a run record), keep a `round.json` beside
  `results.md`, and pass [`tools/check_round.py`](./tools/check_round.py), which checks that the
  report's claims match its files. The `Checks` workflow runs it, the domain checks and the tool
  tests on every pull request.

## Dependencies: stay current

**Updating needs no permission: stay current, major versions included.** A third-party release must be 48 hours old before we take it, in case it was hijacked; our own packages are exempt. `[tool.uv]` `exclude-newer`, `.npmrc` `min-release-age` and the Dependabot `cooldown` enforce this where the repo has them. Override it only with the owner's permission, per package, with a comment saying why (`exclude-newer-package` in `pyproject.toml`; `min-release-age-exclude[]` in `.npmrc`; and `cooldown.exclude` in `.github/dependabot.yml`, or Dependabot keeps holding it). Dependabot security updates skip the cooldown, and one can fail on a fix younger than 48 hours: that needs the same override.
