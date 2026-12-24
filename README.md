# morellini-plugins

Rules for Claude, packaged as plugins so they behave the same in chat, Cowork and Claude Code.

| Plugin | Skills |
|---|---|
| `agent-setup` | typing-architecture, module-structure, error-handling, code-review, agent-tools, building-agents, security-practices |
| `research-defaults` | scientific-writing, scientific-figures, git-commits, notes-style, slides-to-notes |

## Install

- **Claude app (chat, Cowork), synced to Claude Code:** Plugins → Add → Add marketplace →
  `MatteoMorellini/claude-plugins`, then install both plugins.
- **Claude Code only:**
  ```bash
  claude plugin marketplace add MatteoMorellini/claude-plugins
  claude plugin install agent-setup@morellini-plugins
  claude plugin install research-defaults@morellini-plugins
  ```

## Use in a Python project

Copy `project-template/` into the project root. It holds what is specific to a project: `AGENTS.md`,
the hooks and deny rules in `.claude/settings.json`, the type-error baseline script and the
`pyproject` additions. Its settings enable `agent-setup` for every collaborator; Claude Code asks
each of them to install it once.

## Layout

- `plugins/<plugin>/skills/<skill>/SKILL.md`: the rules Claude loads. The only place they're edited.
  `slides-to-notes` also has `references/` (loaded when it makes a visual), `scripts/` and `assets/`.
- `docs/`: the human-readable guides. Each skill names the guide sections it derives from; change
  both together.
- `project-template/`: per-project enforcement, no skills.
