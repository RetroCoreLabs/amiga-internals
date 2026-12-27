# RAMSEY

RAMSEY is the fast RAM controller of the Amiga 3000 and the Amiga 4000. It runs up to 16 MB of 32-bit RAM on the board: it decodes the address, makes the row and column address and the strobes for the RAM chips, and refreshes them. Its second job is to hold the address counter for the SCSI DMA chip of the Amiga 3000 (see [WD33C93, DMAC and SDMAC](../wd33c93/index.md)). Source: A3000 System Schematics, April 1990, "Custom chips"; The A3000+ System Specification, sections 1.1 and 2.2.

## Versions

| Version code read at $DE0043 | Chip | Used in | Source |
|---|---|---|---|
| $7F | RAMSEY revision 1 | not known | test program for Amiga 3000 boards (amiga_sdmac_test) |
| $0D | RAMSEY marked -04, the first one sold in the Amiga 3000 | A3000, A3000 tower | A3000+ specification, section 2.2.2; the test program |
| $0E or higher | Later RAMSEY, with page-detect mode repaired | A3000+ and later | A3000+ specification, section 2.2.2 |
| $0F | RAMSEY marked -07 | later A3000 and A3000 tower boards, A4000, A4000 tower | the test program; see the box below for the A4000 |

The test program notes that RAMSEY -07 lets its registers be read only in supervisor mode.

The chips are marked with a revision number: the Amiga Hardware Database names "Ramsey 4" on A4000 boards of revision 1, and "Ramsey-04" and "Ramsey-07" for the Amiga 3000. The Big Book of Amiga Hardware says that the SCSI DMA chip marked -02 is meant to work with Ramsey-04 and the one marked -04 with Ramsey-07, and that the pairs cannot be mixed.

!!! info "Not in the Commodore documents"
    WinUAE gives the version code $0D to the Amiga 3000 and the Amiga 3000 tower and $0F to the Amiga 4000 and the Amiga 4000 tower. It treats a board whose code is below $0F as carrying the older SCSI DMA chip.

    Source: [WinUAE, cfgfile.cpp lines 10044 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10044-L10087); [WinUAE, a2091.cpp line 4054](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L4054).

Not known: the Commodore part numbers and the pin list. The A3000 schematic sheets show the pins; the scan has no usable text. The parts list of the A3000 calls the chip only "RAM CONTROLLER".

## Where the RAM sits

RAMSEY's RAM fills the space below $08000000. It starts at the top, $07FFFFFF, and grows down as more RAM is fitted. Source: A3000 System Schematics, memory map ("$01000000-$07FFFFFF on board 32 bit RAM space, this grows down from $07FFFFFF").

| RAM fitted | Address range |
|---|---|
| 1 MB | $07F00000-$07FFFFFF |
| 4 MB | $07C00000-$07FFFFFF |
| 8 MB | $07800000-$07FFFFFF |
| 16 MB | $07000000-$07FFFFFF |

The ranges in the table are worked out from that rule. The A3000+ specification says the same in other words.

The RAM is in four banks. A bank is either 1 MB (eight 256K x 4 chips) or 4 MB (eight 1M x 4 chips); all banks must be the same size. Source: notes on the A3000 by Dave Haynie; Amiga Hardware Database, A3000.

RAMSEY does not answer while the /WAIT line of the processor slot is low. A cache card uses this to keep RAMSEY out of an access. Source: The A3000 Local Bus Expansion Slot Specification, section 2.1.

## Registers

Two registers, each one byte, in supervisor data space. Source: The A3000+ System Specification, table 2-2.

| Address | Name | Read/write |
|---|---|---|
| $00DE0003 | Control | read/write |
| $00DE0043 | Version | read |

### $DE0003 control

| Bit | Name | Meaning |
|---|---|---|
| 7 | TEST | Used in the factory test |
| 6-5 | REFRESH RATE | Time between refresh cycles, see the table below |
| 4 | RAMWIDTH | 1 = RAM chips 4 bits wide (256K x 4 or 1M x 4). 0 = chips 1 bit wide (1M x 1) |
| 3 | RAMSIZE | 0 = 256K x 4 chips (1 MB a bank), 1 = 1M x 4 chips (4 MB a bank) |
| 2 | WRAP | 1 = a burst wraps round inside its group of four longwords |
| 1 | BURST | 1 = answer a 68030 burst request |
| 0 | PAGE DETECT | 1 = page-detect mode on |

A value written to $DE0003 does not act until the next refresh cycle. A program that has to wait for the change reads the register in a loop until the bit shows the new value. Source: A3000+ specification, section 2.2.

RAMWIDTH is 1 after power-on on the A3000+. RAMSIZE follows a jumper on the board (J852 on the A3000+ and on the A4000, where 1-2 selects 4 MB modules and 2-3 selects 1 MB modules); it can be written, but there is normally no reason to. Source: A3000+ specification, section 2.2.1; notes on the A4000 by Dave Haynie.

| REFRESH RATE (bits 6-5) | Clocks between refresh cycles | Time at 25 MHz |
|---|---|---|
| 00 | 154 | 6.16 microseconds |
| 01 | 238 | 9.52 microseconds |
| 10 | 380 | 15.2 microseconds |
| 11 | | No refresh at all |

The RAM needs a refresh cycle at least every 15.625 microseconds in the plain mode and at least every 10 microseconds in page-detect mode. Source: A3000+ specification, section 2.2.1 and table 2-3.

