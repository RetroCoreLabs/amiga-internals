# Fat Gary

Fat Gary is the board logic chip of the Amiga 3000, the Amiga 3000 tower, the Amiga 4000 and the Amiga 4000 tower. It does for the 68030 bus what [Gary](../gary/index.md) does for the 68000 bus: it decodes the address, makes the chip selects, and ends the access. It does not handle the fast RAM (that is [RAMSEY](../ramsey/index.md)) and not the expansion slots (that is [Buster](../buster/index.md)).

Commodore's own words for the Amiga 3000: Fat Gary gives chip select and DSACK for the parts on the board, such as the two 8520 chips, the battery clock, chip RAM, the ROMs and the SCSI DMA chip. Source: A3000 System Schematics, April 1990, "Custom chips".

## Versions

| Name | Marking | Commodore part number | Used in | Source |
|---|---|---|---|---|
| Fat Gary | 4141F008A | not readable in the scan | A3000 | A3000 System Schematics, parts list of board 313310 rev D |
| Fat Gary 41 (4393) | | 390540-02 | A3000, A4000 | Big Book of Amiga Hardware |
| Fat Gary 41 (4791) | | 390540-02 | A3000 | Big Book of Amiga Hardware |
| Gary+ | | | A3000+ (a machine that was never sold) | The A3000+ System Specification |

Package: PLCC. Source: Big Book of Amiga Hardware. Not known: the pin count. The A3000 board revision note speaks of sockets for 84-pin PLCC parts on the board but does not say which chips sit in them.

The identity code that the chip gives (see "Identity register" below) is $00 for the Fat Gary of the Amiga 3000 and $90 for Gary+. Source: The A3000+ System Specification, section 2.1.3.

Not known: the pin list. No Commodore pin list of Fat Gary was found. The A3000 schematic sheets (see Sources) show every pin with its net name and would settle it; the scan has no usable text.

## What it does

From The A3000+ System Specification, section 2.1, which describes Gary+ and says where the Amiga 3000 chip is the same:

- Chip select, and for some parts the timing, for the display chip that owns chip RAM (Agnus or Alice), the two 8520 chips, the SCSI DMA chip, the ROM and the 68881 or 68882. It gives each part the cycle length and the bus width that the part needs.
- Control of the buffers between the 68030 bus and the chip bus, and of byte access to the chip bus.
- Switching between the board's own video clock and the clock of a genlock.
- Reset: power-on detect and keyboard reset.
- Bus timeout and bus error.
- The upper address lines for a Zorro II card that masters the bus.
- A decode of $08000000-$0FFFFFFF on a line named /RAMSLOT, for a memory card in the processor slot. Source: The A3000 Local Bus Expansion Slot Specification, section 2.1.

ROM cycle length is set by a jumper: 160 ns or 280 ns on the A3000+ (A3000+ specification, section 2.1); 160 ns or 200 ns on the Amiga 4000, jumper J151 (notes on the A4000 by Dave Haynie).

Access to chip RAM has no fixed length. It ends when the display chip gives the 68030 a free slot, as on the older models.

## Registers

All registers are one byte wide, sit in supervisor data space, and use only bit 7 of the byte. Source: The A3000+ System Specification, table 2-1.

| Address | Bit | Name | Read/write | In which chip | Meaning |
|---|---|---|---|---|---|
| $00DE0000 | 7 | TIMEOUT | read/write | Fat Gary and Gary+ | Picks the kind of bus timeout |
| $00DE0001 | 7 | TOENB* | read/write | Fat Gary and Gary+ | Turns the bus timeout off |
| $00DE0002 | 7 | COLDSTART | read/write | Fat Gary and Gary+ | 1 after power-on |
| $00DE1000 | 7 | DSPRST* | read/write | Gary+ only | Reset line of the signal processor of the A3000+ |
| $00DE1001 | 7 | KBRSTEN | read/write | Gary+ (Not known for Fat Gary) | 1 = ignore the keyboard reset |
| $00DE1002 | 7 | GARYID | read/write | Fat Gary and Gary+ | Identity code, one bit per read |

The address $00DE0003 and $00DE0043 in the same block belong to [RAMSEY](../ramsey/index.md).

