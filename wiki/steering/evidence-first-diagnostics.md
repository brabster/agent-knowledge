---
{
  "type": "Playbook",
  "title": "Evidence-first diagnostics",
  "description": "Obtain diagnostics first when behavior is unclear, then make the minimal targeted change.",
  "tags": ["steering", "diagnostics"],
  "generated": {"by": "github-copilot-cli/1.0.129", "at": "2026-12-31T10:21:28Z"},
  "stale_after": "2027-03-26T00:00:00Z"
}
---

# Evidence-first diagnostics

- Do not assume root cause when failures are ambiguous or silent.
- Gather logs, test output, and direct observations before proposing fixes.
- Prefer small, reversible fixes that directly address verified evidence.
- Before restoring removed tooling or setup steps, use repository history and
  local documentation to identify the job each step did. Check whether that
  job still exists and test what the current setup already does. Restore only
  what closes a verified gap, not the old setup wholesale.

Related concepts:
- [Simplicity by default](./simplicity-default.md)
- [Vendor repo diagnostics](./vendor-repo-diagnostics.md)
- [CI as enforcement gate](./ci-as-enforcement-gate.md)
