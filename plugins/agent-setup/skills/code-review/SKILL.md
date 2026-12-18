---
name: code-review
description: Checklist of anti-patterns, AI-specific failure modes and definition of done. Use this skill whenever reviewing a diff or pull request, whether written by a person, another agent or yourself — and before reporting any code change as complete, as a final self-review, even if nobody asked for a review.
---

# Code Review and Self-Review

AI-written code fails in recognisable ways, and most of them pass the type checker and the tests.
This checklist catches what the tools don't. Apply it to every diff before calling it done.

**Repository conventions win.** In a codebase with its own documented conventions (its
`AGENTS.md`, `CONTRIBUTING.md`, linter or type-checker configuration), follow those where
they differ from these rules.

## How to review

- Check the diff against the task or spec: every requirement implemented, every listed edge case
  tested, nothing added that wasn't asked for.
- Report only gaps that affect correctness, structure or security. Skip formatting and style —
  ruff, pyright and import-linter handle those.
- Don't request abstractions the task doesn't need. A reviewer that always finds *something* pushes
  code toward needless layers; "no issues found" is a valid result.
- For each finding, give the file, the problem, and the fix.

## Definition of done

A change is done when all of these hold:

1. The project's verification commands (listed in its AGENTS.md, where present) report no new
   errors. Violations in code the change
   didn't touch are listed in the report, not fixed.
2. The completion report includes the commands run and their output — not "all tests pass".
3. A bug fix includes a test that failed before the fix.
4. New behaviour has tests; no test was skipped, deleted or weakened to get there.
5. The solution is general — it works for all valid inputs, not only the test cases.
6. The diff contains only what the task required.
7. The change can be explained: what it does, why it is needed, what was considered and rejected.

## AI-specific failure modes

| Failure | What it looks like | Fix |
|---|---|---|
| Duplication | A new helper that copies an existing one; copy-paste instead of moving code | Reuse or extract to the existing base or helper |
| Error masking | Catch-all handlers, silent fallbacks, stubbed methods | Specific exceptions, logged; see the error-handling skill |
| Over-abstraction | Single-use classes, configuration nobody needs | Plain private function; remove unused options |
| Invented APIs | Calls to functions or parameters that don't exist | Open the source or docs and check |
| Invented dependencies | Packages that don't exist, or an attacker's look-alike | Verify; see the security-practices skill |
| Test gaming | Hard-coded values, skipped or weakened tests | General solution; restore the tests |
| Scope creep | Unrelated refactors or reformatting in the diff | Revert; report as a follow-up |
| Silent assumptions | A plausible but wrong reading of the request | State the assumption; ask |

## Anti-patterns

**Standalone function where a class hierarchy exists.** `def execute_task(config, task):` when
`ProviderFactory.make()` already defines the contract → a new `ProviderFactory` subclass. The
converse also holds: no class hierarchy for something with one implementation.

**Horizontal file splitting.** `templates/notification_templates.py`,
`configs/notification_config.py`, `services/notification_service.py` → `notifications/_service.py`,
`notifications/_templates.py`, `notifications/_channels.py`.

**Untyped dictionaries.** `def get_config() -> dict:` → `-> SessionConfig` or a `TypedDict`.

**God files / god classes.** Over ~1000 lines mixing unrelated concepts → split along the concepts.
Don't over-split either.

**Importing private modules externally.** `from engine.exec._base import ExecutionConfig` →
`from engine.exec import ExecutionConfig`.

**Missing `__all__`.** Every `__init__.py` that re-exports symbols has `__all__`, and its docstring
tree matches the directory.

**Duplicate or near-duplicate code.** A pattern copied from another file belongs in a base class or
utility.

**Upward imports.** A lower layer importing from a higher one → push the abstraction down.

**`print()` or f-strings in logging.** → `log.info("... %s", value)` with the module logger `log`.

**Deep nesting.** Pyramids of `if/else` → guard clauses, happy path last.

**Mutable default arguments.** `def f(items: list[str] = [])` → `None` and create inside, or
`field(default_factory=list)` / `Field(default_factory=list)`.

**Making checks pass instead of making code correct.** Skipped, deleted or weakened tests, blanket
ignores, hard-coded values → a general solution; a test that seems wrong is reported and fixed in
its own change.

**Unrequested scope.** Reformatting, refactoring or "improving" code the task didn't touch, or
features nobody asked for → revert and mention as a follow-up.

**Existing violations copied as patterns.** Legacy code that breaks these rules is not a template;
new code follows the rules and the conflict is reported.

<!-- Derived from docs/STYLE_GUIDE.md §9, §12, §13.3, §14, §18. Change both together. -->
