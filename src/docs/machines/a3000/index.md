# Amiga 3000

The Amiga 3000 came out in 1990. It is the first Amiga with a 32-bit processor on the board: a 68030 with a floating point chip, 32-bit fast RAM, SCSI with DMA, a display enhancer for VGA-type monitors, a 200-pin processor slot and the first Zorro III slots. It uses the enhanced chip set (ECS) and five new Commodore chips. Source: A3000 System Schematics, April 1990.

Variants described at the end of this page: the tower (Amiga 3000T) and the Unix models (Amiga 3000UX).

## Board revisions

Main board, from Commodore's board revision note of July 1990 and the Amiga Hardware Database:

| Revision | Notes |
|---|---|
| 6.0 | First candidate for production; stayed in the factory |
| 6.1 | First production board. A rework wire runs to the floating point chip. SCSI terminators are soldered on |
| 6.3 | Listed by the Amiga Hardware Database only |
| 7.0 | Only sockets for the SCSI terminator packs. Does not start without at least one SCSI device |
| 7.1 | A pull-up on the SCSI select line (U800 pin 6 to RP350 pin 4) cures that |
| 7.2 | ROMs on a small "tower" board in place of EPROMs |
| 7.3 | Shipped. The ROM tower is held with wire ties |
| 8.0 | None made |
| 8.9 | Shipped. Inner layers of revision 8, outer layers of revision 9 |
| 9.0 | Shipped; the last one |

The slot board ("daughter card") has its own revisions: 3.0 and 4.0 (first ones), 4.1, 4.2, 5.0, 5.1, 6.0, 6.1, 7.0, 7.1. Early ones lack +12 V on pin B9 of the PC slots. Source: the same note.

## Processor

| Model | Processor | Floating point chip | Clock |
|---|---|---|---|
| A3000-16 | 68030 (QFP, soldered) | 68881 (PLCC) | 16 MHz |
| A3000-25 | 68030 (QFP, soldered) | 68882 (PLCC) | 25 MHz |

Source: A3000 System Schematics (specification and parts list). The 68030 has its memory management unit inside. See the [68000 family page](../../chips/mc68000-family/index.md).

A card in the processor slot can take the bus away from the 68030 (line /BOSS) and run the machine itself. Source: The A3000 Local Bus Expansion Slot Specification.

## Chip set and chip list

From the parts list of board assembly 313310 revision D (A3000 System Schematics). The Commodore part numbers could not be read in the scan; those given are from the Big Book of Amiga Hardware.

| Part | What it is | Part number |
|---|---|---|
| MC68030, 16 or 25 MHz | Processor | |
| MC68881 16 MHz or MC68882 25 MHz | Floating point chip | |
| 8372 | Agnus (ECS, 2 MB chip RAM) | |
| 8373 | Denise (ECS) | |
| 8364 | Paula | |
| 8520, two | The CIA chips | |
| Fat Gary, marked 4141F008A | [Fat Gary](../../chips/fat-gary/index.md): address decode, chip selects, bus timeout | 390540-02 |
| Fat Buster | [Buster](../../chips/buster/index.md): Zorro II and III bus control | 390539-07 and others |
| RAM controller | [RAMSEY](../../chips/ramsey/index.md): fast RAM control | |
| DMAC | [SDMAC](../../chips/wd33c93/index.md): SCSI DMA | 390537-02 or -04 |
| WD33C93 | [SCSI chip](../../chips/wd33c93/index.md) | |
| Amber | [Amber](../../chips/amber/index.md): display enhancer control | 390538-03 |
| RP5C01 | Battery clock | |
| ROM, 32 bits wide, in two chips (upper word and lower word) | Kickstart, 512 KB | |
| 514258, 256K x 4, 80 ns, static column | Fast RAM | |
| MSM514221RS-6 and UPD42101C-2 | Video memories of the display enhancer | |
| Delay line, 25 ns in 5 taps | Makes the CLK90 clock | |
| PALs 16L8D and 16R4A | Small logic | |

