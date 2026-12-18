# Figures Guide — Scientific Figures for Papers and Theses

> **Core principle**: A scientific figure is an argument, not decoration. Each figure exists to make
> one point, and every design choice — chart type, colour, size, labels — either makes that point
> easier to see or gets in its way. In science, the message beats beauty.
>
> **Scope**: figures for papers, theses, preprints and reports, and the code that produces them.
> Dashboards and interactive charts follow general data-visualisation guidance; for publication
> figures, the sizes, fonts and palette here take precedence.
>
> **Agent version**: the `scientific-figures` skill holds the same rules for Claude.

---

## Table of Contents

1. [Message First](#1-message-first)
2. [Choosing the Chart](#2-choosing-the-chart)
3. [Size, Fonts, and Formats](#3-size-fonts-and-formats)
4. [Colour](#4-colour)
5. [Honesty](#5-honesty)
6. [Removing Clutter](#6-removing-clutter)
7. [Captions](#7-captions)
8. [Multi-Panel Figures and Consistency](#8-multi-panel-figures-and-consistency)
9. [Producing Figures in Code](#9-producing-figures-in-code)
10. [Review Checklist](#10-review-checklist)
11. [References](#11-references)

---

## 1. Message First

### 1.1 — Know the audience and the medium

Decide who will see the figure and where: a thesis page, a printed journal column, a projected
slide and a poster need different sizes, densities and font sizes. A figure designed for one medium
rarely works in another; make separate versions. When the medium isn't stated, the default is a
thesis page.

### 1.2 — One message per figure

Write the figure's message as one sentence before designing it: "Treatment doubles the recovery
rate." That sentence becomes the caption's title and decides what goes in the figure. Anything that
doesn't support it is removed or moved to a supplementary figure.

### 1.3 — Message trumps beauty

When clarity and aesthetics conflict, clarity wins. A plain figure that makes its point beats an
elegant one that doesn't.

---

## 2. Choosing the Chart

Choose the chart from the question the figure answers:

| Question | Chart | Avoid |
|---|---|---|
| How do groups compare? (small n) | All data points with mean and CI (strip/dot plot) | Bar of means with error bars ("dynamite plot") |
| How are values distributed? | Histogram, density, box or violin plot with points overlaid | Bar of means |
| How does a quantity change over time? | Line plot | Bars for continuous time |
| How are two variables related? | Scatter plot, with fit and uncertainty band if modelled | Line connecting unordered points |
| How do parts make up a whole? | Stacked bar, or a table for exact values | Pie with many slices, 3D pie |
| How does a value vary over two dimensions? | Heatmap with a perceptually uniform colour map | Rainbow colour map |
| Exact values matter | Table | Chart with values written on every bar |

**Show the data.** Bar charts of means hide the distribution: very different data sets can produce
the same bar. With small samples, plot every point.

---

## 3. Size, Fonts, and Formats

### 3.1 — Design at final size, include at natural size

Set the figure size in code to the exact print size, then choose fonts and line widths for that
size. A figure designed large and shrunk to a column ends up with unreadable 3 pt text and
hairlines.

Include the figure at its natural size: `\includegraphics{figure2.pdf}`, with no `width=`. Scaling
at inclusion (`width=\textwidth`) rescales the fonts and lines that were sized for print, undoing
the work.

### 3.2 — Thesis defaults

Full-width figures match the document's text width. Print it in LaTeX with `\the\textwidth`: the
value is in TeX points (1 pt = 0.3515 mm), typically 140–160 mm on A4. Figure text is 8–10 pt at
final size and never larger than the body text. Use the document's font or a plain sans-serif, the
same in every figure. These are conventions, not a specification: a department's rules override
them.

### 3.3 — Journal specifications

Check the target journal's author guidelines. Nature's are a common reference:

| Property | Nature specification |
|---|---|
| Width | 89 mm (single column), 120–136 mm (1.5 column), 183 mm (double column) |
| Maximum height | 247 mm |
| Font | Sans-serif (Helvetica or Arial), the same in all figures |
| Text size | 5–7 pt at final size |
| Panel labels | 8 pt bold, lowercase (a, b, c) |
| Line widths | 0.25–1 pt at final size |
| Line art and graphs | Vector (PDF, EPS, AI); text not converted to outlines |
| Photographs | 300–600 dpi at final size |
| Colour | RGB |

### 3.4 — Vector for plots, raster only for images

Save plots, diagrams and line art as vector files (PDF, SVG, EPS): they stay sharp at any size and
journals can edit the text. Use raster (TIFF, PNG) only for photographs and micrographs, at
300–600 dpi at final size. Upscaling a low-resolution image doesn't add detail.

---

## 4. Colour

### 4.1 — Use colour deliberately

Colour should encode something or highlight something. If a figure would work in greyscale, colour
is optional. Use a muted colour for context and one strong colour for the element the message is
about.

### 4.2 — Few categories

Qualitative colour works best for three to five categories; beyond eight, readers can't match
colours to categories. With many categories, label lines and groups directly or split the figure
into small multiples.

### 4.3 — Design for colour-vision deficiency

About 8% of men and 0.5% of women have some colour-vision deficiency, most commonly red–green. Never
distinguish categories by red versus green alone, and never encode information by colour alone:
add shape, line style or direct labels. Test figures with a colour-blindness simulator.

The **Okabe–Ito palette** stays distinguishable under all common forms:

| Colour | Hex |
|---|---|
| Orange | `#E69F00` |
| Sky blue | `#56B4E9` |
| Bluish green | `#009E73` |
| Yellow | `#F0E442` |
| Blue | `#0072B2` |
| Vermillion | `#D55E00` |
| Reddish purple | `#CC79A7` |
| Black | `#000000` |

Yellow has low contrast on white; use it only for large filled areas. The shared style file
(§9.4) leaves it out of the colour cycle, so lines and points never get it.

### 4.4 — The right colour map for continuous data

| Data | Colour map |
|---|---|
| Sequential (low → high) | Perceptually uniform: `viridis`, `cividis`, `magma` |
| Diverging (below/above a midpoint) | Diverging with a neutral midpoint at the meaningful value (e.g. zero): `RdBu`, `PiYG` |
| Cyclic (angles, phase) | Cyclic: `twilight` |

Never use rainbow maps (`jet`, `hsv`, `rainbow`) for continuous data: their lightness changes
unevenly, they create false boundaries, and their two ends look alike.

---

## 5. Honesty

A figure can mislead without a single wrong number.

- **Bar charts start at zero.** Bar length encodes value; a truncated axis exaggerates differences.
  Dot and line plots may use a non-zero baseline.
- **Panels being compared share an axis scale.** Different scales on side-by-side panels invite
  false comparisons; if scales must differ, say so prominently.
- **Label transformed axes.** Log scales are marked as such, with readable tick labels.
- **No 3D for 2D data.** Perspective distorts lengths and areas and hides values.
- **Show uncertainty, compute it correctly, and define it.** Confidence intervals for small samples
  use the t distribution, not 1.96: with n = 12, the 95% multiplier is 2.20, and 1.96 gives an
  interval about 11% too narrow. Error bars are meaningless unless the caption says what they
  are — SD, SEM or a confidence interval — and gives n.
- **Don't cherry-pick.** Representative images are representative; selected examples are labelled
  as such.
- **Image integrity.** Image adjustments (brightness, contrast) apply to the whole image and to
  controls equally; no element is added, removed, moved or enhanced. Journals screen for this.

---

## 6. Removing Clutter

Every mark should carry data or help read it. Remove what doesn't:

- Heavy gridlines, background fills, boxes around plots, top and right spines.
- Legends that could be direct labels next to the data.
- Redundant labels: the same text on every panel, units repeated in ticks and axis label.
- Decorative effects: shadows, gradients, 3D, textures.
- Over-precise tick labels (0.250000).

Don't trust the defaults of plotting software: they are generic, rarely right for a specific plot,
and make every figure look the same.

---

## 7. Captions

A caption makes the figure self-contained:

1. **Title sentence states the finding**: "Treatment doubles the recovery rate."
2. **How to read it**: what each panel, axis, colour and symbol encodes.
3. **What the statistics are**: n per group, what error bars or bands show, which test, exact
   p-values or intervals.
4. **Essential method details** needed to interpret the figure, with a pointer to Methods for the
   rest.

```text
# GOOD
Figure 2 | Treatment doubles the recovery rate. a, Response in control and treated mice
(n = 12 per group); dots are individual animals, black points and bars show mean and 95% CI.
b, Fraction of animals recovered over 24 h, fitted with an exponential model.

# BAD — names a topic, not a finding; error bars undefined; no n
Figure 2. Results of the experiment. Error bars show variability.
```

---

## 8. Multi-Panel Figures and Consistency

- **Panel labels** in the journal's style (e.g. bold lowercase a, b, c), placed consistently at the
  top left.
- **Align axes** across panels; share axes when panels show the same variable.
- **Order panels** in the order the text discusses them, left to right and top to bottom.
- **Consistent style across all figures** in the paper: the same font, sizes, colours for the same
  conditions (control is always the same colour), and line widths.

---

## 9. Producing Figures in Code

### 9.1 — Every figure comes from a script

Figures are generated by code from data, never assembled or edited by hand in a graphics program
(labels and panel assembly in vector editors are a last resort, kept minimal). One script per figure,
with fixed random seeds, so any figure can be regenerated when data or reviewers' requests change.

### 9.2 — Set style once

Define the style in one style file that every figure script loads. The paper's figures stay
consistent, and moving to another venue means editing one file.

### 9.3 — Figure scripts are code

Figure scripts follow the repository's coding rules — types, docstrings, linting — like any other
code. The example below passes ruff and pyright in strict mode. matplotlib's own type stubs leave
`**kwargs` untyped on most methods, so the script turns off that one pyright rule for that one
file, with a comment saying why.

### 9.4 — Example (matplotlib)

A single-column figure at Nature's specifications, with Okabe–Ito colours, every data point shown,
a confidence interval from the t distribution, direct labels instead of a legend, and vector output.
For a thesis, change the sizes in the style file and `WIDTH_MM` once.

`paper.mplstyle`:

```text
# Shared figure style: Nature single column (5-7 pt text, 0.25-1 pt lines).
# Hex colours are written without "#", which starts a comment in style files.
font.family: sans-serif
font.sans-serif: Arial, Helvetica, DejaVu Sans
font.size: 7
axes.labelsize: 7
xtick.labelsize: 6
ytick.labelsize: 6
legend.fontsize: 6
axes.linewidth: 0.5
lines.linewidth: 1.0
xtick.major.width: 0.5
ytick.major.width: 0.5
axes.spines.top: False
axes.spines.right: False
# Okabe-Ito without yellow, which has too little contrast on white for lines and points
axes.prop_cycle: cycler(color=["0072B2", "D55E00", "009E73", "E69F00", "CC79A7", "56B4E9", "000000"])
figure.constrained_layout.use: True
pdf.fonttype: 42
svg.fonttype: none
```

`figure2.py`:

```python
"""Figure 2: treatment doubles the recovery rate (single column, vector PDF)."""

# pyright: reportUnknownMemberType=false
# matplotlib's stubs leave **kwargs untyped on most Axes and Figure methods.

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from numpy.typing import NDArray
from scipy import stats

MM = 1 / 25.4  # inches per millimetre
WIDTH_MM = 89  # journal single column; for a thesis, the document's text width
HEIGHT_MM = 45
STYLE = Path(__file__).with_name("paper.mplstyle")


def _plot_groups(ax: Axes, groups: dict[str, NDArray[np.float64]]) -> None:
    rng = np.random.default_rng(seed=1)
    for i, values in enumerate(groups.values()):
        jitter = rng.uniform(-0.12, 0.12, values.size)
        ax.scatter(i + jitter, values, s=8, alpha=0.7, linewidths=0)
        # 95% CI of the mean from the t distribution: 1.96 is too narrow for small n
        t_crit = float(stats.t.ppf(0.975, df=values.size - 1))
        half_width = t_crit * values.std(ddof=1) / np.sqrt(values.size)
        ax.errorbar(
            i + 0.3,
            values.mean(),
            yerr=half_width,
            fmt="o",
            color="black",
            markersize=3,
            capsize=2,
            linewidth=0.75,
        )
    ax.set_xticks(range(len(groups)), labels=list(groups))
    ax.set_xlim(-0.5, len(groups) - 0.3)
    ax.set_ylabel("Response (a.u.)")


def _plot_time_course(ax: Axes, rates: dict[str, float]) -> None:
    t = np.arange(0, 25)
    for name, rate in rates.items():
        y = 1 - np.exp(-rate * t)
        (line,) = ax.plot(t, y)
        # direct label at the line's end instead of a legend
        ax.text(t[-1] + 0.5, y[-1], name, color=line.get_color(), va="center")
    ax.set_xlabel("Time (h)")
    ax.set_ylabel("Fraction recovered")
    ax.set_ylim(0, 1)
    ax.set_xlim(0, 32)
    ax.set_xticks(range(0, 25, 6))


def main() -> None:
    """Draw Figure 2 and save it as PDF (for the paper) and PNG (for previews)."""
    plt.style.use(STYLE)
    rng = np.random.default_rng(seed=0)
    groups = {"Control": rng.normal(10, 2, 12), "Treated": rng.normal(13, 2, 12)}

    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(WIDTH_MM * MM, HEIGHT_MM * MM))
    _plot_groups(ax_a, groups)
    _plot_time_course(ax_b, {"Control": 0.05, "Treated": 0.12})

    for ax, label in zip((ax_a, ax_b), "ab", strict=True):
        # offset in points, so the label sits in the same place whatever the panel width
        ax.annotate(
            label,
            xy=(0, 1),
            xycoords="axes fraction",
            xytext=(-22, 4),
            textcoords="offset points",
            fontsize=8,
            fontweight="bold",
            va="bottom",
        )

    fig.savefig("figure2.pdf")
    fig.savefig("figure2.png", dpi=600)


if __name__ == "__main__":
    main()
```

### 9.5 — Get the right tool

Use the tool that fits the figure: a plotting library for data, a diagramming tool for schematics,
an image tool for micrographs. The analysis tool isn't always the best figure tool.

---

## 10. Review Checklist

Before a figure goes into a draft:

- [ ] The message fits in one sentence, and the caption's title states it.
- [ ] The chart type fits the question (§2); data points are shown for small samples.
- [ ] Size matches the final print width, the figure is included at natural size, and text is in
      the venue's range at that size.
- [ ] Plots are vector; photos are 300–600 dpi.
- [ ] Colours are colour-blind safe and never the only encoding; no rainbow maps.
- [ ] Axes are labelled with units; bar charts start at zero; compared panels share scales.
- [ ] Uncertainty is computed correctly (t distribution for small n), error bars are defined, and
      n is given.
- [ ] Clutter removed; legends replaced by direct labels where possible.
- [ ] Style matches the paper's other figures.
- [ ] The figure is regenerated from a script that passes the repository's checks, not edited by
      hand.

---

## 11. References

- Rougier, N. P., Droettboom, M. & Bourne, P. E. (2014). *Ten Simple Rules for Better Figures*. PLOS
  Computational Biology 10(9): e1003833 — https://doi.org/10.1371/journal.pcbi.1003833
- Tufte, E. R. (2001). *The Visual Display of Quantitative Information* (2nd ed.). Graphics Press.
- Wilke, C. O. (2019). *Fundamentals of Data Visualization*. O'Reilly — https://clauswilke.com/dataviz/
- Weissgerber, T. L. et al. (2015). *Beyond Bar and Line Graphs: Time for a New Data Presentation
  Paradigm*. PLOS Biology 13(4): e1002128 — https://doi.org/10.1371/journal.pbio.1002128
- Okabe, M. & Ito, K. (2008). *Color Universal Design (CUD): How to make figures and presentations
  that are friendly to colorblind people* — https://jfly.uni-koeln.de/color/
- Nature, *Final submission: figure guidelines* — https://www.nature.com/nature/for-authors/final-submission
- Mensh, B. & Kording, K. (2017). *Ten simple rules for structuring papers* (rule 7: figure titles
  state conclusions) — https://pmc.ncbi.nlm.nih.gov/articles/PMC5619685
