# Hard disk: SCSI

Two Amiga models have a SCSI port on the board: the Amiga 3000 (with its tower and Unix models) and the Amiga 4000 tower. Commodore also sold two SCSI controllers for the older models: the A590 for the Amiga 500 and the A2091 card for the Amiga 2000. This page says which chips each one uses and where their registers are seen. The registers themselves, bit by bit, are on the two chip pages.

| Machine or card | SCSI chip | DMA chip | Registers at | Interrupt | Chip page |
|---|---|---|---|---|---|
| [Amiga 3000](../machines/a3000/index.md), tower, Unix models | WD33C93 | SDMAC (Super DMAC) | $DD0000 | level 2 (PORTS) | [WD33C93, DMAC and SDMAC](../chips/wd33c93/index.md) |
| [Amiga 4000](../machines/a4000/index.md) tower | NCR 53C710 | none (the chip masters the bus itself) | $DD0040 | level 2 (PORTS) | [NCR 53C710](../chips/ncr53c710/index.md) |
| A590 (for the Amiga 500) | WD33C93 | DMAC | where Autoconfig puts the unit | level 2 (PORTS) | [WD33C93, DMAC and SDMAC](../chips/wd33c93/index.md) |
| A2091 (Zorro II card) | WD33C93 | DMAC | where Autoconfig puts the card | level 2 (PORTS) | [WD33C93, DMAC and SDMAC](../chips/wd33c93/index.md) |

Sources: A3000 System Schematics (the chips of the Amiga 3000; "the SCSI connector is the same as on the 2091"); Amiga Hardware Reference Manual, A3000 memory map ("$00DD0000 SCSI control"); Linux platform.c, a3000.c, a2091.c and a4000t.c (addresses and interrupt); Amiga Hardware Database (the chips of the A590, the A2091 and the Amiga 4000 tower).

The desktop Amiga 4000 has no SCSI on the board; it has the [IDE port](hard-disk-ide.md).

## Amiga 3000

The address block is $DD0000-$DD00FF as Linux claims it. The Amiga Hardware Reference Manual gives the whole of $DD0000-$DDFFFF to "SCSI control".

| Address | Size | Name | Read/write | What it is |
|---|---|---|---|---|
| $DD0002 | word | DAWR | write | Set-up value (Linux writes 3) |
| $DD0004 | long | WTC | read/write | Word transfer count (old chip only) |
| $DD000A | word | CNTR | read/write | Control |
| $DD000C | long | ACR | read/write | Address of the next byte to move |
| $DD0012 | word | ST_DMA | strobe | Start DMA |
| $DD0016 | word | FLUSH | strobe | Write what is left in the buffer to memory |
| $DD001A | word | CINT | strobe | Clear interrupts |
| $DD001E | word | ISTR | read | Interrupt status |
| $DD003E | word | SP_DMA | strobe | Stop DMA |
| $DD0041 | byte | SASR | write: WD33C93 address register. read: WD33C93 auxiliary status | |
| $DD0043 | byte | SCMD | read/write | The WD33C93 register picked through SASR |
| $DD0047 | byte | SCMD | read/write | Second address of SCMD on the newer chip |
| $DD0049 | byte | SASR | read/write | Second address of SASR on the newer chip |

Commodore's own table lists the same registers as longwords at $DD0004, $DD0008, $DD000C, $DD0010, $DD0014, $DD0018, $DD001C and $DD003C; the word addresses above are the low halves of those longwords. Sources: The A3000+ System Specification, table 2-5; Linux a3000.h.

How a program reaches a WD33C93 register: write the register number to $DD0041, then read or write $DD0043. The number goes up by one after each access to $DD0043, except for the command, data and auxiliary status registers.

The address register ACR is held inside [RAMSEY](../chips/ramsey/index.md).

Two versions of the DMA chip exist; they must match the version of RAMSEY. See the [chip page](../chips/wd33c93/index.md).

