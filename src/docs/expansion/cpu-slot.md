# Processor slot

The processor slot is the slot that carries the bus of the main processor directly, without buffers. A card in it can take the place of the 68000: this is where 68020 and 68030 cards such as the A2620 and A2630 go.

This page covers the 86-pin slot of the Amiga 2000 and the 86-pin edge connector on the side of the Amiga 500 and Amiga 1000, which carries the same signals. Commodore's manual calls it the "coprocessor slot" or "local bus port".

**Not known:** the pin lists and rules of the processor slots of the Amiga 3000 and Amiga 4000 (200 pins) and of the expansion connector under the Amiga 1200 (150 pins). No Commodore document for them was opened for this page. The service manuals and schematics of those machines would settle it.

## The four forms of the 86-pin connector

| Machine | Where | What differs |
|---|---|---|
| Amiga 1000 | edge connector on the right side | The first form. Pin 20 was planned as `/PALOPE` for a ROM expansion and is not used. +5 V can give 1 A. |
| Amiga 500 | edge connector on the left side, under a cover | Same signals as the Amiga 1000, mirrored in position, so Amiga 1000 boxes do not fit without an adapter. Very little power: enough for a ROM cartridge. |
| Amiga 2000, first board (the German "A2000") | slot inside, next to the processor | Pin 9 carries a 28 MHz clock. Pin 11 is not connected, so a card here cannot take part in [Autoconfig](autoconfig.md). `/BR` and `/BG` are the lines of the 68000 itself. |
| Amiga 2000, later board (called "B2000" in the manual) | same place | Adds the 7 MHz clock on pin 7, a real configuration output on pin 11, `/BOSS` on pin 20, and its own request and grant lines `/CBR` and `/CBG` on pins 60 and 64. |

Source: A500/A2000 Technical Reference Manual (Commodore, 1987), section on the 86-pin connector, [scan at archive.org](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual).

## Signals

Most lines are the pins of the 68000 itself. A card must put no more than one "F" type gate load on any of them.

| Signal | Pin | What it does |
|---|---|---|
| A1 to A23 | see pin list | Address bus of the 68000. |
| D0 to D15 | see pin list | Data bus of the 68000. |
| `/AS` | 74 | Address strobe. |
| `/UDS`, `/LDS` | 72, 70 | Upper and lower data strobes. |
| `R/W` | 68 | High for a read, low for a write. |
| `/DTACK` | 66 | Ends a cycle. Normally made by the main board for a cycle with no waiting. |
| `/VPA` | 48 | To the 68000: this address is a 6800-type chip (the 8520s). A card that replaces the 68000 must handle it itself. |
| `/VMA` | 51 | From the 68000: answer to `/VPA`. A card that replaces the 68000 must make it. |
| `E` | 50 | The slow E clock. Always made by the 68000, even when a card owns the bus. |
| FC0 to FC2 | 31, 33, 35 | Function codes. A card that owns the bus must drive them as the 68000 would. |
| `/IPL0` to `/IPL2` | 40, 42, 44 | The encoded interrupt level, as it goes into the 68000. Read only for a card. A card that replaces the 68000 watches these to take interrupts. |
| `/INT2`, `/INT6` | 19, 22 | Interrupt request inputs for level 2 and level 6, as on [Zorro II](zorro-ii.md). |
| `/BERR` | 46 | Bus error input of the 68000. |
| `/RST` | 53 | Reset, both ways. |
| `/HLT` | 55 | Halt, both ways. `/RST` and `/HLT` low together is a full reset. |
| `/OVR` | 17 | Switches off the main board's `/DTACK` so the card can make its own. On the Amiga 500 and the later Amiga 2000 it cannot be used to switch off main board memory outside `$200000` to `$9FFFFF`. |
| `XRDY` | 18 | Pulled low within 60 ns after `/AS` to hold back the main board's `/DTACK`. |
| `/C1`, `/C3` | 16, 14 | 3.58 MHz clocks. `/C1` changes on the falling edge of the 7.16 MHz clock, `/C3` on the rising edge. |
| `CDAC` | 15 | 7.16 MHz, a quarter period away from the processor clock. |
| 7 MHz clock | 7 | Later Amiga 2000 board only. The clock input of the 68000. On the other machines a card can make it as `/C1` XNOR `/C3`. |
| 28 MHz clock | 9 | Amiga 2000 slot only. The 28.64 MHz master clock. |
| CONFIG IN | 12 | Tied to ground on every machine: the card is first in the Autoconfig chain. |
| `/COPCFG` | 11 | Later Amiga 2000 board only: configuration output. It feeds `/CFGIN` of the first Zorro II slot. Not connected on the other machines. |
| `/BR` (`/CBR`) | 60 | Bus request. |
| `/BG` (`/CBG`) | 64 | Bus grant. |
| `/BGACK` | 62 | Bus grant acknowledge. |
| `/BOSS` | 20 | Later Amiga 2000 board only. See below. |

