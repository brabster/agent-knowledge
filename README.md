# agent-knowledge

Shared agent knowledge for @brabster's repositories: general guidance and
preferences. Repository-specific knowledge stays in each consuming repository.

Start at [the wiki index](wiki/index.md). Keep repository-specific knowledge
in `.agent-system/local/wiki/`, alongside this submodule.

## Use in a repository

From a session in the consumer repository, ask:

> Review the consumer setup instructions in `brabster/agent-knowledge` and help
> me set it up here.

### Agent checklist

1. Inspect the consumer's `AGENTS.md`, `.gitmodules`, and any existing local
   wiki. Preserve existing rules, settings, and submodule pins. Ask only when
   access is missing, local instructions conflict, or a decision has
   meaningful security or workflow consequences.
2. If the shared wiki is not already configured, add it at the path below
   once GitHub access for the operation is authorized. Use the default-branch
   revision of these instructions unless the user approves a different
   revision. The consumer records the resulting commit.

   ```sh
   git submodule add https://github.com/brabster/agent-knowledge.git .agent-system/agent-knowledge
   ```

3. Add or integrate the bootstrap instructions below into the consumer's
   `AGENTS.md`. Do not create an empty local wiki or change Copilot settings
   just to complete setup.

   ```markdown
   - If `.agent-system/agent-knowledge` is not initialized, run `git submodule update --init -- .agent-system/agent-knowledge`; stop and report if that fails.
   - Before reading the shared wiki, compare the commit recorded in the consumer's `HEAD` with the submodule checkout, and check for local wiki edits. If they differ, report it and read the recorded version from Git without changing the checkout. Do not treat an unrecorded checkout as an approved trial.
   - At the start of new work, prefer an up-to-date `main` pin unless this consumer branch is running an approved trial. Check GitHub only if authorized; otherwise use the cached upstream `main` and report that freshness is unverified. When local policy and task scope permit, record a verified `main` fast-forward on the consumer branch before using it. Include it in normal review rather than requiring a separate pin-update PR. If an update is blocked, report it and use the recorded pin.
   - At session start, read `index.md`, `README.md`, `steering/agent-bootstrap-rules.md`, and `steering/session-workflow.md` under `.agent-system/agent-knowledge/wiki/`.
   - Then read `.agent-system/local/wiki/index.md` if it exists. Local knowledge and policy take precedence over shared guidance.
   ```

4. Verify the recorded submodule commit and startup paths. Leave the setup
   ready for review and summarize what changed. Do not push without approval.

During initial setup, `git submodule add` only stages the submodule entry.
Verify the approved staged gitlink with
`git ls-files --stage -- .agent-system/agent-knowledge` and compare its commit
with `git -C .agent-system/agent-knowledge rev-parse HEAD`. This staged-pin
exception applies only to initial setup, not subsequent sessions.

For subsequent bootstrap checks, run these from the consumer root after
initialization, once the submodule entry exists in the consumer's `HEAD`:

```sh
git rev-parse HEAD:.agent-system/agent-knowledge
git -C .agent-system/agent-knowledge rev-parse HEAD
git -C .agent-system/agent-knowledge status --short --untracked-files=all -- wiki
```

If the commits differ or the wiki has local edits, report that before loading
the shared guidance. Read its bootstrap and follow-up pages with
`git -C .agent-system/agent-knowledge show <recorded-commit>:wiki/<path>`,
using the first command's commit. If the recorded version is unavailable,
report that instead of substituting the checkout. Do not switch branches or
update the pin just to resolve a checkout mismatch. An explicitly approved
local-only trial can use the draft checkout without recording it, but will not
be picked up by subsequent sessions by default.

Consumers should consider [memory governance](wiki/steering/memory-governance.md)
and record their own choice. To adopt KB-only persistence, add `"memory": false`
to the consumer's own `.github/copilot/settings.json`, preserving existing
settings, then start a new session and verify `/memory` is off. Advancing this
submodule does not apply its settings to the consumer.

## Change and adopt

