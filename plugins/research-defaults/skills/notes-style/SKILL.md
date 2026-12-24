---
name: notes-style
description: Matteo's style for study and technical notes, normally in Notion — how a concept is explained, terms defined, emphasis and callouts used, tables, figures and running examples presented, pages organised, and recall questions written. Use this skill whenever writing, extending, restyling, cleaning up or reviewing notes on a course, book, topic or tool, whatever they come from (slides, a book, a video, code, the user's own ideas) — even if the request only says "add this to my notes" or "explain this in my Notion". When the source is a slide deck, use it together with slides-to-notes. Not for papers, theses or reports (use scientific-writing), and not for literature notes on a single paper.
---

# Notes Style

The notes explain why things are the way they are, in the user's own voice, and can be reviewed
months later in a few minutes. Every choice serves one of those: the explanation, the voice, or the
review.

**Language**: that of the existing notes, otherwise English.

## Keep the voice

These habits make the notes the user's own. Use them whenever a concept allows it:

- **Explain why.** Trace a fact back to the constraint that causes it. GPUs run many simple threads
  *because* chip area spent on large caches can't be spent on arithmetic units.
- **Contrast.** Explain a thing next to its opposite or its neighbour: CPU and GPU, latency and
  throughput. State the tradeoff: what is gained and what it costs.
- **Use real numbers.** "Memory limits the A100 to 389 GFLOPS here, 2% of its peak" says more than
  "memory is the bottleneck". Show the calculation when it is short.
- **Show what breaks.** Explain a rule through the failure it prevents: "without the barrier, thread 0
  overwrites the value that thread 1 still has to read".
- **Offer one physical picture** for an abstract idea: memory as a water pipe, where latency is the
  wait for the first drop and throughput the litres per second.
- **Gloss an English term in Italian** where its everyday meaning helps to remember it: *coalescing*
  (= unione di gocce piccole in una goccia). Not for every term.

Never invent a number, an analogy that misleads, or a failure that can't happen.

## Explain one concept

Follow this order, skipping what the concept doesn't need:

1. **The point**: one or two sentences with the takeaway in plain words.
2. **Why**: the problem it solves, or the mechanism that makes it true.
3. **The precise form**: the definition, equation or code, with every symbol defined next to it.
4. **An example**: numbers, a case, or a figure.
5. **Limits**: when it fails, what it costs, what it is easily confused with.

```text
# GOOD — the point first, then the reason; cases compared in a table; a rule to act on; a question
# (SM, block and warp are defined earlier on the page; [red] marks the term being defined)
### Occupancy
[red]Occupancy[/red] is the share of an SM's warp slots in use: assigned warps / maximum warps. High
occupancy hides latency: when one warp waits for memory, another is ready to run.

It drops when another resource runs out before the warp slots are full:

| Runs out first | e.g.                                                | Occupancy             |
| Thread slots   | 2048 per SM, blocks of 768 → only 2 blocks fit      | 75%                   |
| Block slots    | 32 per SM, blocks of 32 → 1024 of 2048 threads      | 50%                   |
| Registers      | each thread uses many → fewer blocks fit            | depends on the kernel |

💡 Choose a block size that divides the SM's maximum number of threads.

▸ Why does a block of 768 threads waste a quarter of the SM?
    Only 2 blocks fit in 2048 slots (1536 threads). The other 512 are too few for a third.

# BAD — no reason, the cases are buried in fragments, bold on ordinary words, nothing to act on
### Occupancy
**Occupancy** = #assigned warps / max #warps. **High** occupancy is **useful**. Situations that **could**
affect it: block size, #blocks, #registers
```

## Terms and wording

- **Define every technical term where it first appears**, in the same sentence or the next, even when
  the source uses it as if it were known. Say what it is, with a number or an example where that
  helps. This covers abbreviations, words borrowed from another field (manifold, actuator) and
  ordinary words with a special meaning here (block, configuration, horizon).
- **Define it once, in place.** Don't add a glossary that repeats the text. If another page of the
  notes defines the term, link to it.
- **One name per concept**, the one the notes already use. Mention a synonym once, at the definition.
- **No vague words.** Replace "smooth", "violent", "efficient" or "stalls" with what happens: what
  changes, by how much, and what follows.
- **Prose for reasoning, lists for parallel items, tables for comparisons.** "Because", "so" and
  "unless" are what a list of fragments loses.
