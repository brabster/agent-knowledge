---
{
  "type": "Decision",
  "title": "Use the knowledge base instead of Copilot memory",
  "description": "Disable Copilot memory for this repository and review durable session lessons through the knowledge base.",
  "tags": ["decisions", "memory", "knowledge", "governance"],
  "generated": {"by": "agent:github-copilot-coding-agent", "at": "2026-12-29T22:32:27Z"},
  "stale_after": "2027-06-29T00:00:00Z"
}
---

# ADR 0001: Use the knowledge base instead of Copilot memory

## Context

This repository provides reviewed agent guidance that consumers adopt through
pinned submodule commits. Copilot memory is a separate cross-session knowledge
channel, stored outside Git and not automatically synchronized with the wiki.
Duplicated guidance can drift or influence work outside the reviewed knowledge
revision. Requiring special launch settings every session is undesirable.

## Decision

Use the wiki as the durable knowledge and steering source. Set `memory: false`
in the repository's [Copilot settings](../../../../.github/copilot/settings.json)
to disable memory storage and recall by default.

At session close, review useful knowledge and steering, distinguish existing
guidance from new proposals, and obtain approval before incorporating new
guidance. Use wiki changes, git commits, and PRs as the review and change record,
not automatic memory writes.

This decision applies to sessions in this repository. Consumers must explicitly
adopt settings in their own repository root; submodule settings do not
automatically configure them. It does not disable memory across every repository
or delete existing memories. Restart into a new session to avoid retaining
memory text already loaded into the conversation.

Present this ADR for approval in its PR. Under the shared
[ADR process](../../../../wiki/decisions/adr-process.md), merging that PR accepts
the record; an open PR is not accepted policy.

## Alternatives

- Keep sparse memory alongside the wiki: convenient recall, but two independently
  maintained sources create drift and reduce review control.
- Disable memory with per-session flags: avoids persistence, but is easy to omit
  and does not meet the requirement for reusable defaults.
- Disable memory globally: broader than this repository's decision and unnecessary
  for establishing its local workflow.

## Consequences

Durable guidance becomes reviewable, versioned, and reproducible at the pinned
KB revision. Agents must read the relevant wiki pages; useful discoveries need
an explicit capture step instead of automatic cross-session recall.

Net risk is reduced exposure to stale or unreviewed memory guidance, not removal
of prompt-injection risk. Uploaded documents and scratch contents remain
untrusted evidence. Settings are defaults, not immutable organizational policy;
verify `/memory` after startup and consider local overrides.

No direct UK Cyber Essentials technical control changes are made by disabling
memory. Secrets must still stay out of both the KB and memory.

Reconsider if memory gains an auditable, approval-gated workflow tied to the KB
revision, or evidence shows KB-only retrieval materially harms task quality.
Record a materially different decision in a new, bidirectionally linked ADR.
