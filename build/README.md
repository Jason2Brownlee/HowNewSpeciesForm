# Publication build

Extract `production.zip` into the original book root (alongside `content/`, `static/` and the existing Makefile). Apply `update.zip` separately with the existing round updater. No new dependencies for Hugo. This folder is deliberately outside the round updater.

## Build

Requires Python 3.11+, GNU Make, Pandoc 3.1.11+ (native Figure API), Inkscape 1.2+, XeLaTeX and the Noto Serif/Sans families. On recent Debian/Ubuntu:

```sh
sudo apt install python3 make pandoc inkscape texlive-xetex texlive-latex-extra fonts-noto-core fonts-croscore
pandoc --version
```

If the packaged Pandoc is older, install the current release from https://pandoc.org/installing.html. On macOS, install Python and Pandoc/Inkscape with `brew install python pandoc` and `brew install --cask inkscape mactex`; ensure `inkscape` and `/Library/TeX/texbin` are on PATH. Install Noto Sans/Serif from https://fonts.google.com/noto (and Arial or a compatible substitute for diagram labels). No Python packages required.

From the book root:

```sh
make -C build             # all three formats
make -C build paperback   # 6×9 KDP interior PDF
make -C build screen      # US Letter PDF
make -C build epub        # EPUB3
make -C build clean       # remove generated output
```

`build/out/` is disposable. The archive includes three built proofs; the merged Markdown and image derivatives regenerate automatically. No formal PDF/EPUB validation targets. A missing tool, broken internal link, duplicate ID, missing asset or unsupported shortcode stops the build. A missing TeX package/font appears in the XeLaTeX error. All paths are relative to the root; `python3 build/merge.py paperback --source-only` also works to generate a merged source without Pandoc. The two PDF targets share `out/book.md`; EPUB uses `out/epub.md`. Original SVGs remain in `static/figures/`; Inkscape exports vector PDF with outlined labels and 2160-pixel-wide PNG for reader compatibility. Caption and alt text remain distinct through `figure.lua`. Tables and author–year references remain ordinary Markdown.

## Change the appearance

- `book.yaml`: title, author, language, rights; optional fields commented out. Copyright and AI disclosure are canonical in `content/copyright.md`.
- `paperback.yaml` and `screen.yaml`: page geometry, type size, line spacing, fonts. `book.tex` is the compact shared Pandoc template and `style.tex` the shared LaTeX appearance (including title page, captions and heading hierarchy). The paperback has no bleed; screen links are active, paperback links/bookmarks disabled.
- `epub.yaml` and `epub.css`: reflowable EPUB, native navigation plus visible contents after preface. Back matter is a distinct top-level group, not nested under Part IV. When cover is supplied, put `cover.jpg` in `build/` and uncomment `epub-cover-image`. The cover is not included in the paperback interior.
- `merge.py`: explicit order, namespaced anchors, chapter numbering and print-only structural commands. Update the order when adding or renaming canonical pages. No duplicate manuscript to edit.

## Optional Hugo handoff

`site.patch` is optional and separate from the updater; review then apply from root with `git apply build/site.patch` (or `patch -p1 < build/site.patch`). It changes the homepage header to the title, shows preface before Part I, and adds links only when the corresponding files exist. Hugo was not installed here, so the patch has not been rendered. After approving the proofs, deploy the two reading editions with:

```sh
mkdir -p static/downloads
cp build/out/book.epub build/out/screen.pdf static/downloads/
hugo
```

Do not deploy proofs as released editions. No Amazon link until a listing exists.

## Proof and KDP handoff

These are **proofs**, not approved upload files. Generated using Pandoc 3.1.11.1, XeLaTeX and Inkscape 1.4. Paperback: 129 pages, 432 × 648 PDF points, 11 pt body; screen: 104 pages, 612 × 792 points, 12 pt body. EPUB: no cover by request. No paper size manipulation to reach page-count target. Source diagrams are monochrome. Font subsets are embedded in the PDF; the print file is ordinary PDF, not certified PDF/X. KDP prefers fully embedded fonts and PDF/X-1a; do not claim acceptance. KDP may round the page count to 130. Confirm final trim, paper stock, page count, actual cover dimensions, assigned paperback ISBN (KDP free or own), optional imprint and publishing rights before release. Cover must be a separate full-wrap PDF; use the KDP cover calculator after final pagination and paper choice. No guessed cover or ISBN. Printed AI disclosure does not replace KDP's submission declaration: declare AI-generated text and illustrations based on how this book was drafted, even if subsequently edited; the eventual cover is a separate image decision.

Official KDP guidance consulted 21 December 2026:

- Trim/margins: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 — 6×9 no bleed; for 24–150 pages inner margin at least 0.375 in, outer/top/bottom at least 0.25 in. Our 0.8/0.65/0.75/0.8 in margins exceed these.
- File settings: https://kdp.amazon.com/en_US/help/topic/G202145060 — single pages, embedded fonts/images, no print marks, comments, bookmarks or annotations; PDF/X preferred. Diagram line weight recommendation 0.75 pt and 7 pt minimum type are release considerations for dense figures. No formal output checks were requested.
- Cover/pagination: https://kdp.amazon.com/en_US/help/topic/G201857950 — white paper spine = final even page count × 0.002252 in; cream × 0.0025 in. At 130 pages this would be about 0.293/0.325 in respectively; recalculate after final layout.
- AI: https://kdp.amazon.com/en_US/help/topic/G200672390 — separately declare generated content, even when substantially edited.
- ISBN: https://kdp.amazon.com/en_US/help/topic/G201097560 — paperback requires an ISBN; Kindle ebook does not.
