# Amiga 2000

The Amiga 2000 is the Amiga in a large desktop case with slots inside, a battery clock on the board and a separate keyboard. It came out in 1987 together with the Amiga 500. There are two quite different main boards:

| | Model A | Model B |
|---|---|---|
| Also called | A2000, the German board | B2000, B2000-CR, the cost-reduced board |
| Design | The Amiga 1000 circuits with slots added | The Amiga 500 circuits with slots added |
| Agnus | The 48-pin Agnus of the Amiga 1000 | Fat Agnus, 84 pins |
| Address decoding | Separate programmable logic chips | Gary |
| Slot bus control | Programmable logic chips | Buster |
| Chip RAM on the board | 512 KB | 512 KB plus 512 KB at `$C00000`, 1 MB in all |
| Second 512 KB | On a card in the processor slot | On the board |
| Composite video jack | None | Black and white |
| Video slot | One connector with the signals of the outside video port | Two connectors; the second adds all 12 digital colour bits and more |

Sources: A500/A2000 Technical Reference Manual, section 1 (the manual covers the 500, the "A2000" and the "B2000"; where it gives no B2000 note, what it says of the A2000 holds for both); [Amiga Hardware Database, A2000](https://amiga.resource.cx/mod/a2000.html) for the model A parts and the composite jack; [Wikipedia, MOS Technology Agnus](https://en.wikipedia.org/wiki/MOS_Technology_Agnus) for the Agnus of each board; [Wikipedia, Amiga custom chips](https://en.wikipedia.org/wiki/Amiga_custom_chips) for Gary and Buster on the model B.

Common to both: Motorola 68000 at 7.15909 MHz (NTSC) or 7.09379 MHz (PAL), Kickstart in ROM (1.2, version 33.180, on the first machines), two 8520s, an OKI MSM6242 battery clock, 1 MB of memory as sold. Sources: Technical Reference Manual, sections 1 and 7.1; Amiga Hardware Reference Manual, chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html)).

## Variants

Model B board revisions, from the [Amiga Hardware Database, A2000](https://amiga.resource.cx/mod/a2000.html) and [Wikipedia, MOS Technology Agnus](https://en.wikipedia.org/wiki/MOS_Technology_Agnus):

| Revision | What is known |
|---|---|
| 3.9, 4.0, 4.1, 4.2 | Early model B boards. Fat Agnus 8370 (NTSC) or 8371 (PAL) |
| 4.3 | Gary changes from a Toshiba part to Commodore's own |
| 4.4 | |
| 4.5 | Kickstart 1.3. Last revision with the 8370 or 8371 |
| 5.0 | Chip RAM built from fewer, larger memory chips |
| 6.0, 6.1 | Agnus 8372A, so 1 MB of chip RAM is possible. A reset chip is added on 6.1 |
| 6.2, 6.3 | Agnus 8372A |
| 6.4, 6.5 | Agnus 8375. On 6.5: Kickstart 2.04 and the enhanced chip set |

Empty cells: not known. The model B schematics for each revision would settle them. The model A had only its first revisions; not known which.

## Chip list

Chip pages are under [Chips](../../chips/index.md).

| Chip | Job | Model A | Model B |
|---|---|---|---|
| Processor | Motorola 68000 | yes | yes |
| Agnus | Chip memory access, blitter, copper, beam counters | 8361 (NTSC), 8367 (PAL), 48 pins | Fat Agnus 8370 / 8371; 8372A from rev 6.0; 8375 from rev 6.4 |
| Denise | Picture | 8362 | 8362; 8373 on enhanced chip set machines |
| Paula | Sound, disk data, serial port, interrupts | 8364 | 8364 |
| CIA-A, CIA-B | Ports, timers, keyboard, disk control | 8520 | 8520 |
| Gary | Address decoding, bus timing, reset, parts of the disk logic | none | 5719 |
| Buster | Bus grant between the slots, slot bus buffers | none | yes |
| Clock chip | Battery clock | OKI MSM6242 | OKI MSM6242 |
| Kickstart ROM | 256 KB (1.2, 1.3) or 512 KB (2.04) | yes | yes |

Sources as in the table at the top; Amiga Hardware Reference Manual, chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)) and Appendix C ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html)) for the Agnus and Denise numbers. Not known: the part number of Buster and the Paula marking on these boards (8364 is the number seen on Amiga 1000 and 500 chips).

