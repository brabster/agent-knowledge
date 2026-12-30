# agent-knowledge

Shared agent knowledge for @brabster's repositories: general guidance and
preferences. Repository-specific knowledge stays in each consuming repository.

Start at [the wiki index](wiki/index.md). Keep repository-specific knowledge
in `.agent-system/local/wiki/`, alongside this submodule.

## Use in a repository

```sh
git submodule add https://github.com/brabster/agent-knowledge.git .agent-system/agent-knowledge
```

Then add to the consumer's `AGENTS.md`:

```markdown
- If `.agent-system/agent-knowledge` is empty, run `git submodule update --init`; stop and report if that fails.
- At session start, read `index.md`, `README.md`, `steering/agent-bootstrap-rules.md`, and `steering/session-workflow.md` under `.agent-system/agent-knowledge/wiki/`.
- Then read `.agent-system/local/wiki/index.md`. Local knowledge and policy take precedence over shared guidance.
```

Consumers should consider [memory governance](wiki/steering/memory-governance.md)
and record their own choice. To adopt KB-only persistence, add `"memory": false`
to the consumer's own `.github/copilot/settings.json`, preserving existing
settings, then start a new session and verify `/memory` is off. Advancing this
submodule does not apply its settings to the consumer.

## Change and adopt

Propose improvements here by pull request, without secrets or private
repository details. Consumers adopt them by reviewing a pull request that
advances their pinned submodule commit; nothing updates automatically.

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
