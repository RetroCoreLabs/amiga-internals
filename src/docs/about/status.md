# What is written and what is planned

State on 27 December 2026: 107 pages. Every section's own page lists its pages: [Machines](../machines/index.md), [Chip sets](../chipsets/index.md), [Chips](../chips/index.md), [Components](../components/index.md), [Expansion](../expansion/index.md), [File formats](../file-formats/index.md), [Software](../software/index.md), [Reference](../reference/index.md).

## How far the pages are checked

The pages were written from the sources each page names. The part a PAL Amiga 500 with the first chip set needs has since been tested by building that machine in the RetroCore emulator and running the real Kickstart and Workbench on it. A test in an emulator shows that the description is whole and that Commodore's own software is content with it. It does not prove that every clock is right: that takes a real machine.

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
| Rigid disk block | How far each ROM searches for it | [Rigid Disk Block](../file-formats/rigid-disk-block.md) |

### Compared with photos of real machines

The test programs of [vAmigaTS](https://github.com/dirkwhoffmann/vAmigaTS) come with photos of real Amigas. They were used for the left edge of a sprite, sprites lost to the bitplanes, and collisions: see [Sprites](../chips/denise/sprites.md), [Denise](../chips/denise/index.md) and [Memory access slots](../components/memory-access-slots.md).

### Tested on files alone

- Tested against real disks: the boot block checksum, the root block position and type, the block checksum and the disk name field (two Workbench disks).
- Measured on the real media: the Amiga Unix 2.1 boot floppy, root floppy and install tape.

### Not tested

Everything else: NTSC, the enhanced and AGA chip sets, every model but the Amiga 500, the serial and parallel ports, Zorro cards other than the A590, PCMCIA, and Amiga Unix running. As each part is built and run, its page is corrected and the result noted here.

## Open points

- About 180 places are marked "Not known", each with what would settle it.
- About 280 details are in boxes marked "Not in the Commodore documents", each linked to the reference code lines it comes from.
- Not settled between sources: what answers at `$DC0000` on an Amiga 500 without the clock card; whether the Amiga 2000's built-in drive answers with an identity; whether an ECS Denise works beside an OCS Agnus; on which side the Amiga 2000 and 3000 bring out sound channels 0 and 3 (see [Sound](../components/sound.md)).

## Not written yet

- CDTV and CD32 machine pages, and the Akiko chip.
- The A2232 serial card beyond its identity: its schematics are needed.
- Pin lists of Fat Gary, Gayle, RAMSEY, Budgie, Amber, Alice and Lisa.
