# Amiga 600

The Amiga 600 came out in March 1992. It is a small one-piece machine with no numeric keypad, built on the same chip set as the Amiga 500 Plus, with two things added: an IDE port for a 2.5 inch hard disk and a slot for memory and I/O cards (PCMCIA). One new chip, [Gayle](../../chips/gayle/index.md), takes the place of Gary and runs both. Source: A600 System Schematics, April 1992; Amiga Hardware Database.

## Board revisions

| Revision | Notes | Source |
|---|---|---|
| 1, 1.1 | The board is printed "A300". Gayle 01. Kickstart 37.299 or 37.300 | Amiga Hardware Database |
| 1.3 | Printed "A600" | Amiga Hardware Database |
| 1.5 | Kickstart 37.300 or 37.350 | Amiga Hardware Database |
| 2B, 2D | Gayle 02. Kickstart 37.350 | Amiga Hardware Database |

The Commodore service manual that was read covers schematic 315987 revision C.

## Processor

Motorola 68000, soldered to the board, with no socket. Clock 7.15909 MHz on NTSC boards and 7.09379 MHz on PAL boards (the manual prints 7.16 and 7.09). No floating point unit, no memory management unit. Source: A600 System Schematics, system specification. See the [68000 family page](../../chips/mc68000-family/index.md).

## Chip set and chip list

Enhanced chip set (ECS). From the parts list of the A600 System Schematics:

| Position | Part | What it is | Commodore part number |
|---|---|---|---|
| U1 | 68000, 8 MHz | Processor | 390084-01 |
| U2 | 8375 | Agnus (ECS, 2 MB chip RAM) | 390544-01 |
| U3 | 8364 R7 | Paula | 391077-01 |
| U4 | 8373 | Denise (ECS) | 391081-01 |
| U5 | 4145-20 | [Gayle](../../chips/gayle/index.md), 84-pin PLCC | 391155-01 |
| U6 | ROM 256K x 16, 200 ns | Kickstart, 512 KB | 391304-01 |
| U7, U8 | 8520 | The two CIA chips | 391078-01 |
| U10, U11 | Flash memory 128K x 8 (printed "28F10") | Named in the parts list; not known when it was fitted | |
| U12 | CXA1145 | Sony video encoder (colour composite video) | 391084-01 |
| U13 | 6570-30 | Keyboard processor | 391079-01 |
| U14 | NE555 | Reset timer | 391104-01 |
| U15 | LF347 or TL084 | Four operational amplifiers | 391103-01 |
| U16, U17 | DRAM 256K x 16, 120 ns | Chip RAM, 512 KB each | 391105-01 |
| U28 | 1488 | Serial port line driver | 391087-01 |
| U29 | 1489 | Serial port line receiver | 391086-01 |
| X1 | Oscillator 28.63636 MHz (NTSC) or 28.37516 MHz (PAL) | Master clock | 325566-14 (NTSC), 252344-01 (PAL) |
| Y451 | Crystal 4.43619 MHz | PAL colour carrier for the video encoder | |
| Y621 | Ceramic resonator 3 MHz | Clock of the keyboard processor | |

The scan of the parts list is poor in places. The pairing of the last two part numbers with NTSC and PAL is as read; check it against the paper before relying on it.

The chips themselves are described on the pages for Agnus, Denise, Paula and the 8520 under [Chips](../../chips/index.md).

## Memory

| Kind | As sold | Most |
|---|---|---|
| Chip RAM | 512 KB or 1 MB on the board (A600 System Schematics); 1 MB on the boards sold (Amiga Hardware Database) | 2 MB, with a 1 MB card (A601) in the trapdoor slot |
| Fast RAM | none | 4 MB on a memory card in the card slot |
| ROM | 512 KB | |

There is no "slow" RAM at $C00000 on this model; the trapdoor card adds chip RAM.

## Memory map

| Address range | What is there | Source |
|---|---|---|
| $000000-$1FFFFF | Chip RAM (ROM while the overlay is on) | |
| $200000-$5FFFFF | Empty | box below |
| $600000-$9FFFFF | Common memory of a card in the card slot | Linux amigayle.h |
| $A00000-$A1FFFF | Attribute memory of the card | Linux amigayle.h |
| $A20000-$A3FFFF | I/O of the card | Linux amigayle.h |
| $A40000-$A5FFFF | Card reset and control | Linux amigayle.h; box below |
| $A80000-$B7FFFF | Kickstart ROM seen again, twice | box below |
| $BFD000, $BFE001 | The two 8520 chips | |
| $C00000-$D7FFFF | Empty: no repeat of the custom chip registers | box below |
| $DA0000-$DA3FFF | [IDE port](../../components/hard-disk-ide.md) | Linux platform.c |
| $DA8000-$DABFFF | Gayle registers | Linux amigayle.h |
| $DC0000-$DCFFFF | Place for a battery clock; the board has none | box below |
| $DE1000 | Gayle identity register | box below |
| $DFF000-$DFF1FF | Custom chip registers | |
| $E00000-$E7FFFF | Kickstart ROM seen again | box below |
| $F80000-$FFFFFF | Kickstart ROM | A600 System Schematics (512K ROM) |

