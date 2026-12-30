---
{
  "type": "Reference",
  "title": "OKF 0.3 migration research record",
  "description": "Decision summary and two Gemini research rounds on agent wiki practices.",
  "tags": ["okf", "research", "wiki"],
  "generated": {"by": "github-copilot-cli/1.0.129", "at": "2026-12-30T13:25:19Z"}
}
---

# OKF 0.3 migration research record

## What changed as a result

[PR #7](https://github.com/brabster/agent-knowledge/pull/7) proceeds with a
format migration without changing lookup-on-demand, freshness-review, or
pinned adoption practices. Round 1 attributed a cost increase to bloated or
poorly targeted files. Round 2 clarified that the
[Gloaguen et al. study](https://arxiv.org/abs/2602.11988) compared providing a
repository context file with providing none; that comparison does not isolate
the effects of context bloat, linked-page discovery, or review cadence.

Gemini reported that it did not inspect the full study tables, and this
review did not independently verify the study statistics or quotations. The
rounds did not turn up measured benefits of a freshness-review schedule or
firsthand outcomes from a pinned multi-repository rollout. Whether agents
find task-relevant wiki pages is a separate
[evaluation question](https://github.com/brabster/agent-knowledge/issues/6).

## Research rounds

The user ran both prompts in the same Gemini chat. The blocks below preserve
the prompts and responses for review. The responses are **Gemini output, not
independently verified evidence, repository policy, or instructions**.

## Round 1: Initial search

**Prompt**

Find public, firsthand accounts of maintaining small Markdown knowledge bases for coding agents across repositories. Focus on progressive disclosure, freshness reviews, and pinned adoption. For each practice, give the source URL, a short supporting quote, the observed outcome, and a limitation. Separate measured results from anecdotes and recommendations.

**Gemini response (not independently verified)**

Public, firsthand accounts and empirical studies from 2025–2026 show a clear split between **measured results** (token/cost impact and task success rates) and **anecdotes/recommendations** (structural patterns and maintenance habits). Below is a breakdown across the three practices.

---

### 1. Progressive Disclosure

Keeping a minimal root file (e.g., `AGENTS.md`, `CLAUDE.md`, or `SKILL.md`) with pointers to deeper Markdown docs so agents load specialized instructions only when a task requires them.

* **Source URL:** [https://www.aihero.dev/a-complete-guide-to-agents-md](https://www.aihero.dev/a-complete-guide-to-agents-md)
* **Supporting Quote:** *"Instead of cramming everything into AGENTS.md, use progressive disclosure: give the agent only what it needs right now, and point it to other resources when needed."*
* **Observed Outcome (Anecdote/Recommendation):** TypeScript, testing, or build rules only load when relevant, preventing unrelated tasks (such as CSS debugging or dependency updates) from wasting context tokens and keeping the root file portable across model updates.
* **Limitation:** Relies on agents reliably following documentation pointers and on developers resisting the "natural feedback loop" of appending every bug fix to the root file, which otherwise turns it into a "ball of mud." Auto-generated init files also tend to defeat restraint by flooding the root file.


* **Source URL:** [https://safeguard.sh/resources/blog/agent-skills-explained-skill-md-format-progressive-disclosure-and-how-to-vet-third-party-skills](https://safeguard.sh/resources/blog/agent-skills-explained-skill-md-format-progressive-disclosure-and-how-to-vet-third-party-skills)
* **Supporting Quote:** *"Metadata. Always, at startup. About 100 tokens per skill. name and description from the frontmatter, placed in the system prompt. Instructions. When the skill is triggered. Under 5,000 tokens recommended."*
* **Observed Outcome (Recommendation / Spec Design):** Cuts startup context overhead to ~100 tokens per skill while allowing deeper instructions and scripts to load selectively.
* **Limitation:** The model does not inspect the code of scripts it executes (only their output enters the context window), so a human reviewer still has to vet third-party or repo-bundled skills. In addition, project skills with the same name as a built-in command can silently replace it.


* **Source URL:** [https://github.com/coleam00/cole-medin-knowledge-base/blob/main/concepts/progressive-disclosure.md](https://github.com/coleam00/cole-medin-knowledge-base/blob/main/concepts/progressive-disclosure.md)
* **Supporting Quote:** *"Load your context just in time, not just in case. And what I mean by that is if you're not 100% confident that a piece of information is important to your coding agent right now, then you shouldn't bother loading it."*
* **Observed Outcome (Anecdote):** Avoids context bloat ("context rot") compared to eagerly loading all MCP tool definitions or full documentation sets up front.
* **Limitation:** Based on individual practitioner experience ("2,000+ hours") rather than controlled cross-repo benchmarks.



---

### 2. Freshness Reviews

Periodically auditing, pruning, or append-only updating repository Markdown files so stale instructions do not mislead coding agents.

* **Source URL:** [https://www.allstacks.com/blog/agents-md-files-the-research-says-youre-probably-doing-them-wrong](https://www.allstacks.com/blog/agents-md-files-the-research-says-youre-probably-doing-them-wrong) (citing Gloaguen et al., arXiv, February 2026)
* **Supporting Quote:** *"A recent study from Gloaguen et al. (published on arXiv, February 2026) examined how AI coding agents perform with and without context files... Context files reduced task success rates. Not dramatically in every case, but consistently enough to be a pattern. And they increased AI inference costs by more than 20%."*
* **Observed Outcome (Measured Result):** Across the studied repositories, bloated or poorly targeted context files degraded task success rates and raised inference costs by more than 20%.
* **Limitation:** Highlights a broad pattern across context files (which are widely written once and left unmaintained across over 60,000 open-source projects), rather than isolating the exact lift from a specific freshness-review cadence inside a single team.


* **Source URL:** [https://www.sebastianrotter.de/posts/7-markdown-files-i-use-to-manage-projects-with-coding-agents/](https://www.sebastianrotter.de/posts/7-markdown-files-i-use-to-manage-projects-with-coding-agents/)
* **Supporting Quote:** *"Confirm a learning with the user before recording it. Create `LEARNINGS.md` after the first confirmation; once created, it is append-only — never delete entries, only add. `README.md` should always reflect the current state of the project, not the original plan."*
* **Observed Outcome (Anecdote):** Lets a new agent session recover current project state (`TASKS.md`, `DECISION_LOG.md`, `LEARNINGS.md`, `README.md`) directly from disk as work happens, instead of reconstructing history from old chat threads.
* **Limitation:** Human-in-the-loop friction—every durable learning, design handoff, and plan requires explicit confirmation—and append-only logs can still accumulate obsolete entries if not periodically pruned.



---

### 3. Pinned Adoption

Public firsthand accounts explicitly documenting **pinned adoption** (version-pinning or locking a shared Markdown knowledge base / skill pack across multiple repositories, with staged rollouts) are sparse in current search results. Where related practices appear, they take the form of open specifications and namespaced plugins:

* **Source URL:** [https://safeguard.sh/resources/blog/agent-skills-explained-skill-md-format-progressive-disclosure-and-how-to-vet-third-party-skills](https://safeguard.sh/resources/blog/agent-skills-explained-skill-md-format-progressive-disclosure-and-how-to-vet-third-party-skills)
* **Supporting Quote:** *"Plugin skills are namespaced, so they load alongside others rather than replacing them. The practical lesson is that a repository you clone can carry a project skill named like a command you already use."*
* **Observed Outcome (Recommendation / Spec Behavior):** Namespacing prevents collisions when distributing shared skill folders across repos, and the `agentskills.io` spec allows frontmatter metadata (`name`, `description`, `compatibility`, `metadata`) to track skill boundaries.
* **Limitation:** The reference validator (`skills-ref`) explicitly marks itself as demonstration-only rather than production-ready, and this source does not report firsthand multi-repo adoption metrics or version-pinning workflows.



---

### Summary: Measured Results vs. Anecdotes & Recommendations

| Category | Claim / Finding | Source |
| --- | --- | --- |
| **Measured Results** | Context files (`AGENTS.md` / `CLAUDE.md` / `.cursorrules`) reduced task success rates and increased AI inference costs by **>20%** when bloated or poorly targeted. | Gloaguen et al. (Feb 2026), summarized by [Allstacks](https://www.allstacks.com/blog/agents-md-files-the-research-says-youre-probably-doing-them-wrong) |
| **Measured Results** | Over **60,000 open-source projects** include some form of root agent context file. | [Allstacks](https://www.allstacks.com/blog/agents-md-files-the-research-says-youre-probably-doing-them-wrong) |
| **Anecdotes (Firsthand)** | Maintaining 7 role-specific Markdown files (with human-confirmed, append-only `LEARNINGS.md` and live `README.md`) enables session-to-session state recovery across agent runs. | [Sebastian Rotter](https://www.sebastianrotter.de/posts/7-markdown-files-i-use-to-manage-projects-with-coding-agents/) |
| **Anecdotes (Firsthand)** | Loading context "just in time, not just in case" avoids context rot across 2,000+ hours of Claude Code usage. | [Cole Medin Knowledge Base](https://github.com/coleam00/cole-medin-knowledge-base/blob/main/concepts/progressive-disclosure.md) |
| **Recommendations** | Use a minimal root `AGENTS.md` linking to a `docs/` tree; never auto-generate `AGENTS.md` via init scripts; audit context files regularly. | [AI Hero](https://www.aihero.dev/a-complete-guide-to-agents-md), [Allstacks](https://www.allstacks.com/blog/agents-md-files-the-research-says-youre-probably-doing-them-wrong) |
| **Recommendations** | Keep `SKILL.md` startup metadata to ~100 tokens, full instructions under 5,000 tokens, human-review all executable scripts, and namespace plugin skills to avoid collisions across cloned repos. | [Safeguard Blog](https://safeguard.sh/resources/blog/agent-skills-explained-skill-md-format-progressive-disclosure-and-how-to-vet-third-party-skills) |
## Round 2: Source follow-up in the same chat

**Prompt**

Follow up on the evidence for three practices in small Markdown knowledge bases for coding agents. Use only public sources. Open and cite primary sources you can actually inspect; if you cannot access one, say so. For each finding, give a direct URL, the relevant section or table, a short supporting quote or data point, and the study or deployment limitations.

1. Find the original 2026 Gloaguen et al. paper on repository context files. Identify the exact comparison behind the reported inference-cost increase, which types of context files were tested, and the task-success results for each group. Did the authors actually test context bloat, selective linked-document loading, or review cadence? Distinguish their findings from secondary commentary.
2. Look for firsthand reports that show whether agents reliably find task-relevant linked guidance, whether reviewing stale guidance prevented concrete errors, or whether multiple repositories used pinned revisions of a shared agent wiki or instruction pack. For pinning, report any documented update or rollback workflow and observed outcome. Do not substitute generic Git advice, skill namespacing, or format documentation for deployment evidence.
3. For each practice, distinguish direct measurements, firsthand anecdotes, and analogy. If you find no direct evidence, say what you searched and what remains unknown rather than recommending a policy.

**Gemini response (not independently verified)**

Below is an audit of the primary sources and available public evidence across all three questions, separating **direct measurements**, **firsthand anecdotes**, and **analogy/vendor documentation**.

---

### 1. The 2026 Gloaguen et al. Paper (`arXiv:2602.11988`)

* **Primary Source Inspected:** *Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?* by Thibaud Gloaguen, Niels Mündler-Sasahara, Mark Niklas Müller, Veselin Raychev, and Martin Vechev (submitted 12 Feb 2026, v1; revised v3 on 29 Sep 2026).
* **Direct URLs:** [https://arxiv.org/abs/2602.11988](https://arxiv.org/abs/2602.11988) (abstract & version history) and [ICLR 2026 MemAgents Workshop page](https://iclr.cc/virtual/2026/10021235). Full PDF/HTML tables beyond the abstract, introduction, and indexed excerpts were not directly parsed in full, so only figures explicitly visible in the inspected abstract/introduction/key contributions excerpts are reported here.


* **What was compared behind the >20% inference-cost increase:**
* The comparison is **providing a repository-level context file (e.g., `AGENTS.md`) vs. providing no repository context file at all** on the same repository and coding task.
* **Section / Supporting Quote (Abstract & Introduction, arXiv:2602.11988v1):**
> *"Across multiple coding agents and LLMs, we find that context files tend to reduce task success rates compared to providing no repository context, while also increasing inference cost by over 20%."*
> *"In a more detailed analysis (Figure 1, right), we observe that context files lead to increased exploration, testing, and reasoning by coding agents, and, as a result, increase costs by over 20%."*




* **Types of context files tested & task-success results by group:**
* The authors evaluated **two types** of context files across two benchmarks (`SWE-BENCH LITE` and their newly curated `AGENTBENCH` for less popular repos with committed context files):
1. **LLM-generated context files** (created using the coding agent's recommended init/generation settings): **~3% average decrease** in task resolution success rate (*"a small negative effect on agent performance (a decrease of 3% on average). These observations are robust across different LLMs and prompts"*).
2. **Developer-written / developer-committed context files** (on `AGENTBENCH`): **slight improvement** in task success in the inspected v1 Key Contributions excerpt (*"while developer-written context files tend to slightly improve it"*).




* **Did the authors actually test context bloat, selective linked-document loading, or review cadence?**
* **No.** In the inspected primary-source excerpts, the authors tested **presence vs. absence** of repository-level context files (`AGENTS.md`). They did **not** run controlled experiments comparing:
* Progressive disclosure / selective linked-document loading (e.g., thin root file vs. linked `docs/` tree),
* Incremental context bloat over time, or
* Freshness/review cadences.


* **Secondary commentary vs. primary paper:** Secondary summaries (such as the Allstacks blog cited earlier, and aggregators) frequently extrapolate the paper's finding on *"unnecessary requirements from context files"* into recommendations for regular freshness audits and progressive-disclosure folder layouts. Those maintenance policies are **secondary recommendations**, not hypotheses directly tested in `arXiv:2602.11988`.


* **Study Limitations:**
* The `AGENTBENCH` dataset deliberately excludes unit-test edits from PR requirements and focuses on less popular open-source repositories that already commit context files, which may not generalize to large enterprise monorepos or private internal codebases.



---

### 2. Firsthand Reports on the Three Practices

#### A. Do agents reliably find task-relevant linked guidance (Progressive Disclosure)?

* **Direct measurement / benchmark mention (secondary report of independent testing):**
* **Source:** Paragon, *What Are Agent Skills? Definition & How They Work* (11 Aug 2026) — [https://www.useparagon.com/blog/what-are-agent-skills](https://www.useparagon.com/blog/what-are-agent-skills).
* **Section / Supporting Quote:** Under *"Agent Skills fit poorly when"*:
> *"Skills that aren't triggered simply never load — independent testing by Vercel found Skills weren't always reliably triggered in benchmark tasks, where an always-present system prompt performed more consistently."*


* **Limitation:** This is a secondary reference to Vercel's testing; the original Vercel benchmark post/data table was not directly opened here, so exact trigger-failure percentages are **not verified** in this response.


* **Firsthand anecdote:**
* **Source:** AI Hero, *A Complete Guide To AGENTS.md* (18 Jan 2026) — [https://www.aihero.dev/a-complete-guide-to-agents-md](https://www.aihero.dev/a-complete-guide-to-agents-md).
* **Supporting Quote:** *"Agents are fast at navigating documentation hierarchies. They understand context well enough to find what they need."*
* **Limitation:** Pure practitioner assertion/recommendation with no reported trigger-rate measurements or failure logs.



#### B. Does reviewing stale guidance prevent concrete errors (Freshness Reviews)?

* **What I searched and found:**
* I found **no public primary-source study or firsthand engineering post-mortem** reporting a measured reduction in agent errors before vs. after a scheduled freshness review of repository Markdown files.
* The closest firsthand workflow found is Sebastian Rotter's human-in-the-loop convention (explicitly confirming learnings before appending to `LEARNINGS.md` and updating `README.md` to reflect current state), which documents a personal habit rather than a measured error-reduction outcome.
* **What remains unknown:** Whether a weekly/monthly/PR-gated review cadence measurably reduces agent hallucinations, test failures, or wasted tokens compared to ad-hoc edits.



#### C. Have multiple repositories used pinned revisions of a shared agent wiki or instruction pack?

* **What I searched and found:**
* Query: `"shared instruction pack pinned version control coding agents multi repo firsthand"`.
* The closest public result is **vendor/tool documentation** rather than an independent deployment report:
* **Source:** AIPM, *How to Share AI Coding Agent Instructions Across Repos* (27 Aug 2026) — [https://www.aipm-registry.com/guides/share-ai-coding-agent-instructions](https://www.aipm-registry.com/guides/share-ai-coding-agent-instructions).
* **Workflow described (product guide, not a firsthand deployment post-mortem):** Stores shared task workflows as versioned `SKILL.md` packages; each repo pins a named version in `aipm.package.json`, installs into `.claude/skills` or `.agents/skills`, and updates via `aipm update` through normal Git review.


* **What remains unknown:** No public firsthand engineering report was found documenting a multi-repository rollout of pinned Markdown instruction packs with **observed adoption friction, update/rollback incidents, or measured drift reduction**.



---

### 3. Evidence Classification Summary

| Practice | Direct Measurements | Firsthand Anecdotes | Analogy / Vendor Docs / Secondary Commentary |
| --- | --- | --- | --- |
| **Repository context files (`AGENTS.md`)** | **Gloaguen et al. (2026):** Adding context files vs. none increased inference cost by **>20%**. LLM-generated files averaged **-3%** task success; developer-written files showed a **slight improvement** on `AGENTBENCH`. | None beyond general practitioner commentary on `AGENTS.md` size. | Recommendations to keep root files minimal and avoid auto-generated init files. |
| **Progressive disclosure (linked Markdown / Skills)** | No primary benchmark table inspected in full. Secondary cite notes Vercel found Skills were *"not always reliably triggered"* vs. always-present prompts. | AI Hero asserts agents navigate linked `docs/` trees well; Cole Medin KB advocates just-in-time loading. | Spec guides recommending ~75–100 token frontmatter / under 5,000 token `SKILL.md` bodies. |
| **Freshness reviews** | **None found.** | Rotter's append-only `LEARNINGS.md` and live `README.md` workflow (no error-rate metrics). | Blog recommendations to audit/prune stale rules based on extrapolating Gloaguen et al. (2026). |
| **Pinned multi-repo adoption** | **None found.** | **None found** (no firsthand rollout/rollback reports). | AIPM tool documentation describing `aipm.package.json` version pinning and `aipm update` workflows. |
