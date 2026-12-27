# Interrupts

Every interrupt source on the Amiga 1000, 500 and 2000, the bit it has in the two interrupt registers of Paula, the 68000 level it gives, and how the two 8520 chips and the expansion connectors come in.

## The path of an interrupt

```mermaid
flowchart LR
    S1["Paula's own sources<br/>serial, disk, sound"]
    S2["Agnus<br/>blitter, copper, vertical blank"]
    A["CIA-A IRQ"]
    B["CIA-B IRQ"]
    X2["Expansion INT2*"]
    X6["Expansion INT6*"]
    L2["INT2* line"]
    L6["INT6* line"]
    R["Paula<br/>INTREQ AND INTENA,<br/>master bit, highest level wins"]
    P["IPL0*-IPL2*<br/>to the 68000"]

    S1 --> R
    S2 --> R
    A --> L2
    X2 --> L2
    B --> L6
    X6 --> L6
    L2 --> R
    L6 --> R
    R --> P

    style S1 fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style S2 fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style A fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style B fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style X2 fill:#E0F2F1,stroke:#00695C,color:#00695C
    style X6 fill:#E0F2F1,stroke:#00695C,color:#00695C
    style L2 fill:#E0F7FA,stroke:#00838F,color:#00838F
    style L6 fill:#E0F7FA,stroke:#00838F,color:#00838F
    style R fill:#FFF3E0,stroke:#E65100,color:#E65100
    style P fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
```

All hardware interrupts are collected by Paula and turned into six of the seven levels of the 68000. Paula drives the three priority lines IPL0*, IPL1*, IPL2* (pins 13-15). It has three interrupt inputs: INT2* (pin 16), INT3* (pin 17) and INT6* (pin 18). Source: Amiga Hardware Reference Manual, chapter 7, "Interrupts" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0160.html)); Appendix J, Paula pins ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node023d.html)).

Level 7, the one that cannot be masked, is not made anywhere on the board. The three IPL lines are on the 86-pin expansion connector (pins 40, 42, 44), and a device there can pull them to make a level 7. Source: chapter 7, "Nonmaskable Interrupt" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0161.html)).

## The registers

| Register | Address | Access | What it is |
|---|---|---|---|
| INTENAR | `$DFF01C` | read | Enable bits |
| INTREQR | `$DFF01E` | read | Request bits |
| INTENA | `$DFF09A` | write | Set or clear enable bits |
| INTREQ | `$DFF09C` | write | Set or clear request bits |

All four are in Paula. Source: Amiga Hardware Reference Manual, Appendix A, [INTENA](https://amigadev.grimore.org/Hardware_Manual_guide/node0036.html) and [INTREQ](https://amigadev.grimore.org/Hardware_Manual_guide/node0037.html).

Writing: bit 15 of the written word says what to do with the other bits. With bit 15 = 1, every bit 14-0 written as 1 is set. With bit 15 = 0, every bit 14-0 written as 1 is cleared. Bits written as 0 are left alone. Reading: bit 15 has no meaning. Source: chapter 7, "Set and Clear" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0166.html)).

A request bit is set by its source and stays set. Taking the interrupt does not clear it; the program must clear it by writing INTREQ. A program can also set a request bit itself by writing INTREQ, which makes an interrupt as if the source had asked. Source: Appendix A, INTREQ.

## Every source

The same bit number is used in INTENA and INTREQ.

| Bit | Name | Level | Source | Raised when |
|---|---|---|---|---|
| 15 | SET/CLR | | | Not a source. Write control bit |
| 14 | INTEN | (6) | | Master enable, in INTENA only. 0 turns every interrupt off. Makes no request |
| 13 | EXTER | 6 | INT6* line: CIA-B, expansion | The INT6* line is low |
| 12 | DSKSYN | 5 | Paula, disk | The disk data matches the word in DSKSYNC |
| 11 | RBF | 5 | Paula, serial port | The receive buffer holds a new word |
| 10 | AUD3 | 4 | Paula, sound channel 3 | Block of sound data finished |
| 9 | AUD2 | 4 | Paula, sound channel 2 | Same |
| 8 | AUD1 | 4 | Paula, sound channel 1 | Same |
| 7 | AUD0 | 4 | Paula, sound channel 0 | Same |
| 6 | BLIT | 3 | Agnus, blitter | The blitter has finished |
| 5 | VERTB | 3 | Agnus, beam | Start of vertical blanking, line 0 |
| 4 | COPER | 3 | Agnus, copper | The copper wrote this bit |
| 3 | PORTS | 2 | INT2* line: CIA-A, expansion | The INT2* line is low |
| 2 | SOFT | 1 | Program | Only when a program sets it |
| 1 | DSKBLK | 1 | Paula, disk | The disk transfer of DSKLEN words is done |
| 0 | TBE | 1 | Paula, serial port | The transmit buffer is empty |

