---
name: building-agents
description: How to build agents and LLM workflows — code that sends tasks to a model and acts on its output, agent loops, chains of LLM calls, system prompts, subagent orchestration and agent evals. Use this skill whenever creating or changing such code, writing or editing a system prompt, adding subagents, or deciding between a fixed workflow and an agent.
---

# Building Agents

An agent is an LLM using tools in a loop. Agents are powerful but hard to test and debug, expensive
to run, and fail in non-deterministic ways — so add autonomy only where it pays for itself.

**Repository conventions win.** In a codebase with its own documented conventions (its
`AGENTS.md`, `CONTRIBUTING.md`, linter or type-checker configuration), follow those where
they differ from these rules.

## Workflow before agent

A fixed sequence of LLM calls in code is easier to test and debug than an agent. Use a workflow by
default; introduce an agent loop only when the steps can't be known in advance and a fixed path
can't do the job.

```python
# GOOD — the steps are known: a workflow
def summarize_ticket(ticket: TTicket) -> TicketSummary:
    facts = extract_facts(ticket.body)        # LLM call 1
    return write_summary(facts, ticket.meta)  # LLM call 2

# Agent loop — only when the path depends on what the model finds along the way
```

## Context is a budget

A model's recall degrades as its context grows. Keep system prompts short, expose only the tools the
task needs, and let the agent fetch information on demand instead of loading everything up front.
Long tool outputs are summarised before they return to the context.

## Agent components are class families

Each kind of component has its own base class — e.g. tools subclass `BaseTool`, execution backends
subclass `BaseExecutionBroker` — so "Find All Implementations" lists every capability an agent can
have. Tool design itself is covered by the agent-tools skill.

## Prompts are code

System prompts live in versioned files next to the agent that uses them, never as long string
literals inside logic. Prompts that take parameters have typed templates. Prompt changes are
reviewed like code changes.

```
actions/
├── _agents.py
└── prompts/
    ├── code_agent_system.md
    └── report_writer_system.md
```

## Multi-agent only for breadth

A lead agent with subagents fits tasks with many truly independent parts, at a much higher token
cost. Tasks that are sequential, share context, or depend on each other's results use a single
agent — most coding tasks fall here.

Returns diminish with each added agent: coordination overhead grows, subagents duplicate each
other's work, and a subagent running the same model gives a parallel answer, not a better one. The
lead agent's prompt sets how many subagents to spawn for each kind of task; without that limit,
agents over-delegate — spawning many subagents for simple requests and distracting each other with
updates.

| Task | Agents |
|---|---|
| Single fact, single file, sequential change | One agent, no subagents |
| Comparison of a few independent options | 2–4 subagents |
| Broad work with many truly independent parts | More, each with a clear, non-overlapping responsibility |

## Evals from the start

Every agent ships with a small set of representative tasks and automated grading, re-run on every
prompt, tool or model change. Grade the outcome (the final state), not only the path taken — don't
over-specify the steps the agent must follow. Run each task more than once before trusting a change
in score: agents are non-deterministic.

## Safety

An agent that can read untrusted content, access private data and send data out can be turned
against its user. Check the security-practices skill before giving an agent new tools or data.

<!-- Derived from docs/STYLE_GUIDE.md §16 and §13.4. Change both together. -->
