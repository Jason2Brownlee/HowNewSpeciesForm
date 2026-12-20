# How New Species Form · House Style

**How does one population become two, and what prevents them from becoming one again?**

Write for an Australian computer scientist reading for pleasure. The reader understands feedback, probability and algorithms. Biology supplies the excitement. Let the questions and diagrams do the computational work. Leave code, optimisation analogies and algorithm proposals out.

## Prose

Start close enough to see an organism doing something. Give the reader a puzzle before naming the process. Move from an observation to an explanation, then change one condition and follow the consequences. Vary that rhythm. End with a consequence or a question the next chapter can earn. A paragraph can be a single sentence. Read aloud for pace. Example of the voice for a hypothetical scene:

> Imagine two trees at the edge of an orchard. One bears fruit a month before the other. For a fly that lives only a few weeks as an adult, how far apart are those trees?

Prefer active verbs and concrete nouns. Use Australian spelling, e.g. behaviour, fertilisation, modelling. Define a term where it first helps. Give numbers their population, units and time interval. Keep equations rare and explain their moving parts. Avoid stock recaps, rhetorical reversals, boilerplate introductions and lists where a story works better.

Say what observers saw, what they inferred and what the simplified model assumes. Put uncertainty exactly where it changes the conclusion. Never invent field detail or a quotation. A brief, checked quotation can carry a moment of discovery. Cite its edition and page. Avoid epigraphs by default.

## Pages and links

Use one top-level Markdown file for each chapter. Filename stems and weights stay stable if a title changes. Hugo supplies the page heading, part label, chapter number and navigation. Example front matter and body syntax:

```markdown
+++
title = "Watching a Species Form"
weight = 1
part = "I"
+++

Opening paragraphs go here.

## A Stranger on the Island {#stranger}

See [Chapter 2]({{< relref "02-species.md" >}}).
```

Use part I for 01–03, II for 04–09, III for 10–14 and IV for 15. Give sections short Title Case headings with stable lower-case hyphenated IDs. Use ##, rarely ###, no manual section numbers. Prefer prose links such as [the island newcomer]({{< relref "01-watching.md#stranger" >}}). Link only existing targets. Mention future ideas in prose, adding links when the destination exists. Keep the home page short. Hugo builds the contents in weight order.

Use linked author–year references at the relevant sentence, e.g. [Surname et al. (2020, fig. 2)]({{< relref "bibliography.md#surname-2020-key" >}}). Replace examples with verified data. Disambiguate same-year works with a/b. Use an alphabetical bibliography with one entry per source:

```markdown
## Surname et al. (2020) {#surname-2020-key}

Authors. 2020. “Article title.” *Journal* 12, 34–56. [DOI](https://doi.org/actual-doi)
```

Use consistent punctuation for books, including edition and publisher. Only sources cited in prose, drawings or quotations belong here. Give recommended reading its own page.

## Drawings

Use a drawing when it makes a change or relationship easier to grasp. Introduce it with a question or observation. Link to [Figure 4.1](#fig-04-01) and tell the reader what to notice. Use this exact shortcode form on its own line with a blank line before and after:

```markdown
{{< diagram id="04-01" number="4.1" file="04-01-contact.svg" alt="Two populations meet again after a period apart." caption="Contact resumes. Whether the populations interbreed is still an open question." >}}
```

Place editable SVGs in static/figures/. Follow work/example.svg. Use 720 units across, white background, #202020 ink, #ededed fill, 2.5–3 unit lines, Arial or sans-serif at 20–24 units or larger. Use circles and triangles or solid and dashed lines instead of colour. Keep text live, arrows consistent and margins generous. Use ordinary local SVG geometry with no scripts, remote fonts, external images or links. Draw original schematics. Render when possible and check labels at about 4.5 inches wide.

Time runs left to right or top to bottom. Label axes and the meaning of arrows. Hold scales fixed across comparisons. Show individuals, distributions and lineages distinctly. Mark conceptual curves as schematic. Give measured data units and a source in the adjacent prose. Keep a consistent symbol meaning within a sequence. Figure numbers use chapter and local sequence. Cite any scientific source just outside the plain-text caption. Use descriptive alt text. Number substantive tables similarly and put captions above them.
