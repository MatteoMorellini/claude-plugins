# Making Visuals for Notes

Read this before making an animation, an interactive figure or a new plot. Whether a concept needs
one at all is decided by the table in `SKILL.md`.

## Design it before coding

Write three lines first. If the second or third is hard to write, the concept needs text or a static
figure instead:

```text
Question:  From which learning rate does gradient descent stop converging?
Control:   η, from 0.05 to 1.10
Discovery: below 1 it converges; at 1 it oscillates; above 1 it diverges
```

- **One question per figure.** Two questions make two figures, or one figure and a sentence.
- **Compute from the equation in the notes**, with the same symbols. A figure that only imitates the
  behaviour teaches the wrong thing exactly where the reader experiments.
- **Say what is simplified.** If the figure uses a toy case (one dimension, no noise), the caption
  names it.

## Static plots

Draw them in code from the equation, following the `scientific-figures` skill when it is available,
with sizes for the screen: about 1400 px wide, with text that is readable at page width. Never plot
invented measurements. A curve that only shows a typical shape is labelled "schematic".

## Animations

- **Steps before play.** Give Back and Step buttons, with Play as an extra. Readers need to stop on
  the frame that confuses them.
- **Start paused**, on a frame that already means something.
- **Leave a trace** of earlier steps, so the change is visible without remembering the last frame.
- **One change per step**, described in a line of text below the figure.

Where HTML can't be shown (a plain Markdown file, a PDF export), use a row of three to five key
frames. Prefer it to a GIF, which can't be paused.

## Interactive figures

- **Ask for a prediction first**: one line above the figure with a question the reader can answer
  before touching anything. It turns dragging a slider into testing an idea.
- **One control, at most three.** Label each with its symbol from the notes and its current value.
- **The range includes the case where the behaviour changes**, and the default isn't that case, so
  the reader finds it.
- **Say what is happening in words**, updated with the control: "each jump is smaller: it converges".

## Build from the template

Start from [../assets/interactive.html](../assets/interactive.html), a working example (gradient
descent on x², with a slider and steps). Keep its shell and replace the parts marked `REPLACE`. If
nothing happens in steps, remove the step buttons and their code; if there is no parameter, remove
the slider.

- **One self-contained file, under 200 KB.** Note apps show HTML in a sandbox and may block outside
  requests, so use no external scripts, fonts or images. Inline SVG or canvas and plain JavaScript
  are enough.
- **No storage, no forms, no network requests.** The file holds nothing except the figure.
- **Readable everywhere**: it fits from 320 px wide to full page width, in light and dark mode,
  and works with the keyboard.
- **Colour** as in the `scientific-figures` skill: Okabe–Ito, never the only encoding.
- **Same language as the notes**, including buttons and `lang`.

## Check before placing it

1. **Run it** in a browser and look at it, at full width and at phone width. If there is no browser,
   say in the report that it wasn't viewed.
2. **Test it against known cases**: a value worked out by hand, both ends of every control, and the
   point where the behaviour changes. For the template: η = 0.10 gives x = 1.280 after two steps.
3. **Press every button**, including Step at the last step and Play twice.
4. **Read the caption without the figure.** The conclusion must still be there.

If a check fails and can't be fixed, use a static figure. A wrong interactive is worse than none.

<!-- Derived from docs/NOTES_GUIDE.md §5. Change both together. -->
