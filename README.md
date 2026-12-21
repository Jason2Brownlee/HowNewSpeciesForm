# How New Species Form

**[Read the book online or download it](https://jasonbrownlee.me/HowNewSpeciesForm/)**

By Jason Brownlee

## About the book

How does one population become two, and what prevents them from becoming one again?

This short, illustrated book explores how nature generates and maintains diversity. It brings together observations of living populations, biological mechanisms and simple models of speciation, from the first stages of separation to adaptive radiation and the merging of species. It is written for curious readers without formal training in biology.

Read online chapter by chapter, or visit the book homepage for the EPUB and paperback PDF when available.

## Why and how it was made

The book grew out of my interest in evolutionary algorithms and the question of how nature continually generates and maintains diversity. I wanted to understand the biology on its own terms.

It was developed with ChatGPT through a series of literature, writing, review and editing sessions. Generative AI was used to draft text and create illustrations. Research notes, references and the editorial workflow are retained in this repository. The book is written in Markdown, illustrated with SVG diagrams, published online with Hugo and typeset using Pandoc and LaTeX.

## Repository structure

| Path | Contents |
| --- | --- |
| `content/` | Book chapters, preface, bibliography and other pages |
| `static/` | Illustrations, stylesheet and staged book downloads |
| `layouts/`, `hugo.toml` | Hugo templates and site configuration |
| `build/` | Publication build sources and generated editions (`build/out/`) |
| `work/` | Literature notes, research and editorial reviews |
| `tools/` | Writing workflow and download staging helpers |
| `PLAN.md`, `STYLE.md`, `WORK.md` | Writing plan, house style and session instructions |
| `Makefile` | Common development and publication commands |

## Build and preview

Use Make, Python 3.9+ and Hugo. Building the book editions also requires the publication tools described in `build/README.md`, including Pandoc and XeLaTeX.

```sh
make books      # Build publication editions
make site       # Stage EPUB and paperback PDF, then build the website
make preview    # Preview the website at http://localhost:8888/
```

Publish the contents of `public/` to the book's web hosting location. The EPUB and paperback PDF are copied from `build/out/` to `static/downloads/` and included in the generated site. `make downloads` stages the editions without building the site. If the output filenames differ, supply `EPUB_FILE` and `PRINT_PDF` explicitly. For a website-only build without staging downloads, run `hugo` directly.

The original writing workflow is retained for reference: `make` (or `make next`) shows the current task, `make zip` packages a writing session, and `make apply` applies its returned update ZIP. `make finish` is for the extracted session copy only. The writing plan is complete.

Copyright © 2026 Jason Brownlee.
