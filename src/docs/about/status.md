# What is written and what is planned

The site has 131 pages. Every section's own page lists its pages: [Machines](../machines/index.md), [Chip sets](../chipsets/index.md), [Chips](../chips/index.md), [Components](../components/index.md), [Expansion](../expansion/index.md), [File formats](../file-formats/index.md), [Software](../software/index.md), [Reference](../reference/index.md).

## How far the pages are checked

How the pages use their sources is on [How facts are sourced](sourcing.md). The parts that a PAL Amiga 500, 1200, 3000 and 4000/030 need have been tested by building those machines in the RetroCore emulator and running the real Kickstart and Workbench on them. A test in an emulator shows that the description is whole and that Commodore's own software is content with it. It does not prove that every clock is right: that takes a real machine.

### Tested with the real Kickstart in an emulator

| Part | What was seen | Page |
|---|---|---|
| Start-up | Every register write from power-on, for 1.3, 2.04 and 3.1.4 | [Boot sequence](../software/boot-sequence.md) |
| Kickstart and Workbench 1.0 to 3.1.4 | Each version starts its own Workbench disk to the desktop | [Kickstart versions](../software/kickstart-versions.md) |
| Floppy | Tracks read and written, the file written by Workbench 1.3 is in the disk image | [Floppy drive](../components/floppy-drive.md), [Floppy track](../file-formats/floppy-track.md), [ADF](../file-formats/adf.md) |
| Keyboard | Codes, the answer to each code, keys that wait, start-up codes | [Keyboard](../components/keyboard.md) |
| Mouse and joystick | Counts against pointer movement | [Mouse and joystick](../components/mouse-and-joystick.md) |
| Sound | Order and time of the samples, interrupts, the limit at period 124 | [Sound](../components/sound.md) |
| SCSI hard disk | The A590's own ROMs find and start a disk | [A2091 and A590](../expansion/cards/a2091-a590.md), [WD33C93](../chips/wd33c93/index.md) |
| IDE hard disk | Kickstart 3.1.4 finds and starts a disk on an Amiga 500 | [IDE port](../components/hard-disk-ide.md), [Gayle](../chips/gayle/index.md) |
| Enhanced chip set | Kickstart 2.04 and 3.1 and Workbench 3.1 on an Amiga 3000 | [Denise](../chips/denise/index.md) |
| AGA chip set | Kickstart 3.0, 3.1 and 3.1.4 and their Workbench on an Amiga 1200 and 4000/030, with the screen modes of the monitor drivers | [Chip sets](../chipsets/index.md) |
| SCSI of the Amiga 3000 | Workbench starts from a disk; Amiga Unix 2.01, 2.03 and 2.1 install from their tapes and start from their disks; the patch disk brings 2.1 to 2.1p2a; version 1.1 starts from its floppies | [WD33C93](../chips/wd33c93/index.md) |
| 68040 and 68060 | Kickstart 3.1 and 3.1.4 and their Workbench start on an Amiga 4000; Amiga Unix logs in, runs programs and shuts down | [Caches and clocks](../chips/mc68000-family/caches-and-clocks.md) |
| MMU and floating point | Amiga Unix runs programs with paging, and the X desktop | [Amiga Unix on more Amigas](../software/amiga-unix-amigaux.md) |
| Network card | Amiga Unix finds an A2065, gets an address and loads from the internet | [A2065](../expansion/cards/a2065.md) |
| Rigid disk block | How far each ROM searches for it | [Rigid Disk Block](../file-formats/rigid-disk-block.md) |

### Compared with photos of real machines

Photos of test programs running on real Amigas were used for the left edge of a sprite, sprites lost to the bitplanes, and collisions: see [Sprites](../chips/denise/sprites.md), [Denise](../chips/denise/index.md) and [Memory access slots](../components/memory-access-slots.md).

### Tested on files alone

- Tested against real disks: the boot block checksum, the root block position and type, the block checksum and the disk name field (two Workbench disks).
- Measured on the real media: the Amiga Unix 2.1 boot floppy, root floppy and install tape.

### Not tested

Everything else: NTSC machines, the other models, the serial and parallel ports, Zorro cards other than the A590 and the A2065, Zorro III, and PCMCIA. As each part is built and run, its page is corrected and the result noted here.

## Open points

- About 180 places are marked "Not known", each with what would settle it.
- About 280 details are in boxes marked "Not in the Commodore documents".
- Not settled between sources: what answers at `$DC0000` on an Amiga 500 without the clock card; whether the Amiga 2000's built-in drive answers with an identity; whether an ECS Denise works beside an OCS Agnus; on which side the Amiga 2000 and 3000 bring out sound channels 0 and 3 (see [Sound](../components/sound.md)).

## Not written yet

- CDTV and CD32 machine pages, and the Akiko chip.
- The A2232 serial card beyond its identity: its schematics are needed.
- Pin lists of Fat Gary, Gayle, RAMSEY, Budgie, Amber, Alice and Lisa.
