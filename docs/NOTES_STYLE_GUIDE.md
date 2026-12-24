# Notes Style Guide — Notes that Explain and Can Be Reviewed

> **Core principle**: Notes have two readers. One is trying to understand the subject, the other
> understood it months ago and needs it back in five minutes. The explanation serves the first, the
> presentation serves the second.
>
> **Scope**: study and technical notes, whatever their source. Turning slides into notes also follows
> `NOTES_GUIDE.md`; papers and theses follow `WRITING_GUIDE.md`.
>
> **Agent version**: the `notes-style` skill holds the same rules for Claude.

---

## 1. Where the style comes from

The style starts from the user's own notes on GPU programming, robotics and fuzzy control, and upgrades
them. Their strength is the explaining; their weakness is the presentation.

| Habit in the old notes | Verdict |
|---|---|
| Explaining why, contrasting, real numbers, failure cases, analogies, Italian glosses | Kept (§2) |
| Bold and red on many words, ordinary ones included | One meaning per mark (§4) |
| Terms used before they are explained, or defined again in a glossary | Defined once, at first use (§3) |
| Sections that follow the book's chapters, plus an "Extra" at the end | Organised by concept (§5) |
| Tables as screenshots, figures without captions | Real tables, captions with a conclusion (§5) |
| No way to review except rereading | Recall questions (§6) |
| Typos and shorthand left from the first draft | A final pass (§7) |

## 2. The voice

Textbook definitions can be looked up. What makes notes worth keeping is what a textbook doesn't say in
one place: the reason, the comparison, the number that gives a sense of scale, the way it goes wrong.
These habits stay even when an agent writes the notes. Without them the text is correct but generic,
and it no longer feels like the user's.

Italian glosses help when the everyday meaning of an English term carries the idea, as in *coalescing*,
drops that merge into one. On every term they would be noise.

## 3. Terms and wording

An undefined term stops the reader who needs the notes most. Defining it at its first use costs one
sentence; a separate glossary costs a jump, and it drifts away from the text because the same idea is
maintained twice.

Vague words are the same problem in disguise. "The motion is violent" sounds like an explanation, but
the reader can't tell what happens. "The speed jumps, so the arm jerks" can be checked.

The sentence rules of `WRITING_GUIDE.md` (§3, §4, §8) apply here too.

## 4. Emphasis

A mark helps only if it means something. Red says "this is defined here", bold says "take this away",
and a callout says "act on this". When a page also bolds "can" and "wait", the eye has nowhere to go
first.

There is also little to gain from marking more. Dunlosky et al. (2013) reviewed ten study techniques
and rated highlighting as low utility.

## 5. Structure

A book's chapters are ordered for a first reading. Notes are used by looking something up, so they
follow the subject. An "Extra" section is where content goes when the structure has no place for it: the
fix is to find the place.

Notes read as one text by one author. Marking which sentences came from the source and which were
supplied interrupts the reading, so the source is credited once, at the end. The cost is that a wrong
explanation can't be told apart from what the source said. That is why only certain explanations go in, and
doubtful ones become open questions.

Screenshots of tables can't be searched, edited or corrected. A figure without a caption leaves the
reader to work out its point again at every visit.

## 6. Recall questions

Rereading makes a text familiar, which is easily mistaken for knowing it. In Roediger & Karpicke
(2006), students who restudied a passage recalled more after five minutes, but those who had been
tested on it remembered substantially more after two days and after a week. Dunlosky et al. (2013)
rate practice testing as high utility, and rereading as low.

So the main sections end with a few questions, with the answer hidden in a toggle. They ask why, what if
or how much, because a definition can be recited without being understood.

## 7. Working on existing notes

Old notes are upgraded one section at a time, after seeing the before and after. The form changes; the
analogies, examples and questions stay. Errors are reported apart from style, since they need a decision
and not a preference.

The last step is a pass over the finished text: terms, emphasis, voice, facts, structure, questions,
typos.

---

## 8. References

- Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J. & Willingham, D. T. (2013). *Improving
  Students' Learning With Effective Learning Techniques*. Psychological Science in the Public Interest
  14(1) — https://doi.org/10.1177/1529100612453266
- Roediger, H. L. & Karpicke, J. D. (2006). *Test-Enhanced Learning: Taking Memory Tests Improves
  Long-Term Retention*. Psychological Science 17(3) — https://doi.org/10.1111/j.1467-9280.2006.01693.x