!!! info "Not in the Commodore documents"
    In WinUAE the control register is 0 after power-on, keeps its value through a keyboard reset, and reads back the written value at once. The control register is seen at every address in $DE0000-$DE7FFF whose two lowest bits are 11 and whose bits 7 and 6 are 00; the version register at every such address whose bits 7 and 6 are 01. Addresses with the two lowest bits 11 and bits 7 and 6 equal to 10 or 11 read $FF.

    Source: [WinUAE, gayle.cpp lines 898 to 915](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L898-L915) (writing); [WinUAE, gayle.cpp lines 917 to 958](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L917-L958) (reading); [WinUAE, gayle.cpp lines 2295 to 2300](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L2295-L2300) (power-on values).

Not known: what the bits mean on the Amiga 4000, where the RAM is in SIMM modules and the access time can be set to 60 or 80 ns by a program (Amiga Hardware Database, A4000). A RAMSEY specification for the A4000 chip, or the A4000 ROM code that writes $DE0003, would settle it.

### $DE0043 version

Eight bits, read only. See "Versions" above.

## Memory cycles

From The A3000+ System Specification, section 2.2.2. A clock is one period of the processor clock (40 ns at 25 MHz).

| Mode | Bits | Length of a cycle |
|---|---|---|
| Plain | BURST 0, PAGE DETECT 0 | 5 clocks. Works with page-mode and with static-column RAM of 80 ns |
| Burst | BURST 1 | RAMSEY takes part in the 68030 burst handshake (lines /CBREQ and /CBACK) and gives up to four longwords; each burst cycle takes 2 clocks |
| Page-detect, same page as the access before | PAGE DETECT 1 | 3 clocks |
| Page-detect, another page | PAGE DETECT 1 | 7 clocks: 2 to close the old page, 5 to open the new one |

- Burst: the 68030 starts a burst at the longword it wants and takes the other three of the same group of four. With WRAP 1 the burst wraps round behind the first longword, as the 68030 expects. With WRAP 0 the burst does not wrap but stops early with fewer than four longwords. The 68040 cannot take a burst that stops early, so WRAP must be 1 with a 68040.
- Page-detect: after an access RAMSEY keeps the row address strobe low, so the row stays open and the RAM acts like static RAM. RAMSEY compares the row address of each new access with the open one. The page is closed at the next refresh, so it stays open for at most about 10 microseconds.
- The first RAMSEY (version $0D) has a fault in page-detect mode. A program must see version $0E or higher before it sets PAGE DETECT.
- Burst and page-detect need static-column RAM. With page-mode RAM in any bank, both must stay off.

### Telling static-column RAM from page-mode RAM

The steps Commodore gives (A3000+ specification, section 2.2.3):

1. Turn all interrupts off.
2. Set PAGE DETECT and wait until the bit reads back as 1.
3. Write $5AC35AC3, $AC35AC35, $C35AC35A, $35AC35AC to four longwords that follow each other inside one group of four.
4. Clear PAGE DETECT and wait until it reads back as 0.
5. Read the four longwords. If they hold what was written, the bank is static-column RAM.
6. Do steps 2 to 5 for each bank.
7. Turn interrupts on again.

## Address counter for SCSI DMA

The address register of the SCSI DMA chip (ACR, at $DD000C) is physically inside RAMSEY. RAMSEY rounds a value written to it down to an even address. Source: A3000+ specification, section 2.4.1. The register is described on the [WD33C93, DMAC and SDMAC page](../wd33c93/index.md).

## Known fault on the Amiga 4000

When a Zorro III card masters the bus and reads the Amiga 4000's fast RAM, and the card keeps its cycle strobe low for much more than 80 ns after the acknowledge, RAMSEY starts a second cycle to the same address. After about 120 to 160 ns it gives a second acknowledge, which can be taken for the acknowledge of the card's next cycle. A card should end its cycle no later than 40 ns after the acknowledge. Writes are not affected. Source: note on the A4000 fast RAM problem by Dave Haynie.

## Machines

- [Amiga 3000](../../machines/a3000/index.md), with the tower and the Unix models
- [Amiga 4000](../../machines/a4000/index.md), with the tower

## Sources

- The A3000+ System Specification, document revision 0.6, Dave Haynie, Commodore-Amiga, 17 July 1991: <https://www.devili.iki.fi/mirrors/haynie/research/a3000p/docs/a3000p.pdf>. Chapters 1 and 2 read. Backs the registers, the refresh table, the cycle lengths and the RAM test.
- A3000 System Schematics, Commodore part number 314677-02, April 1990: <https://archive.org/details/a-3000-system-schematics-pn-314677-02-1990-apr>. Text pages and parts lists read. Backs the description and the place of the RAM.
- Notes on the A3000 by Dave Haynie: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/a3000.des.txt>. Read in full.
- Notes on the A4000 by Dave Haynie: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga4k/docs/a4000.not.txt>, and the note on the fast RAM problem: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga4k/docs/z2mb.prb.txt>. Both read in full.
- The A3000 Local Bus Expansion Slot Specification, revision 2.0, 16 July 1991: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/a3kcpu.pdf>. Chapters 1 and 2 read.
- Amiga Hardware Database, pages A3000, A4000 and A3640: <https://amiga.resource.cx/mod/a3000.html>, <https://amiga.resource.cx/mod/a4000.html>, <https://amiga.resource.cx/exp/a3640>. Read.
- Big Book of Amiga Hardware, page "DMAC": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1488>. Read.
- amiga_sdmac_test, a test program for the SDMAC, WD33C93 and RAMSEY of real Amiga 3000 boards, by Chris Hooper: <https://github.com/cdhooper/amiga_sdmac_test>. The file sdmac.c read in part. Backs the tie between version code and chip marking.
