---
{
  "type": "Playbook",
  "title": "Evidence-first diagnostics",
  "description": "Obtain diagnostics first when behavior is unclear, then make the minimal targeted change.",
  "tags": ["steering", "diagnostics"],
  "generated": {"by": "github-copilot-cli/1.0.129", "at": "2026-12-31T11:15:02Z"},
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

## Diagnosing Codespaces repository grants

If Git can read a second repository but gets HTTP 403 on push, check when the
Codespace was created and which `devcontainer.json` revision it used. A
repository permission summary is not proof that the current Codespace token
can push. GitHub applies [custom repository permissions at creation](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-repository-access-for-your-codespaces#creating-codespaces-with-custom-permissions);
rebuilding an existing Codespace does not apply changed grants.

Commit only the permissions needed, create a new Codespace from the branch
with that configuration, and authorize the request. With approval, test
Git write access using a dry-run push to the intended branch. A successful
dry run does not publish a ref or verify pull-request API permissions. Check
the operation you actually need with the Codespace credential before widening
the grant.

Related concepts:
- [Simplicity by default](./simplicity-default.md)
- [Vendor repo diagnostics](./vendor-repo-diagnostics.md)
- [CI as enforcement gate](./ci-as-enforcement-gate.md)
