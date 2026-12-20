# One session

NEXT.md is the current assignment. If a pasted prompt is stale, mention the mismatch and follow NEXT.md. Work in the extracted root. Never run commands from a publication. Preserve the author's edits. Leave tools, layouts, configuration, PLAN.md and NEXT.md alone. The finish command ticks the task and inserts any new tasks. Use lower-case filenames with hyphens. Files under work/ and content/ must end in .md and drawings under static/figures/ in .svg. Create static/figures/ if absent. Create missing directories as needed.

## Read economically

Read the task card and STYLE.md. Then follow only the relevant kind below. Use headings or search to locate material. Do not ingest the whole project or re-extract a book each time. Use work/reading.md as an index, work/topics/ for cross-source notes and work/sources/ for individual sources. Browse selectively for bibliographic verification, fresh counterevidence or genuine gaps. Use stable source references in files. Keep chat-specific citations out of the manuscript.

**Scout.** Follow the card. Aim for two to four tightly chosen readings per batch, reusing books and reviews. Locate legal open versions when possible. List searchable titles and section names when pages vary by edition. Keep a compact index of requested, inspected and still-needed items. For every Lit task, start its section in work/reading.md with `## lit-id` using the real ID, then a single line `Upload: ...` with precise titles and sections. The helper displays this line automatically.

**Lit.** Read the topic question, existing notes and the relevant portions of the supplied sources. Start with contents, index and figures. Inspect decisive passages, methods and captions in context. For scans, check the actual page if OCR is dubious. Prefer the original observation for numbers and pedigrees. A review can explain the field. Record when only an abstract or secondary account was available.

For each source worth reusing, create or extend one work/sources/author-year-key.md. Reuse its key throughout. Keep the note short enough to reread. Suggested form follows.

    # Author (year) · Short title
    Full citation, edition, DOI or stable URL. Material actually inspected.
    ## Evidence
    - Printed p. X (PDF p. Y), fig. Z — what was measured, in what population,
      over what interval, result and limits. Chapter(s) that can use it.
    ## Interpretation
    What the authors infer. What assumptions or alternative accounts matter.
    ## Useful detail
    A scene or drawing idea. Optional very short exact quote with checked locator.

In the topic file, write a reusable explanation across sources. Include a mechanism in ordinary language, one telling observation, a contrasting outcome, what remains uncertain and a sketch for a diagram. Cite source keys and locators beside claims. Represent disagreement fairly. Update the index with inspected keys and exact outstanding requests. Put new information in one place and link to it. Avoid long extracts, generic abstracts and PDFs in the project.

**Chapter.** Read relevant topic notes, then only needed source entries. Read the previous ending and next question in PLAN.md. Use 01 as the prose reference once available. Deliver one polished page in content/ with the assigned stem, including its original illustrations where they help. Read it once as the intended reader. Check every load-bearing comparison against the notes. Add full entries for new citations to content/bibliography.md as you go. Append one compact line to work/thread.md giving the chapter's key distinction, diagram and handoff. No separate draft report.

**Review.** Reconstruct the part's argument from the pages and figures before reading the notes. Look for the strongest reason the reader might take away something false. Trace the decisive claim to its source, checking the original where available. Seek missing landmark work, a recent synthesis and serious counterevidence with a focused search. State any access limits. A citation count is never the goal. Fix supported, local mistakes directly, including captions. In work/reviews/TASK-ID.md record a short verdict, what you checked, and only consequential findings with chapter, section, source and action. If sound, say so and move on. For a major gap queue a Lit task, a Repair and a scoped Review only if the inference needs another test. Do not schedule a routine re-review.

**Repair.** Read the named finding and relevant evidence, then fix the affected text, diagram, citations, summary or cross-links together. Mark the finding resolved with the reason. Verify the corrected claim. An author note is a hypothesis to consider.

**Backmatter / Edit.** Follow the assignment. Inspect manuscript pages and figures first, looking up sources only as needed. If late edits introduce citations, update the bibliography in the same round. Keep reports short. Never claim a render or check you did not perform.

## When more work is needed

If a side detail lacks support, omit it or narrow it. If the central explanation depends on unavailable material, save any useful partial result privately in work/ and create **followups.md** at the extracted root. This optional file contains only new task blocks in PLAN.md syntax. It is consumed by make finish. Each new ID must be unique. For example, replace the example wording with an actual source request and exact affected passage.

### [ ] lit-song · Lit · Medium · Check the field pedigree

Extra: Lamichhaney et al., Rapid hybrid speciation in Darwin’s finches, including supplementary material.

Verify the recorded pairings separately from inferences about song. Add locators and what remains uncertain to work/topics/finches.md.

### [ ] repair-song · Repair · Medium · Revisit the mating claim

Extra: None.

Use the new note to correct the account and pedigree in 01 and any dependent text in 07. Check whether the inference about learned song is warranted.

The current session is counted as processed. If its deliverable remains unfinished include an explicit continuation task after the evidence task, with the original filename and remaining instructions. If a requested work is unavailable, offer a substitute or a narrower claim. Avoid asking for the same inaccessible PDF repeatedly. Optional discoveries can go in work/reading.md without adding sessions.

## Return

Run `make finish` once. Return **update.zip** alone as the file, plus a few lines on the result, any limitations, and the next effort and uploads from the command. Keep the book out of chat. The user applies the ZIP locally.
