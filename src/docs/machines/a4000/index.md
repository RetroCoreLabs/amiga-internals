# Amiga 4000

The Amiga 4000 came out in September 1992. It is the follow-up to the [Amiga 3000](../a3000/index.md), with the AGA chip set. The processor sits on a card in the 200-pin processor slot. The board keeps Fat Gary, RAMSEY and Buster from the Amiga 3000, drops the SCSI port and the display enhancer, and gains an IDE port. Source: Amiga Hardware Database.

Models on this page: the A4000/040, the A4000/030, the processor cards A3640 and A3630, and the tower (A4000T).

No Commodore document on the A4000 board with register or address detail was found. What Commodore's own people wrote is limited to the notes by Dave Haynie named under Sources. So most hard detail on this page stands in "Not in the Commodore documents" boxes.

## Board revisions

| Revision | Notes |
|---|---|
| 1 | Chip RAM in a SIMM socket. Alice and Lisa in sockets. Buster 7 and RAMSEY 4. Rechargeable NiCad battery |
| 2 | A4000/030 with the 68EC030 on an A3630 card; A4000/040 with the 68040 on an A3640 card revision 3.0 |
| B | Alice and Lisa soldered |
| C, D | No details given |
| D "cost reduced" | A4000/030: 68EC030 soldered to the main board, PLCC socket for a 68881 or 68882, oscillators of 28 MHz and 50 MHz. A4000/040: 68LC040 on an A3640 revision 3.1; only the 28 MHz oscillator is fitted, the 50 MHz clock comes from the card. Chip RAM soldered. Buster 11 in a socket. Lithium battery that cannot be recharged |

Source: Amiga Hardware Database. Most machines have Buster revision 9, which has faults with Zorro III cards that master the bus; see the [Buster page](../../chips/buster/index.md).

## Processor and processor cards

| Model | Processor | Where | Floating point | Clock |
|---|---|---|---|---|
| A4000/040 | 68040, or 68LC040 on late machines | A3640 card | Inside the 68040; none with the 68LC040 | 25 MHz |
| A4000/030 | 68EC030 | A3630 card; soldered to the main board on late machines | Socket for a 68881 or 68882 | 25 MHz |

Source: Amiga Hardware Database, A4000, A3630 and A3640. See the [68000 family page](../../chips/mc68000-family/index.md).

The A3640 card, from the notes on the A4000 by Dave Haynie and the Amiga Hardware Database:

