# Amiga Internals

Hardware documentation for the Commodore Amiga: every model, every board part, every chip and its versions, and every disk and ROM file format, each fact with the place it comes from.

Source, issues and history: [github.com/RetroCoreLabs/amiga-internals](https://github.com/RetroCoreLabs/amiga-internals).

!!! note "Status"
    First written on 26 December 2026 from the sources each page names. What a PAL Amiga 500 needs has been tested with the real Kickstart and Workbench in the RetroCore emulator; the other models have not. [What is written and what is planned](about/status.md) lists every page.

## Two ways in

The same hardware is described from two sides, and the pages link to each other.

```mermaid
flowchart TD
    M["Machines<br/>A1000, A500, A2000, A600, A1200, A3000, A4000"]
    B["Board of one model<br/>revisions, memory map, clocks, ports"]
    S["Chip sets<br/>OCS, ECS, AGA, PAL and NTSC"]
    C["Chips<br/>Agnus, Denise, Paula, CIA, Gary, Gayle ..."]
    V["Versions of one chip<br/>part numbers and what differs"]
    P["Components<br/>floppy drive, keyboard, mouse, serial, printer, sound"]
    X["Expansion<br/>Zorro, PCMCIA, cards"]
    F["File formats<br/>ADF, DMS, IPF, HDF, Kickstart ROM"]

    M --> B
    B --> S
    S --> C
    C --> V
    B --> P
    B --> X
    P --> F

    classDef cpu fill:#1565C0,stroke:#90CAF9,stroke-width:2px,color:#fff
    classDef mem fill:#2E7D32,stroke:#A5D6A7,stroke-width:2px,color:#fff
    classDef act fill:#FFB300,stroke:#E65100,stroke-width:2px,color:#000
    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    classDef out fill:#AD1457,stroke:#F48FB1,stroke-width:2px,color:#fff
    classDef bus fill:#455A64,stroke:#B0BEC5,stroke-width:2px,color:#fff
    classDef disk fill:#7B1FA2,stroke:#CE93D8,stroke-width:2px,color:#fff
    class M cpu
    class B mem
    class S act
    class C,V chip
    class P out
    class X bus
    class F disk
```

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
