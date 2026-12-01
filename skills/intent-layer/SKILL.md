---
name: intent-layer
description: Use when asked to set up or audit an intent layer, a root guide that points agents to directory-specific instructions before they edit a subsystem.
---

# Intent layer

Adapted from [Crafter Station's intent-layer](https://github.com/crafter-station/skills/tree/f0fe474d76ed3f04113664095ff1b9e9844e8020/skills/intent-layer) (MIT).

## Decide what needs a guide

1. Read the target repository's root and nested instruction files, including symlinks. Check the README, package boundaries and tests. If a root guide already routes readers to local instructions, audit those routes instead of starting over. For an audit request, report findings without editing unless asked to fix them.
2. Before editing, show a short table: directory, approximate source size, what a reader needs to know, and whether to add, update or skip a guide. Count first-party source only; file counts are fine. If estimating tokens, about 20k tokens is a reason to inspect a directory, not a reason to document it.
3. Add a child guide where ownership changes or a local contract is easy to miss. Put a rule shared by siblings in their nearest common parent. A small repository may need only its root file.

## Write the route and the local rule

Keep one authoritative set of root instructions. Extend the existing file in place and preserve aliases and unrelated rules. If neither file exists, use `AGENTS.md` unless the project calls for `CLAUDE.md`. If both are independent files and disagree, ask which rule applies; don't replace either file with a symlink or silently reconcile them.

At the root, tell readers **when** to read each local guide. For example: "Before changing how invoices are retried, read [the billing guide](services/billing/AGENTS.md)." Use paths from the target repository, not this example.

In each child `AGENTS.md`, state what the area owns, where to start a typical change, and which invariant the change must preserve. Point to the test or source that demonstrates it. If the reason for a constraint isn't in the repo, ask the maintainer what has gone wrong before. Don't turn a guess into project policy. Keep each guide under roughly 4k tokens; link to existing docs rather than repeating them.

## Verify or audit

Pick a representative change and follow the links from the root. Can a reader reach the right entry point and the test that checks the local rule? Check paths relative to the file containing each link and compare instructions with current code. Report broken routes, stale rules and missing boundaries with their paths. If the existing guides already answer the question, leave them alone.
