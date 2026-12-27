# Gary

Gary is the board logic chip of the Amiga 500, the Amiga 500 Plus and the Amiga 2000. It sits between the 68000 and the rest of the board. It decodes the address, picks the chip or memory that answers, tells the 68000 when the access is done, and passes a few floppy drive lines through.

Later models replaced it: the Amiga 600 and 1200 carry [Gayle](../gayle/index.md), the Amiga 3000 and 4000 carry [Fat Gary](../fat-gary/index.md).

Gary has no registers. Nothing in it can be read or written by a program.

## Versions

| Name | Chip number | Commodore part number | Used in | Source |
|---|---|---|---|---|
| Gary | 5718 | 318072-01 | A2000 | Big Book of Amiga Hardware |
| Gary | 5719 | 318072-01 | A500, A500 Plus | Big Book of Amiga Hardware |

The Commodore specification names two makes of the chip, a Toshiba gate array and the 5719, and says both share one weak point (see "DTACK and OVR" below). Source: A500/A2000 Gary Specification, note 1 of section 3.4.

Package: 48 pins, two rows 0.6 inch apart, 0.1 inch between pins, plastic or ceramic. Source: Gary Specification, section 4.2.

## Pins

All from the A500/A2000 Gary Specification, section 2.1. A leading N in a name means the line is true when low. The specification itself puts a question mark on pins 16 and 46.

| Pin | Name | Direction | True when | What it is |
|---|---|---|---|---|
| 1 | VSS | power | | Ground |
| 2 | NVPA | out | low | Tells the 68000 that the address belongs to a 6800-type part (the 8520 chips), so the 68000 runs the slow E-clock cycle |
| 3 | NCDR | out | low | Turns on the buffers that drive chip bus data onto the 68000 data bus (a read) |
| 4 | NCDW | out | low | Turns on the buffers that drive 68000 data onto the chip bus (a write) |
| 5 | NKRES | in | low | Reset from power-on or from the keyboard |
| 6 | VDD | power | | +5 V |
| 7 | NMTR | in | low | Floppy motor line |
| 8 | NDKWD | in | low | Floppy write data |
| 9 | NDKWE | in | high | Floppy write enable |
| 10 | NLDS | in | low | 68000 lower data strobe |
| 11 | NUDS | in | low | 68000 upper data strobe |
| 12 | PRW | in | low = write | 68000 read/write line |
| 13 | NAS | in | low | 68000 address strobe |
| 14 | NBGACK | in | low | Bus grant acknowledge: another device owns the bus |
| 15 | NDBR | in | low | The custom chips are using the chip bus right now |
| 16 | NSEL0 | in | low | Drive 0 select (marked "??" in the specification) |
| 17 | VDD | power | | +5 V |
| 18 | NRGAE | out | low | The address is a custom chip register |
| 19 | NBLS | out | low | "Blitter slowdown" line to the custom chips |
| 20 | NRAME | out | low | The address is chip bus RAM (chip RAM or the expansion RAM at $C00000) |
| 21 | NROME | out | low | Chip select of the ROM |
| 22 | NRTCR | out | low | Read enable of the battery clock |
| 23 | NRTCW | out | low | Write enable of the battery clock |
| 24 | VSS | power | | Ground |
| 25 | C4 | out | low | Latch clock for data on the chip bus |
| 26 | NCDAC | in | clock | 7.14 MHz clock, high while C3 changes |
| 27 | C3 | in | clock | 3.57 MHz clock, a quarter period behind C1 |
| 28 | C1 | in | clock | 3.57 MHz clock |
| 29 | NOVR | in | low | Override: an outside device takes over decoding and DTACK |
| 30 | OVL | in | high | Overlay: show the ROM at address 0 |
| 31 | XRDY | in | high | External ready: an outside device holds DTACK back |
| 32 | NEXP | in | low | Expansion RAM is fitted |
| 33 to 39 | A17 to A23 | in | high | 68000 address lines |
| 40 | | | | Not connected |
| 41 | NRESET | out, open drain | low | 68000 reset |
| 42 | NHALT | out, three-state | low | 68000 halt |
| 43 | NDTACK | out, open drain | low | Data transfer acknowledge to the 68000 |
| 44 | DKWEB | out | high | Floppy write enable, buffered |
| 45 | DKWDB | out | high | Floppy write data, buffered |
| 46 | MTR0D | out | high | Motor line of drive 0, latched (marked "?" in the specification) |
| 47 | MTRXD | out | high | NMTR, buffered |
| 48 | VDD | power | | +5 V |

## Address decode

Gary looks only at A17 to A23, so its smallest block is 128 KB. It sorts the address into these blocks. Source: Gary Specification, section 2.1 "Address Decoding".

| Address range | Name in the specification | Meaning |
|---|---|---|
| $000000-$1FFFFF | BANK0 | Chip RAM |
| $200000-$9FFFFF | BANK1 to BANK4 | Expansion space |
| $A00000-$BFFFFF | BANK5 | 8520 chips |
| $C00000-$DFFFFF | BANK6 | Custom chip area |
| $E00000-$FFFFFF | BANK7 | ROM area |
| $C00000-$C7FFFF | ERAM | Expansion RAM, only when NEXP is low |
| $D80000-$DB0000 | NNAC | Battery clock (the area not handled by Autoconfig) |
| $E00000-$E7FFFF | NROM | ROM |
| $FB0000-$FFFFFF | NROM | ROM, as printed in the specification |
| $000000-$1FFFFF | NROM | ROM, while the overlay line is high |

