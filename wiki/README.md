---
{
  "type": "Reference",
  "title": "Shared Wiki Overview",
  "description": "Scope, purpose, and update policy for the shared knowledge base.",
  "tags": ["okf", "wiki", "steering"],
  "generated": {"by": "github-copilot-cli/1.0.129", "at": "2026-12-30T14:06:39Z"},
  "stale_after": "2027-06-29T00:00:00Z"
}
---

# Shared Wiki Overview

General knowledge and preferences that apply across @brabster's repositories.
In these pages, "the repository" and paths such as `evals/kb.json`
mean the repository being worked on. Its local knowledge and
policy take precedence over this wiki.

## Bootstrap model

- always-read bootstrap pages should stay minimal:
  - root navigation (`index.md`)
  - this overview (`README.md`)
  - [agent bootstrap rules](./steering/agent-bootstrap-rules.md)
  - [session workflow](./steering/session-workflow.md)
- other pages are lookup-on-demand reference material
- avoid preloading the whole wiki tree unless a task genuinely depends on it

## Memory versus wiki

- the wiki is the primary knowledge system
- for review-controlled workflows, consider KB-only persistence; consult
  [memory governance](./steering/memory-governance.md) for rationale and adoption
- follow explicit local memory policy; consumer settings must be adopted
  separately and are not applied by updating this submodule

## Authoring rules

Format reference: [Open Knowledge Format 0.3](./references/okf-0.3/spec.md),
vendored for offline lookup under the [Apache 2.0 license](./references/okf-0.3/LICENSE.txt).

- Give concept documents a YAML 1.2 frontmatter mapping with a non-empty `type`. Markdown without `type` is not a concept.
- Record `generated.by` and `generated.at` for locally maintained concepts. Use `human:<id>` for a human author and `producer/version` for an agent when the version is known. The `agent:` scheme records an agent without inventing a version. Update `generated.at` only for meaningful content changes.
- Keep any `verified` events separate from `generated`. Only events at or after the last meaningful change count toward the current trust tier; a human verification must identify a person with `human:<id>`.
- Use `stale_after` when a review date is known. It signals when to check the content again, not that it has become false. Do not invent a date.
- Keep `index.md` and `log.md` out of the concept set. Bundle-root indexes declare the quoted `okf_version` and may include optional bundle metadata; subdirectory indexes and logs have no frontmatter.
- Within a bundle, links and path fields without a leading `/` resolve relative to the containing file; a leading `/` resolves from the bundle root. Links to files outside the bundle are for human or GitHub navigation, not in-bundle OKF links. OKF consumers must not follow them on the local filesystem.
- Prefer links to canonical concepts over duplicate prose.
- When vendoring an external reference, pin its exact upstream revision and
  verify that its license permits redistribution. Keep any required license
  and notices with the copy. Clearly mark local additions, and verify that
  the upstream text matches the pinned source unless changes are intentional
  and documented.

The `brabster/agent-knowledge` repository writes its two wiki bundles'
frontmatter as JSON objects between `---` fences, using the JSON subset of
YAML 1.2. Authors changing these bundles must use double-quoted keys and
strings, with no comments or trailing commas. Its CI checks this convention,
duplicate keys, required concept metadata, and bundle versions.
This is not a requirement for other OKF producers or consumer-local bundles.
Run this drift check with `python3 -m unittest discover -s tests` from the
`agent-knowledge` checkout root (the submodule root in a consumer).

## Update policy

- add only durable, reusable knowledge; keep repository-specific knowledge in that repository
- prefer evidence-backed statements over assumptions
- keep entries short, practical, and action-oriented
- keep merge request descriptions aligned with the agreed approach
- record consequential choices using the [ADR process](./decisions/adr-process.md); decisions under review are not accepted policy
- use git commits and GitHub PRs as the change record; a separate changelog is needed only when local repository policy requires one
