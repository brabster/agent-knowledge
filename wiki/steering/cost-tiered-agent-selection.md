---
{
  "type": "Playbook",
  "title": "Cost-tiered agent selection",
  "description": "Use lower-cost agents for broad discovery and reserve higher-context work for remediation and integration.",
  "tags": ["steering", "agents", "cost"],
  "generated": {"by": "agent:github-copilot-coding-agent", "at": "2026-12-29T22:39:19Z"},
  "stale_after": "2027-06-29T00:00:00Z"
}
---

# Cost-tiered agent selection

- Use cheaper models/agents for low-risk scanning and inventory tasks.
- When local evidence is insufficient for vendor or public research, offer a bounded Gemini prompt for the user to run, following [controlled research](./controlled-research.md).
- Use supplied research for discovery, distinguish unverified claims from evidence, and capture reviewed, non-sensitive prompt/response rounds in the wiki. Do not assume generating a prompt or processing results is free.
- Follow a staged workflow: local search first, user-controlled external research when beneficial, and higher-context work last for integration and remediation.
- Escalate to higher-context work when integrating changes or resolving nuanced issues.
- Keep context-heavy runs focused on decisions that benefit from richer history.

Related concepts:
- [Simplicity by default](./simplicity-default.md)
- [Evidence-first diagnostics](./evidence-first-diagnostics.md)
- [Vendor repo diagnostics](./vendor-repo-diagnostics.md)