The second ROM line is printed as starting at $FB0000. Gary cannot decode that address, because $FB0000 is not on a 128 KB boundary. The Kickstart area of these machines starts at $F80000, so the printed value is most likely a typing error for $F80000. This is a reading of the document, not a measured fact.

!!! info "Not in the Commodore documents"
    The battery clock answers at $DC0000 on the Amiga 500 with a clock card, the Amiga 500 Plus and the later models, and the custom chip registers repeat through $C00000-$DFFFFF wherever no RAM and no clock sits. A clock of the Amiga 2000 kind answers at $D80000-$DBFFFF. The ROM is seen in the whole of $F80000-$FFFFFF.

    Source: [WinUAE, memory.cpp lines 3222 to 3225](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3225) (custom registers through $C00000-$DFFFFF, nothing at $D80000-$DDFFFF unless a clock is there); [WinUAE, memory.cpp lines 3271 to 3278](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3271-L3278) (clock at $D80000 for the Amiga 2000 kind, at $DC0000 for the others); [WinUAE, memory.cpp line 3307](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3307) (ROM at $F80000).

Rules the specification gives for the outputs:

- NROME goes low when the address is in a ROM block, the access is a read, NAS is low and NOVR is high. A write to the ROM area does not select the ROM.
- RAM, custom register and ROM selects are made only while NAS is low and both NDTACK and NOVR are high.
- NRAME covers chip RAM and the expansion RAM. NEXP has a pull-up; the expansion RAM card pulls it to ground.
- NBLS goes low when the 68000 address is in BANK6.
- NVPA goes low for the 8520 area, which makes the 68000 run its 6800-type cycle. See [Clocks and timing](../../components/clocks-and-timing.md) for the E clock.

## DTACK and OVR

Gary makes NDTACK for every access to a part on the board, and also for the expansion space, so that an access to an address where nothing sits still ends. Source: Gary Specification, section 2.1.

- With XRDY high, Gary gives NDTACK early enough that the 68000 adds no wait states.
- An outside device pulls XRDY low to hold NDTACK back. XRDY can only delay NDTACK, it cannot make it.
- While NDBR is low (the custom chips own the chip bus) Gary holds NDTACK back for any access to the chip bus address range. This is how the 68000 waits for a free slot.
- RAM, ROM and custom register accesses are lined up with a fixed phase of C1 and C3. The drawing that shows the phase is missing from the copy of the specification that was read. Not known: the exact clock edge for each kind of access. The Amiga 500 and 2000 Technical Reference Manual timing drawings would settle it.
- NOVR low turns off NDTACK and all selects, so that an outside device can take the place of a part on the board. The outside device then gives NDTACK itself. The specification warns that this is not reliable for replacing chip RAM or the custom registers.
- If NOVR goes low after NAS has already made Gary pull NDTACK low, the open-drain line may not rise again before the 68000 samples it. The specification says this holds for both makes of the chip.

## Reset and overlay

- NKRES low makes Gary pull NRESET and NHALT low.
- OVL comes from port A bit 0 of the 8520 named CIA-A. The pin is an input after reset and reads high, so the ROM is seen at $000000 after every reset. The program in ROM writes the bit low to see chip RAM there. Source: Gary Specification, section 2.1 (OVL "is typically driven by a port line"); the port bit is described on the [8520 page](../cia-8520/index.md).

## Floppy lines

Gary buffers the write data and write enable lines to the drives (DKWDB, DKWEB), buffers the motor line (MTRXD), and holds the motor state of drive 0 (MTR0D, taken from NMTR when NSEL0 goes low). Source: Gary Specification, pin list. The floppy side is described on the [Floppy drive](../../components/floppy-drive.md) page.

## Timing limits

From the Gary Specification, sections 3.2 and 3.4.

| Item | Value |
|---|---|
| C1 and C3 period | 270 to 280 ns |
| C1 and C3 high or low time | 130 to 150 ns |
| Delay from C1 to C3 | 65 to 75 ns |
| NCDAC high or low time | 65 to 75 ns |
| NDTACK low after NAS low and C3 high | 45 ns at most |
| NDTACK released after XRDY low | 35 ns at most |
| NROME after NAS low | 50 ns at most |
| NRAME after address, NEXP and C3 low | 60 ns at most |
| NRTCW high after data strobe high | 30 ns at most |
| C4 low after NCDAC low | 25 ns at most |
| Other outputs | 50 ns at most, given as a loose value |

## Machines

Amiga 500, Amiga 500 Plus, Amiga 2000. The pages for these models are under [Machines](../../machines/index.md).

## Sources

- A500/A2000 Gary Specification, Commodore, no date, text file from the papers of Dave Haynie: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga2k/docs/gary.txt>. Read in full. Backs the pin list, the address blocks, the DTACK and override rules and the timing limits.
- Big Book of Amiga Hardware, page "Gary": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1491>. Read. Backs the chip numbers and part numbers.
