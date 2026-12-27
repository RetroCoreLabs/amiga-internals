# Trapdoor slot (Amiga 500)

The trapdoor slot is the 56-pin connector under the cover on the bottom of the Amiga 500. It is not a bus slot for the processor. It carries the memory lines of the Agnus chip and the lines for a clock chip. Commodore made it for one product: the [A501](cards/a501.md) card with 512 KB of memory and a battery clock.

The Amiga 500 Plus has a slot in the same place. The trapdoor connector of the Amiga 1200 (150 pins) is a different thing; see [Processor slot](cpu-slot.md).

## What the manual says

- Next to the 512 KB on the main board there is a header for another 512 KB of memory and a battery clock, on a small board that the user can put in (the A501).
- The clock on that board works the same as the clock built into the Amiga 2000.
- The clock chip is at `$DC0000`.
- With no card in the slot, the clock addresses reach the custom chip registers. A program that looks for the clock must not write there by accident.
- The extra memory is at `$C00000`. It is "slow" memory: only the processor uses it, but it shares its timing with chip memory, so the custom chips can hold the processor back there in the same way.

Sources: A500/A2000 Technical Reference Manual (Commodore, 1987), A500 overview and "Clock/Calendar Information", [scan at archive.org](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual); Amiga Hardware Reference Manual, chapter 1, [Amiga Memory System](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html).

## Pin list

No Commodore pin table for this connector was found in a readable form. The list below is from a hobby site. The Amiga 500 schematics (sheet with the memory expansion connector) would confirm it.

Directions are as seen from the computer: "out" goes to the card.

| Pin | Name | Direction | What it does |
|---|---|---|---|
| 1, 2 | +5 V | out | Power |
| 3, 4 | Ground | | |
| 5 to 20 | XDRD0 to XDRD15 | both ways | The 16 data lines of the memory. Pin 5 is bit 0, pin 20 is bit 15. |
| 21, 22 | Ground | | |
| 23 | A8 | out | Address lines of the memory chips (not of the processor). |
| 24 | A7 | out | |
| 25 | A6 | out | |
| 26 | A5 | out | |
| 27 | A4 | out | |
| 28 | A3 | out | |
| 29 | A2 | out | |
| 30 | A1 | out | |
| 31 | A0 | out | |
| 32 | `/EXRAM` | in | The card ties this to ground to say "memory is fitted". |
| 33, 34 | Ground | | |
| 35 | `/CASL` | out | Column strobe for the low byte. |
| 36 | `/CASH` | out | Column strobe for the high byte. |
| 37 | `/RAS0` | out | Row strobe, normally used by the memory on the main board. Which strobe goes where depends on a jumper on the main board. |
| 38 | `/RAS1` | out | Row strobe for the memory on the card. |
| 39 | `/WE` | out | Write enable. |
| 40 | `/CCK` | out | A clock. Not used by plain memory cards. The Technical Reference Manual uses the name `/CCK` for the 3.58 MHz clock `/C1`. |
| 41 to 44 | XD0 to XD3 | both ways | Four data lines to the clock chip. |
| 45 to 48 | XA0 to XA3 | out | Four address lines to the clock chip (its 16 registers). |
| 49 | `/XCLKRD` | out | Read strobe for the clock chip. |
| 50 | `/XCLKWR` | out | Write strobe for the clock chip. |
| 51, 52 | +5 V | out | Power |
| 53, 54 | Ground | | |
| 55 | +12 V | out | |
| 56 | -12 V | out | |

Source: pinouts.ru, [Amiga 500 Trapdoor - Memory expansion + Realtime-Clock](https://old.pinouts.ru/Motherboard/amiga_500_trapdoor.shtml).

**Not known:** which processor data and address lines XD0 to XD3 and XA0 to XA3 are. The register addresses in the box below would fit data bits 0 to 3 and address bits 2 to 5; the Amiga 500 schematics would confirm it.

## How the two parts appear to software

!!! info "Not in the Commodore documents"
    **Memory.** With a 512 KB card the memory answers at `$C00000` to `$C7FFFF`. Without a card the custom chip registers answer in that range.

    **Clock.** The clock chip has 16 registers of 4 bits. Register n is read as a byte at the odd addresses `$DC0001 + 4 × n` and `$DC0003 + 4 × n`, and written at the same two addresses; only the low 4 bits count. The 16 registers repeat every 64 bytes. Bytes at even addresses do not reach the chip.

    Source: [WinUAE, memory.cpp lines 3222 to 3226](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3226) and [lines 3246 to 3257](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3246-L3257) (memory), [cia.cpp lines 3092 to 3114](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L3092-L3114) and [lines 3143 to 3176](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L3143-L3176) (clock). FS-UAE: [memory.cpp lines 3217 to 3221](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3217-L3221), [cia.cpp lines 3120 to 3146](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/cia.cpp#L3120-L3146).

### The clock addresses with no card fitted: the sources do not agree

| Source | What it says |
|---|---|
| A500/A2000 Technical Reference Manual | Without the card, the clock addresses reach the custom chip registers. |
| WinUAE | On a machine with no clock (and that is not an Amiga 1000 or an Amiga 2000 with its own clock), nothing answers in `$D80000` to `$DDFFFF`. The custom chip registers answer in `$C00000` to `$D7FFFF` and `$DE0000` to `$DFFFFF`. |
| FS-UAE | The same as WinUAE. |

A web search found the Commodore specification of the Gary chip, which makes the clock read and write strobes ([A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt)). It shows that Gary decodes a range of its own for the clock, apart from the custom chip range, but it does not say what a read gives when no clock chip is fitted. Notes on taking Gary apart ([erikarn.github.io](https://erikarn.github.io/amiga/gary/notes.html)) did not settle it either.

**This site uses:** nothing answers at `$DC0000` when no clock is fitted, as both reference programs do. A write there does nothing.

**Not known:** proof from a real Amiga 500 without a card. A test program that writes a colour register through `$DC0180` and watches the screen would settle it.

The clock registers themselves are listed on the [A501](cards/a501.md) page.

## The jumper for 1 MB of chip memory

The source of the pin list says that which row strobe (`/RAS0` or `/RAS1`) the card's memory gets depends on jumper JP3 of the main board.

**Not known:** the exact jumper settings on each Amiga 500 board revision that turn the trapdoor memory from slow memory at `$C00000` into the second half of 1 MB of chip memory. The Amiga 500 service manual (jumper table for JP2 and JP3 / JP7A) would settle it.

## What a model in software needs

- A switch "card fitted or not".
- If fitted: 512 KB of memory at `$C00000`, timed like chip memory.
- If fitted: the clock at `$DC0000` as above.
- If not fitted: the custom chip registers answer at `$C00000`, and nothing answers at `$DC0000` (see above).

## Sources

- A500/A2000 Technical Reference Manual, Commodore-Amiga, 1987, read as the text of the scan at archive.org.
- Amiga Hardware Reference Manual, 3rd edition, chapter 1, page linked above.
- pinouts.ru page linked above (rank 4, another site).
- WinUAE and FS-UAE source code, linked above.
- A500/A2000 Gary Specification (Commodore), as kept at haynie.amigaworld.de.