!!! info "Not in the Commodore documents"
    The Agnus of the model A behaves like the one in the Amiga 1000 (see the [Amiga 1000 page](../a1000/index.md)): the vertical blank interrupt comes on line 1, and the blitter busy bit goes to 1 only when the blitter has had its first memory slot.

    Source: [WinUAE, custom.cpp lines 1274 to 1301](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1274-L1301), [WinUAE, custom.cpp lines 2379 to 2385](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2379-L2385).

## Memory

Full map: [Memory map](../../components/memory-map.md).

| Address | Model A | Model B |
|---|---|---|
| `$000000`-`$07FFFF` | 512 KB chip RAM | 512 KB chip RAM (1 MB to `$0FFFFF` with the 8372A and the jumper set) |
| `$200000`-`$9FFFFF` | Memory cards in the 100-pin slots, up to 8 MB | Same |
| `$BFD000`, `$BFE001` | The two 8520s | Same |
| `$C00000`-`$C7FFFF` | 512 KB on the card in the processor slot | 512 KB slow RAM on the board |
| Clock chip | `$D80000`-`$DBFFFF` | `$DC0000`-`$DCFFFF` |
| `$DFF000` | Custom chip registers | Same |
| `$E80000` | Autoconfig | Same |
| `$F80000`-`$FFFFFF` | Kickstart ROM | Same |

Sources: Amiga Hardware Reference Manual, Table 1-1 and chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)); A500/A2000 Technical Reference Manual, section 7.1 (clock at `$DC0000`), section 7.3 (model A decoder listing) and section 7.4 (model B jumpers).

The model A decoder listing in section 7.3 of the Technical Reference Manual gives, for the model A:

- The CIA area `$A00000`-`$BFFFFF` answers with VPA (the slow bus cycle tied to the E clock).
- The ROM is selected for `$F80000`-`$FFFFFF` and also for `$E00000`-`$E7FFFF`, and at address zero while the overlay line is high.
- The clock chip is selected for `$D80000`-`$DBFFFF`.

!!! info "Not in the Commodore documents"
    Both models: the ROM is also seen at `$E00000`-`$E7FFFF`. A read from an address where nothing answers gives 0 on the Amiga 2000 (on the 500 and 1000 it gives the last instruction word fetched). The custom chip registers answer at `$DFF000` and its repeats up to `$DFFFFF` only, not through `$C00000`-`$DBFFFF` as on the Amiga 1000.

    Source: [WinUAE, memory.cpp lines 3366 to 3368](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3366-L3368), [WinUAE, memory.cpp lines 338 to 354](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L338-L354), [WinUAE, cfgfile.cpp lines 10038 to 10043](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10038-L10043), [WinUAE, memory.cpp lines 3222 to 3226](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3226).

The slow RAM of the model B is the same as the trapdoor memory of the Amiga 500: only the processor can use it, and it shares the chip memory timing. A jumper turns it on or off. With the 8372A, jumper J101 picks whether the top address line of Agnus is fed from A23 or A19, which makes that second 512 KB slow RAM at `$C00000` or chip RAM at `$080000`. Source: Technical Reference Manual, section 7.4; the scan text is hard to read there, and only J101 (Agnus top address) and J200 (light pen port) could be read with their numbers.

## Clock chip

OKI MSM6242, with a 32.768 kHz crystal and a battery. It has 16 registers of 4 bits each. Source: A500/A2000 Technical Reference Manual, section 7.1.

| Register | Holds | Range |
|---|---|---|
| 0 | Seconds, ones | 0-9 |
| 1 | Seconds, tens | 0-5 |
| 2 | Minutes, ones | 0-9 |
| 3 | Minutes, tens | 0-5 |
| 4 | Hours, ones | 0-9 |
| 5 | Hours, tens; bit 2 is PM (1) or AM (0) in 12-hour mode | 0-2 |
| 6 | Day of month, ones | 0-9 |
| 7 | Day of month, tens | 0-3 |
| 8 | Month, ones | 0-9 |
| 9 | Month, tens | 0-1 |
| A | Year, ones | 0-9 |
| B | Year, tens | 0-9 |
| C | Day of week | 0-6 |
| D | Control D | |
| E | Control E | |
| F | Control F | |

