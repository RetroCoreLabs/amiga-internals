# Amiga Unix on more Amigas: amigaux

Commodore's [Amiga Unix](amiga-unix.md) runs on an Amiga 3000, or on an Amiga 2000 with the right cards, and on nothing newer. A group of hobby programmers has changed that. Their version, called **amigaux**, starts Amiga Unix 2.1 on the Amiga 1200, the Amiga 4000 and the 68040 and 68060 too, from the IDE port as well as from SCSI. It has nothing to do with Commodore and comes from [amigaux.org](https://amigaux.org/).

This page describes version 1.1.6, of 27 December 2026. What it asks of the hardware is the interesting part here: it shows which parts of an Amiga a Unix needs, and why.

## What is different

| | Commodore's 2.1 | amigaux 1.1 |
|---|---|---|
| Processor | 68020 or 68030 | 68030, 68040, 68060 |
| Memory management unit (MMU) | needed | needed |
| Floating point | a 68881 or 68882 is needed | needed with a 68030. The kernel does the work itself on a 68060 without floating point (68LC060) |
| Disk controllers | Amiga 3000 SCSI, A2090, A2091 | those, and IDE of the Amiga 1200 and 4000, SCSI of the Amiga 4000T, A4091, A4092, Buddha, Catweasel, Z3660 |
| Fast memory | 4 to 16 MB | up to 64 MB with a 68030, up to 128 MB with a 68040 or 68060, below 1 GB (`$40000000`) |
| Zorro III cards | not known to it | drivers for some |
| Install medium | two floppies and a tape | a ready disk, a CD with two floppies, or the network |
| Drivers | built into the kernel; a new driver means a new kernel | loaded when the machine starts, as separate files |
| New programs | | packages, fetched over the network with the program `apkg` |

The programs of the system are still Commodore's from 1992. The kernel is Commodore's too, changed and linked again. The boot loader is new.