- 68040 in a socket; the full 68040, the 68LC040 and the 68EC040 fit the same socket.
- No floating point socket and no memory on the card.
- Revisions 3.0, 3.1 and 3.2.
- Jumper J400 "MAP ENABLE" and jumper J100 "EMULATOR" (the latter drives the 68040's input that turns its memory management unit off).
- In an Amiga 3000 with Kickstart 2.04 it does not work with RAMSEY -04 and static column RAM; RAMSEY -07 with DMAC -04 works.

The A3630 card (the "030 board" of the notes):

- 68EC030 at 25 MHz (QFP), optional 68881 or 68882.
- Jumpers: J100 floating point chip package (PLCC or PGA); J101 floating point clock source (its own oscillator or the board's 25 MHz); J103 "MAP ENABLE"; J201 and J202 choose a 68020 or a 68030; J203 bus grant for a 68020 or a 68030.

Not known: what "MAP ENABLE" maps. The schematic of either card would settle it.

Jumpers on the main board that tell it which processor is there (notes on the A4000):

| Jumper | Name | Positions |
|---|---|---|
| J100 | CLK90 source | 1-2 = from the board, 2-3 = from the processor card |
| J104 | Processor clock source | 1-2 = from the board, 2-3 = from the processor card |
| J850 | DSACK enable | 1-2 = a 68020 is fitted; open = 68030 or 68040 |
| J151 | ROM speed | 1-2 = 200 ns, 2-3 = 160 ns |
| J852 | RAM size | 1-2 = 4 MB modules, 2-3 = 1 MB modules |
| J351 | DF1 enable | Second floppy drive |
| J500 | Sync on green | Video |
| J211-J213, J501-J503 | For Alice and Lisa | Must not be changed |

## Chip set and chip list

AGA chip set. From the Amiga Hardware Database and the Big Book of Amiga Hardware; no Commodore parts list was found.

| Part | What it is | Part number |
|---|---|---|
| Alice (8374) | AGA chip that owns chip RAM | |
| Lisa (4203) | AGA video chip | |
| Paula (8364) | Sound, floppy, serial, interrupts | |
| 8520, two | The CIA chips | |
| [Fat Gary](../../chips/fat-gary/index.md) | Address decode, chip selects, bus timeout | 390540-02 |
| [RAMSEY](../../chips/ramsey/index.md) | Fast RAM control | |
| [Buster](../../chips/buster/index.md) (Super Buster) | Zorro II and III bus control | 390537-09 or 390539-11 |
| Bridgette | Called a "complex buffer" by the Amiga Hardware Database | 391380-01 |
| Clock chip | Battery clock at $DC0000 | |

The chip numbers 8374, 4203 and 8364 are those printed in the A1200 schematics for the same three chips.

Not known: what Bridgette does in detail, its pins, and the part numbers of the other chips. The A4000 schematics would settle it.

## Memory

| Kind | As sold | Most |
|---|---|---|
| Chip RAM | 2 MB | 2 MB: one 72-pin SIMM of 1 or 2 MB on most boards, soldered (70 ns) on late boards |
| Fast RAM on the board | varies | 16 MB: four 72-pin SIMM sockets, modules of 1, 4 or 8 MB, all alike; 8 MB modules go in every second socket |
| Processor slot | none | 128 MB |
| Zorro III | none | 1 GB and more |
| ROM | 512 KB | |

The fast RAM access time can be set by a program to 60 or 80 ns. EDO memory does not work on the board. Source: Amiga Hardware Database.

## Memory map

!!! info "Not in the Commodore documents"
    The map is that of the [Amiga 3000](../a3000/index.md) with these differences:

    | Address range | Amiga 3000 | Amiga 4000 |
    |---|---|---|
    | $DD0000-$DD1FFF | SCSI DMA chip | Nothing on the desktop model; the SCSI chip on the tower |
    | $DD2000-$DD3FFF | (the SCSI block repeats) | [IDE port](../../components/hard-disk-ide.md): drive registers from $DD2020, interrupt flag at $DD3020 |
    | $DE0003, $DE0043 | RAMSEY, version code $0D | RAMSEY, version code $0F |

    The rest is the same: chip RAM at 0, Zorro II space, 8520 chips in $BF0000-$BFFFFF, custom chip registers repeated through $C00000-$CFFFFF and at $DF0000, $D00000-$DBFFFF empty, clock at $DC0000, Fat Gary and RAMSEY registers at $DE0000, ROM at $F80000 and not repeated at $E00000, board fast RAM ending at $07FFFFFF, processor slot memory from $08000000, Zorro III from $10000000. A read of an empty address gives 0 or a bus error as set in Fat Gary.
    Source: [WinUAE, cfgfile.cpp lines 10064 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10064-L10087); [WinUAE, memory.cpp lines 3222 to 3284](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3284); [WinUAE, gayle.cpp lines 45 to 63](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L45-L63).

The IDE address is also in the Linux driver (base $DD2020, interrupt register $DD3020), and the SCSI address of the tower in the Linux and NetBSD drivers ($DD0040).

## Clocks

| Clock | Value | Source |
|---|---|---|
| Video master clock | 28 MHz oscillator (28.63636 MHz NTSC, 28.37516 MHz PAL on the other models; not read for this board) | Amiga Hardware Database names a "28 MHz" oscillator |
| Processor clock | 25 MHz, made from a 50 MHz oscillator on the main board or taken from the processor card (jumper J104) | Amiga Hardware Database; notes on the A4000 |
| CLK90 | The processor clock a quarter period later; from the board or from the card (jumper J100) | notes on the A4000 |
| Floating point clock on the A3630 | Its own oscillator or the board's 25 MHz (jumper J101 on the card) | notes on the A4000 |

!!! info "Not in the Commodore documents"
    The time-of-day counter of CIA-A counts pictures (vertical sync) on the Amiga 4000 and its tower, not the mains frequency as on the Amiga 3000.
    Source: [WinUAE, cfgfile.cpp line 9919](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9919); [WinUAE, cfgfile.cpp lines 10064 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10064-L10087); [WinUAE, cia.cpp lines 933 to 943](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L933-L943).

## Overlay

!!! info "Not in the Commodore documents"
    As on the Amiga 3000: ROM at $000000 after reset, switched off by port A bit 0 of CIA-A.
    Source: [WinUAE, cfgfile.cpp line 9918](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9918); [WinUAE, cia.cpp lines 1474 to 1481](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1474-L1481).

## Battery clock

At $DC0000, one 4-bit register in each longword, as on the Amiga 3000. Source: Linux amigahw.h (the layout it gives for the Amiga 3000 type clock at $DC0000).

!!! info "Not in the Commodore documents"
    The clock chip is of the RP5C01A kind.
    Source: [WinUAE, cfgfile.cpp lines 10064 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10064-L10087); [WinUAE, cia.cpp lines 2981 to 2984](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2981-L2984).

## Disk controllers

- Floppy: Paula and the 8520 chips. One 1.76 MB high density drive. Two drives inside, two through the external port (none on the tower, which has no external floppy port).
- Hard disk: [IDE port](../../components/hard-disk-ide.md), 40-pin header with buffers, two drives. The AmigaOS driver for it is named scsi.device (notes on the A4000).
- The tower also has [SCSI](../../components/hard-disk-scsi.md) with the [NCR 53C710](../../chips/ncr53c710/index.md).

## Slots

| Slot | Desktop | Tower |
|---|---|---|
| Processor slot, 200 pins | 1 | 1 |
| Zorro III (also takes Zorro II cards) | 4 | 5 |
| Video slot, extended for 24-bit colour | 1 | 2 |
| PC (ISA) slots, power only until a Bridgeboard is fitted | 3 | 4 |

Source: Amiga Hardware Database. The video slot has two connectors, one of 36 pins and one of 54 pins; the pin lists are in the notes on the A4000 by Dave Haynie.

The processor slot is the one of the Amiga 3000: see the A3000 Local Bus Expansion Slot Specification.

## Ports

Serial (25-pin D plug), parallel (25-pin D socket), RGB video (23-pin D plug), two mouse and joystick ports (9-pin D), stereo audio (two RCA), keyboard (6-pin mini-DIN on the desktop, 5-pin DIN on the tower), external floppy (23-pin D socket, desktop only). Inside: floppy header (34 pins), IDE header (40 pins), audio input header (3 pins: left, ground, right). There is no VGA-type plug: Lisa makes the 31 kHz modes itself. A key lock on the desktop locks the keyboard and the mouse. Sources: Amiga Hardware Database; notes on the A4000.

## Kickstart versions

| Model | Version |
|---|---|
| A4000 desktop | 3.0; can be replaced by 3.1 |
| A4000 tower | 3.1 |

Source: Amiga Hardware Database.

## The tower (Amiga 4000T)

| Item | Value |
|---|---|
| Models | A4000T/040 (Commodore, later Escom): A3640 card revision 3.2, 68040 at 25 MHz. A4000T/060 (Escom): a card by Quikpak with a 68060 at 50 MHz and four SIMM sockets for up to 128 MB |
| Board revision | 4 |
| Chip RAM | 2 MB soldered, 70 ns |
| Fast RAM | four SIMM sockets, 16 MB at most; modules of 1, 2, 4 or 8 MB |
| Chips | As the desktop; Buster revision 11 |
| SCSI | [NCR 53C710](../../chips/ncr53c710/index.md), Fast SCSI-2, at $DD0040; 50-pin header inside, 50-pin D-type socket outside; active termination |
| IDE | As the desktop |
| Floppy | High density drive on Commodore machines, 880 KB drive on Escom machines; no external floppy port |
| Power supply | 250 W (Commodore), 200 W (Escom) |

Source: Amiga Hardware Database, A4000T. Production stopped in April 1994 and started again under Escom in May 1995.

!!! info "Not in the Commodore documents"
    - The SCSI chip answers in the low part of the $DD0000 block, below the IDE port at $DD2020. The low eight address bits are used: offsets $40 and up reach the chip, with the low six bits as the register number in big-endian order; offsets below $40 give 0.
      Source: [WinUAE, gayle.cpp lines 647 to 661](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L647-L661); [WinUAE, gayle.cpp lines 699 to 716](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L699-L716); [WinUAE, ncr_scsi.cpp lines 432 to 436](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ncr_scsi.cpp#L432-L436).
    - A read of $DD3000 gives all ones on this model. The place belongs to a bank of option switches for the SCSI chip.
      Source: [WinUAE, gayle.cpp lines 669 to 670](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L669-L670); [WinUAE, gayle.cpp lines 705 to 706](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L705-L706); [WinUAE, gayle.cpp lines 733 to 734](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L733-L734).
    - The other board settings are those of the desktop.
      Source: [WinUAE, cfgfile.cpp lines 10076 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10076-L10087).

## Known fault

Fast RAM on the board answers twice when a Zorro III card that masters the bus holds its cycle strobe too long after the acknowledge. See the [RAMSEY page](../../chips/ramsey/index.md).

## Sources

- Notes on the A4000 by Dave Haynie (answers to questions, no date): <https://www.devili.iki.fi/mirrors/haynie/systems/amiga4k/docs/a4000.not.txt>, and his note on the fast RAM problem: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga4k/docs/z2mb.prb.txt>. Both read in full.
- Amiga Hardware Database, pages A4000, A4000T, A3630 and A3640: <https://amiga.resource.cx/mod/a4000.html>, <https://amiga.resource.cx/mod/a4000t.html>, <https://amiga.resource.cx/exp/a3630>, <https://amiga.resource.cx/exp/a3640>. Read.
- Big Book of Amiga Hardware, pages "Bridgette", "Buster" and "Gary": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1482>, <https://bigbookofamigahardware.com/bboah/product.aspx?id=1484>, <https://bigbookofamigahardware.com/bboah/product.aspx?id=1491>. Read.
- Linux, drivers/ata/pata_gayle.c, drivers/scsi/a4000t.c, arch/m68k/amiga/platform.c and arch/m68k/include/asm/amigahw.h: <https://github.com/torvalds/linux>. Read.
- NetBSD, sys/arch/amiga/dev/afsc.c: <https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/dev/afsc.c>. Read.
- The A3000 Local Bus Expansion Slot Specification, revision 2.0, Commodore-Amiga, 16 July 1991: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/a3kcpu.pdf>.
