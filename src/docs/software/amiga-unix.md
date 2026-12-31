# Amiga Unix

Amiga Unix (often called "Amix") is Commodore's version of AT&T Unix System V Release 4 for the Amiga, from 1990. It does not run on top of Kickstart. It starts from its own boot floppy and then uses the hardware directly, so it is a hard test for a model of an Amiga 3000: it needs the memory management unit, the floating point unit and the SCSI controller to be right.

Almost everything on this page comes from the Amiga Unix wiki at [amigaunix.com](https://www.amigaunix.com/). The page of the wiki is named beside each part.

## Machines

| Machine | What |
|---|---|
| Amiga 2500UX | One of the two models Commodore sold for Amiga Unix. |
| Amiga 3000UX | The other one. The same machine as a normal Amiga 3000, with a "3000UX" badge, a 200 MB hard disk, at least 8 MB of fast memory, and Amiga Unix already installed. The A2065 network card and the A3070 tape drive were common extras. |
| Any other Amiga | Works if it meets the needs in the next section. Not an Amiga 4000: the kernel takes it for an Amiga 3000 and uses a SCSI controller that is not there. |

Sources: Amiga Unix wiki, [home page](https://www.amigaunix.com/doku.php/home) and [Compatible hardware](https://www.amigaunix.com/doku.php/requirements).

## What it needs

| Part | Need |
|---|---|
| Processor | A full 68020 or 68030 **with** memory management unit (MMU) and floating point unit (FPU). |
| Processors that do not work | 68000; 68020 or 68030 without FPU; 68040; 68060. |
| Disk controller | The SCSI controller on the Amiga 3000 main board, or an A2090 or A2091 card. |
| Hard disk | SCSI. The smallest install of version 2.1 takes less than 70 MB; everything on the tape takes about 300 MB. Drives up to at least 4 GB work. Partitions should stay near 1 GB at most. |
| Fast memory | 4 to 16 MB. With more than 16 MB on the board of an Amiga 3000 the kernel does not find the SCSI controller. The reason is [how the kernel knows an Amiga 3000](amiga-unix-amigaux.md#how-commodores-kernel-knows-an-amiga-3000). |
| Chip memory | The wiki's set-up uses 2 MB. |
| Kickstart | Not needed to run Amiga Unix. A machine that loads Kickstart from disk does not have to load it first. The wiki uses an Amiga 3000 ROM, 2.04 (37.175) or 3.1 (40.68). |
| Chipset | The wiki's set-up uses ECS with the Amiga 3000 extras. |

Sources: Amiga Unix wiki, [Compatible hardware](https://www.amigaunix.com/doku.php/requirements) and [Installation](https://www.amigaunix.com/doku.php/installation).

The Amiga 3000 SCSI controller is a [WD33C93](../chips/wd33c93/index.md) with its data mover. The cards are: [A2091](../expansion/cards/a2091-a590.md), [A2090](../expansion/cards/a2090.md).

## The version for newer Amigas

Everything on this page is about Commodore's own version. A changed version, made by hobby programmers, also runs on an Amiga 1200 or 4000 with the right processor, from the IDE port too. It has a page of its own: [Amiga Unix on more Amigas](amiga-unix-amigaux.md). That page also explains why Unix needs the parts in the table above.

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

### What the tape driver asks for

Each time a program opens the tape, the kernel sends REQUEST SENSE and asks for 14 bytes. Two of them hold the state of the drive in the form of the older QIC-02 tape interface:

| Byte | Bit | Name | Meaning | What the kernel does |
|---|---|---|---|---|
| 8 | 6 | CNI | No cartridge in the drive | The open fails (error 6) |
| 8 | 4 | WRP | Write protected | An open for writing fails (error 30) |
| 9 | 3 | BOM | The tape stands at its beginning | It forgets the state of the tape and sets the density again (MODE SELECT) |

After every rewind the driver refuses all reads until an open has found BOM set. A drive that leaves the bit 0 can be read once, up to the first rewind; every read after that gives an I/O error, and no command reaches the drive.

This is why the choice of drive matters. The Wangtek drives have the bits. The Archive Viper has zeros there, and that fits the special word it needs.

The error report itself is given once. The drive forgets it when REQUEST SENSE has fetched it, or when the next command comes. The state bits are not part of the report: they always tell the state of the moment.

Sources: Wangtek 5525ES OEM manual, 63156-001, section 4.11.18 with figure 4-36; Wangtek 5150EQ OEM manual, 63046-001, section 4.8.1; Archive Viper Theory of Operation and Maintenance, 21981-001, section 5.6.3 (all on [bitsavers.org](https://bitsavers.org/pdf/)); SCSI-2, section 8.2.14; the tape driver of kernel 2.03, routines `ctopen` at `$AD58` and `machine` at `$B1FA` in the program part.

## Install media

Version 2.1 comes as:

| Medium | What |
|---|---|
| Boot floppy | The machine starts from it. |
| Root floppy | Asked for after the boot floppy. It holds the small file system the install script runs from. |
| Install tape | QIC cartridge, about 100 MB of data for version 2.1. A row of files written one after the other with a block size of 32 KB. The first file holds `Version` and `List`; `List` gives the order of the rest. Version 2.1 uses the high density tape device, earlier versions the low density one. |
| Patch disk | Floppy that brings 2.1 up to patch level 2a, with kernel 2.1c. It is a shell script with the packed files after it, read straight from the raw floppy. |

The wiki calls the floppies 720 KB. The image files it offers have the Amiga's normal size, 880 KB (901,120 bytes). What is on the floppies and on the tape, byte by byte, is on the page [Amiga Unix boot floppies and install tape](../file-formats/amiga-unix-tape.md).

Sources: Amiga Unix wiki, [Installation](https://www.amigaunix.com/doku.php/installation), [Tape](https://www.amigaunix.com/doku.php/tape-creation), [Patch disk](https://www.amigaunix.com/doku.php/patch-disk).

## How an install goes

![Amiga Unix 2.1 is installed from its floppies and its tape: questions about keyboard, disk and packages, the packages one by one, the questions of the first start, and the first login](../assets/unix/install-tape.gif)

1. Start from the boot floppy. Swap to the root floppy when asked.
2. Choose the keyboard (12 is American), then "install".
3. The script looks for disks on the SCSI bus and names the one at ID 6 with its size.
4. Say how the disk is divided: megabytes for AmigaDOS, for the root file system and for swap. The script takes 2 MB more for the boot partition. With a disk of 449 MB it proposes 0, 417 and 30.
5. Choose the file system type (`s5` is the default; the wiki says to take `ufs`).
6. Choose what to install. Version 2.1 offers the standard set (67.4 MB), everything on the tape (296.7 MB), or a list to pick from. The tape is wound to and fro once, then read. The manual says the standard install takes about an hour.
7. At the end of the tape two lines appear that look like errors: `tape ct4: blank check` and `dd: read error: No space left on device`. The script has read past the last file. It goes on with `Done reading tape`, winds the tape back and patches the kernel.
8. When it says `The system is halted`, take out the floppy and the tape and restart the machine.

The first start asks:

| Question | Remark |
|---|---|
| Name of the machine, and its network domain | The domain `.uucp` is proposed |
| A small hosts file with two addresses | `n` without a network. It is asked also when no network card is fitted |
| Time zone | A list of 56. Central Europe is 16, `CET` |
| Date (`mmddyy`) and time (`hhmm`) | It cannot take a year after 1999. A fixed clock program is on the wiki |
| Passwords for the system accounts and for the guest account | Without them anybody can log in as `root` |
| A user account | |
| A2024 or Moniterm monitor, and X Windows on a colour graphics card | `n` unless the machine has one |
| Netnews | |

It then shows the answers and asks if one is to be changed. After that the login appears. Stop the system with `shutdown -y -g0 -i0` before the machine is switched off.

With everything on the tape, about 310 MB of the disk are in use.

Sources: Amiga Unix wiki, [Installation](https://www.amigaunix.com/doku.php/installation); version 2.1 installed from its floppies and its tape on a model of an Amiga 3000.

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

What Unix asks of the processor is on the page [Amiga Unix on more Amigas](amiga-unix-amigaux.md#what-a-model-of-the-machine-must-get-right). The rest, for Commodore's own version:

- A 68030 or 68020 with a working MMU and FPU (the wiki's set-up: 68030 with MMU and 68882).
- The SCSI controller with a disk at ID 6 and a tape drive at ID 4. The tape must behave as a tape: files one after the other, 32 KB blocks, winding back.
- The tape drive must tell where its tape stands, see [What the tape driver asks for](#what-the-tape-driver-asks-for). Without that, the install stops with `can't read index from tape`.
- A 68030 whose freeze bits in CACR can be read back, see [How Kickstart tells them apart](../chips/mc68000-family/index.md#how-kickstart-tells-them-apart).
- 4 to 16 MB of fast memory at the place an Amiga 3000 has it.
- For a network: the A2065. For colour X: the A2410. For terminals: the A2232.

## Sources

- Amiga Unix wiki, [amigaunix.com](https://www.amigaunix.com/): home page, Compatible hardware, Installation, Creating an installation tape, Networking, A2232, X11, Patch disk, History, Box and manuals.