Source: Appendix A, INTENA ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0036.html)); chapter 7, the pages under "Setting and Clearing Bits" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0165.html)).

Notes on single sources, from the same chapter:

- AUDx: with the channel fed by Agnus from memory, the bit is raised when the last word of the sound block has been taken; with the channel fed by the program, when the data register can take a new word.
- COPER: the copper can write any value to INTREQ, as it can to most registers. Bit 4 is the one kept for it by agreement, so that the interrupt routine can tell it was the copper.
- VERTB: at line 0. Vertical blanking lasts at least to line 20 (NTSC) or 25 (PAL).
- DSKSYN and DSKBLK: see [Paula](../chips/paula/index.md) for when each is raised, and [Floppy drive](floppy-drive.md) for how a track is read and written.
- PORTS: one line for several sources. CIA-A (keyboard, timers, parallel port), a [SCSI controller card](hard-disk-scsi.md) and the [IDE port](hard-disk-ide.md) all pull INT2* low. The bit in INTREQ comes back as long as any of them still does, so each source must be cleared in its own chip first.

How the level 3 sources reach Paula: Agnus has one output named INT3* ("blitter ready interrupt" on the Fat Agnus pin list, pin 17; pin 12 on the first Agnus) that goes to Paula's INT3* input. The copper sets its bit by a normal register write to INTREQ on the chip bus. Source: Appendix J ([Fat Agnus](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html), [first Agnus](https://amigadev.grimore.org/Hardware_Manual_guide/node023b.html)).

!!! info "Not in the Commodore documents"
    Paula works out the vertical blank interrupt by itself from the strobe addresses Agnus puts on the register bus in the first refresh slot of each line. It raises VERTB when a line that carries a strobe other than STRHOR follows a line that carried STRHOR. With a Fat Agnus that is line 0 of the picture. With the Amiga 1000 Agnus, line 0 still carries STRHOR and the change comes on line 1, so VERTB is raised one line later.

    Source: [WinUAE, custom.cpp lines 1274 to 1301](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1274-L1301), [WinUAE, custom.cpp lines 12643 to 12644](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12643-L12644).

!!! info "Not in the Commodore documents"
    Timing of the request bits: a request made by a chip shows in INTREQR one colour clock after the event. A write to INTREQ or INTENA changes the IPL lines half a colour clock later, and the 68000 needs one more processor clock to see the change; so a write acts on the processor one colour clock after the write.

    Source: [WinUAE, custom.cpp lines 3363 to 3373](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3363-L3373), [WinUAE, custom.cpp lines 3380 to 3433](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3380-L3433).

## From bits to the level

Hardware order, highest first. Inside one level the system's interrupt routine picks the order shown (it is the order of the operating system, not of the hardware).

| Level | Bits, in the system's order |
|---|---|
| 6 | EXTER (13), then the master bit pseudo-entry |
| 5 | RBF (11), DSKSYN (12) |
| 4 | AUD2 (9), AUD0 (7), AUD3 (10), AUD1 (8) |
| 3 | COPER (4), VERTB (5), BLIT (6) |
| 2 | PORTS (3) |
| 1 | TBE (0), DSKBLK (1), SOFT (2) |

Source: chapter 7, Figure 7-4 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node016f.html)).

!!! info "Not in the Commodore documents"
    The rule Paula uses for the IPL lines:

    1. Take INTREQ AND INTENA, bits 14-0.
    2. If INTENA bit 14 is 0, or the result is 0, the level is 0 (no interrupt).
    3. Otherwise the level is the highest one that has a bit set in the result: bits 13 or 14 give 6; bits 11 or 12 give 5; bits 7 to 10 give 4; bits 4 to 6 give 3; bit 3 gives 2; bits 0 to 2 give 1.

    Bit 14 of INTREQ can be set by a program. With the master bit on, it asks for a level 6 interrupt like bit 13 does.

    Source: [WinUAE, custom.cpp lines 3263 to 3291](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3263-L3291).

Not known from the documents opened so far: how the board answers the interrupt acknowledge cycle of the 68000 (which line tells it to use the built-in vector of the level). The Motorola 68000 user's manual and the Amiga 500 schematic would settle it.

## The two 8520 chips

