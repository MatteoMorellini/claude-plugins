---
name: git-commits
description: Rules for git commits, commit messages, branches and pull requests — atomic commits, Conventional Commits format, subject and body rules, trailers, what not to commit, and history hygiene. Use this skill whenever committing, writing or rewording a commit message, splitting changes into commits, staging files, naming a branch, writing a pull-request title or description, or squashing commits — even when the request is just "commit this".
---

# Git Commits

History is documentation: `git log` and `git blame` are how future readers find out why the code is
the way it is. A commit that does one thing and explains why is a permanent answer; "fix stuff" is
a permanent dead end.

**Repository conventions win.** Before committing, check the repository's `AGENTS.md`,
`CONTRIBUTING.md`, commit-lint config and recent `git log` for its own convention, and follow it
where it differs from these defaults.

## When to commit and push

- **Commit only when the task asks for it.** Otherwise, leave changes in the working tree and say
  they are ready to commit.
- **Never push unless the task explicitly includes it.** Committing is local and reversible;
  pushing publishes.

## Atomic commits

- **One logical change per commit.** If the message needs "and", it is probably two commits.

  ```text
  # GOOD — three commits
  refactor(parser): extract token reader into its own class
  fix(parser): handle empty input without raising
  test(parser): cover empty and whitespace-only input

  # BAD — one commit hides a refactor, a fix and new tests behind one vague line
  update parser
  ```

- **Refactoring and behaviour changes go in separate commits**: refactor first, then change
  behaviour.
- **Each commit passes the repository's checks** — no new errors under its standard (a legacy
  baseline counts) — so `git bisect` stays usable. Tests for a change go in the same commit as the
  change.
- **Stage deliberately**: stage files by name and review `git diff --staged` before every commit.
  Never `git add .` or `git commit -a` without reviewing what they include. When one file holds two
  changes, make the edits in sequence and commit between them (`git add -p` is interactive and not
  available to agents).

## Message format (Conventional Commits)

```text
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

| Type | Use for |
|---|---|
| `feat` | A new feature |
| `fix` | A bug fix |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `perf` | Performance improvement |
| `test` | Adding or correcting tests |
| `docs` | Documentation only |
| `build` | Build system or dependencies |
| `ci` | CI configuration |
| `style` | Formatting only, no code change |
| `chore` | Maintenance that fits nothing else |

- **Scope**: optional noun for the affected area — `feat(auth): …`.
- **Breaking change**: `!` before the colon (`feat(api)!: …`) and/or a `BREAKING CHANGE:` footer
  saying what breaks and how to migrate.

## Subject line

The subject completes the sentence **"If applied, this commit will …"**:

| Rule | GOOD | BAD |
|---|---|---|
| Imperative mood | `fix(auth): reject expired tokens` | `fix(auth): rejected expired tokens` |
| Specific | `fix(export): escape commas in CSV fields` | `fix: bug fix` |
| Aim for ≤ 50 characters, never over 72 | `feat(search): add fuzzy matching` | `feat(search): add fuzzy matching using Levenshtein distance with a configurable threshold` |
| No trailing period | `docs: explain baseline update` | `docs: explain baseline update.` |
| Description starts lowercase, except proper nouns and acronyms | `feat: add retry to uploads`, `fix: handle S3 timeouts` | `feat: Add retry to uploads` |

## Body

Blank line after the subject; wrap at 72 characters. Explain **what and why**, not how — the diff
shows how: what was wrong before, why this change fixes it, why this approach over alternatives,
and any side effects or follow-ups.

```text
# GOOD
fix(upload): retry on transient S3 errors

Uploads of large result files failed about once a day with a 503 from
S3, losing the whole run's output. S3 documents 503 as retryable.

Retry up to 3 times with exponential backoff (1 s, 2 s, 4 s). Other
4xx/5xx errors still fail immediately, since retrying them can't help.

Refs: #142

# BAD — the subject says nothing, and the body describes how instead of why
fix upload

added a for loop around the upload call and a sleep
```

Small, self-explanatory changes need no body. Never invent a reason or a number: when the why isn't
known from the task or the code, state only what changed.

## Footers and trailers

A footer is a token, then `: ` or ` #`, then a value; tokens use hyphens instead of spaces.

| Footer | Use |
|---|---|
| `Refs: #123` | Related issue |
| `Closes #123` / `Fixes #123` | Closes the issue on merge (GitHub, GitLab) |
| `BREAKING CHANGE: <what breaks and how to migrate>` | Breaking change |
| `Co-authored-by: Name <email>` | Credit a co-author |

Keep the AI attribution trailer the coding tool adds exactly as the tool writes it (Claude Code
writes `Co-Authored-By:`), unless the repository's policy says otherwise.

## What not to commit

- Secrets: credentials, tokens, `.env` files, private keys. If one is already staged, unstage it and
  say so; if one is already in history, report it — it must be rotated, not just deleted.
- Personal data: participant or patient data, names, emails, identifiers in data files, fixtures or
  notebook outputs.
- Generated files and caches (`__pycache__/`, `.pytest_cache/`, build output).
- Large data, model weights and binaries (use Git LFS or external storage).
- Editor and OS files (`.DS_Store`).

Check `git status` for these before committing; add missing patterns to `.gitignore`.

## Branches and pull requests

- **Branch names** say what the branch does: `feat/fuzzy-search`, `fix/csv-escaping`.
- **One purpose per pull request.** The PR title follows the subject-line rules (it becomes the
  commit subject under squash merging).
- **PR description** (placeholders in angle brackets; fill them only with facts from the task, the
  code or the tests):

  ```markdown
  ## What
  <the change, in one or two sentences>

  ## Why
  <the problem it solves, with evidence if available: an issue, a log, a measurement>

  ## How tested
  <the commands run and the checks done>

  Closes #<issue>
  ```

## History hygiene

- **Never rewrite published history** — no force-push, rebase or `--amend` on commits that others
  may have, unless the task explicitly asks for it.
- **Before sharing, fold fix-up commits** into the commits they belong to:
  `git commit --fixup <sha>`, then `GIT_SEQUENCE_EDITOR=: git rebase -i --autosquash <base>`
  (non-interactive), only on unpublished local branches.
- **Merge strategy** follows the repository's convention.

## Definition of done

A commit is done when all of these hold:

1. It holds one logical change, and the repository's checks report no new errors.
2. `git diff --staged` was reviewed, and it contains no secrets, personal data, generated files or
   large binaries.
3. The message follows the repository's convention, or these defaults: typed subject that completes
   "If applied, this commit will …", body explaining why when the change isn't self-explanatory.
4. Nothing was pushed or rewritten unless the task asked for it.

<!-- Derived from docs/GIT_GUIDE.md §1–§8. Change both together. -->
