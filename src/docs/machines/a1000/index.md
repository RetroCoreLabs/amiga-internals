# Amiga 1000

The Amiga 1000 is the first Amiga, sold from 1985. It has its own versions of the custom chips, no Kickstart ROM, and a separate keyboard. The operating system core (Kickstart) is read from a floppy disk at power-on into a block of memory that is then write-protected.

| | |
|---|---|
| Processor | Motorola 68000 in a socket, 7.15909 MHz (NTSC) or 7.09379 MHz (PAL) |
| Chip set | The first version of the original chip set: Agnus 8361 or 8367, Denise 8362, Paula 8364 |
| Memory as sold | 256 KB chip RAM |
| Kickstart | Not in ROM. An 8 KB start ROM loads it from disk into 256 KB of write-protected memory |
| Battery clock | None |

Sources: Amiga Hardware Reference Manual, chapter 1 ([processor](https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html), [memory](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)); [Wikipedia, Amiga 1000](https://en.wikipedia.org/wiki/Amiga_1000) for the year, the start ROM and the Kickstart memory; [Amiga Hardware Database, A1000](https://amiga.resource.cx/mod/a1000.html) for the chips.

## Variants

| Board | Agnus | Denise | Kickstart memory | Notes |
|---|---|---|---|---|
| NTSC | 8361 | 8362 R5 or R6 | On a small board plugged onto the main board | The first machines. Boards with Denise R5 have no half-bright mode |
| PAL | 8367 | 8362 R6 | On the main board | Made in Germany later. The first PAL machines used the NTSC board |

Source: [Amiga Hardware Database, A1000](https://amiga.resource.cx/mod/a1000.html); [Wikipedia, Amiga 1000](https://en.wikipedia.org/wiki/Amiga_1000).

A machine is either NTSC or PAL; the crystal and the Agnus fix it.

## Chip list

Chip pages are under [Chips](../../chips/index.md).

| Chip | Job | Part number |
|---|---|---|
| Processor | Motorola 68000, in a socket | |
| Agnus | Chip memory access for all chips, blitter, copper, beam counters. 48 pins | 8361 (NTSC), 8367 (PAL) |
| Denise | Picture | 8362, revision R5 (no half-bright) or R6 |
| Paula | Sound, disk data, serial port, interrupts | 8364 |
| CIA-A, CIA-B | Two 8520 | 8520 |
| Start ROM | 8 KB | |
| Address decoder | Separate programmable logic chips; there is no Gary | |

Sources: Amiga Hardware Reference Manual, chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)) and Appendix C ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html)) for the Agnus and Denise numbers; Appendix J, "Original Agnus Pin Assignment" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node023b.html)); [Wikipedia, Amiga Original Chip Set](https://en.wikipedia.org/wiki/Amiga_Original_Chip_Set) (photo of the Amiga 1000 Paula marked 8364 R4).

On the decoder two sources disagree. The Amiga Hardware Database lists a Gary chip for the Amiga 1000. The A500/A2000 Technical Reference Manual (section 3.4, "/OVR") says the timing of the 500 and the 2000 model B comes from the Gary chip and "not the PALs of the older machines", and [Wikipedia, Amiga custom chips](https://en.wikipedia.org/wiki/Amiga_custom_chips) says Gary gathers logic that was built from separate parts in the Amiga 1000. The Commodore manual is followed here: no Gary.

### How this Agnus differs from Fat Agnus

The 8361 and 8367 are 48-pin chips. Compared with the Fat Agnus of the 500 (Amiga Hardware Reference Manual, Appendix J, [first Agnus](https://amigadev.grimore.org/Hardware_Manual_guide/node023b.html) and [Fat Agnus](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html)):

| | Agnus 8361, 8367 | Fat Agnus 8370, 8371 |
|---|---|---|
| Clocks | Gets the colour clock CCK (pin 25) and CCKQ (pin 26) from the board | Gets the 28 MHz crystal clock and makes CCK, CCKQ, 7 MHz and CDAC itself |
| Memory address lines | DRA0-DRA8, 9 lines (pins 28-36) | MA0-MA8, plus the row and column strobes RAS0*, RAS1*, CASU*, CASL* |
| Memory write line | ARW* (pin 16) | RRW (pin 21) |
| Processor address bus | Not connected to the chip; the board puts processor addresses on the memory lines | A19-A1 go into the chip |
| Register address bus RGA8-RGA1 | Both directions | Output only |
| Chip memory reach | 512 KB | 512 KB, and it also handles 512 KB of slow RAM for the processor |
| VPOSR identity, bits 14-8 | `$10` (8361), `$00` (8367) | `$10` (8370), `$00` (8371) |

!!! info "Not in the Commodore documents"
    Behaviour that differs in the Amiga 1000 Agnus:

    - Vertical blanking starts on line 0. In Fat Agnus it starts one line sooner, on the last line of the picture before.
    - The strobe on the register bus in line 0 is STRHOR and in line 1 STREQU, where Fat Agnus gives STRVBL in line 0. Because Paula raises the vertical blank interrupt at the change away from STRHOR, the interrupt comes on line 1 and not on line 0.
    - The blitter busy bit (DMACONR bit 14) reads 1 only from the moment the blitter has had its first memory slot, not from the write that starts it. A program that starts the blitter and tests the bit at once can read "not busy".

    Source: [WinUAE, custom.cpp line 10462](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10462), [WinUAE, custom.cpp lines 1274 to 1301](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1274-L1301), [WinUAE, custom.cpp lines 2379 to 2385](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2379-L2385).

!!! info "Not in the Commodore documents"
    The first Denise (8362 R5, in early NTSC machines) has no half-bright mode: with six bitplanes and neither hold-and-modify nor dual playfield set, bitplane 6 does not halve the brightness. Denise 8362 R6 has the mode.

    Source: [WinUAE, drawing.cpp line 3383](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3383), [WinUAE, custom.cpp line 1243](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1243).

## The start ROM and Kickstart

The Amiga 1000 has no Kickstart ROM. It has a start ROM of 8 KB and, beside the normal memory, 256 KB of memory kept for Kickstart, called the writable control store. At power-on the start ROM asks for the Kickstart disk, reads Kickstart into that memory and write-protects it. After that the machine behaves like one with a 256 KB ROM. A later reset does not load again: the Kickstart stays in its memory. Source: [Wikipedia, Amiga 1000](https://en.wikipedia.org/wiki/Amiga_1000).

On NTSC boards the Kickstart memory is on a small extra board; on PAL boards it is on the main board. Source: [Amiga Hardware Database, A1000](https://amiga.resource.cx/mod/a1000.html).

!!! info "Not in the Commodore documents"
    How the switch works:

    | State | `$F80000`-`$FBFFFF` | `$FC0000`-`$FFFFFF` | Address zero while OVL is high |
    |---|---|---|---|
    | Start ROM in (after any reset) | Start ROM, repeated to fill the area. Read only | Kickstart memory, readable and writable | Start ROM |
    | Start ROM out | Second copy of the Kickstart memory. Writes ignored | Kickstart memory. Writes ignored | Kickstart |

    - The change from the first state to the second is made by the first write to any address in `$F80000`-`$FBFFFF`. The value written does not matter.
    - The change back is made by any reset: power-on, keyboard reset, or the 68000 RESET instruction. The contents of the Kickstart memory are kept.
    - So the start ROM runs after every reset.

    Source: [WinUAE, memory.cpp lines 1060 to 1084](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1060-L1084), [WinUAE, memory.cpp lines 1105 to 1117](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1105-L1117), [WinUAE, memory.cpp lines 1186 to 1198](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1186-L1198).

Not known: how the start ROM checks that a Kickstart is already loaded, and the layout of the Kickstart disk it reads. Reading the start ROM itself would settle the first; for the second see [Kickstart ROM file](../../file-formats/kickstart-rom.md).

A Kickstart for this machine is 256 KB and is built to run at `$FC0000`. Source: Amiga Hardware Reference Manual, Appendix D ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html)).

## Memory

Full map: [Memory map](../../components/memory-map.md).

| Address | What |
|---|---|
| `$000000`-`$03FFFF` | 256 KB chip RAM on the board |
| `$040000`-`$07FFFF` | 256 KB more chip RAM, with the cartridge in the front slot |
| `$200000`-`$9FFFFF` | Memory on the side connector, up to 8 MB |
| `$BFD000`, `$BFE001` | The two 8520s |
| `$DFF000` | Custom chip registers |
| `$E80000` | Autoconfig |
| `$F80000`-`$FBFFFF` | Start ROM |
| `$FC0000`-`$FFFFFF` | Kickstart memory |

- Chip RAM: 256 KB as sold, 512 KB at most. Source: Amiga Hardware Reference Manual, Table 1-1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)).
- The second 256 KB goes on the 60-pin connector behind the front cover, which carries the chip memory bus (pin list on [Power and connectors](../../components/power-and-connectors.md)).
- There is no slow RAM at `$C00000` on this board; the manual speaks of memory there only as something outside cards gave the 1000 as real fast memory. Source: A500/A2000 Technical Reference Manual, section 1, "Internal RAM Expansion on the A500".

!!! info "Not in the Commodore documents"
    On the Amiga 1000 the custom chip registers answer through all of `$C00000`-`$DFFFFF`, repeating every `$200` bytes. There is no clock chip at `$DC0000` and no copy of the Kickstart at `$E00000`. A read from an address where nothing answers gives the instruction word the 68000 fetched last.

    Source: [WinUAE, memory.cpp lines 3222 to 3226](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3226), [WinUAE, cfgfile.cpp lines 10013 to 10016](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10013-L10016), [WinUAE, memory.cpp lines 338 to 372](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L338-L372).

## Clocks

Crystal 28.63636 MHz (NTSC) or 28.37516 MHz (PAL); processor clock = crystal / 4; colour clock = crystal / 8; E clock = processor clock / 10. The dividers are parts on the board, since this Agnus takes the colour clock as an input. Numbers and sources: [Clocks and timing](../../components/clocks-and-timing.md).

The CIA-A event counter is ticked by the mains frequency, 50 or 60 a second; CIA-B's by the horizontal sync. Source: A500/A2000 Technical Reference Manual, section 1, "Time of Day Clock" (by contrast with the 500).

The serial connector of the 1000 carries two of the board clocks to the outside: the buffered E clock on pin 17 and a 3.58 MHz clock (C2*) on pin 24.

## Interrupts

Same as the other models: see [Interrupts](../../components/interrupts.md). The 1000 also has the INT2* line on pin 18 of its serial connector.

## Ports

Pin lists: [Power and connectors](../../components/power-and-connectors.md).

| Port | Kind | Notes |
|---|---|---|
| Serial | 25-pin D, sockets | Carries -5 V, +5 V, +12 V, sound in and out, INT2*, E clock, C2* clock and reset as well |
| Parallel | 25-pin D, pins | +5 V on pin 23, reset on pin 25 |
| Video | 23-pin D, pins | -5 V on pin 21 |
| Composite video | RCA jack | Colour |
| TV modulator | 8-pin DIN | Composite video, both sound channels, +12 V |
| Sound | Two RCA jacks | |
| Controller ports | Two 9-pin D | Light pen on port 0. Current limited |
| External disk | 23-pin D, sockets | Up to three more drives |
| Keyboard | Modular plug | +5 V, KCLK, KDAT, ground |
| Expansion | 86-pin edge, right side | The whole 68000 bus. Pin 20 is /PALOPE on this model |
| Memory cartridge | 60-pin edge, front | Second 256 KB of chip RAM |

Inside: one 3.5 inch double density drive (drive 0) on the 34-pin header.

Drive identity of the built-in drive. The manual describes the identity only for outside drives. WinUAE and FS-UAE, set up as an Amiga 1000, let the built-in drive answer like an outside 3.5 inch double density drive: the line stays low for all 32 reads, which is `$FFFFFFFF` written with a low line as 1 and `$00000000` as read ([WinUAE cfgfile.cpp, line 9922](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9922) and [disk.cpp, lines 3754-3768](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3754-L3768); [FS-UAE cfgfile.cpp, line 10048](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/cfgfile.cpp#L10048) and [disk.cpp, lines 3828-3842](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L3828-L3842)). The search found no test of this on a real Amiga 1000. That value is used here. The values for the other kinds of drive, and the two ways of writing them, are on [Power and connectors](../../components/power-and-connectors.md#external-disk).

The 8520 pins are wired as on the Amiga 500 (table on the [Amiga 500 page](../a500/index.md)), with these differences: the event counter of CIA-A is ticked by the mains; the power light line (CIA-A PA1) is not said to switch a sound filter; the serial ring line is not present. Sources: Amiga Hardware Reference Manual, Appendix F ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node014a.html)) and Appendix E ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0106.html)), where the ring input and the filter are given for the 500 and 2000 only.