Sources: amigaux.org, [Supported hardware](https://amigaux.org/hardware/), [Downloads](https://amigaux.org/downloads/), [Packages](https://amigaux.org/packages/); its technical notes, [Loadable modules](https://grimoire.amigaux.org/drivers/loadable-modules/) and [Memory limit](https://grimoire.amigaux.org/how-it-works/ram-ceiling/).

## Which Amiga can run it

![Without a memory management unit there is no Unix: that rules out the Amiga 1200 and the Amiga 4000/030 as sold. A 68030 with floating point runs Commodore's version on the SCSI of the Amiga 3000, the A2090 or the A2091, and otherwise only amigaux. A 68040 or 68060 runs only amigaux.](../assets/figures/amiga-unix-machines.svg)

"Tested" is what the makers say, about their own tests.

| Machine | Commodore's 2.1 | amigaux 1.1.6 |
|---|---|---|
| Amiga 3000, disk on its own SCSI | yes | yes, tested in an emulator |
| Amiga 4000/030 as sold | no | **no: its 68EC030 has no MMU** |
| Amiga 4000 with a full 68030 and a 68881 or 68882, IDE | no | yes, tested in an emulator |
| The same with an A4091 SCSI card | no | yes, tested in an emulator |
| Amiga 4000 with a 68040 or 68060, IDE | no, the kernel knows neither | yes, tested in an emulator. Commodore's own 68040 card is listed as untested |
| Amiga 4000 or 4000T with a Z3660 card | no | yes, tested on the real machines, with a 68060 and with the 68030 the card imitates |
| Amiga 1200 as sold | no: its 68EC020 has no MMU | no, for the same reason |
| Amiga 1200 with a 68030 card, MMU and floating point | no | yes, tested in an emulator with a Blizzard 1230 III and 32 MB |
| Amiga 1200 with a Blizzard 1230 IV, 1240 or 1260 | no | not yet. The memory of the 1230 IV and the 1260 is above 1 GB |
| Amiga 1200 with a TF1260 card | no | yes, tested on the real machine with a trial version |
| Amiga 600 | no | planned |

Sources: amigaux.org, [Supported hardware](https://amigaux.org/hardware/) and [IDE disk](https://amigaux.org/install/ide-disk/).

## The rules behind the table

### Why an MMU

Unix gives every program its own memory, starting at the same addresses. It also starts a program before all of it is in memory: a page is read from disk when the program first touches it. Both need a processor that can translate addresses and stop in the middle of an instruction when a page is missing. The 68EC020 and 68EC030 cannot. No program can make up for that.

### Why floating point

Commodore's programs, the C compiler among them, were made for a 68881 or 68882. A 68030 without one starts Commodore's kernel, which prints `no fpu detected` and stops later, when it sends the first signal to a program.

### Why the memory must be below 1 GB

The kernel uses the addresses from `$40000000` up for itself, and reaches everything below at its real address. So it can only live in memory below that line. The boot loader looks for fast memory there and stops with this text if it finds none:

```text
no fast memory below 0x40000000 to run the kernel in
```

| Memory | Where it is | Can it be used? |
|---|---|---|
| Board memory of the Amiga 3000 and 4000 | Up to `$07FFFFFF` | yes |
| Zorro II memory cards | `$200000` to `$9FFFFF` | below the line, but 8 MB at most |
| Zorro III memory cards | From `$40000000` up | no |
| Blizzard 1230 IV | Above `$40000000` | no |

`ShowConfig` in an AmigaOS Shell shows where the memory of a machine is.

### Why not more than 64 or 128 MB

For every page of memory the kernel keeps a note of about 60 bytes. All notes must fit in one fixed area of 4 MB, together with other things. The 68030 kernel has pages of 2 KB, which gives about 64 MB. The 68040 and 68060 kernel has pages of 4 KB, so the same number of notes covers about 128 MB.

Commodore's kernel does not check this. With much more memory it finds no room for the notes, writes them from address 0 on, over the memory vectors, the CIAs and the custom chips, and the machine stops without a word on the screen. The loader of amigaux gives the kernel no more than it can take.

### How Commodore's kernel knows an Amiga 3000

Commodore's kernel does not look for the SCSI controller of the Amiga 3000. When the end of the kernel lies above `$07000000`, it takes the machine for an Amiga 3000 and uses `$DD0000`.

This explains two old puzzles:

- **"No more than 16 MB."** With 16 MB the board memory of an Amiga 3000 starts at `$07000000`. With more, it starts lower, the kernel is loaded lower, and the SCSI controller is not found. The memory was never the problem.
- **An Amiga 4000 with an A2091 or A4091.** Its board memory is in the same place, so the kernel uses a controller that is not there.

amigaux looks whether the controller is there.

!!! info "Not in the Commodore documents"
    Read out of the kernel of version 2.03: the test is in the routine `autocon`, at `$19138` in the program part. The A3000 driver, at `$D51C`, then waits for an interrupt bit at `$DD0041` with no time limit. For version 2.1 the amigaux notes give the same test.
    Source: Commodore's kernel files; [How Amix boots](https://grimoire.amigaux.org/how-it-works/boot-process/).

Sources: amigaux.org, [Memory](https://amigaux.org/hardware/); technical notes, [Memory limit](https://grimoire.amigaux.org/how-it-works/ram-ceiling/) and [Hardware](https://grimoire.amigaux.org/how-it-works/hardware/).

## Disk controllers

The kernel needs a driver for the controller before it can read any file. So these drivers are either part of the kernel, or the boot loader puts them in memory beside it.

| Controller | Driver | Part of the kernel? |
|---|---|---|
| Amiga 3000 SCSI, A2090, A2091 | Commodore's | yes |
| IDE of the Amiga 1200 and 4000 | `gayle` | no |
| SCSI of the Amiga 4000T | `a4kt710` | no |
| A4091, A4092 | `a4091` | no |
| Buddha and Catweasel Z-II | `buddha` | no |
| Z3660 | `z3660scsi` | no |

Not there: SCSI cards of other makers such as GVP, the SCSI and IDE of processor cards, and PCMCIA.

On the IDE port of the board:

- The Unix disk is the master. A single drive set as slave is not found.
- A CD drive may be the slave.
- Kickstart does not start from an IDE CD, so the install CD needs the two boot floppies.

On the SCSI of the Amiga 3000 the driver only reads disks that send their data the asynchronous way, with a handshake for each byte. A disk that Kickstart has switched to synchronous transfers cannot be read.

Sources: amigaux.org, [Supported hardware](https://amigaux.org/hardware/), [IDE disk](https://amigaux.org/install/ide-disk/), [Install CD](https://amigaux.org/install/cd/) and [release notes of 1.1.6](https://amigaux.org/release-notes/1.1.6/).

## How it starts

![Kickstart reads the boot block of the Unix partition. The first loader brings in the second, which loads the kernel and the drivers for the disk into fast memory below 1 GB and switches Kickstart off. The kernel then mounts its disk and loads the other drivers itself.](../assets/figures/amigaux-start.svg)

1. **Kickstart** finds the partition with the highest boot priority. The Unix partition has priority 2, so it comes before an ordinary AmigaOS disk with 0.
2. **The first loader** is an ordinary Amiga [boot block](../file-formats/boot-block.md) on that partition.
3. **The second loader** still runs under Kickstart and reads through Kickstart's driver. So it can read a disk that the kernel has no driver for; then the kernel stops later with `cannot mount root: errno 6`. It has a menu and can start the kernel used before, when a new one fails.
4. It puts the kernel in fast memory, with the drivers for the disk controller and the file system, and leaves AmigaOS for good.
5. **The kernel** switches the MMU on, prints its text on the Amiga's own screen and opens the root disk.
6. It loads the drivers for the network and graphics cards from the disk.
7. After the very first start it asks for a name, network settings and passwords.

To start AmigaOS instead: hold both mouse buttons at power on, choose Boot Options, and pick another disk.

### Which Kickstart

Unix does not use Kickstart once it runs, but Kickstart has to start the loader.

| Machine | Kickstart the makers used |
|---|---|
| Amiga 3000 | 2.04 (37.175) for the Amiga 3000 |
| Amiga 4000 with a 68030, IDE | 3.2.1 (47.102) for the Amiga 4000 |
| Amiga 4000 with a 68040, IDE | 3.1 (40.68) for the Amiga 4000 |

The kernel for the 68040 and 68060 switches both [caches](../chips/mc68000-family/caches-and-clocks.md) on. On a 68060 it also switches the floating point unit on, and leaves the branch cache and the running of two instructions in one clock off.

An Amiga with AGA chips needs Kickstart 3.0 or later. With the 2.04 of the Amiga 3000 the screen stays white.

Sources: technical notes, [How Amix boots](https://grimoire.amigaux.org/how-it-works/boot-process/), [Loadable modules](https://grimoire.amigaux.org/drivers/loadable-modules/) and [Hardware](https://grimoire.amigaux.org/how-it-works/hardware/); amigaux.org, [Install: emulator](https://amigaux.org/install/emulator/).

## The disk

The disk has the usual Amiga [partition table](../file-formats/rigid-disk-block.md), so Kickstart and Unix can share it.

| Part | On the 3.6 GB SCSI disk | On the 1.8 GB IDE disk |
|---|---|---|
| 1: root, file system `ufs` | 2,047 MB | 1,671 MB |
| 2: swap | 64 MB | 64 MB |
| 3: the loader, the kernels and the drivers | 64 MB | 64 MB |
| 4: `/home` | 1,424 MB | |

One file system can hold 2,047 MB at most.

A disk is called `c`, `d` and `s` with numbers: `c6d0s1` is part 1 of the disk with SCSI ID 6. A disk moved to another controller gets another name; the makers describe how to tell the system.

Sources: amigaux.org, [Disks](https://amigaux.org/docs/disks/), [Downloads](https://amigaux.org/downloads/) and [IDE disk](https://amigaux.org/install/ide-disk/).

## Ways to install it

| Way | For |
|---|---|
| A ready disk image, written to a disk or memory card | Amiga 3000 with the disk at SCSI ID 6; IDE master of an Amiga 1200 or 4000; Buddha; Z3660. One image for the 68030, another for the 68040 and 68060 |
| Install CD, started from two 880 KB floppies | Every machine in the table above. The smallest disk is 200 MB, or 640 MB for everything |
| Install CD without floppies | An A4091 whose ROM can read a CD |
| Over the network | A small CD that fetches the rest |

The disk is erased. A Commodore installation cannot be brought up to date; it has to be installed again.

A Kickstart ROM is not included in any of them.

### The install CD, step by step

![The installation from the CD: questions about keyboard, disk and packages, the packages one by one, the questions of the first start, and the first login](../assets/unix/install-cd.gif)

1. Start the machine from the first floppy, with the CD in its drive. The program asks for the second floppy.
2. Choose the keyboard, then `install`.
3. The program looks for the CD. After power-on a CD drive answers its first command with a "unit attention" error, and the first look can fail with `No installation CD or installation disk was found`. Press RETURN, and answer the same questions again: the second look finds it.
4. Choose the size of the root file system and of the swap part. The answers in square brackets are good.
5. Choose the packages: (1) Standard, 70.4 MB, or (2) Everything, 129.4 MB.
6. The packages are put on the disk one by one, then the kernel. At `INSTALL COMPLETE` press RETURN. Take the floppy and the CD out before the next start.
7. The first start asks for the name of the machine, the time zone and the password of `root`, and then sets up the system. That takes a long time once. After it the `login:` question comes.

The date is not asked for: it comes from the battery clock.

Sources: amigaux.org, [Install](https://amigaux.org/install/) and [Install CD](https://amigaux.org/install/cd/).

## Screen, sound and network

![The start from the disk, the login of root, and the X desktop with a terminal, a clock, a calculator and a turning solid](../assets/unix/desktop.gif)


- The text screen is the Amiga's own display. It works with OCS, ECS and AGA chips.
- X Window runs on the Amiga's own display in black and white, or in 16 bits of colour on a Z3660, MNT ZZ9000 or MNT VA2000 card.
- Sound goes through Paula, as `/dev/audio`.
- Network cards: the [A2065](../expansion/cards/a2065.md), X-Surf, the Z3660 and the ZZ9000. An A2065 is found at the start as `aen0`, and asks a DHCP server for its address. `apkg update` then fetches the list of packages.

Sources: amigaux.org, [X and RTG](https://amigaux.org/docs/x11/) and [Supported hardware](https://amigaux.org/hardware/).

## What a model of the machine must get right

Unix uses parts of the processor that AmigaOS never touches. A model that runs Workbench perfectly can still fail here.

| Part | What Unix needs |
|---|---|
| A missing page | The processor stops in the middle of an instruction and saves its state on the stack, in the long (`$B`) or short (`$A`) bus error frame. The kernel reads the page, and `RTE` goes on with the same instruction. Registers that the instruction had already changed must not change twice |
| A missing page twice | The instruction that goes on may touch a second missing page. The new frame must tell of that instruction, and not of the `RTE` |
| A missing instruction | The page with the next instruction itself can be missing. The frame must say so, or the processor goes on with an old instruction |
| Marks in the page tables | A 68030 writes them itself: *used* (U) in every descriptor on the way to a page, *modified* (M) in the page's own descriptor at the first write. |
| Write protection | A write to a protected page is a bus error, a read is not. The mark can stand in any descriptor on the way |
| `PTEST` | In its bus error routine the kernel asks the processor what is wrong with an address: with level 0, which looks in the translation cache only, and with level 7, which goes through the tables. The answer is in the 16 bits of the `MMUSR` register. A 68040 has another layout there |
| `MOVES` | The kernel copies to and from programs with it, over page borders too |
| 68882 | Registers of 80 bits, `FSAVE` and `FRESTORE` at every change of program |
| 68882, is it there? | The kernel does `FRESTORE` of an empty (null) frame, then `FSAVE`, and looks at the first byte. It must be 0 again: an empty frame, 4 bytes long. With an idle frame, the kernel prints `no fpu detected` |
| Interrupts | With the Amiga 3000 SCSI, INT2 has to reach the processor within a few instructions |
| Clock | 60 ticks a second from a timer of CIA-A, on PAL and NTSC machines alike |
| Empty addresses | A read of `$DD0000` on an Amiga 4000 finds nothing. The kernel looks there |

Signs of a wrong bus error frame: `init`, the first program, dies at once; or everything seems to work, and a program dies now and then with `User BUS ERROR`.

!!! info "Not in the Commodore documents"
    Read out of the 68030 kernel of version 1.1.6, places counted from the start of its program part: the test for the 68882 is at `$C0`, the two `PTEST` routines are at `$3A8` (level 7) and `$3C0` (level 0). Both ask for user data space, function code 1.

Sources: technical notes, [What an emulator must do right](https://grimoire.amigaux.org/how-it-works/emulation-fidelity/) and [Loadable modules](https://grimoire.amigaux.org/drivers/loadable-modules/); [MC68030 User's Manual](https://www.nxp.com/docs/en/reference-manual/MC68030UM.pdf), section 8 for the frames and section 9 for the page tables; [MC68881/MC68882 User's Manual](https://www.nxp.com/docs/en/reference-manual/MC68881UM.pdf), section 6.4.2, for the frames of `FSAVE`.

## Not known

- Whether it runs on a Commodore 68040 card (A3640). The makers list it as untested.
- Whether the IDE disks work on the real machines. The makers have tested them in an emulator only.

## Sources

- [amigaux.org](https://amigaux.org/), version 1.1.6: Supported hardware, Install, Downloads, Docs, Packages, FAQ, release notes.
- The technical notes of the same project, [grimoire.amigaux.org](https://grimoire.amigaux.org/). The makers say themselves that not all of it has been proofread, and mark each statement as checked, reported or doubtful. This page uses the checked ones.
- Commodore's kernel and boot floppy of Amiga Unix 2.03, for how the Amiga 3000 is recognised.
- Motorola, [MC68030 User's Manual](https://www.nxp.com/docs/en/reference-manual/MC68030UM.pdf), for the bus error frames and the page tables, and [MC68881/MC68882 User's Manual](https://www.nxp.com/docs/en/reference-manual/MC68881UM.pdf).
