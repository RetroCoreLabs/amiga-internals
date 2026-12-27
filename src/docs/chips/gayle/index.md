# Gayle

Gayle is the board logic chip of the Amiga 600 and the Amiga 1200. Commodore describes it as an enlarged version of the 5719 [Gary](../gary/index.md) that also runs the memory and I/O card slot (PCMCIA) and the IDE hard disk port. Source: A600 System Schematics, April 1992, "Custom chips".

So Gayle does four jobs:

1. Address decode, chip selects and DTACK for the board, as Gary does.
2. The IDE port: chip selects for the drive and the drive's interrupt.
3. The card slot: address decode for the card, card status lines, card interrupts.
4. An identity register, so that the ROM can tell which machine it runs on.

The Amiga 4000 has an IDE port that is read and written the same way but sits at another address and has only one status flag. Which chip makes it there is described on the [IDE page](../../components/hard-disk-ide.md).

## Versions

| Name | Marking | Commodore part number | Used in | Source |
|---|---|---|---|---|
| Gayle | 4145-20, also printed "4145R0F020 GAYLE 84PIN PLCC" | 391155-01 | A600, board position U5 | A600 System Schematics, parts list |
| Gayle | | 391155-02 | A600 | Big Book of Amiga Hardware |
| AA Gayle | | 391424-02 | A1200, board position U5 | Big Book of Amiga Hardware; the A1200 schematics name the chip "AA-GAYLE" |

The Amiga Hardware Database lists "Gayle 01" on A600 boards of revision 1 and 1.1 and "Gayle 02" on boards of revision 2B and 2D.

Package: 84-pin PLCC (A600 System Schematics, parts list).

Not known: the pin list. The A600 and A1200 schematic sheets show it; the scans have no usable text.

## Memory map that Gayle decodes

!!! info "Not in the Commodore documents"
    The whole table below. It is the address plan for Gayle as held in WinUAE, where it is noted as coming from a preliminary Gayle data sheet. The card slot addresses agree with the Linux header `amigayle.h` and the NetBSD header `gayle.h`.

    | Address range | Size | What is there |
    |---|---|---|
    | $600000-$9FFFFF | 4 MB | Common memory of the card, when a card is in the slot |
    | $A00000-$A1FFFF | 128 KB | Attribute memory of the card |
    | $A20000-$A2FFFF | 64 KB | Card I/O: 16-bit registers, and 8-bit registers with an even number |
    | $A30000-$A3FFFF | 64 KB | Card I/O: 8-bit registers with an odd number. Register n (odd) is read at $A30000 + n - 1 |
    | $A40000-$A5FFFF | 128 KB | Card reset: see "Card reset" below |
    | $A60000-$A7FFFF | 128 KB | PC I/O |
    | $D80000-$D8FFFF | 64 KB | Spare chip select |
    | $D90000-$D9FFFF | 64 KB | Chip select for a network chip (not fitted) |
    | $DA0000-$DA3FFF | 16 KB | IDE drive registers |
    | $DA4000-$DA4FFF | | Reserved for IDE |
    | $DA8000-$DAFFFF | 32 KB | Gayle's own registers |
    | $DB0000-$DBFFFF | 64 KB | Not used, reserved for an outside IDE port |
    | $DC0000-$DCFFFF | 64 KB | Battery clock, when fitted |
    | $DE0000-$DEFFFF | 64 KB | Identity register |

    Gayle answers in $DA0000-$DBFFFF only. Inside that range only the lowest 16 address bits are looked at, so $DB8000 is the same register as $DA8000. Reads of $D80000-$D9FFFF and $DC0000-$DDFFFF that reach Gayle give 0.

    A Zorro II memory card that has been given an address inside $600000-$9FFFFF hides the card's common memory.

    On these two models the custom chip registers are seen only at $DFF000. They do not repeat through $C00000-$D7FFFF as on the Amiga 500.

    Source: [WinUAE, gayle.cpp lines 45 to 63](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L45-L63) (the address plan); [WinUAE, gayle.cpp lines 487 to 491](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L487-L491) (answers only where address bits 19 and 17 are set, low 16 bits used); [WinUAE, gayle.cpp lines 1901 to 1930](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1901-L1930) (the card slot ranges and the hiding by a Zorro II board); [WinUAE, memory.cpp lines 3222 to 3238](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3238) (no custom register repeat).

