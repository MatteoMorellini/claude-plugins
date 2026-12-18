# Writing Guide — Scientific Papers and Theses

> **Core principle**: The purpose of scientific writing is communication, not the presentation of
> information. It doesn't matter how complete a paper is; it matters whether readers come away
> with what the author meant. Every structural choice — from the title to the order of words in a
> sentence — either helps the reader build that understanding or makes them work for it.
>
> **Scope**: papers, theses, abstracts, research reports, and their sections. General prose
> (emails, blog posts) follows other guidance. How research findings are presented in a chat answer
> is covered by the research-presentation guide.
>
> **Agent version**: the `scientific-writing` skill holds the same rules for Claude. It takes
> precedence over general writing skills for papers, theses and research reports.

---

## Table of Contents

1. [Philosophy](#1-philosophy)
2. [Paper Structure](#2-paper-structure)
3. [Paragraphs](#3-paragraphs)
4. [Sentences](#4-sentences)
5. [Voice, Person, and Tense](#5-voice-person-and-tense)
6. [Claims and Precision](#6-claims-and-precision)
7. [Citations](#7-citations)
8. [AI-Assisted Writing](#8-ai-assisted-writing)
9. [Revision](#9-revision)
10. [LaTeX Sources](#10-latex-sources)
11. [References](#11-references)

---

## 1. Philosophy

### 1.1 — Write for readers who don't know your work

Write for an intelligent newcomer to the specific topic: someone from the field, but not from your
lab. Define every technical term at first use. Avoid abbreviations except the standard ones of the
field — each new abbreviation is a term the reader must hold in memory or look back for.

**Why**: the author is the one reader who can't be confused by the paper. Everything that seems
obvious after two years on a project is new to the reader. Psychologists call this the *curse of
knowledge*; it is the main source of unclear expert writing.

### 1.2 — One central contribution

Build the paper around one main message, and state it in the title. Secondary findings support the
main message or are labelled as secondary. A paper that tries to say five things is remembered for
none.

### 1.3 — Style is a set of choices, not rules

Distinguish real grammatical rules from folklore. "Never split an infinitive", "never start a
sentence with *and*", and "never use the passive" are folklore. The useful principles describe
how readers process text; they are choices that make reading easier, applied with judgement.

> **Note on *The Elements of Style***: Strunk and White's book is widely recommended, but its
> grammar advice is often wrong — linguist Geoffrey Pullum showed that most of its "passive voice"
> examples are not passives at all. Its style maxims ("omit needless words") are useful
> reminders, but they don't say *how*. This guide relies on sources that explain the mechanism:
> Williams's *Style* and Gopen and Swan.

### 1.4 — Language

The rules on structure, paragraphs, claims, statistics and citations apply in any language. The
sentence-level examples and the word tables are English; for text in another language, apply the
same principles with that language's conventions and the institution's style rules.

---

## 2. Paper Structure

### 2.1 — The title states the contribution

```text
# GOOD
Sleep deprivation impairs hippocampal memory consolidation in mice

# BAD — names a topic, not a finding
Investigating the effects of sleep on memory in a mouse model
```

The good title is a finding; the bad one is a topic. Readers decide from the title whether to read
on.

### 2.2 — The abstract tells the complete story

Move from the broad field to the specific gap, then the approach, the key results, and finally the
answer and why it matters. The abstract is the only part most readers see: it must stand alone.

### 2.3 — The introduction explains why the paper matters

Narrow from the broad field to one specific unanswered question through progressively focused
paragraphs. End with what this paper does about the question and, briefly, what it finds.

### 2.4 — Results are a chain of logical statements

Each results paragraph answers one question, structured as in §3.1; the answers connect into the
paper's argument. Each figure supports one statement. Figure titles state the conclusion; legends
explain the method.

### 2.5 — The discussion fills the gap, admits limits, and connects

Start with a summary of the main findings and how they fill the gap. Then address limitations
honestly and how the literature bears on them. End with how the work moves the field forward.
Don't introduce new results in the discussion.

### 2.6 — Spend time where readers spend it

Most readers see only the title, abstract, and figures. Spend most of the effort there. Outline
before drafting: one sentence per planned paragraph. If the outline doesn't make the argument, the
prose won't either.

---

## 3. Paragraphs

### 3.1 — Context, content, conclusion

Each paragraph opens with a sentence that sets its topic and closes with its takeaway. The same
scheme applies to the whole paper and to each section.

```text
# GOOD
Sleep deprivation could impair memory by disrupting consolidation or by impairing retrieval. To
separate these, we deprived mice of sleep either after training or before testing. Only
post-training deprivation reduced recall (Fig. 2a), while pre-test deprivation had no effect
(Fig. 2b). Sleep deprivation therefore impairs consolidation, not retrieval.

# BAD — same data, but the question comes last and is never answered
We deprived mice of sleep after training or before testing. Fig. 2a shows the results for the
first group, which were lower. In Fig. 2b there was no difference. Consolidation and retrieval are
two processes that sleep might affect.
```

The good paragraph poses the question, gives the evidence, and answers it. The bad one reports the
same data with the question last and no answer.

### 3.2 — One point per unit

Every unit of discourse — sentence, paragraph, section — serves one function or makes one point.
A paragraph that makes two points is split into two.

### 3.3 — No zig-zag; parallel structure; consistent terms

- Cover each subject in one place. Returning to a topic after leaving it forces the reader to
  rebuild context.
- Express parallel ideas in parallel form: "Method A was faster; method B was more accurate."
- Use the same term for the same concept throughout. Synonyms, good style in fiction, make
  scientific readers wonder whether "participants", "subjects", and "volunteers" are different
  groups.

---

## 4. Sentences

### 4.1 — Characters as subjects, actions as verbs

Readers find prose clear when the grammatical subjects name the main characters (people, objects,
concepts) and the verbs name their important actions. The most common violation is the
*nominalization*: a verb or adjective turned into a noun ("analysis" for *analyse*, "failure" for
*fail*), which hides the action and usually needs a weak verb to carry it.

```text
# GOOD
We analysed the samples and found that the treatment reduced inflammation.

# BAD — actions hidden in nouns ("analysis", "reduction") carried by weak verbs
An analysis of the samples was performed, and a reduction in inflammation was observed following
treatment.
```

### 4.2 — Keep the subject close to its verb

Readers hold the subject in memory until the verb arrives. Long interruptions between them make
every reader backtrack.

```text
# GOOD
The model, trained on 10,000 images, classified 94% of the test set correctly.

# BAD — 25 words between subject and verb
The model, which we trained on 10,000 images collected from three hospitals over a period of five
years using a protocol described in Methods, classified 94% of the test set correctly.
```

Move long modifiers after the verb or into their own sentence.

### 4.3 — Old information first, new information last

The beginning of a sentence (the *topic position*) is where readers expect context and a link
back to what they just read. The end (the *stress position*) is where they expect the new,
important information.

```text
# GOOD
Compound X inhibited the enzyme. Inhibiting the enzyme reduced tumour growth by 40%.

# BAD — the new result comes first, so the stress falls on what the reader already knew
Compound X inhibited the enzyme. A 40% reduction in tumour growth followed inhibition of the enzyme.
```

In the good version, the second sentence opens with what the reader already knows (the inhibition)
and ends on the new result. The bad version puts the new result first and the old information
last, so the stress falls on what the reader already knew. Gopen and Swan call misplaced old and
new information the most common problem in professional writing.

### 4.4 — Sentence length follows stress positions

A sentence is too long when it holds more important points than it has stress positions. One main
point per sentence; a semicolon or colon can create a second stress position when two points
belong together.

### 4.5 — Omit needless words

Cut words that add no meaning:

| Instead of | Write |
|---|---|
| in order to | to |
| due to the fact that | because |
| it is important to note that | (delete) |
| a total of 25 samples | 25 samples |
| has the ability to | can |
| was found to be | was |

Concision serves clarity; it doesn't override it. Keep words that carry meaning, even if a
sentence gets longer.

---

## 5. Voice, Person, and Tense

### 5.1 — Passive voice is a tool

Use the active voice when the agent matters ("we excluded outliers"). Use the passive when the
agent is unknown, irrelevant, or when it keeps the topic in the topic position (§4.3): "The samples
were stored at −80 °C" keeps the focus on the samples. The rule against passives is folklore; the
real problem is hidden actions (§4.1).

### 5.2 — First person

"We" is standard in most fields and journals and makes agency explicit. Check the target venue's
author guidelines; some fields still prefer impersonal constructions. In a single-author thesis,
follow the department's convention.

### 5.3 — Tense conventions

| Content | Tense | Example |
|---|---|---|
| Established knowledge, general truths | Present | "Sleep supports memory consolidation." |
| What the paper or a figure shows | Present | "Figure 2 shows…", "These results suggest…" |
| What was done (methods) | Past | "We trained the model for 50 epochs." |
| Your own results | Past | "Recall decreased by 23%." |
| Specific prior studies | Past | "Smith et al. found…" |

---

## 6. Claims and Precision

### 6.1 — Match the claim to the evidence

Claims are as strong as the evidence and no stronger. Use calibrated verbs consistently:

| Evidence | Verbs |
|---|---|
| Direct, replicated, causal design | shows, demonstrates |
| Single study, correlational, or indirect | suggests, indicates, is consistent with |
| Speculation | may, could, we speculate that |

Never "prove" an empirical claim. Don't over-hedge either: "may possibly suggest" says nothing.

When a probability can be estimated, use the IPCC likelihood scale — the same scale the
research-presentation guide uses for findings presented in chat — so the same evidence gets the
same words everywhere:

| Term | Probability |
|---|---|
| Virtually certain | 99–100% |
| Extremely likely* | 95–100% |
| Very likely | 90–100% |
| Likely | 66–100% |
| About as likely as not | 33–66% |
| Unlikely | 0–33% |
| Very unlikely | 0–10% |
| Extremely unlikely* | 0–5% |
| Exceptionally unlikely | 0–1% |

\* Additional terms the IPCC allows when appropriate.

### 6.2 — Quantify instead of qualifying

```text
# GOOD
Accuracy increased from 81% to 94% (95% CI 92–96%).

# BAD — "dramatically" is an opinion, not a measurement
Accuracy increased dramatically.
```

Report effect sizes with uncertainty, sample sizes, and units. Words like "significant" are
reserved for statistical significance, with the test named.

### 6.3 — Separate results from interpretation

Results say what was observed; interpretation says what it means. Mark the switch ("This
suggests…", "One explanation is…") so readers can evaluate each separately.

### 6.4 — State limitations plainly

Name each limitation and what it means for the conclusions. A limitation the reader finds alone
costs more credibility than one the authors stated.

### 6.5 — Report statistics completely

Give the test, the statistic with its degrees of freedom, the exact p-value (p < 0.001 below that),
the effect size with its confidence interval, and n. A p-value alone says neither how large the
effect is nor how precisely it was measured.

```text
# GOOD
Treated mice recalled more than controls (t(22) = 3.1, p = 0.005, d = 1.3, 95% CI 0.4–2.1;
n = 12 per group).

# BAD — no statistic, inexact p, no effect size, no n
Treated mice recalled significantly more than controls (p < 0.05).
```

### 6.6 — Numbers and units

Use SI units with a space between number and unit (5 mm, −80 °C) and a true minus sign. Keep the
same units, symbols and precision in text, tables and figures, so a value can be found in each
without conversion.

---

## 7. Citations

- Every claim that is not common knowledge in the field, and not your own result, is cited.
- Cite the primary source for a finding, not a review that mentions it — unless the review's
  synthesis is the point.
- Cite what you have read. A citation copied from another paper's reference list may not say what
  it is cited for.
- Verify every reference — authors, year, title, venue, DOI — before submission. AI tools invent
  plausible references; in one study, 55% of GPT-3.5's references and 18% of GPT-4's were
  fabricated.
- Follow the venue's citation style exactly; use a reference manager rather than formatting by
  hand.

---

## 8. AI-Assisted Writing

### 8.1 — Recognise and remove AI-typical prose

LLM-edited text has a recognisable vocabulary. Kobak et al. found an abrupt rise in certain style
words in biomedical abstracts after ChatGPT's release, and estimate that at least 13.5% of 2024
abstracts were processed with LLMs. The same words read as filler regardless of who wrote them:

| Pattern | Examples | Fix |
|---|---|---|
| Inflated verbs | delves into, underscores, showcases, highlights the importance of | Say what was done or found |
| Empty importance claims | plays a crucial role, is pivotal, a testament to | State the specific effect |
| Generic openers | In today's rapidly evolving landscape…, In recent years… | Open with the specific context |
| Reflexive triples | robust, scalable, and efficient | Keep only properties the paper demonstrates |
| Vague significance | paves the way for, opens new avenues | Name the concrete next step |

Replace each instance with the specific claim it stands in for. Swapping in a synonym fixes
nothing: the new word becomes the next marker.

### 8.2 — AI drafts are first drafts

Use AI for structure, alternatives, and line editing, not as the source of claims. Every fact,
number, and citation in AI-assisted text is checked against the source. The author is accountable
for every word.

### 8.3 — Disclose and follow the rules

Disclose substantive AI use as the venue and university require (usually in Methods or
Acknowledgements); copy-editing alone often needs no declaration. AI is never an author.

---

## 9. Revision

Revision is where clarity is made. Revise in passes, from large to small:

1. **Argument**: read only the topic sentences of each paragraph (a *reverse outline*). They should
   tell the whole story in order. Reorder or cut until they do.
2. **Paragraphs**: each has one point, opens with its topic, ends with its takeaway (§3).
3. **Sentences**: underline subjects and verbs. Check that they name characters and actions (§4.1),
   sit close together (§4.2), and that new information lands at the end (§4.3).
4. **Words**: cut needless words (§4.5), check term consistency (§3.3), remove AI-typical filler
   (§8.1).
5. **Claims**: check every claim's strength against its evidence (§6), that statistics are
   complete (§6.5), and every citation (§7).
6. **Readers**: give the draft to someone outside the project. Where they stumble, the text — not
   the reader — is at fault.

Be willing to delete and rewrite paragraphs. The first draft's job is to exist.

---

## 10. LaTeX Sources

- **One sentence per line** (*semantic line breaks*). The rendered PDF is unchanged, and
  version-control diffs show the sentences that changed instead of reflowed paragraphs.
- **Non-breaking space before references and citations** (`Figure~\ref{fig:recall}`,
  `previously~\cite{smith2020}`), so a number is never separated from its label at a line break.
- **Units through a package** (`siunitx`: `\qty{-80}{\celsius}`), so spacing and minus signs stay
  consistent (§6.6).
- **Labels describe content** (`fig:recall-by-group`), not position (`fig:3`): positions change,
  content doesn't.

---

## 11. References

- Mensh, B. & Kording, K. (2017). *Ten simple rules for structuring papers*. PLOS Computational
  Biology 13(9): e1005619 — https://pmc.ncbi.nlm.nih.gov/articles/PMC5619685
- Gopen, G. D. & Swan, J. A. (1990). *The Science of Scientific Writing*. American Scientist 78(6):
  550–558 — https://www.americanscientist.org/blog/the-long-view/the-science-of-scientific-writing
- Williams, J. M. & Bizup, J. *Style: Lessons in Clarity and Grace* (12th ed.). Pearson.
- Pinker, S. (2014). *The Sense of Style*. Viking.
- Strunk, W. & White, E. B. *The Elements of Style* (4th ed.).
- Pullum, G. K. (2009). *50 Years of Stupid Grammar Advice*. Chronicle of Higher Education —
  https://www.chronicle.com/article/50-years-of-stupid-grammar-advice/
- Kobak, D. et al. (2025). *Delving into LLM-assisted writing in biomedical publications through
  excess vocabulary*. Science Advances — https://doi.org/10.1126/sciadv.adt3813
- Walters, W. H. & Wilder, E. I. (2023). *Fabrication and errors in the bibliographic citations
  generated by ChatGPT*. Scientific Reports — https://pmc.ncbi.nlm.nih.gov/articles/PMC10484980
- Mastrandrea, M. D. et al. (2010). *Guidance Note for Lead Authors of the IPCC Fifth Assessment
  Report on Consistent Treatment of Uncertainties*. IPCC —
  https://www.ipcc.ch/site/assets/uploads/2017/08/AR5_Uncertainty_Guidance_Note.pdf
- Semantic Line Breaks specification — https://sembr.org/
- `siunitx` package documentation — https://ctan.org/pkg/siunitx
- COPE position statement on authorship and AI tools —
  https://publicationethics.org/cope-position-statements/ai-author
