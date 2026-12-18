---
name: module-structure
description: Rules for where code lives, how files and symbols are named, and how modules import each other. Use this skill whenever creating, moving, renaming or splitting a file or package, choosing a name for a class, module or function, adding an import between internal modules, or deferring a heavy import — even for a small new file.
---

# Module Structure, Naming and Imports

Placement, names and import direction are part of the architecture: they decide whether a feature
can be understood by opening one directory, and whether layers stay independent.

**Repository conventions win.** In a codebase with its own documented conventions (its
`AGENTS.md`, `CONTRIBUTING.md`, linter or type-checker configuration), follow those where
they differ from these rules.

## Private modules use an underscore prefix

Files that are implementation details are prefixed with `_`:

```
actions/
├── __init__.py          # public exports
├── _base.py             # BaseAction class (private)
├── _agents.py           # CodeAgent implementation (private)
├── _tools.py            # BaseTool implementation (private)
├── _config.py           # configuration for this module (private)
```

The `__init__.py` re-exports what callers need (see the typing-architecture skill). External code
imports from the package, never from `_base.py` directly.

## Placement follows the dependency fan-out

The deciding factor is **how many consumers a piece of code has**:

- **One-to-one** (the file serves one feature) → **colocate** it with that feature.
- **Many-to-one** (consumed by many unrelated features) → **extract** it to a shared location.

```
# GOOD — vertical: everything that serves notifications is in one place
notifications/
├── _service.py          # notification service class
├── _templates.py        # message templates (only used by this service)
├── _channels.py         # delivery channels (email, SMS, push)
├── _utils.py            # notification-specific utils

# GOOD — horizontal: genuinely shared by 5+ features
services/
├── email.py
├── sms.py

# BAD — 1:1 with notifications, but scattered across 3 directories
templates/notification_templates.py
configs/notification_config.py
services/notification_service.py
```

Before placing a file in a shared directory, ask: does anything *other than the feature being built*
need this? If not, colocate it.

## One concept per file, related concepts close

- `_base.py` — base classes for a sub-package
- `_types.py` — type definitions (enums, TypedDicts, NewTypes, type aliases)
- `_config.py` — configuration for the module
- `_utils.py` — small utilities specific to the module

Past ~1000 lines, check whether a file holds several separable concepts and split along those. Never
split only to reduce line count; never create a god file mixing unrelated concepts.

Large files use banner comments between sections, and `# --- XYZ Methods ---` within classes:

```python
#######################################################################################
# PRIVATE FUNCTIONS
#######################################################################################

def _private_fn(value: int) -> int:
    return value * 2

#######################################################################################
# PUBLIC INTERFACES
#######################################################################################
```

## Naming conventions

| Pattern | Meaning | Example |
|---|---|---|
| `T*` | DB entity / data model | `TConversation`, `TMessage`, `TUser` |
| `Base*` | Abstract base class | `BaseExecutionBroker`, `BaseExecutor` |
| `*Factory` | Factory class | `ProviderFactory`, `StripeProviderFactory` |
| `UPPER_SNAKE` | Constants, enum classes | `TASK_STATUS`, `MAX_RETRIES` |
| `_filename.py` | Private module (not re-exported) | `_base.py`, `_utils.py`, `_types.py` |
| `_function` | Private helper function | `_validate_input()`, `_parse_response()` |

`UPPER_SNAKE` enum classes are a deliberate house convention; ruff's `N801` is ignored in config, so
no `# noqa` is needed on individual classes.

## Never import upward

Lower-level modules never import from higher-level ones. With the layering
`api → orchestrator → engine → core`, `core` never imports from `engine`, and `engine` never imports
from `api`. When a lower layer needs something from a higher one, **push the abstraction down**: define
a base class or Protocol in the lower layer and implement it in the higher one. Import-linter enforces
the layering; fix violations structurally, never by moving imports into functions to hide them.

## Import from packages, not private modules

```python
# GOOD
from engine.exec import ExecutionConfig

# BAD
from engine.exec._base import ExecutionConfig
```

If a needed symbol isn't exported, add it to the package's `__init__.py` and `__all__`.

## Lazy imports only for heavy or optional dependencies

On Python 3.15+, use explicit lazy imports at the top of the file, so the dependency stays visible:

```python
lazy import composio
lazy from composio_langchain import LangchainProvider
```

On earlier versions, import inside the function that needs it:

```python
def forward(self, query: str) -> ToolResult:
    from composio import Composio  # heavy, only needed here
    from composio_langchain import LangchainProvider
    ...
```

Otherwise, imports go at the top of the file, and each package is imported once per file.

<!-- Derived from docs/STYLE_GUIDE.md §2, §3, §7, §9.2, §9.4. Change both together. -->
