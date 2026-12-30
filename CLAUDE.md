# programmers-solutions

Programmers solutions read by beginners: names and comments matter.
File locations and names: `README.md`.

## Working rules

Rule lines: change only with user approval; never reword in passing.

- Simpler approach available: say so before implementing.
- Edits: only what the request needs; adjacent code, comments, formatting untouched; existing style.
- Dead code: remove own orphans only; mention unrelated, no deletion.
- Comments: only what code cannot show (reason, invariant, decision reference, risk); no restating code, no repetition across places. Before committing: list comment and docstring lines added in the staged diff, delete failures.
- Corrections found in review: same task, no "next round"; leave only user decisions.
- Changed premise, link or rule: update every file carrying it in the same task, then grep for leftovers.
- Cleanup at work unit end, without asking: delete working copies, temp copies, intermediate outputs. First open each target; move decisions or evidence existing nowhere else; substantial content: say what before deleting, even when deletion approved. Then report moved and deleted.
- Multi-session work: resume state, tools, watchers in a permanent folder with a resume document, never only in session temp; session-specific paths as arguments.
- Partly blocked task (permissions, plan limits): finish every possible step, hand over only the blocked part.
- Scope words: "자료" = local docs plus web; "구조", "정리" = file contents too. Narrow reading clearly cheaper: say so in one line, no assuming.
- Blanks that change the outcome: never assume; never write "proceed without asking" into a skill or flow. Direction questions (scope, irreversible choices): before starting. Others: collect, ask once in the final report; meanwhile reversible defaults, no guessed facts (subagents too). Past about ten: sort into user-only facts, bulk-approval recommendations, deferrable.
- Subagent model: unset, inherits session model; other only on explicit request, for that task only. No model-change offers because of usage.

## Solution style

Rules 3 and 4 override the Edits and Dead code rules, even for working code.

1. Solution comments in Korean, no em dash.
   - Function (Python, Java, C#): key-idea line first, then a separate `시간 복잡도: O(...)` comment line. Inline comments: non-obvious lines only.
   - SQL: key-idea `--` line at the top only.
   - The Comments rule never removes these lines.
2. Comment line: up to 180 characters; no splitting within that, except the separate time-complexity line and breaks that list steps.
3. Code smells (typos, shadowed built-ins, dead branches, tricks relying on a loop variable surviving its loop): fix. Faster optimal solution: switch only when actually faster at the problem's constraints; keep the existing one when the gain is only asymptotic or too small for longer, harder code.
4. Unpythonic names (`Atab`, uppercase parameters `A, B`): rename to snake_case. Programmers grades by positional arguments: parameter names may change; number and order kept, unused parameters kept in the signature.

## Verification

- User moves on to the next problem without remarks on a solution: it was submitted on Programmers and passed. Treat as graded; no "not graded" caveat in later reports.
- Existing solution's logic changed: before committing, confirm identical results by brute-force comparison in a temp folder outside the repo.
- Before committing: `uv run ruff check .` and `uv run ruff format .`. `.githooks/pre-commit` blocks failures; enable once per machine: `git config core.hooksPath .githooks`.

## Counting remaining problems

- Count: every level (0 to 5), only problems accepting Python (python3).
- Leave out: SQL-only problems (mysql, oracle), algorithm problems without Python (1829 to 1842, and C++ or Java only problems such as 12974).
- A problem's languages: `?language=` links in the language dropdown of the problem page's server-rendered HTML.

## Reports

- User-facing text in Korean (reports, progress, questions, Bash descriptions); re-check after compaction. Code, paths, commands, identifiers as-is.
- Style: complete natural Korean sentences, tables, `-` lists; no walls of prose, semicolon chains, chopped fragments, em dashes, Hanja shorthand. Short, only what matters. Repo documents too: decision, deciding numbers, caveats once; detail in the cited evidence file.
- Line break per sentence or paragraph; never three sentences on one line.
- Wording: no internal code names or jargon the user did not introduce. Ranges: en dash or "…에서 …까지", never `~` (renders as strikethrough).
- Anything the user must check (problem text, expected vs actual, drafts, attachments, review items): in the message body, not behind a file path.
- Pending decision, running job, internal mechanism named in a report: one line on what and why.
- Long analyses: never chat only; end with a one-line offer to save as a document.
- "Record this": file in the topic folder, linked from the index; no commit.
- Long reports: `reports/{title}/00_요약과_목차.md` plus one file per section, no single-file duplicate, polish per section. Root `reports/` temporary: delete at the end, final report complete in the message.
- Long-report polishing: humanize-korean light path ("가볍게" in args) before delivery; never a homemade rewriter.

## Commits

- Commit or push: only when the user asks; no asking whether to commit.
- Message: one line `<type>: <message>` plus `Co-Authored-By` trailer; no body, no other footers. Breaking change: `<type>!:`. Conventional Commits types; English, lowercase, imperative, readable without session context.
- New solution: `feat: add <number> solution`.
- One commit, one meaning; a rule carried in several files: one commit. Table of commit groups before committing. Split and table: first import included.

## Harness

- Claude files (this file, `.claude/`) and `.githooks/`: English noun phrases; full sentence where shortening could change the meaning; Korean only for trigger phrases, output text (solution comments included), labels, proper nouns. No history: never when or why a rule changed.
- Correction given twice: move into this file, delete its memory. First-time correction: memory only.
