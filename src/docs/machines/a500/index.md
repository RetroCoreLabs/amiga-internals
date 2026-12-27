# Amiga 500

The Amiga 500 is the low-cost Amiga in a one-piece case with the keyboard built in. Commodore showed it in January 1987 together with the Amiga 2000. This page covers every board revision and the Amiga 500 Plus, which is a later board in the same case.

| | Amiga 500 | Amiga 500 Plus |
|---|---|---|
| Sold from | 1987 | November 1991 |
| Processor | Motorola 68000 in a socket, 7.15909 MHz (NTSC) or 7.09379 MHz (PAL) | Same |
| Chip set as sold | Original chip set; late boards have the 1 MB Agnus | Enhanced chip set |
| Memory as sold | 512 KB chip RAM | 1 MB chip RAM |
| Kickstart as sold | 1.2, later 1.3 (256 KB ROM) | 2.04 (512 KB ROM) |
| Battery clock | Only in the A501 trapdoor cartridge | On the board |

Sources: A500/A2000 Technical Reference Manual, section 1 (Kickstart 1.2, version 33.180, in ROM; 512 KB built in); Amiga Hardware Reference Manual, chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html)) for the clock; [Amiga Hardware Database, A500](https://amiga.resource.cx/mod/a500.html) and [Wikipedia, Amiga 500](https://en.wikipedia.org/wiki/Amiga_500) for years, the Plus and the Kickstart versions.

The Hardware Reference Manual's Table 1-1 lists the base Amiga 500 with 512 KB of chip RAM and 1 MB of RAM in all ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)); that counts the 512 KB cartridge. The board itself carries 512 KB.

## What differs from the Amiga 1000

From the A500/A2000 Technical Reference Manual, section 1, "Summary of Differences":

- Kickstart is in ROM; there is no start ROM and no Kickstart disk.
- Fat Agnus in place of Agnus, and the Gary chip in place of the separate decoder parts.
- Room inside for 512 KB more memory at `$C00000` and a battery clock (the A501).
- Serial and parallel connectors changed: the serial port has pins, the parallel port sockets, and several non-standard lines were taken off both.
- A black-and-white composite video jack in place of the colour one; no modulator socket.
- The keyboard reset is wired straight to the reset circuit; no reset warning is sent.
- The CIA-A event counter is ticked by the vertical sync and not by the mains.
- The light pen input moved to controller port 1.
- The power light line also switches the sound filter.
- The outside supply; no -5 V.

## Variants

Board revisions of the Amiga 500, and the Amiga 500 Plus:

| Board | Agnus | Chip RAM on the board | Kickstart ROM | Notes |
|---|---|---|---|---|
| Revision 3 | Fat Agnus 8370 (NTSC) or 8371 (PAL) | 512 KB as 16 chips | 1.2 | First boards |
| Revision 5 | 8370 or 8371 | 512 KB | Not known | |
| Revision 6 (6A) | 8372A, which can reach 1 MB | 512 KB as 4 chips, with empty places for 4 more | 1.3 | Agnus socket turned a quarter turn. Solder jumpers let the trapdoor memory be chip RAM |
| Revision 7 | 8372A | 512 KB | 1.3 | Not known what else differs |
| Revision 8, sold as Amiga 500 | 8375 | 512 KB | 2.04 | The Amiga 500 Plus board with half the memory and without battery and clock parts |
| Revision 8, Amiga 500 Plus | 8375 | 1 MB | 2.04 | Enhanced Denise 8373. Battery clock on the board |

Sources: [Amiga Hardware Database, A500](https://amiga.resource.cx/mod/a500.html) (revision list); [Wikipedia, MOS Technology Agnus](https://en.wikipedia.org/wiki/MOS_Technology_Agnus) (which Agnus on which revision); the scan [System Schematics A500 Revisions 5, 6A, 7](https://www.devili.iki.fi/pub/Commodore/docs/books/System%20Schematics%20A500%20Revisions%205%2C%206A%2C%207.pdf) is named on the Other sites page and was not opened for this page. Not known: the exact Kickstart shipped on each revision 5 to 8 board beyond what the two sites say.

Every Amiga 500 with the original chips is either a PAL or an NTSC machine, fixed by its Agnus and its crystal. The 8372A and 8375 can do both; a pin on the chip (pin 41) picks the video standard. Source: Amiga Hardware Reference Manual, chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)) and Appendix J, Fat Agnus pin 41 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html)).