!!! info "Not in the Commodore documents"
    - The register block repeats every $80 bytes through $DD0000-$DD3FFF.
    - The interrupt is level 2, the PORTS interrupt (INTREQ bit 3), shared with CIA-A and the Zorro cards. It is up while the INTEN bit of CNTR is set and the WD33C93 holds its interrupt line.
    - A board whose RAMSEY version register reads less than $0F is treated as having the older DMA chip.

    Source: [WinUAE, a2091.cpp lines 3608 to 3616](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L3608-L3616) (the repeat); [WinUAE, a2091.cpp lines 382 to 425](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L382-L425) (the interrupt); [WinUAE, a2091.cpp line 4054](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L4054) (old or new chip).

### Connectors

External: 25-pin D socket. Source: Amiga Hardware Reference Manual, appendix E, "External SCSI Disk". A star means true when low, as that page prints it.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | REQ | 14 | Ground |
| 2 | MSG* | 15 | C/D |
| 3 | I/O | 16 | Ground |
| 4 | RST* | 17 | ATN* |
| 5 | ACK* | 18 | Ground |
| 6 | BSY* | 19 | SEL* |
| 7 | Ground | 20 | Parity |
| 8 | Data 0 | 21 | Data 1 |
| 9 | Ground | 22 | Data 2 |
| 10 | Data 3 | 23 | Data 4 |
| 11 | Data 5 | 24 | Ground |
| 12 | Data 6 | 25 | Termination power |
| 13 | Data 7 | | |

Internal: 50-pin header on the board. Source: Amiga Hardware Reference Manual, appendix E, "Internal SCSI Disk". All odd pins are ground, except pin 25, which is not connected.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 2 | Data 0 | 26 | Termination power |
| 4 | Data 1 | 28 | Ground |
| 6 | Data 2 | 30 | Ground |
| 8 | Data 3 | 32 | ATN* |
| 10 | Data 4 | 34 | Not connected |
| 12 | Data 5 | 36 | BSY |
| 14 | Data 6 | 38 | ACK* |
| 16 | Data 7 | 40 | RST* |
| 18 | Parity | 42 | MSG* |
| 20 | Ground | 44 | SEL* |
| 22 | Ground | 46 | C/D |
| 24 | Ground | 48 | REQ* |
| | | 50 | I/O |

Termination on the board changed between board revisions: from revision 7.0 on there are only sockets for the terminator packs, and a revision 7.0 board does not start without at least one SCSI device; revision 7.1 added a pull-up on the select line to cure that. Source: A3000 board revision note, Commodore, July 1990.

## Amiga 4000 tower

| Item | Value |
|---|---|
| Chip | NCR 53C710 |
| Registers | $DD0040-$DD007F, in the chip's big-endian order |
| Interrupt | level 2 (PORTS) |
| SCSI clock into the chip | 50 MHz |
| The board's own SCSI address | 7 |
| Connectors | 50-pin header inside, 50-pin D-type outside; active termination |

Sources: Linux a4000t.c; NetBSD afsc.c; Amiga Hardware Database, A4000T. No Commodore document for this board was found.