Each 8520 has one interrupt output, IRQ, an open-drain pin that pulls a shared line low. CIA-A's IRQ is on the INT2* line and so sets PORTS (bit 3, level 2). CIA-B's IRQ is on the INT6* line and so sets EXTER (bit 13, level 6). Source: Amiga Hardware Reference Manual, Appendix F ([address maps](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html), [IRQ pin](https://amigadev.grimore.org/Hardware_Manual_guide/node0152.html)).

Inside each 8520 there are five sources, with one register: the interrupt control register, number `$D` (`$BFED01` for CIA-A, `$BFDD00` for CIA-B).

| Bit | Name | Source inside the 8520 | On CIA-A that is | On CIA-B that is |
|---|---|---|---|---|
| 0 | TA | Timer A counted past 0 | Timer A | Timer A |
| 1 | TB | Timer B counted past 0 | Timer B | Timer B |
| 2 | ALRM | Event counter equals the alarm value | The 50/60 Hz counter | The line counter |
| 3 | SP | Serial register full (8 bits in) or empty (8 bits out) | A key code has arrived from the keyboard | Not used by the system; the pins go to the parallel port (BUSY, POUT) |
| 4 | FLG | Falling edge on the FLAG pin | ACK* of the parallel port | INDEX* of the disk drive, once per turn |
| 5, 6 | | Always 0 on read | | |
| 7 | IR on read, S/C on write | | | |

Reading register `$D` gives the flags of everything that has happened since the last read, with bit 7 (IR) set when at least one flagged source was enabled in the mask. The read clears all the flags and lets the IRQ line go high again.

Writing register `$D` changes the mask, not the flags. With bit 7 = 1 the bits 4-0 written as 1 are set in the mask; with bit 7 = 0 they are cleared. Bits written as 0 stay as they were.

A source sets its flag whether its mask bit is set or not. It pulls IRQ low only when its mask bit is 1.

Source: Appendix F, "Interrupt Control Register" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0142.html)), its two bit maps ([read](https://amigadev.grimore.org/Hardware_Manual_guide/node0143.html), [write](https://amigadev.grimore.org/Hardware_Manual_guide/node0144.html)), "Handshaking" for FLAG ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0132.html)), and "Port Signal Assignments" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node014a.html)).

So the full path of, for example, a key press is: keyboard sends 8 bits into CIA-A's serial register, SP flag set, mask bit 3 is on, IRQ low, INT2* low, INTREQ bit 3 set, INTENA bit 3 and bit 14 on, level 2 to the 68000. The interrupt routine reads `$BFED01` (which clears the 8520 side) and then clears bit 3 of INTREQ.

!!! info "Not in the Commodore documents"
    The INT2* and INT6* inputs act by level, not by edge. While a line is low Paula sets the request bit again. A program that clears PORTS or EXTER in INTREQ without first reading the 8520's register `$D` (or silencing the expansion card) finds the bit set again at once.

    Source: [WinUAE, cia.cpp lines 321 to 333](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L321-L333).

## Expansion connectors

| Line | Amiga 500 and 1000, 86-pin edge | Amiga 2000, 100-pin slots | Gives |
|---|---|---|---|
| /INT2 | pin 19 | pin 19 | PORTS, level 2 |
| /INT6 | pin 22 | pin 22 | EXTER, level 6 |
| /IPL0, /IPL1, /IPL2 | pins 40, 42, 44 | 86-pin processor slot only | The coded level itself |
| /EINT7, /EINT5, /EINT4 | | pins 40, 42, 44 | Levels 7, 5, 4 |
| /EINT1 | | pin 96 | Level 1 |

/INT2 and /INT6 are open lines that any number of cards may pull low; they are the same lines the two 8520s pull. The Amiga 2000 does not run the IPL lines to its 100-pin slots; it has four extra request lines there in their place, and the manual says the system software of the time does not handle them. The serial port of the Amiga 1000 also carries INT2* on pin 18.

Source: Amiga Hardware Reference Manual, chapter 7, "User Interface to the Interrupt System" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0163.html)), Appendix E ([expansion](https://amigadev.grimore.org/Hardware_Manual_guide/node00fe.html), [serial](https://amigadev.grimore.org/Hardware_Manual_guide/node00f5.html)); A500/A2000 Technical Reference Manual, section 3.4, "System Interrupts", and section 1, "A2000 Expansion Bus IPL Lines".

Not known: how /EINT1, /EINT4, /EINT5 and /EINT7 are joined with Paula's IPL outputs on the Amiga 2000 board. The Amiga 2000 model B schematic (the sheet with the interrupt coder) would settle it.

## After a reset

INTENA and INTREQ are 0 and both 8520 masks are 0, so no interrupt can happen until the program turns sources on. See [Reset and overlay](reset-and-overlay.md).

## Sources

- Amiga Hardware Reference Manual, third edition: [chapter 7, interrupts](https://amigadev.grimore.org/Hardware_Manual_guide/node0160.html), [Appendix A](https://amigadev.grimore.org/Hardware_Manual_guide/node0011.html), [Appendix E](https://amigadev.grimore.org/Hardware_Manual_guide/node00f3.html), [Appendix F](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html), [Appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html).
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, [scan with text](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual): sections 1 and 3.4.