## Registers

!!! info "Not in the Commodore documents"
    All of this section. The addresses and the bit names of bits 7 to 2 are in the Linux header `amigayle.h` (which says they were found by taking the card driver of the ROM apart) and in the NetBSD header `gayle.h`. Bits 1 and 0 of each register, the rules for writing, and the interrupt levels are from WinUAE.

    Every register is one byte. The four registers are $1000 apart. Each answers at that one address only: the bytes beside it, and all other addresses from $DA4000 up, read 0.

    | Address | Name | Read/write |
    |---|---|---|
    | $DA8000 | Card status | read/write |
    | $DA9000 | Interrupt request | read/write |
    | $DAA000 | Interrupt enable | read/write |
    | $DAB000 | Card control (voltage and speed) | read/write |

    ### $DA8000 card status

    | Bit | Value | Name | Meaning |
    |---|---|---|---|
    | 7 | $80 | IDE | The IDE drive is asking for an interrupt right now |
    | 6 | $40 | CCDET | A card is in the slot |
    | 5 | $20 | BVD1 / SC | Memory card: battery voltage detect 1. I/O card: status change |
    | 4 | $10 | BVD2 / DA | Memory card: battery voltage detect 2. I/O card: digital audio |
    | 3 | $08 | WR | Writing to the card is allowed (1 = allowed) |
    | 2 | $04 | BSY / IRQ | Memory card: busy. I/O card: the card's interrupt line |
    | 1 | $02 | DAEN | Turn on digital audio from the card |
    | 0 | $01 | DIS | Turn the card slot off |

    Reading gives the card lines in bits 6 to 2, the state of the drive's interrupt line in bit 7, and the two control bits last written in bits 1 and 0.

    Writing stores bits 1 and 0. When bit 0 changes, the card's address ranges are switched on or off, and the card is treated as newly put in (bit 0 written 0) or taken out (bit 0 written 1). Bits 7 to 2 of the written byte are kept and come back, ORed with the live lines, on the next read.

    ### $DA9000 interrupt request

    | Bit | Value | Name | Set when |
    |---|---|---|---|
    | 7 | $80 | IDE | The IDE drive raised its interrupt line |
    | 6 | $40 | CCDET | A card was put in or taken out |
    | 5 | $20 | BVD1 / SC | The BVD1 or status change line changed |
    | 4 | $10 | BVD2 / DA | The BVD2 or digital audio line changed |
    | 3 | $08 | WR | The write-protect line changed |
    | 2 | $04 | BSY / IRQ | The busy line changed, or the I/O card asked for an interrupt |
    | 1 | $02 | RESET | Control bit: reset the machine when the card detect line changes |
    | 0 | $01 | BERR | Control bit: give a bus error when the card detect line changes |

    Bits 7 to 2 are flags. A flag is set when the matching line in the card status register changes, in either direction. The IDE flag is set while the drive holds its interrupt line and the drive's own "interrupt off" bit (bit 1 of its device control register) is 0.

    Writing: for bits 7 to 2, a 0 clears the flag and a 1 leaves it as it is. The new value is (old value AND written value). Bits 1 and 0 take the written value. So a driver that has handled the drive's interrupt writes $7C plus the two low bits it wants to keep.

    Bits 1 and 0 together:

    | Bit 1 | Bit 0 | When the card detect line changes |
    |---|---|---|
    | 0 | 0 | Only the CCDET flag is set |
    | 1 | 0 | The machine is reset |
    | 0 | 1 | A bus error is given |
    | 1 | 1 | Neither. Writing both as 1 also resets the card's configuration |

    Linux and NetBSD name these two bits IDEACK1 and IDEACK0 and treat them as bits to write back unchanged.

    ### $DAA000 interrupt enable

    | Bit | Value | Name | Meaning |
    |---|---|---|---|
    | 7 | $80 | IDE | Let the IDE flag raise an interrupt |
    | 6 | $40 | CCDET | Let the card detect flag raise an interrupt |
    | 5 | $20 | BVD1 / SC | Let the BVD1 flag raise an interrupt |
    | 4 | $10 | BVD2 / DA | Let the BVD2 flag raise an interrupt |
    | 3 | $08 | WR | Let the write-protect flag raise an interrupt |
    | 2 | $04 | BSY / IRQ | Let the busy or card interrupt flag raise an interrupt |
    | 1 | $02 | BVD level | Level of the two BVD interrupts: 0 = level 2, 1 = level 6 |
    | 0 | $01 | BSY level | Level of the busy or card interrupt: 0 = level 2, 1 = level 6 |

    A flag in $DA9000 raises an interrupt only while the same bit here is 1. The level:

    | Flag | Processor interrupt level | Paula interrupt bit |
    |---|---|---|
    | IDE | 2 | PORTS (INTREQ bit 3) |
    | WR | 2 | PORTS |
    | CCDET | 6 | EXTER (INTREQ bit 13) |
    | BVD1, BVD2 | 2 or 6, picked by bit 1 | PORTS or EXTER |
    | BSY / IRQ | 2 or 6, picked by bit 0 | PORTS or EXTER |

    The interrupt stays up as long as a flag and its enable bit are both 1.

    ### $DAB000 card control

    | Bits | Value | Meaning |
    |---|---|---|
    | 1-0 | $00 | Programming voltage 0 V |
    | 1-0 | $01 | Programming voltage 5 V |
    | 1-0 | $02 | Programming voltage 12 V |
    | 3-2 | $00 | Card access time 250 ns |
    | 3-2 | $04 | Card access time 150 ns |
    | 3-2 | $08 | Card access time 100 ns |
    | 3-2 | $0C | Card access time 720 ns |
    | 7-4 | | Read as 0 |

    ### State after reset

    The interrupt request and interrupt enable registers are 0 after a reset.

    Not known: whether a reset clears the card status control bits and the card control register. A read of the four registers on a real machine straight after power-on would settle it.

    Source: [WinUAE, gayle.cpp lines 91 to 140](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L91-L140) (addresses and bits); [WinUAE, gayle.cpp lines 331 to 380](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L331-L380) (reading and writing); [WinUAE, gayle.cpp lines 288 to 308](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L288-L308) (what a status change does); [WinUAE, gayle.cpp lines 232 to 271](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L232-L271) (interrupt levels); [WinUAE, gayle.cpp lines 190 to 225](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L190-L225) (the IDE flag and the drive's interrupt-off bit).

### What Kickstart does with them

Read in Kickstart 3.1.4 for the Amiga 500 and 600 (46.143) as machine code; the addresses in brackets are in that ROM.

- At the very start ($F8010C) it writes $00 and then $01 to $DA8000. Bit 0 at 1 turns the card slot off. It also looks at $A00000 for a program on a card.
- The IDE driver sets bit 7 of $DAA000 and leaves the other bits as they are ($FB6AEA).
- To clear the drive's flag it reads the drive's status register first, then writes the two low bits of $DA9000 back ORed with $7C ($FB6A54). The other way round does not work: the flag comes back for as long as the drive holds its line.

## Card reset

!!! info "Not in the Commodore documents"
    A write of $00 to $A40000 starts a reset of the card. A read of one byte from $A40000 ends it. Source: Linux header `amigayle.h`. In WinUAE any write to $A40000-$A7FFFF resets the card's configuration.

    Source: [WinUAE, gayle.cpp lines 1172 to 1182](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1172-L1182).

## IDE port

Gayle gives the two chip selects of the drive and passes the drive's interrupt line into bit 7 of the registers above. The drive's registers are at $DA0000, four bytes apart; the second status register is at $DA1018. The two halves of the data word are swapped between the drive and the processor. Gayle does not hold any IDE register itself. All addresses, the connector and the timing are on the [IDE page](../../components/hard-disk-ide.md).

## Identity register

!!! info "Not in the Commodore documents"
    The identity code is read at $DE1000, one bit per read, in bit 7 of the byte, highest bit first. A write of any value to the $DE0000 block starts the code from its first bit again. Eight reads give the code.

    | Chip | Code | Bits in the order they are read |
    |---|---|---|
    | Gayle (Amiga 600) | $D0 | 1 1 0 1 0 0 0 0 |
    | AA Gayle (Amiga 1200) | $D1 | 1 1 0 1 0 0 0 1 |

    After the eighth read the bit is 0 until the next write. Bits 6 to 0 of each read are 0. The register also answers at $DD1000.

    This is the same way of reading as the identity register of [Fat Gary](../fat-gary/index.md) at $DE1002.

    Other addresses in $DD0000-$DEFFFF read 0. A write to any of them starts the code again.

    Source: [WinUAE, gayle.cpp lines 827 to 846](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L827-L846); [WinUAE, memory.cpp lines 3260 to 3263](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3260-L3263) (the register block covers $DD0000-$DEFFFF).

### How a ROM uses it

Kickstart 3.1.4 for the Amiga 500 and 600 runs on boards with and without Gayle. At $DE1000 a board without Gayle shows the custom chip registers again. The ROM must not mistake one for the other, so it tests for the repeat first ($F804C8 at the start, $FB7626 in the IDE driver):

1. Interrupts off, INTENAR ($DFF01C) saved.
2. Write $BFFF to $DE109A. Does INTENAR read $3FFF?
3. Write $3FFF to $DE109A. Does INTENAR read 0?
4. Both yes: the custom chips answer at $DE1000, and there is no Gayle.
5. Otherwise write a byte to $DE1000 and read the code from bit 7 of the same address, one bit for each read.

The IDE driver and the card code read four bits and want $D. The test at the start reads all eight. A program should do the same: reading $DE1000 without the test for the repeat gives bits of a custom chip register on an Amiga 500 or 2000, and the write goes into one.

Tested in an emulator with this ROM: with the custom registers repeated at $DE1000 it does not touch $DA2000; with the code $D0 there it uses the IDE port.

## Overlay

!!! info "Not in the Commodore documents"
    On the Amiga 600 and 1200 the ROM is shown at $000000 after a reset, as on other models, but the overlay does not follow port A bit 0 of CIA-A. It ends at the first write to any register of CIA-A, whatever the value. Until then reads of $000000 upward give the ROM and writes there do not reach chip RAM.

    The Kickstart ROM is also seen at $A80000-$AFFFFF and again at $B00000-$B7FFFF on these two models.

    Source: [WinUAE, cia.cpp lines 2128 to 2131](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2128-L2131) (overlay ends at a write to CIA-A); [WinUAE, cfgfile.cpp lines 10001 to 10037](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10001-L10037) (which models); [WinUAE, memory.cpp lines 3369 to 3384](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3369-L3384) (ROM at $A80000 and $B00000).

The A600 schematic text names an OVL net, so a line for the overlay exists on the board. Which pin drives it was not read from the sheets.

## Machines

- [Amiga 600](../../machines/a600/index.md)
- [Amiga 1200](../../machines/a1200/index.md)

## Sources

- Kickstart 3.1.4 for the Amiga 500 and 600 (46.143), read as machine code for this page. Backs the use of the registers and of the identity code.
- A600 System Schematics, Commodore, April 1992 (schematic 315987 rev C): <https://archive.org/details/A600_System_Schematics_1992-04_Commodore>. Text pages and parts list read. Backs the description of Gayle, the marking and the part number.
- A1200 Schematics, Commodore, 1992: <https://archive.org/details/A1200_Schematics_1992_Commodore>. Only the text that the scan gives was read. Backs the name "AA-GAYLE".
- Linux, arch/m68k/include/asm/amigayle.h and amipcmcia.h: <https://github.com/torvalds/linux/blob/master/arch/m68k/include/asm/amigayle.h>. Read in full. Backs the register addresses, bits 7 to 2, the card control values, the card addresses and the card reset.
- NetBSD, sys/arch/amiga/amiga/gayle.h and gayle.c: <https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/amiga/gayle.h>. Read in full. Backs the same, and the write of $7C to clear the IDE flag.
- Big Book of Amiga Hardware, page "Gayle": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1492>. Read. Backs the part numbers.
- Amiga Hardware Database, pages A600 and A1200: <https://amiga.resource.cx/mod/a600.html>. Read. Backs the Gayle revision per board revision.
