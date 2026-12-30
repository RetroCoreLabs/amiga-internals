# Amiga Internals

Hardware documentation for the Commodore Amiga: every model, every board part, every chip and its versions, and every disk and ROM file format, each fact with the place it comes from.

Source, issues and history: [github.com/RetroCoreLabs/amiga-internals](https://github.com/RetroCoreLabs/amiga-internals).

!!! note "Status"
    First written on 26 December 2026 from the sources each page names. What a PAL Amiga 500 needs has been tested with the real Kickstart and Workbench in the RetroCore emulator; the other models have not. [What is written and what is planned](about/status.md) lists every page.

## Two ways in

The same hardware is described from two sides, and the pages link to each other.

![A machine has a board. The board leads to its chip set, the chips and their versions, to the components with their file formats, and to the expansion.](assets/figures/site-map.svg)

- **From the machine:** start at [Machines](machines/index.md), pick a model, and read down: which board revisions exist, which chip set and chips each has, its memory map, clocks, ports and slots.
- **From the chip:** start at [Chips](chips/index.md), pick a chip, and read its registers, pins, timing and versions, and which machines carry which version.

## Sections

- [Machines](machines/index.md): each model and its variants.
- [Chip sets](chipsets/index.md): which chips make up OCS, ECS and AGA, the mixed sets, PAL and NTSC.
- [Chips](chips/index.md): one page per chip, with all its versions.
- [Components](components/index.md): the parts of the board and what is plugged into it, and how they work together.
- [Expansion](expansion/index.md): Zorro, PCMCIA, the CPU slot, and cards.
- [File formats](file-formats/index.md): floppy, hard disk, ROM and tape image files, byte by byte.
- [Software](software/index.md): Kickstart versions and what each needs from the hardware.
- [Reference](reference/index.md): manuals, other sites, and word list.
- [About](about/index.md): how facts are sourced, how a page is laid out, and the status list.
