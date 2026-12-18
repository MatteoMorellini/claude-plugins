---
name: typing-architecture
description: Rules for class families, abstract base classes, factories, T* data models, TypedDict/NewType/Literal/enum types and package public APIs. Use this skill whenever creating a new class, base class, factory, registry, data model, type definition or package __init__.py, changing a public API or a class's contract, or adding a concept that might have several implementations — even if the task doesn't mention typing.
---

# Typing as Architecture

The type system is the architecture. Class hierarchies, type annotations and module boundaries make
the codebase navigable through "Go to Definition → Find All Implementations" — by people and by
agents using a language server. If that chain breaks anywhere, the structure is wrong.

**Repository conventions win.** In a codebase with its own documented conventions (its
`AGENTS.md`, `CONTRIBUTING.md`, linter or type-checker configuration), follow those where
they differ from these rules.

Class names in the examples (`DatabaseClient`, `ProviderConfig`, `BaseExecutor`, ...) illustrate the
patterns. Use the codebase's real classes; never import a name from an example without checking that it
exists.

## Structure first, when a family exists

When a concept has several implementations — or clearly will — model it as a class inheriting from
an abstract base class, even if each implementation is a single `@staticmethod`. This makes every
implementation discoverable via "Find All Implementations", shows that they share a contract, and
lets the type checker catch every call site when the contract changes.

A one-off helper with no family stays a plain function, private (`_helper`) to the module that uses
it. Wrapping a single function in a class adds a layer without adding a map. Classes are never used
as namespaces for unrelated helpers.

Before creating a new family, search for an existing base class that already fits.

## Everything is fully typed

Every function written or modified has complete type annotations — parameters and return types.
Unchanged legacy code isn't annotated in passing.

```python
# GOOD
def fetch_conversations(db: DatabaseClient, user_id: str, limit: int = 32) -> list[TConversation]: ...

# BAD
def fetch_conversations(db, user_id, limit=32): ...
```

No `Any` unless genuinely unavoidable (e.g., an untyped library). When `Any` is necessary, write it
explicitly with a comment explaining why. Silence a diagnostic only with a rule-scoped ignore — a
bare `# type: ignore` hides every other error on the line:

```python
# GOOD
result = legacy_client.fetch(key)  # pyright: ignore[reportUnknownMemberType]  # untyped SDK

# BAD
result = legacy_client.fetch(key)  # type: ignore
```

Code targets pyright in strict mode. Never disable `reportIncompatibleMethodOverride`: it is the
check that a subclass actually matches its abstract base class. If an override legitimately
differs, change the base contract instead.

Every public module, class and function written or modified has a Google-style docstring:

```python
"""Task execution environment."""

class DockerCodeExecutor(BaseExecutor):
    """Execute code in Docker containers via a Jupyter kernel.

    Args:
        kernel_manager: Kernel manager to use.
        additional_imports: Additional imports to install.
        log: Logger instance.
    """
```

## `NewType` prevents semantic mixing

When multiple values share a primitive type but mean different things, make them distinct:

```python
from typing import NewType

OrderId = NewType("OrderId", str)       # public-facing order reference
InvoiceId = NewType("InvoiceId", str)   # internal billing identifier
CustomerId = NewType("CustomerId", str) # user account identifier
```

The type checker then catches an `OrderId` passed where a `CustomerId` is expected.

## `TypedDict` for structured dictionaries

When a dictionary has a known schema, define a `TypedDict`. Never pass `dict[str, Any]` when the
shape is known.

```python
from typing import NotRequired, TypedDict

class GeoLocation(TypedDict):
    lat: float
    lng: float

class ShippingInfo(TypedDict):
    address: str
    location: NotRequired[GeoLocation]
    tracking_id: str | None
```

## `Literal` and enums for fixed value sets

```python
from dataclasses import dataclass, field
from enum import IntEnum, StrEnum, auto
from typing import Literal

type Device = Literal["mobile", "desktop"]

@dataclass
class SessionConfig:
    device: Device = field(default="mobile")

# IntEnum — when ordering/comparison is needed
class TASK_STATUS(IntEnum):
    WAITING = 0
    RUNNING = 1
    DONE = 2

# StrEnum — when values should be auto-generated lowercase strings
class TASK_TYPE(StrEnum):
    DISCOVERY = auto()
    AUTOMATION = auto()
```

Use the `type` statement for aliases. Keep `TypeAlias` only for an alias that must also work at
runtime (in `isinstance`, or as a base class). Enum classes use `UPPER_SNAKE` by house convention.

## Modern typing syntax

