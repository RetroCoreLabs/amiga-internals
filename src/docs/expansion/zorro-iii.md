# Zorro III bus

Zorro III is the 32-bit expansion bus of the Amiga 3000 and Amiga 4000. It uses the same 100-pin slot as [Zorro II](zorro-ii.md). Zorro II cards still work in it. A Zorro III card gets 32 address bits and 32 data bits by using many pins twice: first for the address, then for the data.

How a card gets its address is on its own page: [Autoconfig](autoconfig.md).

## Address ranges

| Area | Addresses | Used for |
|---|---|---|
| Zorro II memory area | `$00200000` to `$009FFFFF` | Zorro II memory cards. Cycles here are Zorro II cycles. |
| Zorro II I/O area | `$00A00000` to `$00B7FFFF` and `$00E80000` to `$00EFFFFF` | Zorro II I/O cards. Cycles here are Zorro II cycles. |
| Main board | `$01000000` to `$07FFFFFF` | Reserved for the main board of the Amiga 3000. |
| 32-bit memory | `$08000000` to `$0FFFFFFF` | Reserved for main board and processor memory. |
| Zorro III area | `$10000000` to `$7FFFFFFF` | Zorro III cards. |
| Zorro III configuration area | `$FF000000` to `$FF00FFFF` | Where a Zorro III card can show its Autoconfig registers. |

Which kind of cycle the bus runs is decided by the address alone. The bus controller looks at the address of every cycle. If it is in a Zorro II area, the controller runs a Zorro II cycle inside the Zorro III cycle.

