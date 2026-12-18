---
name: agent-tools
description: How to design tools that an LLM calls — functions exposed to a model through tool or function calling, BaseTool subclasses, or MCP servers. Use this skill whenever creating or changing such a tool, its parameters, return format, error messages or description/docstring, or when deciding how to split functionality into tools.
---

# Tools That Agents Call

A model never sees a tool's code. It sees only the tool's name, its description and its parameter
schema, and decides from those alone whether and how to call it. So a tool is an API whose user
can't ask questions: overlapping tools get confused, huge outputs swamp the context, and vague errors
can't be acted on. Design tools for that user.

**Repository conventions win.** In a codebase with its own documented conventions (its
`AGENTS.md`, `CONTRIBUTING.md`, linter or type-checker configuration), follow those where
they differ from these rules.

## Few tools, distinct purposes

Each tool does one clearly distinct job. When two tools could plausibly fit the same request, merge
or rename them. Namespace related tools by service:

```
github_search_issues
github_create_issue
jira_search_issues
```

## Typed inputs and outputs

Tool parameters and results are `TypedDict`s or Pydantic models, so the same types document the tool
for people, the type checker and the model — a `Literal` tells the model exactly which values are
valid. Tools subclass the codebase's tool base class (e.g. `BaseTool`), so "Find All Implementations"
lists every capability.

```python
from typing import Literal, NotRequired, TypedDict

class SearchIssuesInput(TypedDict):
    query: str
    state: Literal["open", "closed", "all"]
    limit: NotRequired[int]

class GithubSearchIssuesTool(BaseTool):
    """Search GitHub issues in the configured repository.

    Use when the request concerns existing bugs, feature requests, or discussions.
    Returns at most `limit` issues (default 10) with number, title, state, and URL.
    """

    name = "github_search_issues"

    def run(self, params: SearchIssuesInput) -> list[IssueSummary]:
        ...
```

(Illustrative — follow the actual base class's interface.)

## Compact, meaningful responses

Return what the model needs to decide its next step, not raw API dumps: readable identifiers and
names over opaque IDs, only the relevant fields. Paginate or summarise large results, and offer a
parameter to request more detail.

## Errors that explain the fix

The model can only recover from an error that says what to change:

```python
# GOOD
raise ToolInputError("Invalid date '15/01/2026': use YYYY-MM-DD, e.g. 2026-01-15")

# BAD
raise ToolInputError("Invalid input")
```

## Descriptions written as prompts

The docstring is the model's only documentation. State what the tool does, when to use it, when not
to, what each parameter means, and what it returns. Write it as carefully as instructions for a new
colleague with no context.

## Safety

A tool that reads untrusted content (web pages, emails, issues) or that can send data out changes
the agent's risk profile; check the security-practices skill before adding one.

<!-- Derived from docs/STYLE_GUIDE.md §15. Change both together. -->
