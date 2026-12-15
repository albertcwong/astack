# Global directives

These apply across every project and host.

## Documentation

- When polishing shared prose, use the `unslop` skill if available. Keep
  technical details, examples and the author's voice intact.

- **No emojis or em-dashes in documentation.** In READMEs, design docs, code
  comments, and any other prose meant for other people, do not use emojis or em-dashes
  (—). Prefer plain ASCII punctuation (commas, colons, parentheses, or a regular hyphen).
  This keeps shared docs clean and portable. (Personal notes/vault files are exempt.)

## Git

- **Never add co-author trailers.** Do not append `Co-Authored-By:` lines (or any
  similar attribution trailer) to commit messages or PR bodies.

## Shared skills

- Install portable skills once in `~/.agents/skills/<name>/` or link them there
  from a trusted checkout. Run `sync-skills --apply` and `sync-skills --doctor`
  after adding or removing skills. Keep host-specific skills native and do not
  create independent copies of portable skills.

## Git worktrees

- **Location:** create worktrees inside the repository, under `<repo>/.worktrees/<name>`
  (for example `.worktrees/29-canonical-model-json`). Never create sibling directories
  next to the repo.
- **Never checked in:** make sure `/.worktrees/` is listed in the repo's
  `.git/info/exclude` (a local ignore; do not edit the tracked `.gitignore` for this).
  Add the line if it is missing before creating the first worktree.
- Prefer Worktrunk (`wt`) when available. From the main checkout, use `wt list`
  to inspect worktrees and `wt switch --create <branch> --path .worktrees/<name>`
  to create one. Otherwise use `git worktree add -b <branch> .worktrees/<name>`.
- Move existing worktrees with `git worktree move`. After moving, rebuild
  any virtualenv (for example `rm -rf .venv && uv sync`) because it embeds absolute paths.
- Do not touch worktrees or untracked work that belong to someone else.
- A project rule on worktree placement takes precedence over this default.

## Private work notes

- **Location:** `<repo>/.notes/<issue>-<slug>.md` (or `<repo>/.notes/<slug>.md` when no
  issue exists yet), under the main repository checkout root (for example
  `.notes/406-sdlc-29.md`). From a worktree under `.worktrees/<name>`, resolve the main
  checkout root (the parent of `git rev-parse --git-common-dir`) so notes are shared
  across worktrees and survive worktree cleanup. Do not write notes inside a worktree or
  a repository's `workspace/`.
- **Never checked in:** make sure `/.notes/` is listed in the repo's `.git/info/exclude`
  (a local ignore; do not edit the tracked `.gitignore` for this). Add the line if it is
  missing before writing the first note.
- **Only when needed.** The issue and PR description are the default record. Write a note
  only when there is private state to keep: a review server is running (URL, port, PID,
  restart command), work is being handed to another session, or a session is about to
  clear or compact partway through a task.
- **Contents:** only what is not in the issue or PR, such as the worktree path, branch,
  review URL and port, restart command, and the user's instructions for the task (for
  example "full-stop: no merge"). Start the file with the full issue URL and a
  `State:` line (`in progress`, `in review`, `handed off`, `done`).
- **Finding work:** look the note up by issue number in `.notes/`. To list open work, run
  `rg -l '^State: (in progress|in review)' .notes` from the main checkout root. There is
  no index file.
- **Handoff:** write or update the note, then point the other session at its path.
- Older notes in `~/notes/<repo>/` and `<repo>/workspace/local-agents/` are history. Read
  them when a task references one; do not add new ones there.

## Long-running services (servers, dev servers, workers)

- **Don't kill or restart a service the user is running** just to see its output or
  test behavior. The user owns the long-running processes; killing them disrupts their
  session and throws away output they were watching.
- **Inspect logs, don't bounce processes.** Prefer a standard, fixed log location and
  read it with `tail`/`grep`. If the service can write to a log file (e.g. a
  `*_LOG_FILE` env var, a conventional `./logs/` path, journald/docker logs), set that
  up once so activity (sign-in links, errors, request traces) is readable without
  touching the process. Add the env/flag to `.env.example` or run docs so it persists.
- **Let the user own the servers.** When something needs to run continuously, give the
  user the exact command(s) to run in their own terminal(s) rather than backgrounding
  it in a tool shell (which dies between calls and can't be read reliably anyway).
- **Need an isolated instance to test? Use a throwaway port** (and/or temp state) so the
  user's instance is untouched, and say so explicitly. Stop only what you started.
- A restart is fine when the user asks for it, or when it's genuinely required (e.g. to
  load a config/code change), but say so first and prefer the least-disruptive option.
