# Amiga Unix

Amiga Unix (often called "Amix") is Commodore's version of AT&T Unix System V Release 4 for the Amiga, from 1990. It does not run on top of Kickstart. It starts from its own boot floppy and then uses the hardware directly, so it is a hard test for a model of an Amiga 3000: it needs the memory management unit, the floating point unit and the SCSI controller to be right.

Almost everything on this page comes from the Amiga Unix wiki at [amigaunix.com](https://www.amigaunix.com/). The page of the wiki is named beside each part.

## Machines

| Machine | What |
|---|---|
| Amiga 2500UX | One of the two models Commodore sold for Amiga Unix. |
| Amiga 3000UX | The other one. The same machine as a normal Amiga 3000, with a "3000UX" badge, a 200 MB hard disk, at least 8 MB of fast memory, and Amiga Unix already installed. The A2065 network card and the A3070 tape drive were common extras. |
| Any other Amiga | Works if it meets the needs in the next section. |

Sources: Amiga Unix wiki, [home page](https://www.amigaunix.com/doku.php/home) and [Compatible hardware](https://www.amigaunix.com/doku.php/requirements).

## What it needs

| Part | Need |
|---|---|
| Processor | A full 68020 or 68030 **with** memory management unit (MMU) and floating point unit (FPU). |
| Processors that do not work | 68000; 68020 or 68030 without FPU; 68040; 68060. |
| Disk controller | The SCSI controller on the Amiga 3000 main board, or an A2090 or A2091 card. |
| Hard disk | SCSI. The smallest install of version 2.1 takes less than 70 MB; everything on the tape takes about 300 MB. Drives up to at least 4 GB work. Partitions should stay near 1 GB at most. |
| Fast memory | The kernel only knows 4 to 16 MB of fast memory. With more than 16 MB the kernel gets the address of the SCSI controller wrong. 32-bit memory beyond that is said to be ignored. |
| Chip memory | The wiki's set-up uses 2 MB. |
| Kickstart | Not needed to run Amiga Unix. A machine that loads Kickstart from disk does not have to load it first. The wiki uses an Amiga 3000 ROM, 2.04 (37.175) or 3.1 (40.68). |
| Chipset | The wiki's set-up uses ECS with the Amiga 3000 extras. |

Sources: Amiga Unix wiki, [Compatible hardware](https://www.amigaunix.com/doku.php/requirements) and [Installation](https://www.amigaunix.com/doku.php/installation).

The Amiga 3000 SCSI controller, the processor's MMU and the FPU are not described on this site yet. The cards are: [A2091](../expansion/cards/a2091-a590.md), [A2090](../expansion/cards/a2090.md).

## The new version of 2026, and which machines it adds

![Without a memory management unit there is no Unix: that rules out the Amiga 1200 and the Amiga 4000/030 as sold. A 68030 with floating point runs Commodore's version on the SCSI of the Amiga 3000, the A2090 or the A2091, and otherwise only the new version. A 68040 or 68060 runs only the new version.](../assets/figures/amiga-unix-machines.svg)

Everything else on this page is about Commodore's own version. In September 2026 a group of hobby programmers brought out a changed version, [amigaux.org](https://amigaux.org/). It has nothing to do with Commodore. It has a second kernel for the 68040 and 68060, and new drivers, among them one for the IDE port of the Amiga 1200 and Amiga 4000.

| Machine | Commodore's 2.1 | The new version, 1.1 |
|---|---|---|
| Amiga 3000 | yes | yes, tested by the makers in an emulator |
| Amiga 4000/030 as sold | no | **no: its 68EC030 has no MMU** |
| Amiga 4000 with a card with a full 68030 and a 68881 or 68882 | not known | yes with an A4091 SCSI card, tested in an emulator |
| Amiga 4000/040 | no, the kernel does not know the 68040 | the kernel runs on a 68040, but this machine is listed as untested |
| Amiga 1200 as sold | no: its 68EC020 has no MMU | no, for the same reason |
| Amiga 1200 with a 68030 card with MMU | not known | yes, tested in an emulator with a Blizzard 1230 III and 32 MB. Not yet with a Blizzard 1230 IV |

The new version needs at least one block of fast memory below 1 GB (`$40000000`), and it uses 128 MB at most on a 68040 or 68060.

It also starts from a hard disk on the IDE port, so it does not need a SCSI controller.

Sources: amigaux.org, [Supported hardware](https://amigaux.org/hardware/) and [home page](https://amigaux.org/), version 1.1.6, read on 30 December 2026; The Register, [22 September 2026](https://www.theregister.com/a/5297805).

## Cards and devices with drivers in the kernel

| Device | Use | Notes |
|---|---|---|
| Amiga 3000 main board SCSI | disks and tape | |
| [A2090](../expansion/cards/a2090.md), [A2091](../expansion/cards/a2091-a590.md) | disks and tape | |
| [A2065](../expansion/cards/a2065.md) Ethernet card | network | The only network card that works without extra drivers. The Ameristar AE2000 is the same card. The network device is called `aen0`. |
| [A2410](../expansion/cards/a2410.md) graphics card | colour X Window display | 8 bits for each dot. Without it (or another display) X is black and white only. Started with `olinit -- -tiga` for 1024 × 768 or `olinit -- -tiga -tm 3` for 800 × 600. |
| [A2232](../expansion/cards/a2232.md) serial card | terminals | Seven ports on each card. |
| A3070 tape drive | install and backup | External SCSI tape drive for 150 MB QIC cartridges (also reads the 120 MB kind). |
| A2024 monitor | high resolution black and white display | Switched on or off with the `A2024` command. |

Known not to work: the A2060 ARCnet card, some Zorro II memory cards (ADSG ProRAM 2000 with version 1.1), the DKB 3128 Zorro III memory card (version 2.1). Amiga Unix cannot use Zorro III cards: its memory handling does not know them.

More drivers (Village Tronic Ariadne Ethernet, GVP SCSI, several graphics cards in Zorro II mode) came later on the "Gateway! Volume 2" CD and are not part of Commodore's product.

Sources: Amiga Unix wiki, [Compatible hardware](https://www.amigaunix.com/doku.php/requirements), [Networking](https://www.amigaunix.com/doku.php/networking), [X11](https://www.amigaunix.com/doku.php/x11), [A2232](https://www.amigaunix.com/doku.php/a2232), [Tape](https://www.amigaunix.com/doku.php/tape-creation), [History](https://www.amigaunix.com/doku.php/history).

## SCSI numbers that are fixed

| Device | SCSI ID |
|---|---|
| Install tape | 4 |
| Hard disk to install on | 6 |

The install script has these numbers built in. It looks nowhere else for the tape.

Tape drives that work: the Commodore A3070; Caliper, Sankyo and Wangtek QIC-150 drives (Wangtek 5150ES and Sankyo CP-150SE checked by users); the Archive Viper 150 MB after typing `viper_kludge` at the first install prompt. The Tandberg TDC4120 does not work.

Sources: Amiga Unix wiki, [Installation](https://www.amigaunix.com/doku.php/installation) and [Tape](https://www.amigaunix.com/doku.php/tape-creation).

## Install media

Version 2.1 comes as:

| Medium | What |
|---|---|
| Boot floppy | 720 KB. The machine starts from it. |
| Root floppy | 720 KB. Asked for after the boot floppy. It holds the small file system the install script runs from. |
| Install tape | QIC cartridge, about 100 MB of data for version 2.1. A row of files written one after the other with a block size of 32 KB. The first file holds `Version` and `List`; `List` gives the order of the rest. Version 2.1 uses the high density tape device, earlier versions the low density one. |
| Patch disk | Floppy that brings 2.1 up to patch level 2a, with kernel 2.1c. It is a shell script with the packed files after it, read straight from the raw floppy. |

The floppies are 720 KB, which is not the Amiga's normal 880 KB format. The tape as a file is on the [Amiga Unix tape](../file-formats/amiga-unix-tape.md) page.

**Not known:** how the 720 KB boot floppy is laid out on disk (track format, and how the machine gets from the Kickstart floppy boot to the Unix kernel). Looking at the boot floppy image block by block would settle it.

Sources: Amiga Unix wiki, [Installation](https://www.amigaunix.com/doku.php/installation), [Tape](https://www.amigaunix.com/doku.php/tape-creation), [Patch disk](https://www.amigaunix.com/doku.php/patch-disk).

## How an install goes

1. Start from the boot floppy. Swap to the root floppy when asked.
2. Choose language, then "install".
3. The script reads the tape at SCSI ID 4 and looks for a Unix partition table on the disks. If there is none, it makes one.
4. Choose the file system type (`s5` is the default; the wiki says to take `ufs`).
5. Choose which packages to install. The tape is wound to and fro once, then read. The manual says the standard install takes about an hour.
6. The kernel is patched. Restart the machine without the floppies and the tape.
7. On first start: machine name, network addresses (only asked with a network card), time zone, date, passwords, and questions about a high resolution monitor and a colour graphics card.

The date question cannot take a year after 1999. A fixed clock program is on the wiki.

Source: Amiga Unix wiki, [Installation](https://www.amigaunix.com/doku.php/installation).

## Device names inside Amiga Unix

| Device | Name |
|---|---|
| Network card | `aen0` |
| Serial card ports, first card | `/dev/term/ql00` to `/dev/term/ql06` |
| Tape at SCSI ID 4 | `/dev/rmt/4` (low density), `/dev/rmt/4h` (high density); with `n` at the end the tape is not wound back after use |
| Floppy drive | `/dev/dsk/fd0` |

Sources: Amiga Unix wiki, [Networking](https://www.amigaunix.com/doku.php/networking), [A2232](https://www.amigaunix.com/doku.php/a2232), [Tape](https://www.amigaunix.com/doku.php/tape-creation), [Patch disk](https://www.amigaunix.com/doku.php/patch-disk).

## Versions

The wiki names versions 1.1, 2.0, 2.02, 2.1 and the patched 2.1 ("2.1p2a", kernel 2.1c). 2.1 with the patch disk is the last one.

**Not known:** the full list of versions with dates. Commodore's release notes would settle it.

Sources: Amiga Unix wiki, [Compatible hardware](https://www.amigaunix.com/doku.php/requirements), [Patch disk](https://www.amigaunix.com/doku.php/patch-disk), [home page](https://www.amigaunix.com/doku.php/home).

## Background

- The code is based on AT&T's System V Release 4 for the 3B2 computer, not on the 68000 version, according to people quoted on the wiki.
- Amiga Unix does not run AmigaOS programs and makes little use of the Amiga's picture and sound chips.
- Commodore stopped supporting it before the company closed in 1994.

Source: Amiga Unix wiki, [History](https://www.amigaunix.com/doku.php/history).

## Manuals

"Learning Amiga Unix", "Installing Amiga Unix" and "Using Amiga Unix" are Commodore's manuals. The wiki's [box and manuals page](https://www.amigaunix.com/doku.php/boxed) links to scans. See also [Manuals](../reference/manuals.md).

## What a model of the machine must get right

For Commodore's own version:

- A 68030 or 68020 with a working MMU and FPU (the wiki's set-up: 68030 with MMU and 68882).
- The SCSI controller with a disk at ID 6 and a tape drive at ID 4. The tape must behave as a tape: files one after the other, 32 KB blocks, winding back.
- Floppy drive reading 720 KB disks.
- 4 to 16 MB of fast memory at the place an Amiga 3000 has it.
- For a network: the A2065. For colour X: the A2410. For terminals: the A2232.

## Sources

- Amiga Unix wiki, [amigaunix.com](https://www.amigaunix.com/): home page, Compatible hardware, Installation, Creating an installation tape, Networking, A2232, X11, Patch disk, History, Box and manuals.