## Memory

| Kind | As sold | Most |
|---|---|---|
| Chip RAM | 1 MB soldered | 2 MB (eight more chips in sockets) |
| Fast RAM on the board | 1 MB (4 MB on the 25 MHz model with the larger disk) | 16 MB: four banks of eight ZIP chips, either 256K x 4 (1 MB a bank) or 1M x 4 (4 MB a bank), 80 ns, static column or page mode |
| Processor slot | none | 128 MB of address space kept for it |
| Zorro III | none | 1.75 GB of address space kept for it |
| ROM | 512 KB | |

Sources: A3000 System Schematics; notes on the A3000 by Dave Haynie; Amiga Hardware Database.

## Memory map

From the Amiga Hardware Reference Manual, third edition, appendix D, "A3000 memory map":

| Address range | What is there |
|---|---|
| $00000000-$001FFFFF | Chip RAM |
| $00200000-$009FFFFF | Zorro II memory space |
| $00A00000-$00B7FFFF | Zorro II I/O space |
| $00B80000-$00BEFFFF | Reserved |
| $00BF0000-$00BFFFFF | The two 8520 chips |
| $00C00000-$00C7FFFF | "Expansion memory" (the place of the Amiga 500's extra RAM) |
| $00C80000-$00D7FFFF | Reserved |
| $00D80000-$00DBFFFF | Reserved |
| $00DC0000-$00DCFFFF | Battery clock |
| $00DD0000-$00DDFFFF | SCSI control: [SDMAC and WD33C93](../../chips/wd33c93/index.md) |
| $00DE0000-$00DEFFFF | Board registers: [Fat Gary](../../chips/fat-gary/index.md) and [RAMSEY](../../chips/ramsey/index.md) |
| $00DF0000-$00DFFFFF | Custom chip registers |
| $00E00000-$00E7FFFF | Reserved |
| $00E80000-$00EFFFFF | Zorro II I/O and Autoconfig |
| $00F00000-$00F7FFFF | Diagnostic ROM (reserved) |
| $00F80000-$00FFFFFF | Kickstart ROM, 512 KB |
| $01000000-$03FFFFFF | Reserved |
| $04000000-$07FFFFFF | Fast RAM on the board. It ends at $07FFFFFF and grows down |
| $08000000-$0FFFFFFF | Processor slot |
| $10000000-$7FFFFFFF | Zorro III |
| $80000000-$FEFFFFFF | Reserved |
| $FF000000-$FF00FFFF | Zorro III configuration |
| $FF010000-$FFFFFFFF | Reserved |

The manual's table prints three of the ranges with overlapping ends ($DC0000-$DDFFFF, $DD0000-$DEFFFF, and "$00E80000-$0EFFFFFF"); the drawing beside it shows the ranges as given above.

Commodore's older table, in the A3000 System Schematics of April 1990, is coarser and differs in three places. All that was found:

| Range | A3000 System Schematics, 1990 | Hardware Reference Manual, 1991 | One reference implementation (WinUAE) | A second reference implementation (FS-UAE) |
|---|---|---|---|---|
| $C00000-$D7FFFF | Place of the Amiga 500's extra RAM; not used | $C00000-$C7FFFF expansion memory, the rest reserved | Custom chip registers repeat through $C00000-$CFFFFF; $D00000-$D7FFFF empty. [WinUAE, memory.cpp lines 3222 to 3238](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3238) | The same. [FS-UAE, memory.cpp lines 3217 to 3233](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3217-L3233) |
| $D80000-$DDFFFF | $D80000-$D9FFFF custom register repeat or clock; $DA0000-$DBFFFF not used; $DC0000-$DDFFFF clock | $D80000-$DBFFFF reserved; $DC0000 clock; $DD0000 SCSI | $D80000-$DBFFFF empty; $DC0000 clock; $DD0000 SCSI DMA chip. [WinUAE, memory.cpp lines 3223 to 3225](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3223-L3225) [WinUAE, a2091.cpp lines 4048 to 4056](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L4048-L4056) | The same. [FS-UAE, a2091.cpp lines 4052 to 4060](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/a2091.cpp#L4052-L4060) |
| $DE0000-$DFFFFF | Custom chip registers | $DE0000 board registers, $DF0000 custom chip registers | $DE0000 board registers, $DF0000 custom chip registers. [WinUAE, memory.cpp lines 3283 to 3284](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3283-L3284) | The same |

A web search for tests on real machines found nothing on whether the custom registers repeat at $C00000 on an Amiga 3000 (searched: hardware forums, the NetBSD and Linux Amiga lists, the Big Book of Amiga Hardware). The NetBSD list post ["Mystery areas in 3000's memory map"](https://mail-index.netbsd.org/amiga-dev/1994/06/06/0005.html) of 1994 only says that no full list of the $DE0000 block was public.

**What this page uses:** the 1991 manual for every range, which the drivers of Linux and NetBSD and both reference implementations agree with; and, for $C00000-$CFFFFF, the repeat of the custom registers as both reference implementations have it. What would settle the last point: read $C0F01C (the place where INTENAR would repeat) on a real Amiga 3000 and compare with $DFF01C.

!!! info "Not in the Commodore documents"
    - A read of an address where nothing answers gives 0, or a bus error, as set in [Fat Gary](../../chips/fat-gary/index.md). On the older models such a read gives what was last on the data bus.
      Source: [WinUAE, memory.cpp lines 329 to 353](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L329-L353); [WinUAE, memory.cpp lines 417 to 423](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L417-L423); [WinUAE, cfgfile.cpp lines 10044 to 10053](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10044-L10053).
    - The Kickstart ROM is not seen again at $E00000 on this model.
      Source: [WinUAE, cfgfile.cpp lines 10044 to 10053](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10044-L10053); [WinUAE, memory.cpp lines 3366 to 3368](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3366-L3368).
    - Fast RAM on the board ends at $07FFFFFF and starts lower the more there is; memory on a processor slot card starts at $08000000 and grows up.
      Source: [WinUAE, memory.cpp lines 2707 to 2730](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L2707-L2730).
    - Empty Zorro II space reaches up to $BEFFFF; the 8520 chips answer only in $BF0000-$BFFFFF.
      Source: [WinUAE, memory.cpp lines 3226 to 3232](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3226-L3232).

## Clocks

| Clock | Value | Source |
|---|---|---|
| Processor clock (CPUCLK) | 16 MHz or 25 MHz, from its own oscillator | A3000 Local Bus Expansion Slot Specification |
| CLK90 | The processor clock delayed by a quarter period, made with the 25 ns delay line: the 10 ns tap at 25 MHz, the 15 ns tap at 16 MHz (jumper J100) | the same, jumper appendix |
| Video master clock | 28.63636 MHz (NTSC) or 28.37516 MHz (PAL), as on every Amiga | Not read from the A3000 documents; see the [clocks and timing page](../../components/clocks-and-timing.md) |
| C7M and CDAC | 7.16 or 7.09 MHz, for the custom chips and for Zorro II timing | Fat Buster II specification, section 2.1 |
| E clock for the 8520 chips | Not known: which part makes it on this board. The schematic sheets would settle it | |
| WD33C93 clock | about 14.2 MHz | test program amiga_sdmac_test, which measures it on real boards |

The processor clock and the video clock are not tied to each other. Fat Gary and Buster line 68030 cycles up with the 7 MHz clock when the 68030 reaches the chip bus or a Zorro II card.

!!! info "Not in the Commodore documents"
    The time-of-day counter of CIA-A counts the mains frequency on this model and on the tower: 50 a second on PAL machines, 60 a second on NTSC machines. On the Amiga 600, 1200 and 4000 it counts pictures.
    Source: [WinUAE, cfgfile.cpp lines 10044 to 10063](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10044-L10063); [WinUAE, cia.cpp lines 933 to 943](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L933-L943).

## Overlay

After reset the ROM is seen at $000000. Port A bit 0 of CIA-A (the OVL line) switches the overlay off when the ROM writes it low, as on the Amiga 500 and 2000.

!!! info "Not in the Commodore documents"
    This model uses the CIA port bit for the overlay; only the Amiga 600 and 1200 switch it off at the first write to CIA-A.
    Source: [WinUAE, cfgfile.cpp line 9918](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9918); [WinUAE, cfgfile.cpp lines 10044 to 10053](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10044-L10053); [WinUAE, cia.cpp lines 1474 to 1481](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1474-L1481).

## Battery clock

A Ricoh RP5C01 at $DC0000, with a battery. Each of its 4-bit registers takes one longword of address space; the register is read in the low four bits of the byte at $DC0003 + 4 x register number. Sources: A3000 System Schematics, parts list (the chip); Linux amigahw.h (the layout). The same battery keeps the SCSI settings (Amiga Hardware Database).

!!! info "Not in the Commodore documents"
    The clock is of the RP5C01A kind on the Amiga 3000 and 4000 families and of the MSM6242B kind on the Amiga 500 and 2000 type clock cards.
    Source: [WinUAE, cfgfile.cpp lines 10044 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10044-L10087); [WinUAE, cia.cpp lines 2981 to 2984](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2981-L2984).

## Disk controllers

- Floppy: Paula and the 8520 chips. One 880 KB drive (or a 1.76 MB high density drive on later machines). Two drives on the header inside, two through the external port.
- Hard disk: [SCSI](../../components/hard-disk-scsi.md) with the WD33C93 and the SDMAC at $DD0000. 50-pin header inside, 25-pin D socket outside.

## Slots

| Slot | Number | Notes |
|---|---|---|
| Processor slot | 1 | 200 pins. Memory on a card answers at $08000000-$0FFFFFFF; Fat Gary decodes that range on a line named /RAMSLOT |
| Zorro III (also takes Zorro II cards) | 4 | 100 pins each, on the upright slot board |
| Video slot | 1 | In line with one Zorro slot |
| PC (ISA) slots | 2 | In line with two Zorro slots. Power and ground only, until a Bridgeboard is fitted |

Sources: A3000 System Schematics; A3000 Local Bus Expansion Slot Specification; Amiga Hardware Database.

Jumpers on the board that matter to a model (A3000 Local Bus Expansion Slot Specification, appendix): J100 picks the CLK90 delay (1-2 = 25 MHz, 2-3 = 16 MHz, 3-4 = CLK90 from a card); J102 and J104 pick the board's own clock or a card's; J103 routes the floating point chip select.

## Ports

Serial (25-pin D plug), parallel (25-pin D socket), RGB video 15 kHz (23-pin D plug), VGA-type video 31 kHz from the display enhancer (15-pin), two mouse and joystick ports (9-pin D), stereo audio (two RCA), keyboard (5-pin DIN), external floppy (23-pin D socket), external SCSI (25-pin D socket). Inside: floppy header (34 pins), SCSI header (50 pins). A switch on the back turns the display enhancer off. Source: Amiga Hardware Database.

## Kickstart versions

| ROM | Notes |
|---|---|
| "1.4" boot ROM | In early machines. It loads the real Kickstart (1.3 or 2.0) from the hard disk into fast RAM and uses the memory management unit of the 68030 to make that RAM appear as the ROM. It does not work with a 68040 or 68060 |
| 2.04 | In most machines |
| 3.1 | A later replacement |

Sources: Amiga Hardware Database; notes on the A3000 by Dave Haynie (the machine ships with 1.3 and 2.0 on disk). The COLDSTART bit of [Fat Gary](../../chips/fat-gary/index.md) at $DE0002 is what lets such a machine start again from the boot ROM.

## Variants

### Amiga 3000T (tower)

| Item | Difference from the desktop | Source |
|---|---|---|
| Models | 3000T/030: 68030 and 68882 at 25 MHz on the board. 3000T/040: 68040 at 25 MHz on an A3640 card; the 68030 and 68882 are left off the board | Amiga Hardware Database |
| Board revisions | Revision 2 is the A3500 prototype (four ROM sockets). Revision 6.1 is the production board (two ROM sockets) | Amiga Hardware Database |
| Chip RAM | 1 MB soldered, as ZIP chips; sockets for 1 MB more | Amiga Hardware Database |
| Fast RAM | 32 ZIP sockets, 16 MB at most; sold with 4 MB | Amiga Hardware Database |
| Chips | Early 030 machines: DMAC -01 or -02, RAMSEY -04, Buster -07. The 040 machines: DMAC -04 and RAMSEY -07, needed by the A3640 | Amiga Hardware Database |
| Slots | 5 Zorro III, 1 video, 4 PC slots, all on the main board | Amiga Hardware Database |
| Kickstart | 2.04 | Amiga Hardware Database |
| Other | 280 W power supply, small speaker inside | Amiga Hardware Database |

The registers and the memory map are those of the desktop.

!!! info "Not in the Commodore documents"
    The tower is given the same board settings as the desktop: Fat Gary, RAMSEY version code $0D, the SCSI DMA chip at $DD0000, the clock at $DC0000, the mains-frequency time-of-day counter.
    Source: [WinUAE, cfgfile.cpp lines 10044 to 10063](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10044-L10063).

### Amiga 3000UX (Unix models)

The Amiga 3000UX is the 25 MHz Amiga 3000 sold with AT&T Unix System V Release 4 (Commodore's "Amiga Unix") in place of AmigaOS, a three-button mouse, and usually a tape drive (A3070), the A2410 graphics card and the A2065 Ethernet card. Source: Amiga Hardware Database, A3000 page. The board is the same; nothing in this page changes for it.

Not known: whether the Unix models had a different boot ROM. A dump of the ROMs of such a machine would settle it.

## Sources

- A3000 System Schematics, Commodore part number 314677-02, April 1990: <https://archive.org/details/a-3000-system-schematics-pn-314677-02-1990-apr>. Text pages and parts lists read; the schematic sheets not.
- Amiga Hardware Reference Manual, third edition, Commodore-Amiga, 1991, appendix D, A3000 memory map: <https://amigadev.grimore.org/Hardware_Manual_guide/node00D4.html>. Read from a text copy.
- The A3000 Local Bus Expansion Slot Specification, revision 2.0, Commodore-Amiga, 16 July 1991: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/a3kcpu.pdf>. Chapters 1 and 2 and the jumper appendix read.
- Notes on the A3000 by Dave Haynie: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/a3000.des.txt>, and the A3000 board revision note by Hedley Davis, July 1990: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/pcb.rev.txt>. Both read in full.
- Fat Buster II specification, Commodore, 1991: <https://www.devili.iki.fi/mirrors/haynie/chips/buster/docs/buster2.pdf>. Sections 1 and 2 read.
- Amiga Hardware Database, pages A3000 and A3000T: <https://amiga.resource.cx/mod/a3000.html>, <https://amiga.resource.cx/mod/a3000t.html>. Read.
- Big Book of Amiga Hardware, chip pages: <https://bigbookofamigahardware.com/bboah/product.aspx?id=1491>, <https://bigbookofamigahardware.com/bboah/product.aspx?id=1484>, <https://bigbookofamigahardware.com/bboah/product.aspx?id=1488>, <https://bigbookofamigahardware.com/bboah/product.aspx?id=1481>. Read.
- Linux, arch/m68k/include/asm/amigahw.h: <https://github.com/torvalds/linux/blob/master/arch/m68k/include/asm/amigahw.h>. Read. Backs the clock chip layout.
- amiga_sdmac_test by Chris Hooper: <https://github.com/cdhooper/amiga_sdmac_test>. The file sdmac.c read in part.