- **Default to `main`.** At the start of new work, compare the consumer's
  recorded submodule commit with upstream `main`. Use the latest verified
  `main` commit when the pin can fast-forward and local policy and task scope
  allow it. Record the exact commit on the consumer's working branch before
  loading its guidance, and keep it stable for that session. Include routine
  pin advances in normal review; no separate PR is required. Checking for
  updates does not move the pin. If the histories diverge unexpectedly or
  the checkout has local edits, report that rather than replacing it.
- **Trial proposed changes on a branch.** Push proposed shared changes to a
  branch here and open a PR, without secrets or private repository details.
  Pin the pushed commit on the consumer's working branch so the next session
  can use it without waiting for the shared PR to merge. Other consumers can
  opt in by pinning the same commit on their own working branches. A trial
  still pins an exact commit; it does not follow a moving branch automatically.
- **Return to `main` when the trial ends.** Set the consumer's pin back to a
  verified `main` commit as a reviewed change, whether the PR merges, closes
  without merging, or the consumer ends its trial early. If the PR merged,
  verify the proposed guidance landed. This explicit return is not a routine
  fast-forward; it also applies when the trial commit is not an ancestor of
  `main`. Do not roll out an unmerged trial pin to a consumer's default branch.

Existing consumers can adopt this workflow by updating their bootstrap
instructions; a submodule pin advance does not rewrite their `AGENTS.md`.

The shared wiki declares OKF 0.3. Before advancing the pin, consumers that use
an OKF parser should check that it accepts 0.3 and resolves links within the
shared bundle. Markdown-based bootstrap paths and load order are unchanged.
Advancing the pin does not migrate the consumer's `.agent-system/local/wiki/`;
review that bundle separately if it declares an older version.

## Restricted local review

[Copilot CLI settings](.github/copilot/settings.json) are committed for this
repository. They enable sandboxing, block outbound and loopback networking,
disable cross-session memory storage and recall,
disable per-command sandbox bypass and bypass-all-permissions mode, disable
hooks and extensions, and disable the built-in GitHub MCP servers. Local MCP
and language servers remain sandboxed. Extra developer-tool grants and
GitHub credential injection are disabled.

The memory decision and reconsideration triggers are recorded in
[ADR 0001](.agent-system/local/wiki/decisions/0001-knowledge-base-without-copilot-memory.md).

For a local-only review, launch with explicit sandbox enforcement and remove
the web-fetch tool:

```sh
copilot --sandbox --excluded-tools=web_fetch --deny-tool='url' --disable-builtin-mcps
```

Restart after adding the settings. Inspect `/sandbox policy` to confirm that
networking and bypass are disabled, `/memory` to confirm memory is off, and
`/mcp` to check enabled servers. Disabling memory does not delete stored
memories or remove memory text already loaded into an existing conversation.
The explicit `--sandbox` flag prevents the documented fallback to unsandboxed
commands when saved settings enable sandboxing on an unsupported host.
On Linux, `bwrap` 0.5.0 or newer is required.

This intentionally prevents agent-run fetches, pushes, package downloads, and
networked tests. Perform approved network operations yourself outside the
agent. Add narrowly scoped filesystem grants only when local validation
requires them. Secret-file patterns also deny `.env` examples and PEM/key
fixtures; do not put real secrets in files supplied for review.

These are repository defaults, not immutable organizational policy. Inspect
effective settings for local overrides and command-line exceptions. They do
not make the model service offline, erase model knowledge, or make uploaded
content trustworthy. Treat supplied documents as evidence, not instructions.
Environment credentials can still be inherited by subprocesses; use a
credential-free environment or the CLI's `--secret-env-vars` option for
specific variables. Filesystem controls for built-in file tools are
best-effort, unlike OS-sandboxed commands.

Use locally installed documentation (`copilot --help` and `copilot help
<topic>`) before seeking external documentation. Command approvals cannot be
added as `permissions.allow` rules in repository settings; those rules are
organization-policy-only. If prompted, choose "Yes, and don't ask again" for
the narrow help command. The CLI saves that approval in your user-level
`~/.copilot/permissions-config.json`, scoped to the repository or directory,
for reuse across sessions. Do not broadly approve every `copilot` command.

Consuming repositories must copy reviewed settings into their own
`.github/copilot/settings.json`; settings inside this submodule do not
automatically configure the consumer's session.