All values are plain decimal digits. Bits marked unused in a register read as 0. The manual's table names these control bits: 30-second adjust, IRQ flag, BUSY and HOLD in register D; interrupt period, interrupt or standard pulse, and MASK in register E; TEST, 24/12, STOP and REST (reset) in register F. Which bit number each has could not be read from the scan text. Not known from it; the OKI MSM6242 data sheet gives the layout.

!!! info "Not in the Commodore documents"
    Addresses: register n is read at `$DC0001 + 4 x n` and at `$DC0003 + 4 x n`, in the low 4 bits of the byte; the top 4 bits are not driven. It is written at the same odd addresses. Even addresses give nothing. The 16 registers repeat every 64 bytes through the clock area. On the model A the same layout starts at `$D80001`.

    Control bits that matter to a program:

    - Register F bit 2: 1 = 24-hour mode, 0 = 12-hour mode. In 12-hour mode register 4 and 5 hold the hour modulo 12 and register 5 bit 2 is set from noon on.
    - Register D: only bits 0 and 3 can be set; the others read 0.
    - Registers E and F keep what was written.
    - The year is two digits.
    - Day of week: 0 = Sunday.

    Source: [WinUAE, cia.cpp lines 3105 to 3112](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L3105-L3112), [WinUAE, cia.cpp lines 3163 to 3166](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L3163-L3166), [WinUAE, rtc.cpp lines 14 to 87](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rtc.cpp#L14-L87).

## Clocks

As on the other models: crystal 28.63636 MHz (NTSC) or 28.37516 MHz (PAL), processor clock = crystal / 4, colour clock = crystal / 8, E clock = processor clock / 10. On the model B, Fat Agnus divides the crystal. Numbers and sources: [Clocks and timing](../../components/clocks-and-timing.md).

Special to the Amiga 2000:

- The 28 MHz clock is on pin 9 of the processor slot.
- The CIA-A event counter is ticked by TICK, a 50 or 60 Hz signal from the power supply that follows the mains. On the model B a jumper can pick the vertical sync in its place. Source: Technical Reference Manual, section 7.4. The video slot of the model B carries the chosen signal on pin 14 (TBASE).
- The 100-pin slots carry /C1, /C3, CDAC, E and the 7 MHz clock (pins 16, 14, 15, 50 and 92).

## Interrupts

Full table: [Interrupts](../../components/interrupts.md). Special to the Amiga 2000: the 100-pin slots carry /INT2 (pin 19) and /INT6 (pin 22) like the edge connector of the other models, but not the three IPL lines. In their place are /EINT7 (pin 40), /EINT5 (pin 42), /EINT4 (pin 44) and /EINT1 (pin 96), which the system software of the time does not use. The IPL lines are on the processor slot. Source: Technical Reference Manual, section 1, "A2000 Expansion Bus IPL Lines".

## Slots

| Slot | Count | Connector | For |
|---|---|---|---|
| Expansion (Zorro II) | 5 | 100-pin edge | Autoconfig cards: memory, disk controllers and so on |
| Processor | 1 | 86-pin edge | A card that takes the place of the 68000; on the model A also the 512 KB memory card |
| Video | 1 | 36-pin edge (model A); two edges (model B) | Genlocks, flicker removers, video coders |
| PC | 4 | 2 of the AT kind, 2 of the XT kind | Not connected to the Amiga side; used with a bridge card |

Sources: Technical Reference Manual, sections 1 and 3.4; [Amiga Hardware Database, A2000](https://amiga.resource.cx/mod/a2000.html) for the PC slot kinds.

### The 100-pin slots

The slots carry the 68000 bus with buffers between it and the processor, plus lines for Autoconfig and for cards that take over the bus. The lines the board logic must handle (Technical Reference Manual, section 3.4):

| Pin | Line | Meaning |
|---|---|---|
| 7 | /OWN | Low while a card owns the bus |
| 9 | /SLAVEn | One per slot. The card pulls it low when it has decoded an address as its own |
| 11 | /CFGOUTn | One per slot. Goes low when the card in this slot has been set up; feeds the next slot's /CFGIN |
| 12 | /CFGINn | One per slot. Low: this card may now answer at the Autoconfig address `$E80000` |
| 14, 15, 16 | /C3, CDAC, /C1 | Clocks |
| 17 | /OVR | Card switches off the board's own decoding and DTACK. On the model B only for `$200000`-`$9FFFFF` |
| 18 | XRDY | Card holds back DTACK to lengthen an access |
| 19, 22 | /INT2, /INT6 | Interrupt requests |
| 40, 42, 44, 96 | /EINT7, /EINT5, /EINT4, /EINT1 | Extra interrupt requests, not used by the system |
| 50 | E | E clock |
| 53 | /RST | Reset, both directions, as on the 86-pin connector |
| 60 | /BRn | One per slot. Bus request |
| 62 | /BGACK | Bus grant acknowledge |
| 64 | /BGn | One per slot. Bus grant |
| 92 | 7MHZ | Processor clock |
| 93 | DOE | Data output enable, from the board's buffer control |
| 94 | /BUSRST | Reset, output only, buffered |
| 95 | /GBG | Model B: the grant from the processor before Buster shares it out |
| 8, 10, 20 | -5 V, +12 V, -12 V | Power; +5 V and ground are on several pins |

Address, data and the 68000 strobe lines are on the same pins as on the 86-pin connector. The full pin list belongs on the [Zorro II](../../expansion/zorro-ii.md) page; pins above 40 could not all be read from the scan text of the manual.

Autoconfig chain: /CFGIN of the first slot is always low. Each slot's /CFGOUT goes to the next slot's /CFGIN. On the model B the processor slot comes first in the chain, before slot 1. Bus requests: slot 1 has the highest priority and slot 5 the lowest; requests are taken in on the rising edge of the 7 MHz clock. Source: same section. Not known from the text read: whether an empty slot passes the chain signal on by itself.

### The processor slot

The 86-pin list is on [Power and connectors](../../components/power-and-connectors.md). Model B only: pin 11 /COPCFG, pin 20 /BOSS, pin 60 /CBR, pin 64 /CBG. A processor card asks for the bus with /CBR, gets /CBG, and then pulls /BOSS low in place of /BGACK. The 68000 on the board then stays off the bus until /BOSS is let go. While /BOSS is low, /CBR and /CBG change direction: /CBR becomes an output that carries the joined bus requests of the slots to the card, and /CBG an input by which the card grants them. Source: Technical Reference Manual, section 3.4, "Coprocessor Slot".

### The video slot

Model A, one 36-pin connector (Technical Reference Manual, section 3.4, "Video Slot Pinouts"):

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | Reserved | 2 | Reserved |
| 3 | Sound left | 4 | Sound right |
| 5 | Reserved | 6 | +5 V |
| 7 | Analogue red | 8 | +5 V |
| 9 | Video ground | 10 | +12 V |
| 11 | Analogue green | 12 | Video ground |
| 13 | Video ground | 14 | /CSYNC |
| 15 | Analogue blue | 16 | /XCLKEN |
| 17 | Ground | 18 | BURST |
| 19 | A clock; the scan text is unclear, most likely /C4 | 20 | Ground |
| 21 | Ground | 22 | /HSYNC |
| 23 | B0, used as digital intensity | 24 | Ground |
| 25 | B3, digital blue | 26 | /VSYNC |
| 27 | G3, digital green | 28 | Composite sync |
| 29 | R3, digital red | 30 | /PIXELSW |
| 31 | -5 V | 32 | Ground |
| 33 | XCLK | 34 | /C1 |
| 35 | Reserved | 36 | Reserved |

/PIXELSW is the pixel switch line (pin 14, ZD*, of the outside video port, by the database's statement that this slot carries the outside port's signals).

Model B: the same 36-pin connector, and in line with it a second 36-pin connector:

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | Ground | 2 | R0 |
| 3 | R1 | 4 | R2 |
| 5 | Ground | 6 | G0 |
| 7 | G1 | 8 | G2 |
| 9 | Ground | 10 | B1 (the scan text is unclear here) |
| 11 | B2 | 12 | Ground |
| 13 | Composite video | 14 | TBASE, the 50 or 60 Hz tick |
| 15 | CDAC | 16 | POUT |
| 17 | /C3 | 18 | BUSY |
| 19 | /LPEN, light pen | 20 | /ACK |
| 21 | SEL | 22 | Ground |
| 23-30 | PD0-PD7, parallel port data | 31 | /LED |
| 32 | Ground | 33 | Sound left, before the filter |
| 34 | Sound ground | 35 | Sound right, before the filter |
| 36 | Sound ground | | |

Together with R3, G3, B3 and B0 on the first connector this gives a card all 12 colour bits. The parallel port lines are there so that a video card can be controlled through the parallel port.

## Ports

Pin lists: [Power and connectors](../../components/power-and-connectors.md).

| Port | Kind | Notes |
|---|---|---|
| Serial | 25-pin D, pins | Wired as on the Amiga 500. A 26-pin header on the board carries the same lines for cards |
| Parallel | 25-pin D, sockets | As on the Amiga 500 |
| Video | 23-pin D, pins | -5 V on pin 21 |
| Composite video | RCA jack | Model B only; black and white |
| Sound | Two RCA jacks | Filter switched by the power light line |
| Controller ports | Two 9-pin D, on the front | Light pen on port 1 (model B: jumper J200 moves it to port 0) |
| External disk | 23-pin D, sockets | Starts with drive 2; two outside drives at most |
| Keyboard | 5-pin DIN | KCLK, KDAT, ground, +5 V |

Disk drives inside: one 3.5 inch drive (drive 0) as sold, and room and a cable place for a second (drive 1). A jumper on the model B tells the board that the second drive is there. Source: Technical Reference Manual, sections 1 and 7.4.

The 8520 pins are wired as on the Amiga 500 (table on the [Amiga 500 page](../a500/index.md)), with these differences: CIA-A's event counter is ticked by the mains tick; CIA-B PB3 selects drive 0 and PB4 drive 1, both inside; PB5 and PB6 select the two outside drives.

!!! info "Not in the Commodore documents"
    The drive built into an Amiga 2000 answers the drive identity question like an outside 3.5 inch double density drive: the line stays low for all 32 reads, which is `$FFFFFFFF` written with a low line as 1 and `$00000000` as read (an Amiga 500's built-in drive does not answer). This is what WinUAE and FS-UAE do when set up as an Amiga 2000 ([WinUAE cfgfile.cpp, line 9922](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9922) and [disk.cpp, lines 3754-3768](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3754-L3768); [FS-UAE cfgfile.cpp, line 10048](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/cfgfile.cpp#L10048) and [disk.cpp, lines 3828-3842](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L3828-L3842)). It is not settled: a note in both programs and a remark in the Linux floppy driver say the built-in drive of the 2000 does not identify itself. The manual says nothing about the built-in drive. All four sources, the full list of identity values and the test that would settle it are on [Power and connectors](../../components/power-and-connectors.md#external-disk). The keyboard sends the reset warning code `$78` before it resets the machine.

## Reset

The keyboard is a separate unit. Ctrl with both Amiga keys makes it pull KCLK low for at least half a second; the board turns that into a reset. See [Reset and overlay](../../components/reset-and-overlay.md). The slots get the reset as /RST (both directions) and /BUSRST (out only).

## Power

Supply inside the case, rated 200 W in the manual: +5 V 20 A, +12 V 8 A, -5 V 0.3 A, -12 V 0.3 A. Source: Technical Reference Manual, section 7.2. The supply also gives the TICK signal.

## What can be fitted

Cards in the five 100-pin slots (memory to 8 MB at `$200000`, disk controllers and others), a processor card in the processor slot, a video card in the video slot, a bridge card for the PC slots, a second floppy drive inside. Source: Technical Reference Manual, section 1; [Amiga Hardware Database, A2000](https://amiga.resource.cx/mod/a2000.html).

## Kickstart versions

Sold with 1.2, then 1.3 (revision 4.5), then 2.04 (revision 6.5). Sources: Technical Reference Manual, section 1; [Amiga Hardware Database, A2000](https://amiga.resource.cx/mod/a2000.html).

## Sources

- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, [scan with text](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual): sections 1, 3.4, 7.1, 7.2, 7.3 and 7.4.
- Amiga Hardware Reference Manual, third edition: [chapter 1](https://amigadev.grimore.org/Hardware_Manual_guide/node0002.html), [Appendix C](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html), [Appendix E](https://amigadev.grimore.org/Hardware_Manual_guide/node00f3.html).
- [Amiga Hardware Database, A2000](https://amiga.resource.cx/mod/a2000.html).
- Wikipedia: [MOS Technology Agnus](https://en.wikipedia.org/wiki/MOS_Technology_Agnus), [Amiga custom chips](https://en.wikipedia.org/wiki/Amiga_custom_chips).
