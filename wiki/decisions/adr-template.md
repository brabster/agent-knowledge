---
{
  "type": "Reference",
  "title": "Architecture decision record template",
  "description": "Minimal template for a decision concept in this wiki.",
  "tags": ["decisions", "adr", "template"],
  "generated": {"by": "github-copilot-cli/1.0.129", "at": "2026-12-30T12:25:22Z"},
  "stale_after": "2027-06-29T00:00:00Z"
}
---

# Architecture decision record template

Copy and complete the following using the
[wiki authoring rules](../README.md#authoring-rules). Replace the example author
and timestamps; omit `stale_after` if no review date is known.

```markdown
---
{
  "type": "Decision",
  "title": "Decision title",
  "description": "One-sentence summary of the decision.",
  "tags": ["decisions", "adr", "relevant-topic"],
  "generated": {"by": "human:author-id", "at": "YYYY-MM-DDTHH:MM:SSZ"},
  "stale_after": "YYYY-MM-DDTHH:MM:SSZ"
}
---

# ADR NNNN: Decision title

## Context

Why is a decision needed?

## Decision

What was chosen, and what are its boundaries?

## Alternatives

What meaningful options were considered, and why were they not chosen?

## Consequences

What are the benefits, costs, risks, and triggers for reconsideration?
Include security and compliance implications when relevant.
```
