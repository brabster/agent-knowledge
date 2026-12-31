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
   - Before reading the shared wiki, compare the commit recorded in the consumer's `HEAD` with the submodule checkout, and check for local wiki edits. Report any difference and read the recorded version from Git without changing the checkout. Use draft guidance only when the user explicitly approves a local trial.
   - At session start, read `index.md`, `README.md`, `steering/agent-bootstrap-rules.md`, and `steering/session-workflow.md` under `.agent-system/agent-knowledge/wiki/`.
   - Then read `.agent-system/local/wiki/index.md` if it exists. Local knowledge and policy take precedence over shared guidance.
   - Once per work session, check whether the shared wiki pin can advance. Check GitHub only if authorized; otherwise use any cached upstream `main` ref and say that freshness is unverified. If a newer descendant is known, suggest a pin-update PR and summarize relevant changes if available. Keep working from the existing pin unless the user approves an update.
   ```

4. Verify the recorded submodule commit and startup paths. Leave the setup
   ready for review and summarize what changed. Do not push without approval.

For the bootstrap check, run these from the consumer root after initialization:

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
update the pin just to read it. An explicitly approved local trial can use
the draft checkout without recording it as the consumer's pin.

Consumers should consider [memory governance](wiki/steering/memory-governance.md)
and record their own choice. To adopt KB-only persistence, add `"memory": false`
to the consumer's own `.github/copilot/settings.json`, preserving existing
settings, then start a new session and verify `/memory` is off. Advancing this
submodule does not apply its settings to the consumer.

## Change and adopt

Propose improvements here by pull request, without secrets or private
repository details. Consumers adopt them by reviewing a pull request that
advances their pinned submodule commit. Compare the consumer's recorded
submodule commit with upstream `main`; checking for updates does not move the
pin. If the histories diverge, report that rather than recommending a routine
roll-forward. Nothing updates automatically.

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
