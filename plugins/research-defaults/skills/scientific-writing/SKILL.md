---
name: scientific-writing
description: Rules for writing and revising scientific papers, theses, abstracts, research reports and their sections (title, introduction, methods, results, discussion). Use this skill whenever drafting, editing, restructuring, shortening or reviewing the prose of a paper, thesis chapter, abstract, manuscript or research report — including a single paragraph of one, or its LaTeX source — even if the request only says "improve this" or "make it clearer". Not for emails, blog posts or general prose.
---

# Scientific Writing

Scientific writing exists to communicate, not to present information: what matters is whether the
reader comes away with what the author meant. Every choice — from the title to the order of words
in a sentence — either helps the reader build that understanding or makes them work for it.

For papers, theses and research reports, this skill takes precedence over general writing skills
(such as `human-thread-writing`) where they conflict. When they are available, use `citation-check`
to verify references and `paper-critique` for a referee-style review.

**Language**: the rules on structure, paragraphs, claims, statistics and citations apply in any
language. The sentence-level examples and the word tables are English; for text in another
language, apply the same principles with that language's conventions and the institution's style
rules.

## Before writing

- **Identify the central contribution** in one sentence. The whole text serves it; secondary
  findings are labelled as secondary.
- **Write for an intelligent newcomer** to the topic: from the field, not from the lab. Define every
  technical term at first use. Avoid abbreviations except the field's standard ones.
- **Outline first**: one sentence per planned paragraph. If the outline doesn't make the argument,
  the prose won't either.
- **When editing someone's text**, preserve their claims, data and voice. Improve how it is said;
  never change what is claimed without flagging it.

## Paper structure

- **Title states the finding**, not the topic.

  ```text
  # GOOD
  Sleep deprivation impairs hippocampal memory consolidation in mice

  # BAD — names a topic, not a finding
  Investigating the effects of sleep on memory in a mouse model
  ```

- **Abstract tells the complete story** and stands alone: broad field → specific gap → approach →
  key results → answer and significance.
- **Introduction narrows** from the broad field to one unanswered question through progressively
  focused paragraphs, ending with what this paper does about it.
- **Results are a chain of statements**, one paragraph per question (structured as below). Each
  figure supports one statement; figure titles state the conclusion, legends explain the method.
- **Discussion**: main findings and how they fill the gap → limitations and how the literature bears
  on them → how the work moves the field forward. No new results.

## Paragraphs

**Context, content, conclusion.** Each paragraph opens with a sentence that sets its topic or
question and closes with its takeaway or answer.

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

- **One point per unit** — sentence, paragraph, section. A paragraph with two points becomes two.
- **No zig-zag**: each subject is covered in one place.
- **Parallel ideas in parallel form**: "Method A was faster; method B was more accurate."
- **One term per concept** throughout. "Participants", "subjects" and "volunteers" read as three
  different groups.

## Sentences

**Characters as subjects, actions as verbs.** Grammatical subjects name the main characters;
verbs name their important actions. Turn nominalizations ("analysis", "reduction", "failure")
back into verbs.

```text
# GOOD
We analysed the samples and found that the treatment reduced inflammation.

# BAD — actions hidden in nouns ("analysis", "reduction") carried by weak verbs
An analysis of the samples was performed, and a reduction in inflammation was observed following
treatment.
```

**Subject close to its verb.** Move long modifiers after the verb or into their own sentence.

```text
# GOOD
The model, trained on 10,000 images, classified 94% of the test set correctly.

# BAD — 25 words between subject and verb
The model, which we trained on 10,000 images collected from three hospitals over a period of five
years using a protocol described in Methods, classified 94% of the test set correctly.
```

**Old information first, new information last.** The start of a sentence links back to what the
reader knows; the end carries the new, important point.

```text
# GOOD
Compound X inhibited the enzyme. Inhibiting the enzyme reduced tumour growth by 40%.

# BAD — the new result comes first, so the stress falls on what the reader already knew
Compound X inhibited the enzyme. A 40% reduction in tumour growth followed inhibition of the enzyme.
```

**One main point per sentence.** A sentence is too long when it holds more important points than
it has stress positions; a semicolon or colon can create a second one.

**Omit needless words**, but never at the cost of meaning:

| Instead of | Write |
|---|---|
| in order to | to |
| due to the fact that | because |
| it is important to note that | (delete) |
| a total of 25 samples | 25 samples |
| has the ability to | can |
| was found to be | was |

## Voice, person and tense