### TIMEOUT and TOENB*

When the 68030 reads or writes an address where nothing answers, something has to end the access. On the Amiga 3000 the end of an access can come from Fat Gary, RAMSEY, Buster, the 68882 or a card in the processor slot, so Fat Gary keeps a timer. Source: The A3000+ System Specification, section 2.1.1.

| TIMEOUT | TOENB* | What happens to an access that nobody answers |
|---|---|---|
| 0 | 0 | After 9 microseconds Fat Gary ends it as a normal 32-bit access (DSACK0 and DSACK1). The program does not notice. This is the state after power-on, used while the ROM looks for hardware. |
| 1 | 0 | After 250 milliseconds Fat Gary ends it with a bus error (BERR). This is the normal state while AmigaOS 2.0 runs. |
| any | 1 | No timeout at all. |

No timer runs during an access to the chip bus, because the display chip may keep the 68030 waiting for a long time there.

The Commodore text and working reference code do not agree on these two bits. All that was found:

| Where | Bit 7 of $DE0000 (TIMEOUT) | Bit 7 of $DE0001 (TOENB*) |
|---|---|---|
| Commodore, A3000+ System Specification, section 2.1.1 | 1 = end the access with a bus error after 250 ms; 0 = end it normally after 9 microseconds | 1 = no timeout at all |
| One reference implementation, WinUAE: [WinUAE, memory.cpp lines 314 to 328](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L314-L328), [WinUAE, memory.cpp lines 417 to 423](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L417-L423), [WinUAE, memory.cpp lines 1464 to 1468](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1464-L1468), [WinUAE, gayle.cpp lines 908 to 913](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L908-L913) | 1 = the access is slow (a wait); no bus error from this bit alone | 1 = a read of an empty address gives a bus error; a write does too when the processor has a memory management unit; an instruction fetch from an empty address gives a bus error instead of stopping the processor |
| A second reference implementation, FS-UAE: [FS-UAE, memory.cpp lines 311 to 325](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L311-L325), [FS-UAE, memory.cpp lines 414 to 420](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L414-L420), [FS-UAE, gayle.cpp lines 908 to 913](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L908-L913) | the same as the first | the same as the first |
| Search: a test program for real Amiga 3000 boards ([amiga_sdmac_test](https://github.com/cdhooper/amiga_sdmac_test), file sdmac.c) | its note on $DE0000 says bit 7 = 1 gives a bus error on timeout, otherwise a normal end; it saves the byte, changes it while it probes, and puts it back | not used |
| Search: NetBSD mailing list, 1994, ["Mystery areas in 3000's memory map"](https://mail-index.netbsd.org/amiga-dev/1994/06/06/0005.html) | says no full list of $DE0000-$DEFFFF was public then; nothing on these two bits | nothing |

The test program agrees with the Commodore text about $DE0000. Nothing was found on real machines that shows what $DE0001 does.

**What this page uses:** the behaviour of the two reference implementations, because the house rule is to take them where they and a document differ, and because they start the real ROMs. So: both bits clear, an access to an empty address ends at once and a read gives 0; bit 7 of $DE0001 set, it ends in a bus error; bit 7 of $DE0000 set, it is slow. What would settle it: on a real Amiga 3000, in supervisor mode, set each of the two bits in turn and read an empty address such as $00D00000 with a bus error handler in place.

!!! info "Not in the Commodore documents"
    The addresses that count as "nothing sits here" for this rule are, with Fat Gary fitted: $D00000-$DBFFFF and $DD0000-$DDFFFF where no part is fitted, and every other empty address from $B80000 up, except $DF8000-$DFFFFF, $E80000-$F7FFFF and any address that an Autoconfig card has taken. Addresses below $B80000 never give a bus error.

    The registers repeat through $DE0000-$DE7FFF. Only the two lowest address bits pick the register: 0 = TIMEOUT, 1 = TOENB*, 2 = COLDSTART. A read gives the bit in bit 7 and ones in bits 6 to 0. $DE8000-$DEFFFF holds nothing.

    Source: [WinUAE, memory.cpp lines 294 to 312](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L294-L312) (which addresses count as empty); [WinUAE, gayle.cpp lines 898 to 915](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L898-L915) and [WinUAE, gayle.cpp lines 917 to 958](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L917-L958) (the register decode); [FS-UAE, memory.cpp lines 291 to 309](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L291-L309) (the same in FS-UAE).

### COLDSTART

Bit 7 of $DE0002 is 1 after power-on and only then. A program writes it to 0; it then stays 0 through every later reset until the power is switched off. The ROM uses it to tell a cold start from a warm start. Source: The A3000+ System Specification, section 2.1.2.

!!! info "Not in the Commodore documents"
    On an Amiga 3000 with the early ROM that loads Kickstart from disk, an operating system that takes over the machine sets bit 7 of $DE0002 back to 1 before it resets, so that the ROM starts from the beginning again. Without this the machine has to be switched off and on to start again. Source: the Amiga start-up code of Linux (arch/m68k/amiga/config.c) and of NetBSD (sys/arch/amiga/amiga/amiga_init.c), both read.

    At power-on WinUAE sets COLDSTART to 1 and TIMEOUT and TOENB* to 0. A reset from the keyboard or from the RESET instruction does not change the three bits.

    Source: [WinUAE, gayle.cpp lines 2290 to 2300](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L2290-L2300).

### Identity register

To read the identity code, write a 0 to $DE1002, then read $DE1002 eight times. Each read gives one bit of the code in bit 7, highest bit first. The upper four bits of the code say what kind of chip it is, the lower four its revision. Source: The A3000+ System Specification, section 2.1.3.

| Chip | Code |
|---|---|
| Fat Gary of the Amiga 3000 | $00 |
| Gary+ of the A3000+ | $90 |

Not known: the code of the Fat Gary in the Amiga 4000. A read of the eight bits on a real Amiga 4000 would settle it.

The same way of reading is used by [Gayle](../gayle/index.md) at $DE1000, with the codes $D0 and $D1.

## Jumpers that change what Fat Gary does

Amiga 4000 board, from the notes on the A4000 by Dave Haynie:

| Jumper | Name | Positions |
|---|---|---|
| J151 | ROM SPEED | 1-2 = 200 ns ROM, 2-3 = 160 ns ROM |
| J100 | CLK90 SOURCE | 1-2 = from the board, 2-3 = from the processor card |
| J104 | CPU CLOCK SOURCE | 1-2 = from the board, 2-3 = from the processor card |

## Machines

- [Amiga 3000](../../machines/a3000/index.md), with the tower and the Unix models
- [Amiga 4000](../../machines/a4000/index.md), with the tower

## Sources

- The A3000+ System Specification, document revision 0.6, Dave Haynie, Commodore-Amiga, 17 July 1991: <https://www.devili.iki.fi/mirrors/haynie/research/a3000p/docs/a3000p.pdf>. Chapters 1 and 2 read. Backs the register table, the timeout rules, the cold start bit and the identity code.
- A3000 System Schematics, Commodore part number 314677-02, April 1990: <https://archive.org/details/a-3000-system-schematics-pn-314677-02-1990-apr>. The text pages and the parts lists read; the schematic sheets not. Backs the description and the marking.
- The A3000 Local Bus Expansion Slot Specification, revision 2.0, Scott Schaeffer and Dave Haynie, Commodore-Amiga, 16 July 1991: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/a3kcpu.pdf>. Chapters 1 and 2 and the jumper appendix read. Backs /RAMSLOT.
- Notes on the A4000 by Dave Haynie (answers to a list of questions, no date): <https://www.devili.iki.fi/mirrors/haynie/systems/amiga4k/docs/a4000.not.txt>. Read in full. Backs the jumpers.
- A3000 board revision note by Hedley Davis, Commodore, 27 July 1990: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/pcb.rev.txt>. Read in full.
- Big Book of Amiga Hardware, page "Gary": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1491>. Read. Backs the part numbers.
- Linux, arch/m68k/amiga/config.c: <https://github.com/torvalds/linux/blob/master/arch/m68k/amiga/config.c>, and NetBSD, sys/arch/amiga/amiga/amiga_init.c: <https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/amiga/amiga_init.c>. Both read. Back the use of $DE0002.
