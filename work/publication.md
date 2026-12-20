# Publication metadata and reading order

Author-supplied notes (2026-12-21) are the basis for the preface and metadata. Author biography also checked against https://jasonbrownlee.me/ (2026-12-21); homepage describes his background, degrees, technical writing and open-ended evolutionary algorithm research. No additional personal history inferred.

## Metadata for book.yaml

- Title: How New Species Form
- Author: Jason Brownlee
- Language: en-AU
- Copyright: © 2026 Jason Brownlee (credited holder/year supplied by author)
- Website: https://JasonBrownlee.me/
- Contact: jason.brownlee05@gmail.com
- Online book: https://jasonbrownlee.me/HowNewSpeciesForm
- Materials: https://github.com/Jason2Brownlee/HowNewSpeciesForm
- Subtitle: undecided; omit by default.
- Publisher/imprint, edition statement, exact release date: unknown; omit rather than invent.
- ISBN: intentionally omitted at author's request. Do not insert a placeholder; revisit only if distribution requires it.
- Licence/reuse terms: unspecified; do not infer from public repository or copyright notice. Do not assert blanket rights in third-party material.
- AI disclosure: use the sentence in content/copyright.md verbatim. Platform declarations are separate.

## Publication order

Generated title page (title and author only); copyright page (content/copyright.md); preface (content/preface.md); generated contents; Parts I–IV and chapters 01–15 in existing order; bibliography; further reading; about the author (content/about-author.md). No acknowledgements, dedication, glossary or index. The preface is intentionally short and the computational motivation stays in it rather than in the scientific chapters.

For PDF, use unnumbered title/copyright pages and Roman front-matter pagination where appropriate, Arabic numbering from chapter 1, and unnumbered backmatter headings. EPUB should use semantic front/back matter and generated navigation without print page numbers or blank recto pages. Title and contents generation are publication-only. The copyright page remains at the end of the Hugo reading copy; the preface precedes chapter 1 (negative weight avoids Hugo's special handling of zero weight). The author page follows existing backmatter. Explicit merge order must override Hugo weights for copyright. Do not merge the home page as a chapter.

## Decisions and handoff to publication-build

- Use the title alone in place of the Hugo header label “An illustrated monograph”. Existing layout is fixed under the session updater; adjust locally or include the exact layout change in the production bundle, not update.zip. The current homepage groups non-chapter pages under “Reading and Sources”; give the preface its own front-matter entry without that label. Preserve chapter numbering and navigation.
- Add homepage links for EPUB and PDF downloads when actual files and paths are known; add Amazon link only once a real listing exists. No dead links or invented destinations. Provide the website change separately with the production bundle and document deployment paths. Keep the current home page usable in the meantime.
- Confirm cover treatment, any desired subtitle/imprint/edition, licence and any platform-required identifier before release. Default to omission for optional unknowns and a clearly marked proof where necessary. Verify KDP requirements in the build task; no ISBN is to be invented.

## Build handoff (publication-build)

Completed `production.zip` separately from the updater: unzip into the book root, then `make -C build` (or `paperback`, `screen`, `epub` targets). See `build/README.md` for dependencies, configuration, optional site patch and official KDP links. The canonical manuscript is unchanged. One Python merge validates the explicit order of 20 pages and all relrefs, local figure links and assets; a small Lua filter keeps the 22 captions and alt texts distinct. Shared LaTeX style, target YAML and EPUB CSS are independently editable. The EPUB has a distinct top-level Back matter after Part IV and its own visible contents after preface; the cover config is commented out. Preview outputs are paperback 129 pages (6×9, no bleed, mirrored margins 0.8/0.65 in), screen 104 pages (Letter, clickable), and EPUB3. All three built locally (Pandoc 3.1.11.1, XeLaTeX, Inkscape 1.4); a missing minus glyph was fixed. Minimal representative rendering only; no formal PDF/EPUB checking suite, at author's request. Inkscape emitted nonfatal GTK warnings. Hugo unavailable, so optional `build/site.patch` is not rendered or applied. Print proof has embedded font subsets and disabled bookmarks/links; not PDF/X-certified or KDP-approved. KDP officially recommends fully embedded fonts and PDF/X, and requires separate AI-generated content declaration for generated text and images even if edited. See README links, including margins and cover calculation. KDP rounds odd page counts up; final paper/cover/ISBN and rights decisions remain. No ISBN invented, no cover supplied, no invented Amazon link. Keep final task focused on the author's layout feedback and remaining release decisions, not a formal checking programme unless requested. Upload new project.zip, production.zip (or edited build sources), local proofs if changed, and optional cover/layout notes; no publications.

## Final local proof

Author approved layout. Supplied local 129-page paperback, 104-page screen PDF and EPUB checked; see work/reviews/publication-proof.md for observed checks, limitations and separate cover specifications. Keep current production files unchanged. Remaining work is author-controlled cover and distribution setup, EPUBCheck and platform acceptance, not manuscript revision.
