---
name: delete-comment
description: Audit and remove low-value code comments in a scoped repository cleanup. Use when asked to classify comments, recover decisions, estimate removable comment lines, or add a lint ratchet against new disallowed comments.
license: MIT
metadata:
  author: paulbalaji
  version: "1.0.0"
---

# Delete low-value comments

Read the repository instructions, define the source scope, and inventory
comments before editing. Use the language's lexer, parser, or existing lint
tooling to distinguish comments from strings and to count physical lines.
Keep an audit read-only if the request only asks for advice or an estimate.

## Classify and act

- **Tautology** repeats information visible in nearby code. Delete it once the
  code clearly expresses the intent.
- **Stale** describes behavior that has changed. Check current callers and
  contracts, then delete it. Correct any still-relevant contract information.
- **Excuse** justifies a workaround or a broken invariant. Record the current
  behavior, reason, and removal condition before deleting the comment. Fix the
  underlying issue when it fits the request. Otherwise prepare an issue with
  the evidence and submit it only with authorization. Retain context locally
  when callers still need it to use or change the code safely.
- **Decision record** preserves a non-obvious choice, constraint, or rejected
  alternative. Put durable cross-cutting decisions in the existing ADR system,
  or link to an existing decision. Keep concise local rationale when a reader
  needs it at the code boundary. Preserve uncertainty about historical intent.

Identify comments required for semantics or operations before classifying prose.
Keep license headers, public API docs, compiler and linter directives, generator
markers, and other machine-consumed comments where their tools expect them.
Exclude vendor and generated sources according to repository conventions.

## Ratchet the lint rule

When requested, use the existing lint stack to reject new disallowed prose
comments in the agreed scope. Define explicit exceptions for directives,
contracts, and justified local rationale. Use a merge-base comparison or an
existing baseline that tracks individual comment occurrences. Moving a file or
removing one old comment must never let an unrelated new one pass. Retire
baseline entries as their comments are removed.

Run the standard lint command on the cleaned scope. Verify that it accepts
approved exceptions and existing baseline debt, rejects a newly introduced
disallowed comment even when another is deleted, and accepts further removals.
Run affected build or documentation checks when changing anything parsed by
the toolchain.

## Report the line savings

Report actual deleted comment-only source lines, trailing comments removed,
and remaining removable comment-only lines by scope. Count multiple comments
on a physical line once for line totals. Trailing comment removal saves no
physical lines when code remains on the line. Report additions for ADRs, lint,
and fixtures separately from source lines saved. Label a sampled estimate with
its coverage and denominator.

## Copy-paste prompt

```text
Audit every code comment in <repo or path>. Classify removable prose as
tautology, stale, excuse, or decision record. Delete tautologies and stale
comments, file issues for unresolved workarounds when authorized, and move
durable decisions into ADRs. Preserve directives, public contracts, and
necessary local rationale. Add a scoped lint ratchet and verify that it
rejects new disallowed comments. Report removed and remaining removable
comment-only lines separately from trailing comments.
```
