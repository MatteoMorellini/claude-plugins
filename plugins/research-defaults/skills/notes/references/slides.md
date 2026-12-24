# Slides into Notes

Read this before turning a slide deck or lecture into notes. How the notes are written, illustrated and
placed in Notion is in `SKILL.md`; this file covers only what is specific to slides.

A deck needs two inputs: the deck and the notes it builds on. If only earlier slides exist, read them
first and treat them as what the user already knows. Paths to `scripts/` start from the skill's own
directory.

## Read every slide as an image

Extracted text loses equations, diagrams and plots, which often carry the point of the slide. For
example, a plot of diverging training and validation curves extracts as "stop where? train val".

View PDF pages directly. If they can't be viewed as images and a shell is available, render them
into a temporary folder with the script in this skill's directory, which also lists the regions of
each slide that look like figures:

```bash
uv run scripts/slides.py render deck.pdf <output-dir>
```

For a PPTX, read the speaker notes too. If its slides can't be rendered, ask for a PDF export rather
than working from the text alone. Slides that build up step by step count as one, and often mark a
process worth animating. List any slide that couldn't be read; never guess its content.

## Write what the speaker said

Slides are prompts for a speaker, and the speaker is gone. The notes supply what was said between
the bullets: the mechanism, the conditions, the reason one line follows from another.

```text
# GOOD — takeaway first, then the mechanism, the equation with its symbols, and a worked case
## Learning rate
The learning rate sets how far each step of gradient descent moves. Steps that are too small make
training slow; steps that are too large overshoot the minimum and can diverge.

x_{t+1} = x_t − η f′(x_t)

Here x_t is the position at step t, f′(x_t) the gradient there, and η the learning rate.

For example, for f(x) = x², each step multiplies x by 1 − 2η. Descent therefore converges only when
0 < η < 1, and the best choice, η = 0.5, reaches the minimum in one step.

# BAD — the slide's bullets, copied: no mechanism, symbols undefined
## Learning rate
- x_{t+1} = x_t − η f′(x_t)
- η too big → diverges!
- η too small → slow
```

- **No slide references**: no `[L5, s. 3]`, no "slide 12", also in captions, callouts and open
  questions. Where a sentence has to point to the deck, as in a conflict, write "the lecture" or name
  its topic.
- **If a slide doesn't say why** and you aren't sure either, make it an open question. If a slide looks
  wrong, flag it; don't silently correct it.

## Use the deck's figures

**Cropping.** Crop to the figure, without the slide's title, logo and bullets:

```bash
uv run scripts/slides.py crop deck.pdf <output-dir>/early-stopping.png --slide 3 --box 0.40 0.15 0.95 0.90
```

The box is `x0 y0 x1 y1`, as fractions of the slide from the top left. The regions listed by
`render` are tight and can miss axis labels, so widen them, then view the crop: nothing may be cut
off, and the text must be readable at page width.

**Redrawing.** Redraw a figure when it is illegible, cluttered, or in another notation. Never redraw
measured data by eye: invented points look like results. Crop the original instead.

## Before calling it done

Besides the checks in `SKILL.md`:

1. Every slide is integrated, already covered, deliberately left out, or listed as unreadable.
2. The notes make sense without the slides.
3. The deck is listed once under `Sources`, and nowhere else.

<!-- Derived from docs/NOTES_GUIDE.md §2, §3 and §6. Change both together. -->
