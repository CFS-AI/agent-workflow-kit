# agent-workflow-kit

Portable workflow template (Claude Code, scaffold/prime, Codex delegate, autonomy ladder, review-gate). Domain-neutral and publishable.

## Checks & Hooks

- Enable hooks once per clone and worktree: `./.githooks/install`
- Run pre-push checks locally: `./.githooks/pre-push < /dev/null`
- Run harness check: `python3 scripts/check_agent_harness.py`

## Hard Rules

- **No CFS-AI internal data:** never include client/employee names, deals, chats, prod URLs, internal repo/task IDs, keys, or tokens. Use synthetic examples and verify against `.scrub-denylist`.
- **Templates:** `templates/` must install into an empty repo with zero manual edits; `packs/` are optional domain packs (no internal data); `docs/` explains the process.
- **Git & Security:** `git add` by filename only (no `git add .` or `-A`). Conventional commits: `<type>: <description>`. Never commit secrets or exclude files from secret scans; validate external input, parameterize SQL, check auth on touched paths.

## Workflow & Quality

- Ask before guessing on ambiguity. Every task requires a DoD (result, one executable anti-criterion, stop condition) and proof before claiming done.
- Log non-trivial decisions in `decisions/DECISIONS-YYYY-MM-DD-<topic>.md` (fork, decision, why, rollback).
- Production deploys require a review-gate by a different model, recorded in `review/`.
- Keep changes minimal; update docs in the same commit as behavior changes.
- Russian for human-facing docs/replies; English for code, filenames, commits, and PRs. Tracker: Linear (`Rodionk100`).
