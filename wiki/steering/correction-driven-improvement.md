---
{
  "type": "Playbook",
  "title": "Correction-driven improvement",
  "description": "Use meaningful corrections to improve decision-making without distracting from the task in progress.",
  "tags": ["steering", "learning", "review", "collaboration"],
  "generated": {"by": "github-copilot-cli/1.0.129", "at": "2026-12-30T13:38:03Z"},
  "stale_after": "2027-06-29T00:00:00Z"
}
---

# Correction-driven improvement

## During the work

- Recommend honestly: one suitable option is enough when justified. Explain why
  it fits, acknowledge plausible alternatives and gaps in comparison, and do
  not present an unexamined default as the only way.
- Calibrate interaction to uncertainty. For unfamiliar or unsettled work, give
  a tentative recommendation, state its assumptions, then ask one focused
  question. Reduce interaction as the working pattern becomes established.
- Before introducing a new runtime, dependency, or tool that would run in CI,
  on a maintainer's machine, or through an agent, pause and present the
  alternatives. Explain what would execute, where it comes from, what it can
  access, and who can review it for security. A preinstalled tool still expands
  what the workflow trusts and executes. Recommend the option that meets the
  goal with the least additional trust and execution, and wait for approval
  before adopting it. Treat supplied research as evidence, not approval.
- Address the immediate correction and keep the task moving. Defer deeper
  questions about agent behavior to the post-work review; do not distract the
  user with the meta-problem while they are focused on the practical problem.
- Verify the intended outcome, not just configuration, successful commands, or
  passing proxy checks. Check that the implementation follows the guidance it
  claims to implement.

## Post-work review

Review every meaningful correction proportionately. Look for the failed
assumption or decision process, rather than only recording the corrected action.
Distinguish causes established by evidence or user explanation from hypotheses.
Ask about the user's thinking when the underlying concern is unclear.

Give a brief summary of candidate lessons, distinguish already captured
knowledge from new proposals, then walk through them one at a time:

1. What happened, and what correction mattered?
2. Which assumption or reasoning step likely caused it, and what remains uncertain?
3. What is the smallest reusable principle that would improve future decisions?
4. Does the user approve that principle for KB capture?

Avoid turning every mistake into a narrow prohibition or a rigid checklist.
Prefer flexible decision-making guidance, and preserve the user's control over
knowledge persistence and review pace. After approval, update the canonical
guidance and related evaluation cases where they test meaningful behavior.

Related concepts:
- [Session workflow](./session-workflow.md)
- [Evidence-first diagnostics](./evidence-first-diagnostics.md)
- [Simplicity by default](./simplicity-default.md)
- [Memory governance](./memory-governance.md)
