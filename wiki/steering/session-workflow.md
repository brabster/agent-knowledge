---
{
  "type": "Playbook",
  "title": "Session workflow",
  "description": "Default end-to-end workflow for issue handling, research, planning, implementation, and evidence-driven iteration.",
  "tags": ["steering", "workflow", "research"],
  "generated": {"by": "github-copilot-cli/1.0.129", "at": "2026-12-31T11:25:25Z"},
  "stale_after": "2027-06-29T00:00:00Z"
}
---

# Session workflow

Minimize the human work needed to adopt and maintain the system. Handle
routine, reversible steps within approved boundaries. Keep the user involved
in decisions about their actual problem, meaningful trade-offs, permissions,
and security. Do not turn routine procedure into a series of approvals.

1. **Review the task**: classify whether it needs explanation, diagnosis, planning, or implementation.
2. **Investigate locally first**: inspect repository context, relevant files, logs, tests, and CI evidence.
3. **Keep research user-controlled**: follow [controlled research](./controlled-research.md). Use local documentation first; external retrieval requires explicit permission. When local evidence is insufficient, prepare a Gemini prompt for the user with the scratch round template, assess supplied results, and capture reviewed, non-sensitive rounds with the wiki research record template. Repeat only while more rounds materially improve confidence. For dependency or GitHub Actions upgrades, check the latest stable release and authoritative release notes or metadata using supplied or explicitly approved sources; verify runtime and runner requirements plus behavior-changing defaults, and select the latest compatible release while preserving current behavior unless a change is intended. Report insufficient evidence rather than guessing.
4. **Offer diagnosis**: explain the most evidence-backed understanding of the problem before proposing changes.
5. **Frame recommendations honestly**: one justified option is enough; acknowledge plausible alternatives and gaps in comparison rather than implying it is the only way. For unfamiliar or unsettled work, give a tentative recommendation, state assumptions, then ask one focused question. Expand options when the decision warrants it, not by default. Use the [decision and merge checkpoints](#decision-and-merge-checkpoints) to challenge important assumptions. Before introducing a new runtime, dependency, or tool, follow the [trust and execution review](./correction-driven-improvement.md#during-the-work).
6. **Produce a plan for review**: describe the intended path before implementation when the task is non-trivial.
   For consequential architectural or workflow choices, use the [ADR process and template](../decisions/adr-process.md); an ADR under review is not accepted policy.
7. **Keep the merge request description decision-aligned**: keep early MR descriptions high-level while decisions are still fluid, then update them whenever the agreed approach changes materially so reviews and automation stay in sync with the implementation.
8. **Implement incrementally**: make the smallest secure change that satisfies the agreed direction.
9. **Validate the intended outcome**: run the smallest relevant checks early, then broader validation before completion. Verify actual behavior and consistency with the agreed guidance, not just configuration, successful commands, or passing proxy checks.
10. **Review non-trivial helper script changes independently**: for repository-owned helper scripts, ask a separate agent to review substantive changes before finalizing.
11. **Keep helper-script tests focused and current**: add or update focused unit tests for repository-owned Python scripts by default, run them locally before finishing, and keep the tests aligned with the script's observable behavior.
12. **Run normal security validation before closing**: do not stop at functional checks for helper scripts or other code changes; complete the usual review and security-validation path as well. After a push that may be ready for merge, apply the [merge checkpoint](#decision-and-merge-checkpoints).
13. **Iterate until accepted**: respond to review, new evidence, or external research by refining the implementation, re-aligning the MR description if needed, and repeating validation. Address immediate corrections without distracting the user with deeper process-improvement questions during the work.
14. **Review reusable lessons before closing**: follow [correction-driven improvement](./correction-driven-improvement.md). Examine every meaningful correction proportionately for the underlying assumption or decision process; distinguish established causes from hypotheses and clarify the user's thinking where needed. Give a brief summary of potential additions, distinguish already captured knowledge from new proposals, then walk through proposals one at a time for case-by-case decisions. Obtain approval before writing new guidance. After approval, update the relevant OKF wiki pages and keep the PR description aligned. Git commits and GitHub PRs provide the change record; follow [memory governance](./memory-governance.md) rather than substituting automatic memory writes.
15. **Maintain evaluation cases where useful**: when changing the knowledge base, `AGENTS.md`, prompts, or agent capabilities, consider whether `evals/kb.json` needs updates for meaningful behavior changes. Evidence-integrity tests do not evaluate agent behavior; never report evaluations as passed if they were not run.

## Decision and merge checkpoints

Help the user stay focused on the problem while surfacing the important
checks they might miss. Bring up the few checks that could change the decision
or block a merge, not a generic checklist.

- **Before committing to an approach:** Name a key assumption and what
  evidence would change the recommendation. Surface relevant quality,
  security, privacy or compliance obligations early enough to act on them.
  Distinguish an applicable requirement from an open question.
- **After a push that may be ready for merge:** Prompt the user to run an
  independent code review and a security review on the pushed revision if
  those reviews are still outstanding. Green CI does not replace either
  review. Tailor their scope to the change; for example, search for references
  to deleted or renamed files in unchanged content, and check changes to
  permissions and data handling. Flag security questions earlier if they
  could change the design.
- **Before calling the work done:** Say what passed, what is pending and what
  was not checked. Surface unresolved findings or required approvals before
  describing the change as ready to merge. Rerun the affected review after
  a material change to its scope; do not repeat the reminder on every
  work-in-progress push.

Related concepts:
- [Agent bootstrap rules](./agent-bootstrap-rules.md)
- [Evidence-first diagnostics](./evidence-first-diagnostics.md)
- [Cost-tiered agent selection](./cost-tiered-agent-selection.md)
- [Helper script quality bar](./helper-script-quality-bar.md)
- [Simplicity by default](./simplicity-default.md)
