---
{
  "type": "Decision",
  "title": "Validate JSON-style wiki frontmatter in Python",
  "description": "Prevent metadata drift without adding a CI dependency.",
  "tags": ["decisions", "okf", "ci"],
  "generated": {"by": "github-copilot-cli/1.0.129", "at": "2026-12-30T12:25:22Z"}
}
---

# ADR 0002: Validate JSON-style wiki frontmatter in Python

## Context

The existing CI suite checks evaluation evidence but did not check wiki
frontmatter. The goal is to catch drift in this repository's two wiki bundles,
not to accept or validate arbitrary YAML.

## Decision

Write frontmatter as JSON objects inside the existing Markdown fences. JSON is
a subset of YAML 1.2, so the bundles remain readable by OKF 0.3 tools. Use
Python's standard library in the existing CI suite to check every document in
both bundles against the repository's frontmatter contract. No new runtime or
package is needed.

## Alternatives

- A full YAML parser, including Ruby's standard-library option, supports more
  syntax but adds a toolchain or dependency for a format we do not need.
- Checking fences and key names alone is smaller but misses malformed syntax
  and duplicate keys. A custom YAML subset parser adds maintenance without
  the benefit of using an existing parser.

## Consequences

Authors must use JSON syntax in frontmatter, including quoted strings and no
trailing commas. The check is repository policy, not a full OKF validator or
a requirement for consumer-local bundles. Revisit this decision if a required
authoring tool cannot preserve the subset or we need to validate externally
authored YAML without reformatting it.