The manual says about `CDAC` here that it "leads" the processor clock by about 70 ns; the Hardware Reference Manual says it "trails" by 90 degrees, about 35 ns. For the E clock this manual says six clock periods high and four low; the Hardware Reference Manual says four high and six low.

For the E clock the Motorola manual settles it: one E period is ten processor clock periods, six low and four high (M68000 User's Manual, section 3.7 "M6800 Peripheral Control", "Enable (E)", and appendix B, [copy of the manual](https://cdn.hackaday.io/files/1805367724052224/M68000UM_AD_M68000_Microprocessor_Users_Manual_Rev8_1993.pdf)). The Hardware Reference Manual is right and the Technical Reference Manual has the two numbers swapped. This site uses six low, four high.

**Not known:** which statement about `CDAC` is right. A scope picture of `CDAC` against the 7 MHz clock, or the timing page of the Amiga 500 schematics, would settle it.

Source: A500/A2000 Technical Reference Manual, coprocessor slot signals, [scan at archive.org](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual); Amiga Hardware Reference Manual, appendix K, [Clock Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node029e.html).

## Taking the place of the 68000

### The plain way (all four forms)

1. The card pulls `/BR` low.
2. The 68000 finishes what it is doing and pulls `/BG` low.
3. When `/AS`, `/DTACK` and `/BGACK` are all high, the card pulls `/BGACK` low. The 68000 is now off the bus and the card runs its own cycles.
4. The card lets go of `/BGACK` and `/BR` to give the bus back.

On the first Amiga 2000 board this has a flaw: while the card holds the bus, no Zorro II card can get it. A `/BG` seen on the slot may also be meant for a Zorro II card.

### The later Amiga 2000 board: `/CBR`, `/CBG` and `/BOSS`

1. The card pulls `/CBR` low. This request has the highest priority, above all Zorro II slots.
2. The bus controller chip (Buster) answers with `/CBG`. Only the processor slot ever gets `/CBG`.
3. The card now pulls `/BOSS` low instead of `/BGACK`.
4. The 68000 treats `/BOSS` like `/BGACK` and stays off the bus for as long as it is low.
5. `/CBR` and `/CBG` now change direction. `/CBR` becomes an output from the bus controller to the card: "a Zorro II card wants the bus". `/CBG` becomes an input from the card: "granted". The card must give the bus to Zorro II cards the way the 68000 would.
6. To hand the machine back to the 68000 the card lets `/BOSS` go.

A card that pulls `/BGACK` instead of `/BOSS` in step 3 just owns the bus like any other card.

Bus priority on the later board: processor slot first, then Zorro II slot 1, down to slot 5.

### Autoconfig from the processor slot

On the later Amiga 2000 board the card in the processor slot is configured first, before Zorro II slot 1. When it has its address, or has been told to shut up, it pulls `/COPCFG` low. A card that does not use Autoconfig does not need to do anything: the main board passes the chain on.

The processor slot has no `/SLAVE` line. The main board cannot see if a processor card and a Zorro II card answer the same address.

Source: A500/A2000 Technical Reference Manual, "The B2000 Coprocessor Interface", [scan at archive.org](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual).

## Pin list of the 86-pin connector

The text of the scan that was read is damaged in the table for pins 21 to 38 and 55 to 59. Those rows are marked. The signal descriptions in the same manual give the pin numbers of FC0 to FC2 (31, 33, 35), `/INT6` (22) and `/HLT` (55).

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | Ground | 2 | Ground |
| 3 | Ground | 4 | Ground |
| 5 | +5 V | 6 | +5 V |
| 7 | not connected (later Amiga 2000: 7 MHz clock) | 8 | -5 V |
| 9 | not connected (Amiga 2000: 28 MHz clock) | 10 | +12 V |
| 11 | not connected (later Amiga 2000: `/COPCFG`) | 12 | CONFIG IN, tied to ground |
| 13 | Ground | 14 | `/C3` |
| 15 | `CDAC` | 16 | `/C1` |
| 17 | `/OVR` | 18 | `XRDY` |
| 19 | `/INT2` | 20 | not connected (later Amiga 2000: `/BOSS`) |
| 21 | not readable | 22 | `/INT6` |
| 23 | not readable | 24 | not readable |
| 25 | not readable | 26 | not readable |
| 27 | not readable | 28 | not readable |
| 29 | not readable | 30 | not readable |
| 31 | FC0 | 32 | not readable |
| 33 | FC1 | 34 | not readable |
| 35 | FC2 | 36 | not readable |
| 37 | not readable | 38 | not readable |
| 39 | A13 | 40 | `/IPL0` |
| 41 | A14 | 42 | `/IPL1` |
| 43 | A15 | 44 | `/IPL2` |
| 45 | A16 | 46 | `/BERR` |
| 47 | A17 | 48 | `/VPA` |
| 49 | Ground | 50 | E clock |
| 51 | `/VMA` | 52 | A18 |
| 53 | `/RST` | 54 | A19 |
| 55 | `/HLT` | 56 | not readable |
| 57 | not readable | 58 | not readable |
| 59 | not readable | 60 | `/BR` (later Amiga 2000: `/CBR`) |
| 61 | Ground | 62 | `/BGACK` |
| 63 | D15 | 64 | `/BG` (later Amiga 2000: `/CBG`) |
| 65 | D14 | 66 | `/DTACK` |
| 67 | D13 | 68 | `R/W` |
| 69 | D12 | 70 | `/LDS` |
| 71 | D11 | 72 | `/UDS` |
| 73 | Ground | 74 | `/AS` |
| 75 | D0 | 76 | D10 |
| 77 | D1 | 78 | D9 |
| 79 | D2 | 80 | D8 |
| 81 | D3 | 82 | D7 |
| 83 | D4 | 84 | D6 |
| 85 | Ground | 86 | D5 |

Every readable row is the same as the first 86 pins of the Zorro II slot, except pins 7, 9, 11, 12, 20, 40, 42 and 44. If the unreadable rows follow the same rule they are: 21 A5, 23 A6, 24 A4, 25 Ground, 26 A3, 27 A2, 28 A7, 29 A1, 30 A8, 32 A9, 34 A10, 36 A11, 37 Ground, 38 A12, 56 A20, 57 A22, 58 A21, 59 A23.

**Not known:** the unreadable rows for certain. The printed manual, a clean scan of its 86-pin table, or the Amiga 500 schematics would settle it.

Source: A500/A2000 Technical Reference Manual, "86 Pin Connector Pinouts", [scan at archive.org](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual). Zorro II column: [Zorro II bus](zorro-ii.md).

## Power

| Machine | +5 V on pins 5 and 6 |
|---|---|
| Amiga 2000 | 2.0 A |
| Amiga 1000 | 1 A |
| Amiga 500 | less than 1 A; the manual says "enough for a ROM cartridge" |

Source: A500/A2000 Technical Reference Manual, coprocessor slot power connections.

## Commodore processor cards for this slot

| Card | Processor | Autoconfig maker / product | Notes |
|---|---|---|---|
| A2620 | 68020 at 14 MHz, 68881, 68851 | 514 / 80 (`$0202` / `$50`) | 2 or 4 MB of 32-bit memory |
| A2630 | 68030 at 25 MHz, 68882 | 514 / 81 (`$0202` / `$51`) | 2 or 4 MB of 32-bit memory. A jumper picks start-up into AmigaOS or Unix. |

Both cards were used in the Amiga 2500 models and are what [Amiga Unix](../software/amiga-unix.md) runs on in an Amiga 2000.

Sources: Amiga Hardware Database, [A2620](https://amiga.resource.cx/exp/a2620) and [A2630](https://amiga.resource.cx/exp/a2630); Linux kernel source, file `include/linux/zorro_ids.h` (maker and product numbers).

!!! info "Not in the Commodore documents"
    The first six identity bytes of the A2630 are `$E7 $51 $40 $00 $02 $02`: type `$E7` (Zorro II, memory to be added to the free list, next card belongs to the same board not set, size code 4 MB), product `$51`, flags `$40` (cannot be shut up), maker `$0202`. See [Autoconfig](autoconfig.md) for the meaning of each byte.

    Source: [WinUAE, expansion.cpp line 1772](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L1772-L1772); the same line in [FS-UAE](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/expansion.cpp#L1772-L1772).

## Sources

- A500/A2000 Technical Reference Manual, Commodore-Amiga, 1987. Read as the text of the scan at archive.org; the text has reading errors, which is why some table rows are marked.
- Amiga Hardware Reference Manual, 3rd edition, appendix K (for the clock remark).
- M68000 8-/16-/32-Bit Microprocessors User's Manual, Motorola, revision 8, 1993 (E clock).
- Amiga Hardware Database (amiga.resource.cx), card pages for the A2620 and A2630.
- Linux kernel source, `include/linux/zorro_ids.h`.