!!! info "Not in the Commodore documents"
    Differences from the Amiga 500 as WinUAE has them for this model:

    - Addresses from the end of chip RAM up to $BEFFFF where nothing sits read as empty; the 8520 chips answer only in $BF0000-$BFFFFF. On the Amiga 500 the 8520 area is all of $A00000-$BFFFFF.
    - $C00000-$D7FFFF is empty. The custom chip registers are seen only in $DF0000-$DFFFFF. $DD0000-$DEFFFF holds only the Gayle identity register.
    - Gayle owns $D80000-$DDFFFF but answers only in $DA0000-$DBFFFF.
    - $DC0000 is decoded for a clock even though no clock chip is on the board. A clock appears there only when an expansion carries one.
    - The 512 KB ROM is seen at $A80000-$AFFFFF and at $B00000-$B7FFFF as well as at $F80000, and at $E00000.

    Source: [WinUAE, memory.cpp lines 3222 to 3285](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3285) (the map); [WinUAE, gayle.cpp lines 487 to 491](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L487-L491) (where Gayle answers); [WinUAE, memory.cpp lines 3366 to 3384](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3366-L3384) (the ROM repeats); [WinUAE, cfgfile.cpp lines 10001 to 10012](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10001-L10012) (the settings of this model).

## Clocks

One oscillator, X1: 28.63636 MHz (NTSC) or 28.37516 MHz (PAL). The schematic names the clocks made from it: the 7.15909 MHz processor clock and the 7.15909 MHz quadrature clock for the chips (NTSC values). Source: A600 System Schematics, signal list.

| Clock | Divider | NTSC | PAL |
|---|---|---|---|
| Processor clock | crystal / 4 | 7.15909 MHz | 7.09379 MHz |
| Colour clock | crystal / 8 | 3.579545 MHz | 3.546895 MHz |
| E clock for the 8520 chips | processor clock / 10 | 715.909 kHz | 709.379 kHz |

The divider column is worked out from the frequencies; they are the same clocks as on the Amiga 500, described on the [clocks and timing page](../../components/clocks-and-timing.md). Two more clocks stand alone: the 4.43619 MHz crystal of the PAL video encoder and the 3 MHz resonator of the keyboard processor.

!!! info "Not in the Commodore documents"
    The time-of-day counter of CIA-A counts pictures (the vertical sync of the display), not the mains frequency. The 8520 chips of this model are of the kind whose time-of-day alarm has a known fault.

    Source: [WinUAE, cfgfile.cpp line 9919](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9919) and [WinUAE, cfgfile.cpp lines 10001 to 10012](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10001-L10012); [WinUAE, cia.cpp lines 933 to 943](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L933-L943).

## Overlay

After reset the ROM is seen at $000000 so that the 68000 finds its reset vectors.

!!! info "Not in the Commodore documents"
    On this model the overlay is not switched by port A bit 0 of CIA-A. Gayle ends the overlay at the first write to any CIA-A register after a reset.

    Source: [WinUAE, cia.cpp lines 2128 to 2131](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2128-L2131); [WinUAE, cfgfile.cpp lines 10001 to 10012](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10001-L10012).

## Battery clock

None on the board. See the box under "Memory map".

## Disk controllers

- Floppy: Paula and the 8520 chips as on every Amiga. One 880 KB drive is built in. Up to four drives: one on the header inside, three through the external port.
- Hard disk: [IDE port](../../components/hard-disk-ide.md), 44-pin header, for one 2.5 inch drive inside; two drives can share the cable.

## Slots

| Slot | Pins | For | Source |
|---|---|---|---|
| Trapdoor | 40 | Chip RAM card only (the A601, 1 MB). Not the same as the Amiga 500 trapdoor | Amiga Hardware Database; A600 System Schematics |
| Card slot (PCMCIA, JEIDA) | 68 | Memory cards up to 4 MB and I/O cards | A600 System Schematics; Amiga Hardware Database |

There is no Zorro slot, no processor slot and no side expansion port.

## Ports

Serial (25-pin D plug, RS-232), parallel (25-pin D socket), RGB video (23-pin D plug), colour composite video (RCA), RF television output (RCA), two mouse and joystick ports (9-pin D), stereo audio (two RCA), external floppy (23-pin D socket). Inside: floppy header (34 pins), IDE header (44 pins). Source: Amiga Hardware Database; A600 System Schematics (composite and RF).

## Kickstart versions

Kickstart 2.05 in a 512 KB ROM.

| Version | Hard disk support | Source |
|---|---|---|
| 37.299 | None in ROM | Amiga Hardware Database |
| 37.300 | Drives up to 40 MB | Amiga Hardware Database |
| 37.350 | No limit of that kind | Amiga Hardware Database (the page also prints "37.500" once) |

## Sources

- A600 System Schematics, Commodore, April 1992 (schematic 315987 rev C): <https://archive.org/details/A600_System_Schematics_1992-04_Commodore>. Text pages and parts list read; the schematic sheets only as far as the scan gives text.
- Amiga Hardware Database, page A600: <https://amiga.resource.cx/mod/a600.html>. Read.
- Linux, arch/m68k/include/asm/amigayle.h and arch/m68k/amiga/platform.c: <https://github.com/torvalds/linux/blob/master/arch/m68k/include/asm/amigayle.h>. Read.
