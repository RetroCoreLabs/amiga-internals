# Contributing

## What is welcome

- A correction to a fact, with the source that shows it.
- A new page from the planned lists, following the page layout of its section.
- A measurement or test result from a real machine, with what was run and what was seen.

## The one rule

A new fact comes with its source. The full rule is in `src/docs/about/sourcing.md`. A change that adds a fact without a source will be sent back.

Do not add ROM images, disk images or scanned manuals. Link to where they can be found.

## Where things go

- A page about one model goes under `src/docs/machines/<model>/`.
- A page about one chip goes under `src/docs/chips/<chip>/`, with one page per version beside the chip's own page.
- A page that follows one job across several chips goes under `src/docs/components/`.
- A file format goes under `src/docs/file-formats/`.

Each section's `index.md` says what a page of that kind must hold.

## Writing

- Plain, everyday English. Short sentences.
- The first line of a page is its `# ` heading. That heading is the page's name in the menu.
- Hex numbers with `$` or `0x`. Decimal numbers plain.
- Diagrams are SVG pictures under `src/docs/assets/`, written by a script in `src/eng/`: `gen_page_figures.py` for the hardware pages, `gen_whdload_figures.py` for the WHDLoad pages, `svg_figure.py` for what both use. Change the script and run it, never the SVG. A new diagram may start as Mermaid. The colours and their meanings are in [DIAGRAM-COLOURS.md](DIAGRAM-COLOURS.md).
- Paths relative to the repository root. Never a path from your own computer.

## Before you send a change

From the repository root:

```bash
python3 src/eng/gen_nav.py
python3 src/eng/check-docs.py
mkdocs build --strict -f src/docs-site/mkdocs.yml -d ~/amiga-internals-site-out
```

`gen_nav.py` writes the menu (`src/docs-site/mkdocs.yml`) from the files. Commit that file together with a new or renamed page. All three commands must end without a warning.

## Submitting a change

Branch off `main`, make one change per pull request, and say in the description which source each new fact comes from.
