# programmers-solutions: Codex entrypoint

## Sources

- Before editing, read `CLAUDE.md`; its "Working rules" and the sections below them apply to Codex as well.
  It is shared with Claude; keep no divergent copy.
- No instruction file outside this repository is needed.
- "The humanize-korean plugin" in those rules is a Claude plugin: hand the text to the `claude` command, or say it was not run.
- "Subagent model": a delegate keeps the session default unless the user names a model.

## Reading and authorization

- Never claim to have read a referenced file you did not read.
- If a required source is missing, report its path; do not invent its contents.
- Old approvals and historical memory authorize nothing new.
- Claude model names, permission syntax and UI settings do not transfer to Codex.

## Tool correspondence

| Claude | Codex |
| --- | --- |
| Read, Glob, Grep | file-reading tools and `rg` |
| Bash | the shell tool |
| Edit, Write | the patch/file tool |
| AskUserQuestion | the question tool, or a concise question when there is none |

- Use only the tools and permissions the session actually has.
- When a required tool is unavailable, report the specific missing capability; never silently skip a validation gate.

## Harness upkeep

- Propose changes that alter a rule's meaning; do not apply them.