- **Passive is a tool.** Active when the agent matters ("we excluded outliers"); passive when the
  agent is unknown or irrelevant, or to keep the topic at the start of the sentence ("The samples
  were stored at −80 °C"). The real problem is hidden actions, not the passive.
- **"We"** is standard in most venues; follow the venue's or department's convention when it
  differs.
- **Tense**: present for established knowledge and for what the paper or a figure shows ("Figure 2
  shows…"); past for methods, own results and specific prior studies ("We trained…", "Recall
  decreased by 23%", "Smith et al. found…").

## Claims and precision

- **Claim strength matches evidence**:

  | Evidence | Verbs |
  |---|---|
  | Direct, replicated, causal design | shows, demonstrates |
  | Single study, correlational, or indirect | suggests, indicates, is consistent with |
  | Speculation | may, could, we speculate that |

  Never "prove" an empirical claim; don't stack hedges ("may possibly suggest").
- **When a probability can be estimated, use the IPCC likelihood scale**, the same scale used for
  presenting research findings in chat: virtually certain (99–100%), very likely (90–100%), likely
  (66–100%), about as likely as not (33–66%), unlikely (0–33%), very unlikely (0–10%),
  exceptionally unlikely (0–1%); extremely likely (95–100%) and extremely unlikely (0–5%) when
  needed.
- **Quantify instead of qualifying**: "Accuracy increased from 81% to 94% (95% CI 92–96%)", not
  "increased dramatically". "Significant" means statistically significant, with the test named.
- **Report statistics completely**: the test, the statistic with its degrees of freedom, the exact
  p-value (p < 0.001 below that), the effect size with its confidence interval, and n.

  ```text
  # GOOD
  Treated mice recalled more than controls (t(22) = 3.1, p = 0.005, d = 1.3, 95% CI 0.4–2.1;
  n = 12 per group).

  # BAD — no statistic, inexact p, no effect size, no n
  Treated mice recalled significantly more than controls (p < 0.05).
  ```

- **Numbers and units**: SI units with a space between number and unit (5 mm, −80 °C), a true minus
  sign, and the same units, symbols and precision in text, tables and figures.
- **Separate results from interpretation**, and mark the switch ("This suggests…").
- **State limitations plainly**, with what each means for the conclusions.

## Citations

- Cite every claim that is neither common knowledge in the field nor the author's own result.
- Prefer primary sources over reviews, unless the review's synthesis is the point.
- **Never invent or complete a reference from memory.** Every reference added or suggested is one
  that has been looked up and verified (authors, year, title, venue, DOI); otherwise mark it
  `[citation needed]` for the author to fill.
- Follow the venue's citation style exactly.

## AI-typical prose to remove

LLM-edited text has a recognisable vocabulary that reads as filler whoever wrote it. Replace each
instance with the specific claim it stands in for — swapping in a synonym fixes nothing:

| Pattern | Examples | Fix |
|---|---|---|
| Inflated verbs | delves into, underscores, showcases, highlights the importance of | Say what was done or found |
| Empty importance claims | plays a crucial role, is pivotal, a testament to | State the specific effect |
| Generic openers | In today's rapidly evolving landscape…, In recent years… | Open with the specific context |
| Reflexive triples | robust, scalable, and efficient | Keep only properties the text demonstrates |
| Vague significance | paves the way for, opens new avenues | Name the concrete next step |

## LaTeX sources

- **One sentence per line**, so version-control diffs show changed sentences, not reflowed
  paragraphs.
- **Non-breaking space before references and citations**: `Figure~\ref{fig:recall}`,
  `as shown previously~\cite{smith2020}`.
- **Units through a package** (`siunitx`: `\qty{-80}{\celsius}`), so spacing and minus signs stay
  consistent.
- **Labels describe content** (`fig:recall-by-group`), not position (`fig:3`).

## Revision passes

When revising, work from large to small:

1. **Argument**: read only the topic sentences. They should tell the whole story in order; reorder
   or cut until they do.
2. **Paragraphs**: one point each, topic first, takeaway last.
3. **Sentences**: subjects and verbs name characters and actions, sit close together, and new
   information lands at the end.
4. **Words**: needless words cut, terms consistent, AI-typical filler removed.
5. **Claims**: each claim's strength checked against its evidence; statistics complete; each
   citation checked.

## Definition of done

A text is done when all of these hold:

1. The topic sentences alone tell the argument in order.
2. Every claim's strength matches its evidence, and every statistic is reported completely.
3. Every reference was verified or is marked `[citation needed]`.
4. No AI-typical filler remains.
5. When editing someone's text, the report summarises what changed and why, and flags every change
   that affects a claim, a number or a citation.

<!-- Derived from docs/WRITING_GUIDE.md §1–§10. Change both together. -->
