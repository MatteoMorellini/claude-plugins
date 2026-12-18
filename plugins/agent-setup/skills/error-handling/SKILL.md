---
name: error-handling
description: Rules for exceptions, fallbacks and logging. Use this skill whenever writing or changing a try/except block, raising or defining an exception, adding a fallback or default value on failure, or adding a log call or print statement — including when fixing a bug that involves an error path.
---

# Error Handling and Logging

Errors that are swallowed or logged badly are the hardest bugs to find. Catch-all handlers that
return defaults are also the most common way AI-written code hides failures.

**Repository conventions win.** In a codebase with its own documented conventions (its
`AGENTS.md`, `CONTRIBUTING.md`, linter or type-checker configuration), follow those where
they differ from these rules.

## Custom exception hierarchy

Domain exceptions live in the central `exceptions` module and inherit from an appropriate base:

```python
class AppInternalError(Exception):
    """Base for internal application errors."""

class LLMGenerationError(AppInternalError):
    """LLM generation failed."""

class ServiceCrashError(AppInternalError):
    """An external service crashed unexpectedly."""
```

Before defining a new exception, check whether an existing one already fits.

## Never swallow exceptions silently

Catch the most specific exception possible. Log before re-raising or returning a fallback, and
chain the original with `from e`:

```python
# GOOD
except KernelStartError as e:
    log.exception("Failed to provision kernel %s", kernel_id)
    raise KernelResourceError(kernel_id) from e

# BAD — swallows the error and returns a default
except Exception:
    return None
```

`except Exception` belongs only at system boundaries — request handlers, task runners, agent loops —
and always logs with `log.exception`. Every new fallback value needs a reason that can be stated:
a fallback that hides a real failure turns a crash into silent wrong behaviour.

## Logging, not print

Use the module's logger, always named `log`, with pattern strings rather than f-strings. The
message is then only built if it is emitted, and log tools can group entries by pattern:

```python
import logging

log = logging.getLogger(__name__)

log.info("Loaded %d conversations", count)
log.exception("Failed to load conversation %s", conversation_id)  # inside an except block
```

```python
# BAD
print(">>>>" + something)
log.error(f"Failed to load {conversation_id}")
```

`print` is only for temporary debugging that never ships.

## Guard clauses keep error paths visible

Exit on failure at the top; the main logic flows unindented at the bottom:

```python
# GOOD
def process_order(order: TOrder | None) -> Result:
    if order is None:
        return Error("no order")
    if order.status != "valid":
        return Error("invalid")
    if not order.items:
        return Error("no items")
    return handle(order)

# BAD — pyramid of doom
def process_order(order: TOrder | None) -> Result:
    if order is not None:
        if order.status == "valid":
            if order.items:
                return handle(order)
            else:
                return Error("no items")
        else:
            return Error("invalid")
    else:
        return Error("no order")
```

<!-- Derived from docs/STYLE_GUIDE.md §8, §9.9, §9.10. Change both together. -->
