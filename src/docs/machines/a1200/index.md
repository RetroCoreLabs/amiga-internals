# Amiga 1200

The Amiga 1200 came out in December 1992. It is a one-piece machine with the AGA chip set, a 68EC020 processor, an IDE port for a 2.5 inch hard disk, a card slot (PCMCIA) and a 150-pin expansion slot under a trapdoor. Commodore stopped making it in April 1994; Escom started again in May 1995 under the name Amiga Technologies. Source: Amiga Hardware Database.

## Board revisions

| Revision | Notes |
|---|---|
| 1A | Chip RAM in 256K x 16 chips. Budgie rev 0. Two full-length headers at the clock port, meant for a chip RAM or flash ROM daughter board. Mouse port on the main board |
| 1B | One full-length clock port header |
| 1D | One half-length clock port header. Mouse port joined to the board by a ribbon cable |
| 2B | Chip RAM in 512K x 8 chips. Budgie rev A. Mouse port on its own small board. +12 V is missing from the RGB port, so a genlock needs its own power |

Source: Amiga Hardware Database. The Commodore schematic that was read is marked for boards of revision 1 to 1D.

## Processor

Motorola 68EC020, soldered. 32 data lines, 24 address lines, so the whole address space is 16 MB. Clock 14 MHz (the Amiga Hardware Database prints 14.28 MHz). No memory management unit. A 68881 or 68882 can be soldered to the board, but no socket is fitted. Source: Amiga Hardware Database. See the [68000 family page](../../chips/mc68000-family/index.md).

Not known: the exact processor clock on PAL and on NTSC boards. Twice the 7 MHz clock named on the schematic would be 14.31818 MHz (NTSC) and 14.18758 MHz (PAL).

## Chip set and chip list

AGA chip set. From the chip list of the A1200 schematics; the scan is poor, so the part numbers could not be read.

| Part | What it is |
|---|---|
| 68EC020 | Processor |
| 8374 | Alice (AGA): the chip that owns chip RAM, in place of Agnus |
| 4203 | Lisa (AGA): the video chip, in place of Denise |
| 8364 | Paula |
| AA Gayle (Commodore ASIC), position U5 | [Gayle](../../chips/gayle/index.md): address decode, IDE, card slot. Part number 391424-02 (Big Book of Amiga Hardware) |
| Budgie (Commodore ASIC), position U20 | [Budgie](../../chips/budgie/index.md): chip RAM control and the trapdoor slot. Part number 391425-01 or -02 (Big Book of Amiga Hardware) |
| 8520, two | The CIA chips |
| ROM 512K x 16, 150 ns | Kickstart. Not known from the scan: how many ROM chips there are and how they share the 32 data lines |
| DRAM 256K x 16, 80 ns | Chip RAM, 2 MB |
| BT101 type | Video converter, three channels of 8 bits (red, green, blue) |
| CXA1145 | Sony video encoder (colour composite video) |
| 68HC05 type | Keyboard processor |
| PST518 | Low voltage detector (reset) |
| Oscillator 28.63636 MHz (NTSC) or 28.37516 MHz (PAL) | Master clock |
| Crystal 4.43619 MHz | PAL colour carrier |
| Ceramic resonator 3 MHz | Clock of the keyboard processor |

Not known: the Commodore part numbers of Alice, Lisa, the ROMs and the other parts. The paper parts list in the A1200 service manual gives them.

## Memory

| Kind | As sold | Most |
|---|---|---|
| Chip RAM | 2 MB, soldered | 2 MB |
| Fast RAM | none | 8 MB inside the 16 MB address space: on a trapdoor card, or 4 MB on a memory card in the card slot. More on a processor card with its own 32-bit address space |
| ROM | 512 KB | |

Source: Amiga Hardware Database.

## Memory map

| Address range | What is there | Source |
|---|---|---|
| $000000-$1FFFFF | Chip RAM (ROM while the overlay is on) | |
| $200000-$9FFFFF | Fast RAM of a trapdoor card, placed by Autoconfig, 8 MB at most | Amiga Hardware Database |
| $600000-$9FFFFF | Common memory of a card in the card slot, when no trapdoor RAM sits there | Linux amigayle.h; box below |
| $A00000-$A1FFFF | Attribute memory of the card | Linux amigayle.h |
| $A20000-$A3FFFF | I/O of the card | Linux amigayle.h |
| $A40000-$A5FFFF | Card reset and control | Linux amigayle.h |
| $A80000-$B7FFFF | Kickstart ROM seen again, twice | box below |
| $BFD000, $BFE001 | The two 8520 chips | |
| $C00000-$D7FFFF | Empty | box below |
| $DA0000-$DA3FFF | [IDE port](../../components/hard-disk-ide.md) | Linux platform.c |
| $DA8000-$DABFFF | Gayle registers | Linux amigayle.h |
| $DC0000-$DCFFFF | Battery clock, when one is fitted on the clock header | A1200 schematics (a clock chip select is drawn); box below |
| $DE1000 | Gayle identity register | box below |
| $DFF000-$DFF1FF | Custom chip registers | |
| $E00000-$E7FFFF | Kickstart ROM seen again | box below |
| $E80000-$EFFFFF | Autoconfig | |
| $F80000-$FFFFFF | Kickstart ROM | |

