# Amiga Internals

Hardware documentation for the Commodore Amiga: every model, board, chip and file format, with the sources named on each page.

[![Docs site](https://github.com/RetroCoreLabs/amiga-internals/actions/workflows/docs.yml/badge.svg)](https://github.com/RetroCoreLabs/amiga-internals/actions/workflows/docs.yml)
[![Licence: CC BY 4.0 and MIT](https://img.shields.io/badge/licence-CC%20BY%204.0%20%2B%20MIT-blue)](LICENSE)

[Why it exists](#why-it-exists) · [What you can use it for](#what-you-can-use-it-for) · [Status](#status) · [Quick start](#quick-start) · [Documentation](#documentation)

The site: <https://retrocorelabs.github.io/amiga-internals/>

## Why it exists

Writing an Amiga emulator, repairing a board or reading a disk image all need the same facts: which chip sits at which address, what each register bit does, what happens on each clock, how a track is laid out. Those facts are spread over Commodore manuals, schematics, data sheets and many web pages, and the sources do not always agree.

This repository collects them in one place, organised two ways: from the machine down to its chips, and from each chip up to the machines that carry it. Each page names its sources, and marks the details that no Commodore document gives.

It is written alongside the Amiga machines of the RetroCore emulator. What that work finds out goes in here.

## What you can use it for

- Look up one model: its board revisions, chip list, memory map, clocks, ports and slots.
- Look up one chip: its versions, pins, registers and timing, and which machines have which version.
- Follow one job across the chips: how a floppy track is read, how a picture line is built, how a key press arrives.
- Read or write an image file: ADF, Extended ADF, DMS, IPF, SCP, hard disk files, the Rigid Disk Block, Kickstart ROM files.
- Find the Commodore manual page behind a fact.

## Status

No tagged release yet. The layout was made on 26 December 2026.

- 107 pages are in the site: all models from the Amiga 1000 to the 4000, the chips, the board parts, expansion, file formats and software.
- What a PAL Amiga 500 needs has been tested by running Kickstart and Workbench 1.0 to 3.1.4 in the RetroCore emulator. A PAL Amiga 1200 with Kickstart 3.0 and 3.1 has been run with Workbench 3.1 from floppy and from an IDE hard disk. The other models are sourced but not tested, and nothing was measured on a real machine for these pages; [the status list](src/docs/about/status.md) says how far each part is checked.
- The site is built from `main` on every push, and a broken link stops the build.

## Prerequisites

Only for building the site on your own computer. Reading the pages needs nothing: they are Markdown.

| # | Requirement | Needed for | How to check |
|---|---|---|---|
| 1 | Python 3.12 or newer | MkDocs, and the scripts in `src/eng` | `python3 --version` |
| 2 | The packages in `src/docs-site/requirements.txt` | Building the site | `pip install -r src/docs-site/requirements.txt` |
| 3 | git | The page tree is made from the files git knows | `git --version` |

## Quick start

```bash
git clone https://github.com/RetroCoreLabs/amiga-internals.git
cd amiga-internals
python3 -m venv ~/venvs/amiga-internals-site
~/venvs/amiga-internals-site/bin/pip install -r src/docs-site/requirements.txt
python3 src/eng/gen_nav.py
~/venvs/amiga-internals-site/bin/mkdocs serve -f src/docs-site/mkdocs.yml
```

Then open the address MkDocs prints.

## Building from source

The site is always built to a folder outside the checkout:

```bash
python3 src/eng/gen_nav.py --check
python3 src/eng/check-docs.py
~/venvs/amiga-internals-site/bin/mkdocs build --strict -f src/docs-site/mkdocs.yml -d ~/amiga-internals-site-out
```

## Repository layout

| Path | What it holds |
|---|---|
| `src/docs/` | The pages. `machines`, `chipsets`, `chips`, `components`, `expansion`, `file-formats`, `software`, `reference`, `about` |
| `src/docs-site/` | The site settings. `mkdocs.base.yml` is written by hand, `mkdocs.yml` by `src/eng/gen_nav.py` |
| `src/eng/` | `gen_nav.py` makes the page tree from the files; `check-docs.py` checks links, paths and diagrams |
| `.github/` | The workflow that builds and publishes the site, and the contributing and security pages |

## About the Amiga

The Amiga is a family of home and office computers sold by Commodore from 1985. It has a Motorola 68000-family processor and a set of custom chips that produce the picture and the sound and move disk data without the processor. The models differ in processor, in which version of the custom chips they carry, and in their slots and disk controllers.

## Documentation

- [The site's home page](src/docs/index.md)
- [How facts are sourced](src/docs/about/sourcing.md)
- [What is written and what is planned](src/docs/about/status.md)
- [Other sites with Amiga hardware documentation](src/docs/reference/other-sites.md)

## Contributing

Corrections with a source are welcome. Read [CONTRIBUTING.md](.github/CONTRIBUTING.md) first.

## Licence

Text and diagrams: CC BY 4.0. Scripts: MIT. Material quoted from others stays with its owners. See [LICENSE](LICENSE).
