---
name: scientific-figures
description: Rules for designing, coding and reviewing figures for scientific papers, theses, preprints and reports — chart choice, print sizing, fonts, colour-blind-safe colours, honest axes, error bars, captions and multi-panel layout. Use this skill whenever writing plotting code (matplotlib, seaborn, plotnine, ggplot) for a paper or thesis, creating or revising a publication figure, writing a figure caption, or critiquing a figure — even if the request only says "plot this" in a research context. Not for dashboards or interactive web charts.
---

# Scientific Figures

A scientific figure is an argument, not decoration: each figure makes one point, and every choice
— chart type, colour, size, labels — either makes that point easier to see or gets in its way. In
science, the message beats beauty.

For publication figures, the sizes, fonts and palette here take precedence over general
data-visualisation skills (such as `dataviz`), which cover dashboards, web and interactive charts.

## Message first

- **State the figure's message in one sentence** before designing it ("Treatment doubles the
  recovery rate"). It becomes the caption's title and decides what the figure contains; anything
  that doesn't support it is cut or moved to a supplementary figure.
- **Design for the medium.** A thesis page, a journal column, a slide and a poster need different
  sizes and densities. When the medium isn't stated, infer it from the project (a thesis
  repository, a journal template) or ask; if neither works, assume a thesis page and say so.
- **Clarity beats aesthetics** when they conflict.

## Choosing the chart

| Question | Chart | Avoid |
|---|---|---|
| How do groups compare? (small n) | All data points with mean and CI (strip/dot plot) | Bar of means with error bars ("dynamite plot") |
| How are values distributed? | Histogram, density, box or violin plot with points overlaid | Bar of means |
| How does a quantity change over time? | Line plot | Bars for continuous time |
| How are two variables related? | Scatter plot, with fit and uncertainty band if modelled | Line connecting unordered points |
| How do parts make up a whole? | Stacked bar, or a table for exact values | Pie with many slices, 3D pie |
| How does a value vary over two dimensions? | Heatmap with a perceptually uniform colour map | Rainbow colour map |
| Exact values matter | Table | Chart with values written on every bar |

**Show the data**: bar charts of means hide the distribution. With small samples, plot every point.

## Size, fonts and formats

- **Set the figure size in code to the final print size**, then choose fonts and line widths for
  that size. Never design large and shrink.
- **Include the figure at its natural size**: `\includegraphics{figure2.pdf}`, with no `width=`.
  Scaling at inclusion (`width=\textwidth`) rescales the fonts and lines that were sized for print.
- **Thesis** (default): full-width figures match the document's text width — print it in LaTeX
  with `\the\textwidth` (in TeX points; 1 pt = 0.3515 mm), typically 140–160 mm on A4. Figure text
  is 8–10 pt at final size and never larger than the body text; the font is the document's font or
  a plain sans-serif, the same in every figure.
- **Journal**: follow the target journal's guidelines. Nature's, as the fallback:

  | Property | Value |
  |---|---|
  | Width | 89 mm single column, 120–136 mm 1.5 column, 183 mm double column; max height 247 mm |
  | Font | Sans-serif (Arial/Helvetica), same in all figures |
  | Text | 5–7 pt at final size; panel labels 8 pt bold lowercase (a, b, c) |
  | Lines | 0.25–1 pt at final size |
  | Colour space | RGB |

- **Formats**: plots and line art are vector (PDF, SVG, EPS) with fonts embedded as text, not
  outlines. Photographs and micrographs are raster at 300–600 dpi at final size; upscaling doesn't
  add detail.

## Colour

- **Colour encodes or highlights something**; otherwise it's optional. One strong colour for the
  element the message is about, muted colours for context.
- **Three to five categories** work; beyond eight, use direct labels or small multiples.
- **Colour-blind safe, and never the only encoding.** Never red versus green alone; add shape, line
  style or direct labels. Default qualitative palette — Okabe–Ito:
  `#0072B2` blue, `#D55E00` vermillion, `#009E73` bluish green, `#E69F00` orange, `#CC79A7`
  reddish purple, `#56B4E9` sky blue, `#000000` black, and `#F0E442` yellow for large filled areas
  only — it has too little contrast on white for lines, points and text, so the style file below
  leaves it out of the colour cycle.
- **Continuous data**: sequential → `viridis`, `cividis`, `magma`; diverging → `RdBu` or `PiYG`
  with the neutral midpoint at the meaningful value (e.g. zero); cyclic → `twilight`. Never
  `jet`, `hsv` or `rainbow`.

## Honesty

- **Bar charts start at zero.** Dot and line plots may use a non-zero baseline.
- **Compared panels share axis scales**; if they can't, say so in the caption.
- **Transformed axes are labelled** (log scale marked, readable ticks).
- **No 3D for 2D data.**
- **Uncertainty is shown, computed correctly and defined.** Confidence intervals for small samples
  use the t distribution, not 1.96 (with n = 12, the 95% multiplier is 2.20). The caption says
  whether error bars are SD, SEM or a CI, and gives n.
- **Image integrity**: adjustments apply to whole images and controls equally; nothing is added,
  removed, moved or selectively enhanced. Representative images are labelled as representative.

## Removing clutter

Every mark carries data or helps read it. Remove heavy gridlines, background fills, boxes, top and
right spines, shadows, gradients and over-precise tick labels. Replace legends with direct labels
where possible. Never accept plotting-library defaults unchanged.

## Captions

1. **Title sentence states the finding.**
2. **How to read it**: what each panel, axis, colour and symbol encodes.
3. **Statistics**: n per group, what error bars or bands show, which test, exact p-values or
   intervals.
4. **Essential method details**, with a pointer to Methods for the rest.

```text
# GOOD
Figure 2 | Treatment doubles the recovery rate. a, Response in control and treated mice
(n = 12 per group); dots are individual animals, black points and bars show mean and 95% CI.
b, Fraction of animals recovered over 24 h, fitted with an exponential model.

# BAD — names a topic, not a finding; error bars undefined; no n
Figure 2. Results of the experiment. Error bars show variability.
```

## Multi-panel figures and consistency

- Panel labels in the venue's style, placed consistently at the top left.
- Axes aligned; shared when panels show the same variable.
- Panels ordered as the text discusses them.
- The same font, sizes, line widths and condition colours across every figure of the document
  (control is always the same colour).

## Figure code

- **Every figure comes from a script**, from data, with fixed random seeds — never edited by hand.
  One script per figure.
- **Style is set once**, in a style file that every figure script loads, so the document's figures
  stay consistent and a change of venue means editing one file.
- **Figure scripts follow the repository's coding rules** (types, docstrings, linting) like any
  other code.

Template (matplotlib), at Nature single-column specifications. For a thesis, change the sizes in
the style file and `WIDTH_MM` once.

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

## Definition of done

A figure is done when all of these hold:

1. Its message fits in one sentence, and the caption's title states it.
2. The chart type fits the question; data points are shown for small samples.
3. Its size matches the final print width, it is included at natural size, and its text is in the
   venue's range at that size.
4. Plots are vector; photographs are 300–600 dpi.
5. Colours are colour-blind safe and never the only encoding; no rainbow maps.
6. Axes are labelled with units; bar charts start at zero; compared panels share scales.
7. Uncertainty is computed correctly, error bars are defined, and n is given.
8. Clutter is removed; legends are replaced by direct labels where possible.
9. Its style matches the document's other figures.
10. It is regenerated from a script that passes the repository's checks, not edited by hand.
11. When the rendered figure can be viewed, it has been looked at at final size.

<!-- Derived from docs/FIGURES_GUIDE.md §1–§10. Change both together. -->