!!! info "Not in the Commodore documents"
    As WinUAE has this model:

    - The memory map rules are those of the [Amiga 600](../a600/index.md): no repeat of the custom registers below $DF0000, 8520 chips only in $BF0000-$BFFFFF, Gayle answering in $DA0000-$DBFFFF, the ROM seen again at $A80000, $B00000 and $E00000.
    - A Zorro II type memory board placed inside $600000-$9FFFFF hides the card slot's common memory.
    - No clock chip unless an expansion brings one. When one is there it is at $DC0000.
    - The identity register gives $D1 (AA Gayle).

    Source: [WinUAE, memory.cpp lines 3222 to 3285](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3285); [WinUAE, gayle.cpp lines 1901 to 1930](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1901-L1930) (the card slot and Zorro II boards); [WinUAE, gayle.cpp lines 832 to 846](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L832-L846) (the identity code); [WinUAE, cfgfile.cpp lines 10029 to 10037](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10029-L10037) (the settings of this model).

## Clocks

One oscillator: 28.63636 MHz (NTSC) or 28.37516 MHz (PAL). The schematic names a 7.15909 MHz processor clock and a 7.15909 MHz quadrature clock for the chips (NTSC values), as on the older models. Source: A1200 System Schematics Service Addendum, signal names.

Not known: the dividers that make the 68EC020 clock, and which part makes the E clock for the 8520 chips. The A1200 schematic sheets would settle both.

!!! info "Not in the Commodore documents"
    The time-of-day counter of CIA-A counts pictures (the vertical sync), not the mains frequency.

    Source: [WinUAE, cfgfile.cpp line 9919](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9919) and [WinUAE, cfgfile.cpp lines 10029 to 10037](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10029-L10037); [WinUAE, cia.cpp lines 933 to 943](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L933-L943).

## Overlay

!!! info "Not in the Commodore documents"
    As on the Amiga 600: after reset the ROM is seen at $000000, and the overlay ends at the first write to any CIA-A register, whatever is written. It does not follow port A bit 0.

    Source: [WinUAE, cia.cpp lines 2128 to 2131](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2128-L2131); [WinUAE, cfgfile.cpp lines 10029 to 10037](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10029-L10037).

## Battery clock

None on the board. A 22-pin header (the "clock port") takes a small card with a clock chip. The schematic marks the clock as optional and prints the chip name "RF5C01A" beside it. Source: A1200 Schematics; Amiga Hardware Database.

!!! info "Not in the Commodore documents"
    WinUAE gives this model a clock chip only when a fitted expansion carries one, and then uses a clock of the MSM6242B kind. So both kinds of clock chip may be met at $DC0000; a program tells them apart by how the registers behave.

    Source: [WinUAE, cfgfile.cpp lines 10029 to 10037](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10029-L10037); [WinUAE, cia.cpp lines 2981 to 2984](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2981-L2984).

## Disk controllers

- Floppy: Paula and the 8520 chips. One 880 KB drive is built in. Up to four drives.
- Hard disk: [IDE port](../../components/hard-disk-ide.md), 44-pin header without buffers, for one 2.5 inch drive inside; two drives can share the cable.

## Slots

| Slot | Pins | For |
|---|---|---|
| Trapdoor expansion slot | 150 | Processor cards, memory cards, SCSI controllers. Run by [Budgie](../../chips/budgie/index.md) |
| Card slot (PCMCIA) | 68 | Memory cards up to 4 MB and I/O cards |
| Clock port | 22 | Battery clock; the pins were also meant for a chip RAM daughter board on a planned 1 MB model |

Source: Amiga Hardware Database.

Not known: the pin list of the 150-pin slot. The A1200 schematic sheet for the connector gives it.

## Ports

Serial (25-pin D plug), parallel (25-pin D socket), RGB video (23-pin D plug), composite video (RCA), RF television output (RCA), two mouse and joystick ports (9-pin D), stereo audio (two RCA), external floppy (23-pin D socket). Inside: floppy header (34 pins), IDE header (44 pins). Source: Amiga Hardware Database.

## Kickstart versions

| Maker | Version |
|---|---|
| Commodore | 3.0 |
| Escom (Amiga Technologies) | 3.1 |

A 3.0 ROM can be replaced by a 3.1 ROM. Source: Amiga Hardware Database.

## Sources

- A1200 Schematics, Commodore, 1992: <https://archive.org/details/A1200_Schematics_1992_Commodore>, and A1200 System Schematics Service Addendum, Commodore, 1992: <https://archive.org/details/A1200_System_Schematics_Service_Addendum_1992_Commodore>. Only the text that the scans give was read; much of it is unreadable.
- Amiga Hardware Database, page A1200: <https://amiga.resource.cx/mod/a1200.html>. Read.
- Big Book of Amiga Hardware, pages "Gayle" and "Budgie": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1492>, <https://bigbookofamigahardware.com/bboah/product.aspx?id=1483>. Read.
- Linux, arch/m68k/include/asm/amigayle.h and arch/m68k/amiga/platform.c: <https://github.com/torvalds/linux/blob/master/arch/m68k/include/asm/amigayle.h>. Read.