- **Known first, new last.** A sentence starts from what the reader already has.
- **Subjects do things; verbs say what.** "The penalty shrinks the weights", not "a reduction of the
  weights is obtained".
- **Shorthand**: → and *e.g.* are welcome in lists and tables. In sentences, write words: "number of
  threads", not "#threads"; "so that", not "s.t.".
- **No filler.** Cut "it is important to note", "plays a crucial role", "in essence".

```text
# GOOD — both terms defined on first use, and the effect stated
The trajectory is a list of waypoints. A waypoint is the set of joint angles the robot should have at
one given instant. The robot receives a new one at every control cycle: one round of the loop in which
the controller reads the sensors and commands the motors. If the distance between waypoints changes
abruptly, so does the speed, and the arm jerks.

# BAD — neither term is explained, and "smooth" and "violent" say nothing precise
The way there is cut into many small waypoints, one per control cycle. How they are spaced decides
whether the motion is smooth or violent.
```

Keep the shortest version that still lets the user rebuild the idea.

## Emphasis has a meaning

| Mark | Meaning | Limit |
|---|---|---|
| Red text | The term being defined, at its definition | Once per term |
| **Bold** | The one phrase to take away from a paragraph | At most one per paragraph, often none |
| *Italics* | *e.g.*, glosses, and a word used as a word | — |
| `Code` | Names of functions, variables, commands | — |
| 💡 callout | A rule to act on, or a consequence that is easy to miss | At most one per section |
| ⚠️ callout | A conflict between sources, or a common mistake | Only when there is one |

Emphasis that is everywhere guides nobody. Never mark ordinary words such as "can", "wait" or "small".
Outside Notion, where red may not exist, use bold for the defined term.

## Organise the page

- **By concept, not by source.** Chapters and lectures follow their author's order; the notes follow
  the subject. A later detail goes to the section it belongs to, never to an "Extra" section.
- **Open with an overview**: two or three sentences on what the subject is about and how its parts
  connect.
- **Headings**: H1 for the parts of the subject, H2 for a concept, H3 for its aspects. Don't skip a
  level.
- **Running example**: when several sections use the same one, show it in full the first time, code
  included. Later, show only what changes.
- **Tables are real tables**, never screenshots, so that they can be searched and edited.
- **Figures have a caption** that states the conclusion, then how to read it.
- **Close with** `Open questions`, for what isn't understood yet, and `Sources`, where each book,
  lecture or link is credited once.

The notes read as one text by one author. Don't label which explanations came from the source and
which were supplied (no `Added:`), and don't put chapter, page or slide references in the text.
Because nothing marks them, add only explanations you are sure of; put the rest under open questions.

## Make it reviewable

Rereading makes a text familiar; trying to recall it makes it stick. So each main section ends with one
to three **recall questions** in toggles, with the answer inside.

- Ask *why*, *what if* or *how much*, not "what is X?".
- The answer is in the section, and takes one to three sentences or one calculation.
- Skip the questions when a section has nothing worth remembering, such as a list of commands.

```text
# GOOD
▸ The kernel is memory bound. Does a GPU with twice the cores make it faster?
# BAD — asks for a definition to be recited
▸ What is memory bandwidth?
```

## Working on existing notes

- **Adding is covered by a request to add; changing isn't.** Before rewording, moving or removing the
  user's text, show the before and after and wait for a yes.
- **For a restyle, convert one section first** and show it. Continue once the user agrees.
- **Keep the user's own analogies, glosses, examples and questions.** Restyling changes the form, not
  the voice.
- **Report errors separately from style**: wrong facts, numbers that don't add up, misspelled code
  names. Say what is wrong and why.

## Before calling it done

Reread the notes once for each of these:

1. **Terms**: each one is defined at its first use, and only once.
2. **Emphasis**: red only on definitions, at most one bold phrase per paragraph.
3. **Voice**: each main concept says why, and has a number, a contrast, a failure or a picture.
4. **Facts**: calculations were redone, and code names checked.
5. **Structure**: overview first, no skipped heading level, no leftover "Extra", figures captioned,
   tables real.
6. **Review**: recall questions can be answered from the page.
7. **Language**: no typos, no vague words, no shorthand in sentences.

<!-- Derived from docs/NOTES_STYLE_GUIDE.md §1–§7. Change both together. -->
