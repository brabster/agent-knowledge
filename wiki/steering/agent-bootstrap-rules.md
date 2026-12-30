---
{
  "type": "Playbook",
  "title": "Agent bootstrap rules",
  "description": "Minimal always-read rules for agent behavior in this repository.",
  "tags": ["steering", "bootstrap", "rules"],
  "generated": {"by": "agent:github-copilot-coding-agent", "at": "2026-12-29T22:51:10Z"},
  "stale_after": "2027-06-29T00:00:00Z"
}
---

# Agent bootstrap rules

- Treat the wiki as the primary repository knowledge system; use lookup-on-demand pages instead of preloading all detailed guidance.
- Work from evidence first: gather diagnostics before remediation when behavior is unclear or silent; base fixes on verified evidence and prefer small, reversible remediation.
- Prefer the simplest secure implementation that is easy to review and validate; only add complexity when evidence requires it.
- When upgrading a dependency or action, compare the latest stable release with the current version and choose the latest compatible option; verify compatibility and behavior changes from authoritative sources, and explain any decision not to use the latest.
- For repository-owned Python helper scripts, default to lean stdlib-only implementations unless repository evidence shows an added dependency is necessary.
- Use CI as the merge-time enforcement gate and local checks as fast feedback.
- Use local documentation and evidence first; do not retrieve external material without explicit user permission. For wider research, follow [controlled research](./controlled-research.md) using user-run Gemini prompts and supplied results.
- For ambiguous, risky, or architectural tasks: diagnose first, offer options, then provide a plan before implementation.
- For straightforward, narrow tasks: diagnose briefly, provide a concise plan, and move to implementation without unnecessary option expansion.
- Justify recommendations without implying unexplored alternatives do not exist. For uncertain work, state a tentative recommendation and assumptions, then ask one focused question; defer deeper [correction-driven improvement](./correction-driven-improvement.md) to the post-work review.
- During implementation, iterate on evidence until the merge request is accepted.
- Keep the merge request description aligned with the current agreed approach: avoid premature low-level specifics, and update the description after any material change in direction so review automation and reviewers see the same story as the code.
- If wiki guidance conflicts with newer ADRs or explicit user direction, follow the user direction first and then update the wiki.
- Prefer authoritative sources for system changes and least privilege; do not introduce secrets or unsafe download/install patterns.
- Use git commits and GitHub PRs as the change record; do not require a separate changelog unless local repository policy requires one. For security-impacting changes, include a concise threat model, rationale, explicit net-risk assessment, and relevant UK Cyber Essentials impacts in the PR description.
- Treat the wiki as a token-efficiency tool as well as a knowledge base: when durable preferences such as helper-script quality expectations are discovered, record them here once instead of re-explaining them in later sessions.
- Follow explicit local memory policy. Consider KB-only persistence for review-controlled workflows; consult [memory governance](./memory-governance.md). If memory is enabled locally, treat it as sparse hints, not the main repository rules engine.

Related concepts:
- [Session workflow](./session-workflow.md)
- [Simplicity by default](./simplicity-default.md)
- [Helper script quality bar](./helper-script-quality-bar.md)
- [Evidence-first diagnostics](./evidence-first-diagnostics.md)
- [CI as enforcement gate](./ci-as-enforcement-gate.md)
- [Cost-tiered agent selection](./cost-tiered-agent-selection.md)
