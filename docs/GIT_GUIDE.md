# Git Guide — Commits, Messages, and Pull Requests

> **Core principle**: History is documentation. `git log` and `git blame` are how future readers —
> people and agents — find out why the code is the way it is. A commit that does one thing and
> explains why is a permanent answer to that question; "fix stuff" is a permanent dead end.
>
> **Scope**: personal default for every repository. A repository's own convention, stated in its
> `AGENTS.md`, `CONTRIBUTING.md` or commit-lint config, takes precedence.
>
> **Agents**: commit only when the task asks for it, and never push unless the task explicitly
> includes it (§8.1).
>
> **Agent version**: the `git-commits` skill holds the same rules for Claude.

---

## Table of Contents

1. [Atomic Commits](#1-atomic-commits)
2. [Message Format](#2-message-format)
3. [The Subject Line](#3-the-subject-line)
4. [The Body](#4-the-body)
5. [Footers and Trailers](#5-footers-and-trailers)
6. [What Not to Commit](#6-what-not-to-commit)
7. [Branches and Pull Requests](#7-branches-and-pull-requests)
8. [Pushing and History Hygiene](#8-pushing-and-history-hygiene)
9. [References](#9-references)

---

## 1. Atomic Commits

### 1.1 — One logical change per commit

Each commit does one thing: a feature, a fix, a refactor. If the message needs "and" to describe
it, it's probably two commits.

```text
# GOOD — three commits
refactor(parser): extract token reader into its own class
fix(parser): handle empty input without raising
test(parser): cover empty and whitespace-only input

# BAD — one commit hides a refactor, a fix and new tests behind one vague line
update parser
```

**Why**: atomic commits can be reviewed, reverted and cherry-picked independently, and
`git bisect` can pinpoint the change that introduced a bug.

### 1.2 — Separate refactoring from behaviour changes

A commit that moves code and changes behaviour at the same time is nearly impossible to review: the
real change hides in the move. Refactor first, commit, then change behaviour.

### 1.3 — Each commit works

Every commit passes the repository's checks under its own standard: in a repository with a legacy
baseline, that means no new errors, not zero errors. A broken intermediate commit breaks
`git bisect` for everyone. Tests for a change go in the same commit as the change.

### 1.4 — Stage deliberately

Stage files by name and review what is staged before committing (`git diff --staged`). Never
commit with `git add .` or `git commit -a` without looking. When one file holds two changes, stage
parts of it (`git add -p`), or — for agents, which can't use interactive commands — make the edits
in sequence and commit between them.

---

## 2. Message Format

Follow **Conventional Commits**:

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

- **Scope** is an optional noun for the affected area: `feat(auth): …`, `fix(parser): …`.
- **Breaking changes** are marked with `!` before the colon (`feat(api)!: …`) and/or a
  `BREAKING CHANGE:` footer explaining what breaks and how to migrate.
- The types map to semantic versioning: `fix` → patch, `feat` → minor, breaking change → major.
  Tools can generate changelogs and versions from history only when messages follow the format.

---

## 3. The Subject Line

The subject completes the sentence **"If applied, this commit will …"**:

| Rule | GOOD | BAD |
|---|---|---|
| Imperative mood | `fix(auth): reject expired tokens` | `fix(auth): rejected expired tokens` / `fixes …` |
| Specific | `fix(export): escape commas in CSV fields` | `fix: bug fix` |
| Short: aim for ≤ 50 characters, never over 72 | `feat(search): add fuzzy matching` | `feat(search): add fuzzy matching using Levenshtein distance with a configurable threshold` |
| No trailing period | `docs: explain baseline update` | `docs: explain baseline update.` |
| Description starts lowercase, except proper nouns and acronyms | `feat: add retry to uploads`, `fix: handle S3 timeouts` | `feat: Add retry to uploads` |

The last rule follows the Conventional Commits tooling convention (commitlint's default config);
without the type prefix, the classic convention capitalises the subject instead.

---

## 4. The Body

Separate the body from the subject with a blank line, and wrap it at 72 characters.

The body explains **what and why**, not how — the diff already shows how:

- What was wrong or missing before.
- Why this change fixes it, and why this approach over the alternatives.
- Side effects, limitations, or follow-ups.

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

Small, self-explanatory changes need no body: `docs: fix typo in README` is complete. A body states
only reasons that are known — from the issue, the task or the code. An invented rationale is worse
than none, because readers trust it.

---

## 5. Footers and Trailers

A footer is a token, then `: ` or ` #`, then a value (Conventional Commits allows both separators;
`Closes #123` uses the second). Tokens use hyphens instead of spaces.

| Footer | Use |
|---|---|
| `Refs: #123` | Related issue |
| `Closes #123` / `Fixes #123` | Closes the issue on merge (GitHub, GitLab) |
| `BREAKING CHANGE: <what breaks and how to migrate>` | Breaking change |
| `Co-authored-by: Name <email>` | Credit a co-author (pairing, AI assistance) |
| `Reviewed-by: Name <email>` | Record a reviewer |

**AI-assisted commits**: keep the attribution trailer that coding tools add exactly as the tool
writes it (Claude Code writes `Co-Authored-By:`), unless the repository's policy says otherwise. It keeps the history honest about
how code was produced — the same principle as disclosing AI use in papers.

---

## 6. What Not to Commit

- **Secrets**: credentials, tokens, `.env` files, private keys. A secret that reaches the history
  must be rotated: deleting it in a later commit doesn't remove it.
- **Personal data**: participant or patient data, names, emails and other identifiers in data
  files, fixtures or notebook outputs. Research data under GDPR or an ethics approval stays where the
  data-management plan says, not in the repository.
- **Generated files**: build output, caches (`__pycache__/`, `.pytest_cache/`), compiled files.
- **Large data and binaries**: datasets, model weights, large media. Use Git LFS or external storage
  and commit a pointer or download script.
- **Personal environment files**: editor settings, OS files (`.DS_Store`).
- **Notebook outputs** with large or sensitive results: clear them, or strip them with a pre-commit
  hook.

Keep a `.gitignore` that covers these from the first commit.

---

## 7. Branches and Pull Requests

- **Branch names** say what the branch does: `feat/fuzzy-search`, `fix/csv-escaping`.
- **Small pull requests**: one purpose per PR. Large PRs get skimmed, not reviewed.
- **PR description**:

  ```markdown
  ## What
  <the change, in one or two sentences>

  ## Why
  <the problem it solves, with evidence if available: an issue, a log, a measurement>

  ## How tested
  <the commands run and the checks done>

  Closes #<issue>
  ```

---

## 8. Pushing and History Hygiene

### 8.1 — Commit when asked, push when included

Agents commit only when the task asks for it, and push only when the task explicitly includes it.
Committing is local and reversible; pushing publishes to everyone who shares the remote.

### 8.2 — Keep shared history stable

- **Never rewrite published history** — no force-push, rebase or amend on branches others use,
  unless the team agreed to it. Rewriting shared history breaks everyone else's clones.
- **Clean up local history before sharing**: squash "wip" and "fix typo" commits into the commits
  they belong to (`git commit --fixup <sha>`, then `git rebase -i --autosquash <base>`; agents run it
  non-interactively with `GIT_SEQUENCE_EDITOR=:`).
- **Merge strategy** follows the repository's convention (merge commits, squash merge or rebase);
  with squash merging, the PR title becomes the commit subject and follows §3.

---

## 9. References

- Conventional Commits 1.0.0 — https://www.conventionalcommits.org/en/v1.0.0/
- Beams, C. *How to Write a Git Commit Message* — https://cbea.ms/git-commit/
- commitlint, `config-conventional` — https://github.com/conventional-changelog/commitlint
- Git documentation, `git-interpret-trailers` — https://git-scm.com/docs/git-interpret-trailers
- Git documentation, `git-bisect` — https://git-scm.com/docs/git-bisect
- Semantic Versioning 2.0.0 — https://semver.org/
