# Zorro II bus

Zorro II is the expansion bus of the Amiga 2000. It is a 100-pin card-edge slot that carries the bus of the 68000 processor, almost unchanged, plus a few lines for card set-up and for cards that take over the bus. It is 16 bits wide for data and 24 bits wide for addresses. The Amiga 3000 and Amiga 4000 have Zorro III slots, which still run Zorro II cards (see [Zorro III bus](zorro-iii.md)).

How a card gets its address is on its own page: [Autoconfig](autoconfig.md).

## Address ranges

| Area | Addresses | Size | Used for |
|---|---|---|---|
| Memory area | `$200000` to `$9FFFFF` | 8 MB | Memory cards, and other cards of 512 KB or more |
| I/O area | `$E80000` to `$EFFFFF` | 512 KB | Small cards (usually 64 KB each). `$E80000` is also where a card shows its Autoconfig registers before it has an address. |
| I/O area, second part | `$A00000` to `$B7FFFF` | 1.5 MB | Only on the Amiga 3000 and later. |

A card answers only inside the range Kickstart gave it.

Sources: Amiga Hardware Reference Manual, 3rd edition, appendix K, [The Zorro III Rationale](https://amigadev.grimore.org/Hardware_Manual_guide/node028f.html) (figure K-1) and [Bus Memory Mapping and Cache Support](https://amigadev.grimore.org/Hardware_Manual_guide/node0293.html).

## A normal bus cycle

The bus cycle is the 68000 cycle. The card sees these steps:

1. The address appears on A1 to A23, `READ` shows the direction, FC0 to FC2 show the kind of access.
2. `/AS` goes low. The address is now valid.
3. `/UDS` and `/LDS` go low to pick the upper byte (D15 to D8), the lower byte (D7 to D0) or both. On a write the data is valid when they go low.
4. A card that owns the address pulls its `/SLAVEn` line low. It must do this within 35 ns after `/AS` goes low, and let go within 50 ns after `/AS` goes high.
5. The main board ends the cycle by giving `/DTACK`. If the card does nothing, the cycle is four clock periods of the 7.16 MHz clock long. `/DTACK` is first looked at on the falling clock edge of processor state S4; read data is taken on the falling edge of S6, and `/AS` goes high in S7.
6. A slow card stretches the cycle by pulling `XRDY` low within 60 ns after `/AS` goes low. The main board holds back `/DTACK` until `XRDY` is high again. Or the card pulls `/OVR` low and then gives `/DTACK` itself.
7. `/AS`, `/UDS` and `/LDS` go high. The cycle is over.

A card must stay off the data lines while `DOE` is low.

`/AS` can stay low across several cycles in a read-modify-write access (the 68000 TAS instruction). A card must look at the data strobes as well as `/AS` to see each cycle.

On a Zorro III machine a read from the Zorro II memory area always has both data strobes low, whatever size the processor asked for. In the Zorro II I/O area the strobes show the bytes really asked for.

Only one card may pull `/SLAVEn` low in a cycle. If two cards do, or if a card answers at an address that belongs to the main board, the main board gives `/BERR`.

The 6800-type slow cycle of the 68000 (with `/VPA` and `/VMA`) is not supported for cards, although the pins exist on the Amiga 2000.

Sources: Amiga Hardware Reference Manual, appendix K, [Zorro II Bus Architecture](https://amigadev.grimore.org/Hardware_Manual_guide/node029b.html), [Slot Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02a0.html), [Addressing and Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02a2.html).

## Signals

A slash before a name means the line is active when low. "n" after a name means each slot has its own line.

### Power

| Signal | Pins | Limit |
|---|---|---|
| Ground | 1, 2, 3, 4, 13, 25, 37, 49, 61, 73, 85, 87, 88, 89, 90, 99, 100 | |
| +5 V | 5, 6 | 2 A for each slot |
| -5 V | 8 | 0.3 A for the whole Amiga 2000 |
| +12 V | 10 | 8 A for the whole Amiga 2000, most of it for drives |
| -12 V | 20 | 0.3 A for the whole Amiga 2000 |

Source: Amiga Hardware Reference Manual, appendix K, [Power Connections](https://amigadev.grimore.org/Hardware_Manual_guide/node029d.html).

### Clocks

| Signal | Pin | What it is |
|---|---|---|
| `/C1` | 16 | 3.58 MHz clock (NTSC) or 3.55 MHz (PAL). It changes on the falling edge of the 7 MHz clock. |
| `/C3` | 14 | Same rate as `/C1`. It changes on the rising edge of the 7 MHz clock, so it is a quarter of its own period away from `/C1`. |
| `CDAC` | 15 | 7.16 MHz (NTSC) or 7.09 MHz (PAL), a quarter period (about 35 ns) behind the 7 MHz processor clock |
| `E Clock` | 50 | The slow "E" clock made by the 68000. One period is ten periods of the 7 MHz clock. |
| `E7M` | 92 | The 7 MHz processor clock itself |

The Hardware Reference Manual says the E clock is high for four 7 MHz periods and low for six. The A500/A2000 Technical Reference Manual says six high and four low.

The Motorola manual settles it: one E period is ten processor clock periods, six low and four high (M68000 User's Manual, section 3.7 "M6800 Peripheral Control", "Enable (E)", and appendix B, [copy of the manual](https://cdn.hackaday.io/files/1805367724052224/M68000UM_AD_M68000_Microprocessor_Users_Manual_Rev8_1993.pdf)). So the Hardware Reference Manual is right. WinUAE and FS-UAE keep only the length of the period (ten processor clocks) and do not model the high and low parts. This site uses six low, four high.

Sources: Amiga Hardware Reference Manual, appendix K, [Clock Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node029e.html); A500/A2000 Technical Reference Manual (Commodore, 1987), expansion connector signal list, [scan at archive.org](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual).

### System control

| Signal | Pin | Direction | What it does |
|---|---|---|---|
| `/RST` | 53 | both ways | The reset line of the processor. A card may pull it low to reset the machine. |
| `/BUSRST` | 94 | to card | Buffered reset. A card uses this one to reset itself. |
| `/HLT` | 55 | both ways | The halt line of the processor. A reset from power-on or from the keyboard pulls `/HLT` low together with `/RST`. The RESET instruction pulls only `/RST` and `/BUSRST` low. |
| `/BERR` | 46 | both ways | Bus error. Given by the main board when two cards answer at once, or when a card that owns the bus reaches for something it may not touch. A card may give it too for a hardware fault of its own. Every card must get off the bus while it is low. |
| `/INT2` | 19 | from card | Asks for an interrupt at level 2. Open-collector, shared by all slots. |
| `/INT6` | 22 | from card | Asks for an interrupt at level 6. Open-collector, shared by all slots. |
| `/EINT1`, `/EINT4`, `/EINT5`, `/EINT7` | 96, 44, 42, 40 | from card | Extra interrupt lines on the Amiga 2000. Not supported by the system software; cards must not use them. |

### Interrupts

A card has two interrupt lines to choose from, `/INT2` and `/INT6`. Both are shared. Inside the machine they are the same two lines the two 8520 chips use:

- `/INT2` shows up as bit 3 (PORTS) of the interrupt request register `INTREQ` and gives a level 2 interrupt.
- `/INT6` shows up as bit 13 (EXTER) and gives a level 6 interrupt.

There is no interrupt vector from the card on Zorro II. The system software calls every handler on the level in turn, and each handler must look at its own card to see if that card asked. A card must therefore have a readable "I asked" bit and a way to switch the request off.

Sources: Amiga Hardware Reference Manual, appendix K, [System Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node029f.html); Amiga Hardware Reference Manual, chapter 7, [External Interrupts](https://amigadev.grimore.org/Hardware_Manual_guide/node0168.html) and [figure 7-4](https://amigadev.grimore.org/Hardware_Manual_guide/node016f.html).

### Slot control

| Signal | Pin | Direction | What it does |
|---|---|---|---|
| `/SLAVEn` | 9 | from card | "This address is mine." One line per slot. |
| `/CFGINn` | 12 | to card | Autoconfig chain input. |
| `/CFGOUTn` | 11 | from card | Autoconfig chain output. |
| `DOE` | 93 | to card | Data output enable. High when a card may drive the data lines. |

### Taking over the bus (DMA)

A card can become bus master and run its own cycles, for example a disk controller that copies data straight to memory.

| Signal | Pin | Direction | What it does |
|---|---|---|---|
| `/BRn` | 60 | from card | Bus request. One per slot. |
| `/BGn` | 64 | to card | Bus grant. One per slot. |
| `/BGACK` | 62 | both ways | Bus grant acknowledge; low while a card owns the bus. |
| `/OWN` | 7 | from card | Turns the main board's bus buffers around while a card owns the bus. |
| `/GBG` | 95 | to card | Low when the main board sees that a card wants the bus. |

The steps for a card:

1. Pull `/BRn` low on a rising edge of the 7 MHz clock.
2. Wait for `/BGn` to go low. It comes on a falling edge of the 7 MHz clock.
3. Wait until the cycle in progress is over: `/AS` high, `/DTACK` high, `/BGACK` high.
4. Pull `/OWN` low, then `/BGACK` low, then let go of `/BRn`.
5. Run 68000-type cycles: drive A1 to A23, `READ`, `/AS`, `/UDS`, `/LDS` and (on writes) the data lines. Wait for `/DTACK`.
6. When done, let go of `/BGACK` first and then `/OWN`.

A card can only reach addresses that exist on the 24-bit bus: on a Zorro III machine it cannot copy to memory above `$00FFFFFF`.

Source: Amiga Hardware Reference Manual, appendix K, [DMA Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02a1.html) (figure K-4).

### Address, data and cycle control

| Signal | Pins | Direction (card as slave) | What it does |
|---|---|---|---|
| A1 to A23 | see pin list | to card | Address. There is no A0; `/UDS` and `/LDS` pick the byte. |
| D0 to D15 | see pin list | both ways | Data. |
| `READ` | 68 | to card | High for a read, low for a write. |
| `/AS` | 74 | to card | Address strobe. |
| `/UDS` | 72 | to card | Upper data strobe: picks D15 to D8. |
| `/LDS` | 70 | to card | Lower data strobe: picks D7 to D0. |
| `/DTACK` | 66 | to card (or from card with `/OVR`) | Ends the cycle. |
| FC0 to FC2 | 31, 33, 35 | to card | Kind of access, as given by the processor. A Zorro II card that owns the bus does not drive them, so a card may only trust them while `/BGACK` is high. |
| `/OVR` | 17 | from card | Switches off the main board's own `/DTACK` so the card can give it. |
| `XRDY` | 18 | from card | Pulled low to stretch the cycle. |

The Autoconfig registers are read at even addresses and their half-bytes arrive on D15 to D12 ([The Autoconfig Mechanism](https://amigadev.grimore.org/Hardware_Manual_guide/node02c7.html)). So the byte at an even address travels on D15 to D8 with `/UDS`, as on the 68000. The signal page of the manual words this the other way round ("lower strobe ... even byte"); the register addresses show which is meant.

Source for the table: Amiga Hardware Reference Manual, appendix K, [Addressing and Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02a2.html).

## Pin list of the 100-pin slot

Odd pins are on one side of the card edge, even pins on the other.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | Ground | 2 | Ground |
| 3 | Ground | 4 | Ground |
| 5 | +5 V | 6 | +5 V |
| 7 | `/OWN` | 8 | -5 V |
| 9 | `/SLAVEn` | 10 | +12 V |
| 11 | `/CFGOUTn` | 12 | `/CFGINn` |
| 13 | Ground | 14 | `/C3` |
| 15 | `CDAC` | 16 | `/C1` |
| 17 | `/OVR` | 18 | `XRDY` |
| 19 | `/INT2` | 20 | -12 V |
| 21 | A5 | 22 | `/INT6` |
| 23 | A6 | 24 | A4 |
| 25 | Ground | 26 | A3 |
| 27 | A2 | 28 | A7 |
| 29 | A1 | 30 | A8 |
| 31 | FC0 | 32 | A9 |
| 33 | FC1 | 34 | A10 |
| 35 | FC2 | 36 | A11 |
| 37 | Ground | 38 | A12 |
| 39 | A13 | 40 | `/EINT7` |
| 41 | A14 | 42 | `/EINT5` |
| 43 | A15 | 44 | `/EINT4` |
| 45 | A16 | 46 | `/BERR` |
| 47 | A17 | 48 | `/VPA` |
| 49 | Ground | 50 | E Clock |
| 51 | `/VMA` | 52 | A18 |
| 53 | `/RST` | 54 | A19 |
| 55 | `/HLT` | 56 | A20 |
| 57 | A22 | 58 | A21 |
| 59 | A23 | 60 | `/BRn` |
| 61 | Ground | 62 | `/BGACK` |
| 63 | D15 | 64 | `/BGn` |
| 65 | D14 | 66 | `/DTACK` |
| 67 | D13 | 68 | `READ` |
| 69 | D12 | 70 | `/LDS` |
| 71 | D11 | 72 | `/UDS` |
| 73 | Ground | 74 | `/AS` |
| 75 | D0 | 76 | D10 |
| 77 | D1 | 78 | D9 |
| 79 | D2 | 80 | D8 |
| 81 | D3 | 82 | D7 |
| 83 | D4 | 84 | D6 |
| 85 | Ground | 86 | D5 |
| 87 | Ground | 88 | Ground |
| 89 | Ground | 90 | Ground |
| 91 | Ground | 92 | `E7M` |
| 93 | `DOE` | 94 | `/BUSRST` |
| 95 | `/GBG` | 96 | `/EINT1` |
| 97 | not connected | 98 | not connected |
| 99 | Ground | 100 | Ground |

Pin 91 is ground on a Zorro II backplane. A Zorro III card uses that to tell which kind of slot it is in.

Source: Amiga Hardware Reference Manual, appendix K, [Physical and Logical Signal Names](https://amigadev.grimore.org/Hardware_Manual_guide/node02c9.html) (the "Zorro II" column).

## What a card model in software needs

- The 16 identity bytes and the address write: see [Autoconfig](autoconfig.md).
- A range of the size given by its size code, answering to byte and word reads and writes.
- If it interrupts: a line to `/INT2` (level 2) or `/INT6` (level 6), a readable request bit and a way to clear it.
- If it copies data itself: reads and writes of main memory at 24-bit addresses, 16 bits at a time.

## Sources

- Amiga Hardware Reference Manual, 3rd edition (Addison-Wesley, 1991), appendix K "Zorro Expansion Bus", the Zorro II pages linked above. The links go to the web pages that were read (a web copy of the manual from the Amiga Developer CD).
- A500/A2000 Technical Reference Manual (Commodore, 1987), read as the text of the archive.org scan. Used only for the E clock remark.
- M68000 8-/16-/32-Bit Microprocessors User's Manual, Motorola, revision 8, 1993 (E clock).
