---
{
  "type": "Playbook",
  "title": "CI as enforcement gate",
  "description": "Use required CI checks as the merge-time control while local hooks provide fast local feedback.",
  "tags": ["steering", "ci", "controls"],
  "generated": {"by": "agent:github-copilot-coding-agent", "at": "2026-12-29T22:39:19Z"},
  "stale_after": "2027-06-29T00:00:00Z"
}
---

# CI as enforcement gate

- Treat CI status checks as the source of merge enforcement.
- Configure branch protection or an active ruleset to require the checks; running CI alone does not enforce merging.
- Prefer rulesets for new branch protection. Retain classic rules when there is a concrete compatibility or migration reason; account for combined restrictions when both apply.
- Verify active enforcement, intended branch targeting, a non-empty required-check list, exact check names, and the expected integration. A configured workflow or enabled status-check toggle alone does not prove enforcement.
- Use local hooks to shorten feedback loops, not as the sole control.
- Keep CI controls explicit, deterministic, and aligned with repository policy.
- When a workflow is required both before merge and after merge, prefer `pull_request` as the PR review gate and reserve `push` validation for `main` unless branch-push-only coverage is genuinely needed.
- Required workflows must run on every PR targeting the protected branch. Do not use workflow-level `pull_request.paths` or `paths-ignore` filters: skipped workflows leave required checks pending and block unrelated PRs.
- When validation needs scoping, keep an always-triggered required gate and conditionally run relevant jobs inside the workflow. The gate must fail on failed or cancelled validation and accept skipped validation only when it is intentionally not applicable.
- Workflow-level path filters are suitable only for non-required workflows; review those filters whenever new workflow inputs are added.

Related concepts:
- [Cost-tiered agent selection](./cost-tiered-agent-selection.md)
