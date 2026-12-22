# Skills

[![Validate skills](https://github.com/paulbalaji/skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/paulbalaji/skills/actions/workflows/validate-skills.yml)

Portable [Agent Skills](https://agentskills.io/) for reliable software work.

[Browse the catalogue](https://skills.pbio.xyz/) for searchable instructions, install prompts and examples.

## Available skills

Copy-paste prompts for [Docker build caching](optimise-the-fuck-out-of-this/references/builds.md#copy-paste-prompt),
[sustained architecture cleanup](deslop-repository/references/operating-guide.md#a-sustained-architecture-goal),
and [comment cleanup](delete-comment/SKILL.md#copy-paste-prompt).

### `comprehensive-review`

A harness-agnostic supervisor workflow for comprehensive reviews: choose
orthogonal review lenses, brief independent workers, and consolidate verified
findings into one review. It tracks prior findings across rereviews, adds
production evidence for deployed changes, and optionally fixes verified
findings with regression checks. Workers can be subagents or other model CLIs;
sequential passes are a disclosed fallback. Posting and other mutations require
authorization.

### `delete-comment`

Audit comments in an explicit source scope, remove stale or redundant prose,
preserve tooling directives and local invariants, and record durable decisions.
A scoped lint ratchet can prevent new disallowed comments while existing debt
is retired. Report removable comment-only lines separately from trailing comments.

### `deslop-repository`

An evidence-first, deletion-led workflow for simplifying mature repositories
without weakening behavior, security boundaries, public contracts, or
production proof.

Use it for repository de-slopping programs, dead-path removal, duplicate
contract consolidation, architectural simplification, or durable cleanup
guardrails. Its detailed operating guide also includes reusable issue and pull
request checklists and copy-paste prompts, including a sustained architecture
goal.

### `exact-head-pr-review`

A target-pinned GitHub pull-request workflow for reviewing moving heads,
reconciling checks and review threads, guarding comments/approvals/merges against
target drift, and reading back the durable result.

### `optimise-the-fuck-out-of-this`

An aggressive, evidence-driven performance workflow: inspect running-service
signals, eliminate async waterfalls and contention, reduce database over-fetching
and JSONB costs, improve data layout and allocation, and evaluate AVIF/JPEG XL
and zstd/Brotli for media and data compression. It favors structural
fixes over application memoization and requires reproducible before/after
measurements, uncertainty, and visualizations. The build guide covers Docker
layer invalidation, warm-rebuild benchmarks, and runtime image validation.
The skill also covers relationship-aware database tests at 10x, 100x, and 1000x
scale and wide-event logging guidance based on
[Logging Sucks](https://loggingsucks.com/).

Its reporting guide defines when to use absolute savings, percentages or speedup
multiples; distinguishes latency, CPU, memory and work counts; and requires each
table row to explain an impact or tradeoff. It draws on public performance PRs
and keeps local, modeled and production claims separate.

Example: `$optimise-the-fuck-out-of-this` on a service or package to find, fix,
and measure its bottlenecks. Ask for an audit or plan to keep it read-only.

### [`production-readiness`](production-readiness/SKILL.md)

Assess a service before launch or a traffic increase. Get a launch decision,
the evidence behind it and a prioritised checklist across code, infrastructure
and operations.

Example: `$production-readiness` assess this API before we open it to public
traffic. Separate verified limits from assumptions and tell me when to pause
the rollout.

### `write-like-paul`

A context-sensitive writing skill that matches Paul Balaji's content judgment as
well as phrasing across chat, pull requests, issues, reviews, handoffs, runbooks,
and long-form technical explanations.

## Install

Paste this into your coding agent:

```prompt
Inspect the Agent Skills available at https://github.com/paulbalaji/skills.
Briefly explain each skill and ask me which ones I want to install. Install my
selection using your normal skill installation mechanism, then verify that each
selected skill is discoverable.
```

## Validation

Every pull request and push to `main` discovers all `SKILL.md` files and
validates each skill directory with the pinned official `skills-ref` reference
library. The workflow fails when no skills are present or any current or future
skill violates the specification.

## Catalogue

Build the site from the top-level skill directories with Python 3.11 or later.

```sh
cd site
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build.py
.venv/bin/python -m http.server --bind 127.0.0.1 --directory dist
```

CI builds the catalogue on each pull request and push to `main`.
To deploy a verified build, run `npx cf@1.1.0 deploy dist` in `site/`
with Cloudflare access.

## License

MIT