Source: Amiga Hardware Reference Manual, 3rd edition, appendix K, [The Zorro III Rationale](https://amigadev.grimore.org/Hardware_Manual_guide/node028f.html) (figure K-1), [Bus Memory Mapping and Cache Support](https://amigadev.grimore.org/Hardware_Manual_guide/node0293.html), [Compatibility With Zorro II Devices](https://amigadev.grimore.org/Hardware_Manual_guide/node02ad.html).

!!! info "Not in the Commodore documents"
    Zorro III cards are placed from `$40000000` upward, each at a multiple of its own size. See [Autoconfig](autoconfig.md).

    Source: [WinUAE, include/memory.h lines 36 to 37](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/include/memory.h#L36-L37) and [expansion.cpp lines 2685 to 2702](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L2685-L2702); FS-UAE has the same: [include/memory.h lines 39 to 40](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/include/memory.h#L39-L40).

## The basic cycle

There is no bus clock in a Zorro III cycle. Each step follows a signal edge from the other side.

**Address part**

1. The bus master drives A31 to A8 on pins AD31 to AD8, A7 to A2 on their own pins, the function code on FC2 to FC0 and the direction on `READ`.
2. The master pulls `/FCS` (full cycle strobe) low.
3. Every card keeps a copy of A31 to A8 at the falling edge of `/FCS`. Soon after, the master takes the address off AD31 to AD8. A7 to A2, FC2 to FC0 and `READ` stay valid for the whole cycle.
4. The card that owns the address pulls its `/SLAVEn` low as fast as it can. With it, it may pull `/CINH` low ("do not cache this") and `/MTACK` low ("I can do multiple transfers").

**Data part**

5. The master raises `DOE`. Data may now be driven.
6. Read: the master pulls low the data strobes `/DS3` to `/DS0` for the bytes it wants. The card drives the data and then pulls `/DTACK` low.
7. Write: the master drives the data and then pulls low the strobes for the bytes that are to be written. The card takes the data and pulls `/DTACK` low. The card may give `/DTACK` at any time after `/FCS`; the master only looks at it once the strobes are low.
8. The master lets `/FCS` go high. The card lets go of `/SLAVEn`, `/DTACK` and the data lines.

Only one card may answer an address. If two answer, or one answers at an address of the main board, the bus controller gives `/BERR`.

Data strobes:

| Strobe | Bytes |
|---|---|
| `/DS3` | D31 to D24 (the byte at the lowest address of the four) |
| `/DS2` | D23 to D16 |
| `/DS1` | D15 to D8 |
| `/DS0` | D7 to D0 |

Only bytes next to each other may be picked in one cycle. A card that allows caching (`/CINH` high) must give all four bytes on every read, whatever the strobes say. A card that pulls `/CINH` low gives only the bytes asked for.

Function codes (card answers only where the table says so):

| FC2 | FC1 | FC0 | Kind of access | Card answers |
|---|---|---|---|---|
| 0 | 0 | 0 | reserved | no |
| 0 | 0 | 1 | user data | yes, as memory |
| 0 | 1 | 0 | user program | yes, as memory |
| 0 | 1 | 1 | reserved | no |
| 1 | 0 | 0 | reserved | no |
| 1 | 0 | 1 | supervisor data | yes, as memory |
| 1 | 1 | 0 | supervisor program | yes, as memory |
| 1 | 1 | 1 | processor space | only the quick interrupt cycle |

The manual prints the column heads of this table as "FC0 FC1 FC2"; the values are those of the Motorola function codes, where user data is FC2 FC1 FC0 = 001.

Sources: Amiga Hardware Reference Manual, appendix K, [Simple Bus Cycle Operation](https://amigadev.grimore.org/Hardware_Manual_guide/node02a6.html), [Address And Related Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02b4.html) (table K-1), [Data And Related Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02b5.html).

## Multiple transfer cycle

This is a way to move several 32-bit words with one address part. It works inside one 256-byte block, because only A7 to A2 can change.

1. The master starts a normal cycle and also pulls `/MTCR` low together with `/FCS`.
2. A card that supports it pulls `/MTACK` low together with `/SLAVEn`. If either side does not, the cycle is a basic cycle.
3. The first transfer runs as in the basic cycle.
4. Then the master lets go of the data strobes and `/MTCR` but keeps `/FCS` low and `DOE` high.
5. For each following "short cycle" the master puts a new A7 to A2 (and may change `READ`), then pulls `/MTCR` low. For a read the data strobes go low with `/MTCR`; for a write the data and strobes follow a little after. The card answers with data and `/DTACK`.
6. The master looks at `/MTACK` at each falling edge of `/MTCR`. A card that cannot go on lets `/MTACK` go high one short cycle ahead. The master ends everything by letting `/FCS`, `DOE` and `/MTCR` go.

Source: Amiga Hardware Reference Manual, appendix K, [Multiple Transfer Cycles](https://amigadev.grimore.org/Hardware_Manual_guide/node02aa.html).

## Bus lock

A master pulls `/LOCK` low during the address part and keeps it low over several cycles. While it is low, a card with its own processor must stay away from memory it shares with the master. This is for flags shared between two processors.

Source: Amiga Hardware Reference Manual, appendix K, [Bus Locking](https://amigadev.grimore.org/Hardware_Manual_guide/node02a8.html).

## A Zorro II cycle inside a Zorro III cycle

For an address in a Zorro II area:

1. The cycle starts like any other, with the full address and `/FCS`.
2. A8 to A23 stay on the pins for the whole cycle. Only A24 to A31 are taken away.
3. The controller takes `/FCS` in on a falling edge of `CDAC` and gives `/CCS` (the Zorro II `/AS`) on a rising edge of the 7 MHz clock.
4. On a read, `/DS3` and `/DS2` (the Zorro II `/UDS` and `/LDS`) go low with `/CCS`. On a write they go low one rising 7 MHz edge later (state S4). `DOE` rises at the start of S4.
5. The controller looks for `/DTACK` on the falling 7 MHz edge between S4 and S5 and waits until it finds it. It gives `/DTACK` itself at the start of S4 unless the card holds it back.
6. Data is taken on the falling edge between S6 and S7. `/CCS` and the strobes go high.

A cycle with `/CCS` low and `/FCS` high is always a Zorro II card running the bus.

Source: Amiga Hardware Reference Manual, appendix K, [Compatibility With Zorro II Devices](https://amigadev.grimore.org/Hardware_Manual_guide/node02ad.html) (figure K-9).

## Interrupts

A card asks for an interrupt on `/INT2` (level 2) or `/INT6` (level 6), both shared and open-collector, as on Zorro II. It can be handled the Zorro II way: the system calls each handler on that level and each handler asks its card.

The other interrupt lines of the Amiga 2000 slot (levels 1, 4, 5 and 7) are reserved pins on Zorro III.

### Quick interrupt (the card gives its own vector)

A card that supports this has a register for a vector number, which its driver gets from the system and writes to the card.

1. The card pulls `/INT2` or `/INT6` low.
2. The bus controller starts an interrupt vector cycle: `/FCS` and `/MTCR` low, function code 7, the value 15 on A19 to A16, and the interrupt number (2 or 6) on A3 to A1. A1 is on the `/LOCK` pin.
3. Poll part: every card that asked for that interrupt and wants to give a vector pulls its `/SLAVEn` low. Then `/MTCR` goes high and the cards let `/SLAVEn` go.
4. Vector part: the controller itself pulls the `/SLAVEn` of one of those cards low, together with `/MTCR` and `/DS0`. No address is given.
5. That card puts its 8-bit vector on data bits D7 to D0 (pins AD15 to AD8) and pulls `/DTACK` low, very quickly. If no card does, the processor falls back to the normal fixed vector for that level.
6. The card stops asking when it has been answered. It must also be possible to clear the request by software.

A card that supports quick interrupts must be able to stop driving `/SLAVEn`, because the controller drives it in step 4.

Sources: Amiga Hardware Reference Manual, appendix K, [Quick Interrupts](https://amigadev.grimore.org/Hardware_Manual_guide/node02ac.html), [System Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02b1.html), [Slot Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02b2.html).

## Taking over the bus (DMA)

Zorro III cards do not use the 68000-type hand-over. `/BRn` and `/BGn` have a new meaning.

1. **Register:** the card pulls `/BRn` low on a rising edge of the 7 MHz clock and lets it go on the next rising edge.
2. The card waits. The controller shares the bus between the processor and all registered cards.
3. **Grant:** the controller pulls the card's `/BGn` low. The card may now run one full cycle (which may be a multiple transfer cycle). `/BGn` goes high again soon after the card pulls `/FCS` low, unless more cycles are granted. A card that holds `/LOCK` is given more cycles in a row.
4. The card drives only the cycle signals: address, `/FCS`, strobes, data. The controller drives `/OWN` and `/BGACK`; a Zorro III card must not drive them.
5. **Unregister:** the card pulses `/BRn` again in the same way, best during its last cycle. A card that is granted the bus with nothing to do unregisters without pulling `/FCS` low.
6. If a granted cycle runs out of time, the controller unregisters the card by itself.
7. If the card sees `/BERR` in its cycle it ends the cycle and tries once more. If that fails too, it must tell its driver.

`/BCLR` goes low when a Zorro II card wants the bus. Requests from Zorro III cards do not change it.

Zorro II cards in a Zorro III machine use the Zorro II hand-over. The controller sees to it that no card is kept waiting for ever.

Sources: Amiga Hardware Reference Manual, appendix K, [Quick Bus Arbitration](https://amigadev.grimore.org/Hardware_Manual_guide/node02ab.html) (figure K-7), [DMA Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02b3.html).

## Signals

| Signal | Pin | Driven by | What it does |
|---|---|---|---|
| AD31 to AD8 | see pin list | master, then master or card | A31 to A8 in the address part. Data in the data part. |
| SD7 to SD0 | see pin list | master or card | Data only: D23 to D16. |
| A7 to A2 | see pin list | master | Low address bits, valid for the whole cycle. |
| FC2 to FC0 | 35, 33, 31 | master | Kind of access. |
| `READ` | 68 | master | High for a read, low for a write. |
| `/FCS` | 97 | master | Full cycle strobe; starts every Zorro III cycle. |
| `/CCS` | 74 | controller | The Zorro II address strobe. |
| `DOE` | 93 | master | High when data may be driven. |
| `/DS3` to `/DS0` | 72, 70, 98, 51 | master | Data strobes, one for each byte. |
| `/DTACK` | 66 | card | Ends the cycle. In a Zorro III cycle always the card's job. |
| `/SLAVEn` | 9 | card | "This address is mine." One per slot. |
| `/CINH` | 17 | card | Low: this cycle must not be cached. |
| `/MTCR` | 18 | master | Multiple transfer strobe. |
| `/MTACK` | 48 | card | Low: the card can do multiple transfers. |
| `/LOCK` | 29 | master | Bus lock. Carries A1 in Zorro II cycles and in the interrupt vector cycle. |
| `/BRn`, `/BGn` | 60, 64 | card, controller | Register for the bus; grant of one cycle. |
| `/OWN`, `/BGACK` | 7, 62 | controller (or a Zorro II master) | Show that a card owns the bus. |
| `/BCLR` | 95 | controller | A Zorro II card wants the bus. |
| `/BERR` | 46 | controller or card | Bus fault. All cards get off the bus. The card that was addressed stays ready: if `/BERR` goes away and the cycle goes on, it answers as usual. |
| `/RESET` | 53 | both ways | Reset line; a card may pull it. |
| `/IORST` | 94 | controller | Buffered reset for cards. Resets the Autoconfig logic. |
| `/HLT` | 55 | both ways | Low together with `/RESET` for a full reset (power-on or keyboard). |
| `/INT2`, `/INT6` | 19, 22 | card | Interrupt requests. |
| `/CFGINn`, `/CFGOUTn` | 12, 11 | controller, card | Autoconfig chain. |
| `SenseZ3` | 91 | backplane | Ground in a Zorro II machine, not connected in a Zorro III machine. The card pulls it up with 1 kilohm and reads it. In a Zorro II machine the card must at least stay off the bus and pass `/CFGIN` on to `/CFGOUT`. |
| `/C1`, `/C3`, `CDAC`, `7M`, `E Clock` | 16, 14, 15, 92, 50 | controller | The Zorro II clocks. Still there, but not tied to Zorro III cycles. |

Power that each slot must be able to give:

| Pin | Supply |
|---|---|
| 5, 6 | +5 V, within 5 %, 2 A |
| 8 | -5 V, within 5 %, 60 mA |
| 10 | +12 V, within 5 %, 500 mA |
| 20 | -12 V, within 5 %, 60 mA |

Sources: Amiga Hardware Reference Manual, appendix K, the signal pages linked above and [Slot Power Availability](https://amigadev.grimore.org/Hardware_Manual_guide/node02c0.html).

## Pin list of the 100-pin slot

"Address part" and "data part" give what a pin carries at each time in a Zorro III cycle. The last column is the name of the same pin on Zorro II.

| Pin | Zorro III name | Address part | Data part | Zorro II name |
|---|---|---|---|---|
| 1 to 4 | Ground | | | Ground |
| 5, 6 | +5 V | | | +5 V |
| 7 | `/OWN` | | | `/OWN` |
| 8 | -5 V | | | -5 V |
| 9 | `/SLAVEn` | | | `/SLAVEn` |
| 10 | +12 V | | | +12 V |
| 11 | `/CFGOUTn` | | | `/CFGOUTn` |
| 12 | `/CFGINn` | | | `/CFGINn` |
| 13 | Ground | | | Ground |
| 14 | `/C3` | | | `/C3` |
| 15 | `CDAC` | | | `CDAC` |
| 16 | `/C1` | | | `/C1` |
| 17 | `/CINH` | | | `/OVR` |
| 18 | `/MTCR` | | | `XRDY` |
| 19 | `/INT2` | | | `/INT2` |
| 20 | -12 V | | | -12 V |
| 21 | A5 | A5 | A5 | A5 |
| 22 | `/INT6` | | | `/INT6` |
| 23 | A6 | A6 | A6 | A6 |
| 24 | A4 | A4 | A4 | A4 |
| 25 | Ground | | | Ground |
| 26 | A3 | A3 | A3 | A3 |
| 27 | A2 | A2 | A2 | A2 |
| 28 | A7 | A7 | A7 | A7 |
| 29 | `/LOCK` | `/LOCK` | `/LOCK` | A1 |
| 30 | AD8 | A8 | D0 | A8 |
| 31 | FC0 | | | FC0 |
| 32 | AD9 | A9 | D1 | A9 |
| 33 | FC1 | | | FC1 |
| 34 | AD10 | A10 | D2 | A10 |
| 35 | FC2 | | | FC2 |
| 36 | AD11 | A11 | D3 | A11 |
| 37 | Ground | | | Ground |
| 38 | AD12 | A12 | D4 | A12 |
| 39 | AD13 | A13 | D5 | A13 |
| 40 | reserved | | | `/EINT7` |
| 41 | AD14 | A14 | D6 | A14 |
| 42 | reserved | | | `/EINT5` |
| 43 | AD15 | A15 | D7 | A15 |
| 44 | reserved | | | `/EINT4` |
| 45 | AD16 | A16 | D8 | A16 |
| 46 | `/BERR` | | | `/BERR` |
| 47 | AD17 | A17 | D9 | A17 |
| 48 | `/MTACK` | | | `/VPA` |
| 49 | Ground | | | Ground |
| 50 | E Clock | | | E Clock |
| 51 | `/DS0` | | | `/VMA` |
| 52 | AD18 | A18 | D10 | A18 |
| 53 | `/RESET` | | | `/RST` |
| 54 | AD19 | A19 | D11 | A19 |
| 55 | `/HLT` | | | `/HLT` |
| 56 | AD20 | A20 | D12 | A20 |
| 57 | AD22 | A22 | D14 | A22 |
| 58 | AD21 | A21 | D13 | A21 |
| 59 | AD23 | A23 | D15 | A23 |
| 60 | `/BRn` | | | `/BRn` |
| 61 | Ground | | | Ground |
| 62 | `/BGACK` | | | `/BGACK` |
| 63 | AD31 | A31 | D31 | D15 |
| 64 | `/BGn` | | | `/BGn` |
| 65 | AD30 | A30 | D30 | D14 |
| 66 | `/DTACK` | | | `/DTACK` |
| 67 | AD29 | A29 | D29 | D13 |
| 68 | `READ` | | | `READ` |
| 69 | AD28 | A28 | D28 | D12 |
| 70 | `/DS2` | | | `/LDS` |
| 71 | AD27 | A27 | D27 | D11 |
| 72 | `/DS3` | | | `/UDS` |
| 73 | Ground | | | Ground |
| 74 | `/CCS` | | | `/AS` |
| 75 | SD0 | | D16 | D0 |
| 76 | AD26 | A26 | D26 | D10 |
| 77 | SD1 | | D17 | D1 |
| 78 | AD25 | A25 | D25 | D9 |
| 79 | SD2 | | D18 | D2 |
| 80 | AD24 | A24 | D24 | D8 |
| 81 | SD3 | | D19 | D3 |
| 82 | SD7 | | D23 | D7 |
| 83 | SD4 | | D20 | D4 |
| 84 | SD6 | | D22 | D6 |
| 85 | Ground | | | Ground |
| 86 | SD5 | | D21 | D5 |
| 87 to 90 | Ground | | | Ground |
| 91 | `SenseZ3` | | | Ground |
| 92 | `7M` | | | `E7M` |
| 93 | `DOE` | | | `DOE` |
| 94 | `/IORST` | | | `/BUSRST` |
| 95 | `/BCLR` | | | `/GBG` |
| 96 | reserved | | | `/EINT1` |
| 97 | `/FCS` | | | not connected |
| 98 | `/DS1` | | | not connected |
| 99, 100 | Ground | | | Ground |

Source: Amiga Hardware Reference Manual, appendix K, [Physical and Logical Signal Names](https://amigadev.grimore.org/Hardware_Manual_guide/node02c9.html).

## The two versions of the Amiga 3000 bus controller

The first Amiga 3000 bus controller chip ("Fat Buster", up to revision 13G) is a "Level 1" Zorro III bus: it does not do multiple transfer cycles, Zorro III bus hand-over or quick interrupts. Revision 13H and later is "Level 2" and does all of them.

Source: Amiga Hardware Reference Manual, appendix K, [Zorro III Implementations](https://amigadev.grimore.org/Hardware_Manual_guide/node02ca.html).

## What a card model in software needs

- The identity bytes, type bits `10`: see [Autoconfig](autoconfig.md).
- A range of the configured size answering to 8-, 16- and 32-bit reads and writes, highest byte first.
- If it interrupts: a line to level 2 or level 6, a readable request bit and a way to clear it.

## Sources

- Amiga Hardware Reference Manual, 3rd edition (Addison-Wesley, 1991), appendix K "Zorro Expansion Bus", the pages linked above. The links go to the web pages that were read (a web copy of the manual from the Amiga Developer CD).