| Use | Instead of |
|---|---|
| `list[int]`, `dict[str, int]`, `type[Base]` | `List`, `Dict`, `Type` from `typing` |
| `X \| None` | `Optional[X]`, `Union[...]` |
| `Sequence`, `Mapping`, `Callable` from `collections.abc` | the same names from `typing` |
| `def first[T](xs: Sequence[T]) -> T:` | `T = TypeVar("T")` at module level |
| `-> TConversation \| None` | `-> "TConversation \| None"` (Python 3.14+; on 3.12–3.13 add `from __future__ import annotations`) |

## Abstract base classes define contracts

Use base classes to define the contract of a family, even if the base class is nearly empty:

```python
from abc import ABC, abstractmethod
from typing import TypedDict

type JsonValue = str | int | float | bool | None | list[JsonValue] | dict[str, JsonValue]

class ExecResult(TypedDict):
    stdout: str
    stderr: str
    ok: bool

class BaseExecutionBroker(ABC):
    """Base for code execution brokers."""

    @abstractmethod
    def exec(
        self,
        code: str | None,
        action: str | None = None,
        payload: dict[str, JsonValue] | None = None,
    ) -> ExecResult:
        """Run code or a named action and return its result."""

    @abstractmethod
    def close(self) -> None:
        """Release the broker's resources."""

class JupyterExecutionBroker(BaseExecutionBroker):
    """Broker that executes code via a Jupyter kernel."""
    ...

class RemoteExecutionBroker(BaseExecutionBroker):
    """Broker that executes code on a remote sandbox."""
    ...
```

"Find All Implementations" on `BaseExecutionBroker` now lists every execution backend.

Use `Protocol` only when inheritance can't be enforced — a callback shape, or a third-party object.
For internal code, prefer ABCs: they're discoverable.

## Factories for pluggable creation

When the implementation is chosen at runtime, use factory classes and a typed registry:

```python
from abc import ABC, abstractmethod

class ProviderFactory(ABC):
    """Factory class to create provider integrations."""

    @staticmethod
    @abstractmethod
    def make(provider_id: str, config: ProviderConfig) -> ProviderClient:
        """Create a client for this provider."""

class StripeProviderFactory(ProviderFactory):
    """Creates Stripe clients."""

    @staticmethod
    def make(provider_id: str, config: ProviderConfig) -> ProviderClient:
        ...

PROVIDERS: dict[str, type[ProviderFactory]] = {
    "stripe": StripeProviderFactory,
    "paypal": PayPalProviderFactory,
    "manual": ManualProviderFactory,
}
```

A new integration is a new factory subclass registered in the dictionary — never a standalone
`def execute_task(config, task):` function.

## Entity operations are static methods on the model

Keep all operations on an entity under its `T*` class:

```python
from typing import TypedDict, Unpack

from pydantic import BaseModel

class TConversationUpdate(TypedDict, total=False):
    title: str
    archived: bool

class TConversation(BaseModel):
    """A conversation in a workspace."""

    @staticmethod
    def create(db: DatabaseClient, workspace_id: str, title: str, t: int) -> TConversation: ...

    @staticmethod
    def get(db: DatabaseClient, workspace_id: str, t: int) -> TConversation | None: ...

    @staticmethod
    def update(db: DatabaseClient, workspace_id: str, t: int, **fields: Unpack[TConversationUpdate]) -> bool: ...

    @staticmethod
    def delete(db: DatabaseClient, workspace_id: str, t: int) -> TConversation | None: ...

    @staticmethod
    def fetch(db: DatabaseClient, workspace_id: str, limit: int, t: int) -> list[TConversation]: ...
```

`Unpack[TConversationUpdate]` turns a misspelled field name into a type error. Entity operations
are never scattered as standalone functions in utility files.

## `__init__.py` defines the public surface

Every package's `__init__.py`:
1. Imports and re-exports the public symbols.
2. Defines `__all__` listing every exported name.
3. Has a docstring with a summary, a tree of the directory, and a 1–2 sentence explanation of each
   file or subdirectory.

```python
"""Actions — Task and tool execution framework.

Directory structure:
├── _base.py           # BaseAction class: logging, approval, action tracking
├── _agents.py         # CodeAgent: code-executing agent with report generation
├── _tools.py          # BaseTool: base class for all tools with execution wrapping
├── _config.py         # Configuration templates for code and tool-calling agents
├── builtin_tools/     # Built-in tools available to all agents (final_answer, llm, etc.)
├── tools/             # Standalone tools (search, web scrape, external APIs)
└── providers/         # Provider factories that create integration-specific configurations
"""

from ._agents import CodeAgent
from ._base import BaseAction
from ._tools import BaseTool

__all__ = ["BaseAction", "BaseTool", "CodeAgent"]
```

Update the tree in the same change that adds, removes or renames a file: an outdated tree misleads
more than a missing one.

<!-- Derived from docs/STYLE_GUIDE.md §1.2, §4, §5, §6. Change both together. -->