Not known: what /PALOPE on expansion pin 20 does. The Amiga 1000 schematic would settle it.

## Keyboard and reset

The keyboard is a separate unit with its own processor, joined by KCLK and KDAT. Ctrl with both Amiga keys makes the keyboard pull KCLK low for at least half a second, which the board turns into a reset. Some 1000 keyboards first send the reset warning code twice and give the computer up to 10 seconds. Source: Amiga Hardware Reference Manual, Appendix G ([reset warning](https://amigadev.grimore.org/Hardware_Manual_guide/node0178.html), [hard reset](https://amigadev.grimore.org/Hardware_Manual_guide/node0179.html)). Details: [Reset and overlay](../../components/reset-and-overlay.md).

The Amiga 1000 keyboard has 89 keys; the five keypad keys with codes `$5A` to `$5E` were added on the 500 and 2000. Source: A500/A2000 Technical Reference Manual, section 1, "Extra Keys on the Keyboard".

## What can be fitted

- The 256 KB memory cartridge in the front.
- Devices on the side connector: hard disk controllers and drives, more memory. Placed by Autoconfig.

Source: Amiga Hardware Reference Manual, chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0007.html)).

## Kickstart versions

Any Kickstart of 256 KB can be loaded, which means version 1.3 and older (Amiga Hardware Reference Manual, chapter 1, [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0003.html): versions 1.3 and earlier used 256 KB of ROM). Not known from the documents opened: the list of Kickstart disks Commodore shipped for the 1000; the versions themselves are on the page [Kickstart versions](../../software/kickstart-versions.md).

## Sources

- Amiga Hardware Reference Manual, third edition: [chapter 1](https://amigadev.grimore.org/Hardware_Manual_guide/node0002.html), [Appendix C](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html), [Appendix D](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html), [Appendix E](https://amigadev.grimore.org/Hardware_Manual_guide/node00f3.html), [Appendix F](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html), [Appendix G](https://amigadev.grimore.org/Hardware_Manual_guide/node0172.html), [Appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html).
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, [scan with text](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual): sections 1 and 3.4.
- [Amiga Hardware Database, A1000](https://amiga.resource.cx/mod/a1000.html).
- Wikipedia: [Amiga 1000](https://en.wikipedia.org/wiki/Amiga_1000), [Amiga Original Chip Set](https://en.wikipedia.org/wiki/Amiga_Original_Chip_Set), [Amiga custom chips](https://en.wikipedia.org/wiki/Amiga_custom_chips).