!!! info "Not in the Commodore documents"
    In the part of the block below the IDE port, offsets $40 to $FF of every $100 bytes reach the chip, with the low six address bits as the register number. The IDE port of the same board starts at $DD2020.

    Source: [WinUAE, gayle.cpp lines 647 to 661](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L647-L661); [WinUAE, gayle.cpp lines 699 to 716](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L699-L716); [WinUAE, ncr_scsi.cpp lines 432 to 436](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ncr_scsi.cpp#L432-L436).

## A590 and A2091

Both are Autoconfig devices with manufacturer number 514. The Amiga Hardware Database gives the product numbers 2, 3 and 10 for both. They ask for a 64 KB block in the Zorro II I/O space ($E90000-$EFFFFF); the registers below are offsets from the start of that block.

| Offset | Size | Name | What it is |
|---|---|---|---|
| $00-$3F | | | Autoconfig description |
| $40 | word | ISTR | Interrupt status |
| $42 | word | CNTR | Control |
| $80 | long | WTC | Word transfer count |
| $84 | long | ACR | Address of the next byte to move |
| $8E | word | DAWR | Set-up value (Linux writes 3) |
| $91 | byte | SASR | WD33C93 address register and auxiliary status |
| $93 | byte | SCMD | The WD33C93 register picked through SASR |
| $E0 | word | ST_DMA | Strobe: start DMA |
| $E2 | word | SP_DMA | Strobe: stop DMA |
| $E4 | word | CINT | Strobe: clear interrupts |
| $E8 | word | FLUSH | Strobe: write what is left in the buffer |

Source: Linux a2091.h. The control bits sit two places higher than on the Amiga 3000; see the [chip page](../chips/wd33c93/index.md).

Other facts, from the Amiga Hardware Database:

- Both carry a boot ROM (16 KB on the A2091) that can be switched off. Starting from the disk needs Kickstart 1.3 or later. ROM revision 7.0 is needed in a machine with a 68040.
- The DMAC can move data only to memory that a Zorro II card can reach (24-bit addresses). With 32-bit fast RAM the driver falls back to moving the bytes with the processor.
- Both also have a second, 8-bit hard disk port of the XT type; on the A2091 its plug is not fitted.
- Both have sockets for 0.5, 1 or 2 MB of RAM.

What the boot ROM does at start-up, step by step, and how ROM 6.0 differs from 6.6 and 7.0, is on the [card's page](../expansion/cards/a2091-a590.md#what-the-rom-does-at-start-up).

!!! info "Not in the Commodore documents"
    - The size of the Autoconfig block (64 KB) and the place of the boot ROM (from offset $2000 of the block).
    - Offset $C0 reads $F8 plus the three option switches in bits 2 to 0.
    - Offsets $A1, $A3, $A5 and $A7 are the registers of the XT disk port.
    - Linux limits DMA on these cards to addresses with the top eight bits clear and bit 0 clear (mask $FF000001).

    Source: [WinUAE, a2091.cpp lines 4183 to 4191](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L4183-L4191) (Autoconfig bytes: 64 KB, product 2 for the older DMAC and 3 for the newer, boot ROM vector $2000); [WinUAE, a2091.cpp lines 2277 to 2279](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L2277-L2279) (offset $C0); [WinUAE, a2091.cpp lines 2379 to 2383](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L2379-L2383) and [WinUAE, a2091.cpp lines 2581 to 2585](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L2581-L2585) (the XT port); Linux a2091.c (the DMA mask).

## Sources

- The A3000+ System Specification, document revision 0.6, Dave Haynie, Commodore-Amiga, 17 July 1991: <https://www.devili.iki.fi/mirrors/haynie/research/a3000p/docs/a3000p.pdf>. Section 2.4 read.
- A3000 System Schematics, Commodore part number 314677-02, April 1990: <https://archive.org/details/a-3000-system-schematics-pn-314677-02-1990-apr>. Text pages read.
- Amiga Hardware Reference Manual, third edition, Commodore-Amiga, 1991: A3000 memory map <https://amigadev.grimore.org/Hardware_Manual_guide/node00D4.html>, external SCSI connector <https://amigadev.grimore.org/Hardware_Manual_guide/node00FC.html>, internal SCSI connector <https://amigadev.grimore.org/Hardware_Manual_guide/node0116.html>. Read from a text copy of these three pages.
- A3000 board revision note by Hedley Davis, Commodore, 27 July 1990: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/pcb.rev.txt>. Read in full.
- Linux, arch/m68k/amiga/platform.c and drivers/scsi/a3000.h, a3000.c, a2091.h, a2091.c, a4000t.c: <https://github.com/torvalds/linux/tree/master/drivers/scsi>. Read.
- NetBSD, sys/arch/amiga/dev/ahsc.c and afsc.c: <https://github.com/NetBSD/src/tree/trunk/sys/arch/amiga/dev>. Read.
- Amiga Hardware Database, pages A590, A2091 and A4000T: <https://amiga.resource.cx/exp/a590>, <https://amiga.resource.cx/exp/a2091>, <https://amiga.resource.cx/mod/a4000t.html>. Read.
