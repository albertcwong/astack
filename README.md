# astack

astack tracks personal instructions and skill selections. Keep private data out
of this repository. Team skills live in their publishing repo, not here.

## Everyday commands

Run these from any directory after setup. After changing a selection or
updating a provider, preview, apply, then verify:

~~~sh
sync-skills --dry-run   # preview links and conflicts; also the default
sync-skills --apply     # reconcile local selections and installed skills
sync-skills --doctor    # expect zero actions and zero conflicts
~~~

| Question | Command |
| --- | --- |
| What sources have I recorded? | `sync-skills sources` |
| Which skills are on disk? | `sync-skills list` |
| Who supplies this skill? | `sync-skills why hunk-review` |
| Where did a promoted skill go? | `sync-skills why review-loop` |
| Are there overlaps? | `sync-skills audit` compares team plugins with selected DevBar providers, then runs doctor. |
| How do I consolidate identical copies? | `sync-skills --cleanup` applies changes and backs up matching native copies. Review conflicts first. |

The preview shows planned personal links. The backend sees new links only
when applied. If doctor reports a conflict, inspect both providers before
removing anything. Cleanup does not choose between different implementations.
Reload the agent after changes.

## Update personal instructions

~~~sh
cd ~/.local/share/astack/repo
# Edit instructions/AGENTS.md, then:
scripts/install
scripts/install --apply
scripts/install --doctor
~~~

## Setup

Rendering keeps DevBar's trailing
managed block outside version control. Each update backs up the live rules.

From the repo root, with ~/.local/bin on PATH:

~~~sh
mkdir -p ~/.local/bin
ln -s "$PWD/scripts/sync-skills" ~/.local/bin/sync-skills
~~~

If the link exists, inspect it before replacing it. The wrapper requires the
work installation's sync-skills backend (override with SKILL_BACKEND). Use the
backend directly for sandbox --home checks. Inventory shows files, not live
plugin activation.

## Upstream skills and plugins

Use the Rex installer for its shared skill and Terminal Browser's bundled
skill directory. For caveman, clone mattpocock/skills into
~/.local/share/astack/mattpocock and check out the commit in sources.lock.
The historical version requires explicit invocation.

Update plugins in their native manager first, then run sync-skills --apply.
Only skill files are shared. Hooks, commands, MCP configuration and plugin
activation stay with the original manager. Disable duplicate plugins there.

## Select or retire a skill

After promoting a personal skill, verify the published version in isolation.
Retire the personal selection and its link before enabling the new provider.
Use the why command to verify the new path. Remove the old implementation
and its tests here, leaving the history in Git. A bookmark is not a second
installation.

In sources.json, references are bookmarks, tools are vendor-installed shared
skills. To select your own skill, add a skills entry such as
"my-notes": {"type":"local","path":"skills/my-notes"}. For an external skill
use type git, a dedicated reviewed checkout path to the skill directory, and
record its full HEAD hash keyed by skill name in sources.lock. Pin checks run
on sync, not at agent runtime. Don't pull an active checkout in place. Review
new revisions separately. No automatic downloads or merges.

To retire a selection, remove its entry, verify and unlink only its discovery
symlink under ~/.agents/skills, then rerun sync. Use a separate agent home to
test a fork rather than activating two providers. Keep work-specific materials
out of this repo.