## Chip list

Chip pages are under [Chips](../../chips/index.md).

| Chip | Job | Part number by board |
|---|---|---|
| Processor | Motorola 68000, in a socket | All boards |
| Fat Agnus | Chip memory control, all chip memory access, blitter, copper, beam counters, clock divider | 8370 NTSC / 8371 PAL (rev 3, 5); 8372A (rev 6, 7); 8375 (rev 8 and Plus) |
| Denise | Picture: bitplanes to colours, sprites, mouse counters | 8362 (Amiga 500); 8373 (Plus) |
| Paula | Sound, disk data, serial port, interrupts, pot inputs | 8364 |
| CIA-A, CIA-B | Two 8520: ports, timers, keyboard, disk control | 8520 |
| Gary | Address decoding, bus control, parts of the disk logic | 5719 |
| Kickstart ROM | 256 KB (1.2, 1.3) or 512 KB (2.04) | |
| Clock chip | OKI MSM6242 | In the A501; on the Plus board |
| Keyboard processor | On the keyboard board inside the case | Not known which part; the keyboard schematic would say |

Sources: Amiga Hardware Reference Manual, chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)) for 8370, 8371, 8372A; Appendix C ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html)) for 8362 and 8373; Appendix F for the 8520; A500/A2000 Technical Reference Manual, section 3.4 (Gary in the 500 and the 2000 model B) and section 7.1 (MSM6242); [Wikipedia, Amiga custom chips](https://en.wikipedia.org/wiki/Amiga_custom_chips) for the Gary number 5719; [Wikipedia, Amiga Original Chip Set](https://en.wikipedia.org/wiki/Amiga_Original_Chip_Set) for the Paula number 8364 (photo of the chip).

What a program reads back to tell the chips apart (Amiga Hardware Reference Manual, Appendix C, "Determining Chip Revisions"):

| Chip | Where | Value |
|---|---|---|
| Agnus 8371 (PAL) | VPOSR `$DFF004` bits 14-8 | `$00` |
| Agnus 8370 (NTSC) | same | `$10` |
| Agnus 8372 as PAL | same | `$20` |
| Agnus 8372 as NTSC | same | `$30` |
| Denise 8362 | DENISEID register | No such register: the read gives what was last on the chip bus |
| Denise 8373 | same | `$FC` in the low 8 bits |

## Memory

Full map: [Memory map](../../components/memory-map.md). In short, for the Amiga 500:

| Address | What |
|---|---|
| `$000000`-`$07FFFF` | 512 KB chip RAM (1 MB to `$0FFFFF` on the Plus, or on a revision 6 board set up for it) |
| `$200000`-`$9FFFFF` | Memory cards on the side connector |
| `$BFD000`, `$BFE001` | The two 8520s |
| `$C00000`-`$C7FFFF` | Trapdoor memory, when fitted as slow RAM |
| `$DC0000` | Battery clock, when fitted |
| `$DFF000` | Custom chip registers |
| `$E80000` | Autoconfig |
| `$FC0000`-`$FFFFFF` | Kickstart, 256 KB (`$F80000`-`$FFFFFF` for a 512 KB ROM) |

At reset the ROM also appears at `$000000`; see [Reset and overlay](../../components/reset-and-overlay.md).

### Trapdoor memory

Under a cover on the bottom is a header for one cartridge. Commodore's A501 holds 512 KB of memory and the battery clock.

- With Fat Agnus 8370 or 8371 the trapdoor memory is slow RAM at `$C00000`-`$C7FFFF`. The processor can use it; the chips cannot. It still shares the chip memory timing, so the processor waits for it whenever it would wait for chip RAM. Source: A500/A2000 Technical Reference Manual, section 1, "Internal RAM Expansion on the A500".
- On revision 6 and later, with the 8372A, solder jumpers can move the same memory to `$080000`-`$0FFFFF`, where it is the second half megabyte of chip RAM. Source: [Wikipedia, Amiga 500](https://en.wikipedia.org/wiki/Amiga_500), "Memory".
- On the Amiga 500 Plus the board has 1 MB of chip RAM and the trapdoor takes up to 1 MB more, as chip RAM (2 MB in all). The Plus has no way on the board to make it slow RAM. Source: [Amiga Hardware Database, A500](https://amiga.resource.cx/mod/a500.html); Wikipedia as above.
- When the system moves the Exec library base to `$C00000`, all chip RAM is left free for the chips, but nothing runs faster for it. Source: Technical Reference Manual, same section.

How much slow RAM the trapdoor can carry:

- **The manual.** The memory map in the Hardware Reference Manual, Appendix D, gives slow RAM `$C00000`-`$D7FFFF`, 1.5 MB, and marks `$D80000`-`$DBFFFF` reserved ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html)). The A501 itself is 512 KB.
- **WinUAE.** Sizes of 512 KB, 1 MB, 1.5 MB and 1.75 MB; the last one ends at `$DBFFFF` ([main.cpp, lines 546-554](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/main.cpp#L546-L554); [memory.cpp, lines 3247-3258](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3247-L3258)).
- **FS-UAE.** The same ([main.cpp, lines 562-570](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/main.cpp#L562-L570); [memory.cpp, lines 3242-3253](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3242-L3253)).
- **What the search found.** Trapdoor cards with "1.8 MB" (1.75 MB) of slow RAM were sold, for example the RocTec RM2MC. Anything above 512 KB needs an adapter in the Gary socket, because Gary selects trapdoor memory only for `$C00000`-`$C7FFFF` ([Big Book of Amiga Hardware, RM2MC](https://www.bigbookofamigahardware.com/bboah/product.aspx?id=1992); [A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt)).
- **Value used here.** Up to 1.75 MB, `$C00000`-`$DBFFFF`, with such a card and adapter; 512 KB with what Commodore sold. More on [Memory map](../../components/memory-map.md#the-largest-size-15-mb-or-175-mb).

!!! info "Not in the Commodore documents"
    Sizes that work: trapdoor slow RAM can be up to 1.75 MB (`$C00000`-`$DBFFFF`). With an 8372A, 512 KB of chip RAM and 512 KB of slow RAM and the jumpers left alone, the chips still reach the slow RAM through pointers `$080000`-`$0FFFFF`, while the processor sees it only at `$C00000`.

## Clocks

One crystal, 28.63636 MHz (NTSC) or 28.37516 MHz (PAL), goes into Fat Agnus. Fat Agnus divides it: by 4 for the 68000 clock, by 8 for the colour clock. The 68000 makes the E clock (processor clock / 10) for the two 8520s. Details and all the numbers: [Clocks and timing](../../components/clocks-and-timing.md).

The CIA-A event counter is ticked by the vertical sync of the video; CIA-B's by the horizontal sync. Source: A500/A2000 Technical Reference Manual, section 1, "Time of Day Clock".

## Interrupts

As on every model here: Paula collects all sources and gives the 68000 levels 1 to 6. CIA-A is on level 2, CIA-B on level 6. Cards on the side connector can use /INT2 and /INT6, and can reach the IPL lines. Full table: [Interrupts](../../components/interrupts.md).

## Ports

Pin lists for all of these are on [Power and connectors](../../components/power-and-connectors.md).

| Port | Kind | Notes |
|---|---|---|
| Serial | 25-pin D, pins | +12 V and -12 V on pins 9 and 10; sound out and in on pins 11 and 18; ring input on pin 22 |
| Parallel | 25-pin D, sockets | Reset out on pin 16 |
| Video | 23-pin D, pins | Pin 21 is -12 V on this model |
| Composite video | RCA jack | Black and white only |
| Sound | Two RCA jacks | Filter switched by the power light line |
| Controller ports | Two 9-pin D | Light pen on port 1 |
| External disk | 23-pin D, sockets | Up to three more drives |
| Expansion | 86-pin edge, left side, under a cover | The whole 68000 bus; Autoconfig cards |
| Trapdoor | Header on the bottom | Memory and clock cartridge |
| Power | Square 5-pin DIN | +5 V 4.3 A, +12 V 1.0 A, -12 V 0.1 A |

Inside: one 3.5 inch double density drive on the 34-pin header (drive 0), and the keyboard.

The 8520 pins on this board:

| Pin | Line | Meaning |
|---|---|---|
| CIA-A PA0 | OVL | 1 = ROM at address zero |
| CIA-A PA1 | LED* | 0 = power light bright and sound filter on |
| CIA-A PA2 | CHNG* | 0 = disk was removed |
| CIA-A PA3 | WPRO* | 0 = disk write-protected |
| CIA-A PA4 | TK0* | 0 = head on track 0 |
| CIA-A PA5 | RDY* | 0 = drive ready |
| CIA-A PA6 | FIR0* | 0 = fire button, port 0 |
| CIA-A PA7 | FIR1* | 0 = fire button, port 1 |
| CIA-A PB0-PB7 | Parallel data 0-7 | |
| CIA-A SP, CNT | KDAT, KCLK | Keyboard data and clock |
| CIA-A PC, FLAG | STROBE*, ACK* | Parallel handshake |
| CIA-A TOD | Vertical sync | |
| CIA-B PA0 | BUSY | Parallel |
| CIA-B PA1 | POUT | Parallel, paper out |
| CIA-B PA2 | SEL | Parallel select; also pulled low by the serial ring line |
| CIA-B PA3 | DSR* | Serial |
| CIA-B PA4 | CTS* | Serial |
| CIA-B PA5 | CD* | Serial |
| CIA-B PA6 | RTS* | Serial, output |
| CIA-B PA7 | DTR* | Serial, output |
| CIA-B PB0 | STEP* | Disk step pulse |
| CIA-B PB1 | DIR | Disk step direction |
| CIA-B PB2 | SIDE* | 0 = upper head |
| CIA-B PB3 | SEL0* | Select internal drive |
| CIA-B PB4-PB6 | SEL1*-SEL3* | Select outside drives 1 to 3 |
| CIA-B PB7 | MTR* | 0 = motor on, taken over by a drive when it is selected |
| CIA-B SP, CNT | BUSY, POUT | Wired to the same parallel pins |
| CIA-B FLAG | INDEX* | Disk index pulse |
| CIA-B TOD | Horizontal sync | |

Source: Amiga Hardware Reference Manual, Appendix F ([address maps](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html), [port signal assignments](https://amigadev.grimore.org/Hardware_Manual_guide/node014a.html)); A500/A2000 Technical Reference Manual, section 1, for the filter, the ring line and the vertical sync tick.

!!! info "Not in the Commodore documents"
    The internal drive of the Amiga 500 has no identity circuit: it gives no identity bits on RDY* when asked.

## Reset

The three keys Ctrl, left Amiga and right Amiga pull the reset line directly. Power-on and the 68000 RESET instruction work as on the other models. See [Reset and overlay](../../components/reset-and-overlay.md).

## What can be fitted

- A501 in the trapdoor: 512 KB and the battery clock.
- Cards on the side connector: memory up to 8 MB at `$200000`, hard disk controllers, and others, all placed by Autoconfig.
- A processor card in the 68000 socket.
- An IDE port like that of the Amiga 600, on a board of one's own. Kickstart 3.1.4 for the Amiga 500 and 600 has the driver for it. What the board must do is on the page [Hard disk: the IDE port](../../components/hard-disk-ide.md).
- The [A590](../../expansion/cards/a2091-a590.md) on the side connector: SCSI hard disk and up to 2 MB of memory.

Source: [Amiga Hardware Database, A500](https://amiga.resource.cx/mod/a500.html).

## Kickstart versions

Sold with 1.2, then 1.3; the Plus with 2.04. A Kickstart 1.x ROM is 256 KB; 2.04 and later are 512 KB. Source: A500/A2000 Technical Reference Manual, section 1; Amiga Hardware Reference Manual, chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0003.html)); [Wikipedia, Amiga 500](https://en.wikipedia.org/wiki/Amiga_500). Which later versions run is on the page [Kickstart versions](../../software/kickstart-versions.md): 1.0 to 3.1.4 were all started on an emulated PAL Amiga 500, each with its own Workbench disk.

## Sources

- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, [scan with text](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual): sections 1, 3.4, 6, 7.1 and 7.2.
- Amiga Hardware Reference Manual, third edition: [chapter 1](https://amigadev.grimore.org/Hardware_Manual_guide/node0002.html), [Appendix C](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html), [Appendix F](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html), [Appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html).
- [Amiga Hardware Database, A500](https://amiga.resource.cx/mod/a500.html).
- Wikipedia: [Amiga 500](https://en.wikipedia.org/wiki/Amiga_500), [MOS Technology Agnus](https://en.wikipedia.org/wiki/MOS_Technology_Agnus), [Amiga custom chips](https://en.wikipedia.org/wiki/Amiga_custom_chips), [Amiga Original Chip Set](https://en.wikipedia.org/wiki/Amiga_Original_Chip_Set).
