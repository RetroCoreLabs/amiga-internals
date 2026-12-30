# Higher resolutions and graphics cards

This page answers two questions: how sharp a picture the Amiga's own chips can make, and what a graphics card adds.

## What the Amiga's own chips can do

![Left, the Amiga's own chips: 640 by 256, 640 by 480 and 1280 by 512 interlaced. Right, graphics cards: 800 by 600, 1024 by 768, 1152 by 864 interlaced, 1280 by 1024 and 1600 by 1200.](../../assets/figures/resolutions.svg)

| Mode | Dots | Colours, ECS | Colours, AGA | Monitor |
|---|---|---|---|---|
| High resolution, PAL | 640 × 256, or 640 × 512 interlaced | 16 | 256 | any |
| SuperHires, PAL | 1280 × 256, or 1280 × 512 interlaced | 4 | 256 | any |
| Productivity | 640 × 480, not interlaced | 4 | 256 | one that follows the VGA line rate |

NTSC has 200 lines where PAL has 256. The numbers are for a normal picture; a program can also use part of the border.

Interlace doubles the lines by drawing the odd and the even ones in turn, so thin lines flicker.

So the sharpest picture of a normal Amiga 1200 or Amiga 4000 is **1280 × 512 in 256 colours, interlaced**. Its dots are much narrower than they are tall. Of the modes in the table, 640 × 480 is the sharpest without flicker.

Sources: [ECS](../../chipsets/ecs.md), "New display modes"; [AGA](../../chipsets/aga.md), the tables of planes for each resolution; [Video output](../../components/video.md) for interlace.

## What a graphics card does

![Workbench and programs that draw through AmigaOS go through the driver to the graphics card. Games that write to the custom chips come out of the video plug, and that picture goes through the card too. A switch on the card gives one of the two to the monitor.](../../assets/figures/graphics-card-path.svg)

A graphics card has its own picture memory and its own video chip, usually one made for PCs. The custom chips have no part in it. A driver sends AmigaOS's drawing to the card. The two driver systems most cards have are Picasso96 and CyberGraphX.

This works for Workbench and for programs that draw through AmigaOS. **Games and demos that write to the custom chips do not gain anything**: they still come out of the normal video plug. That is why many cards have a pass-through: the Amiga's own picture goes into the card, and a switch on the card chooses which one the monitor gets.

## Three well-known cards

| | Picasso II | Picasso IV | CyberVision 64 |
|---|---|---|---|
| Maker, year | Village Tronic, 1993 | Village Tronic, 1996 | phase5, 1995 |
| Slot | Zorro II | Zorro II or Zorro III, found by the card | Zorro III |
| Listed for | Amiga 2000, 3000, 4000 | Amiga 2000, 3000, 4000 | Amiga 3000, 4000 |
| Video chip | Cirrus Logic GD5426 or GD5428 | Cirrus Logic GD5446 | S3 Trio64 (86C764) |
| Memory | 1 or 2 MB | 4 MB | 2 or 4 MB |
| 256 colours | 1600 × 1280 interlaced | | 1600 × 1200 |
| 65,536 colours | 1152 × 864 interlaced | 1600 × 1200 interlaced | 1280 × 1024 |
| 16 million colours | 800 × 600 | 1280 × 1024 | 1024 × 768 |
| Drivers | Picasso96, CyberGraphX | Picasso96, CyberGraphX | Picasso96, CyberGraphX |
| Autoconfig maker | 2167 (`$0877`) | 2167 (`$0877`) | 8512 (`$2140`) |
| Products | 11, 12, 13 | 21, 22, 23, 24 | 34 |

The Picasso II+ of 1996 is a Picasso II with the GD5428 and 2 MB.

The Amiga 1200 has no Zorro slot. It needs a Zorro bus board from another maker for these cards, or a processor card with a graphics connector; see [CyberVision PPC and BlizzardVision PPC](cybervision-ppc.md). Commodore's own [A2410](a2410.md) is another kind of card, made for Amiga Unix.

Sources: Amiga Hardware Database, [Picasso II](https://amiga.resource.cx/exp/picasso2), [Picasso II+](https://amiga.resource.cx/exp/picasso2plus), [Picasso IV](https://amiga.resource.cx/exp/picasso4), [CyberVision 64](https://amiga.resource.cx/exp/cybervision64); Linux kernel source, `include/uapi/linux/zorro_ids.h` (maker and product numbers).

## The Picasso II as software sees it

The card shows itself as two cards in the Autoconfig chain:

| Product | What |
|---|---|
| 11 | The picture memory |
| 12 | The registers of the video chip |
| 13 | The card in "segmented" mode |

- The whole picture memory lies in the 8 MB area for Zorro II memory. With 2 MB on the card, 6 MB are left for fast memory. With 8 MB of Zorro II fast memory in the machine the card must run in segmented mode, which is slower.
- The registers are those of a VGA chip with the Cirrus additions, at their normal PC port addresses counted from the start of the register card. The chip tells which one it is in register `$27` of the CRT controller: the value shifted right by 2 is `$24` for a GD5426 and `$26` for a GD5428.
- A Picasso II+ has the Autoconfig serial number `$00100000`.
- The chip needs no wake-up. One write switches the monitor between the Amiga's picture and the card's.
- The NetBSD driver lets the dot clock go up to 86 MHz.

Sources: Amiga Hardware Database, Picasso II (memory and segmented mode); Linux `zorro_ids.h` (names of the three products); NetBSD source, [`sys/arch/amiga/dev/grf_cl.c`](https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/dev/grf_cl.c) and `grf_clreg.h` (the rest).

**Not known** on this page: how the segmented mode is switched, whether the card uses an interrupt, and the size of the register card. The English user manual on the Picasso II page above and the card's identity bytes would settle it.

## Sources

- Amiga Hardware Database, the four card pages, read on 30 December 2026.
- NetBSD source, `sys/arch/amiga/dev/grf_cl.c` and `grf_clreg.h`.
- Linux kernel source, `include/uapi/linux/zorro_ids.h`.
