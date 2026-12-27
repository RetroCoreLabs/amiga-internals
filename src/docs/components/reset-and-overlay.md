# Reset and overlay

What happens at power-on and at each kind of reset on the Amiga 1000, 500 and 2000, and how the ROM is made to appear at address zero so the 68000 can start.

Addresses are on [Memory map](memory-map.md). Clocks are on [Clocks and timing](clocks-and-timing.md).

## Why the overlay is needed

After a reset the 68000 reads its first stack pointer from `$000000` and its start address from `$000004`. Chip RAM lives there and holds nothing useful at power-on. So the board has one line, OVL (overlay), that puts the ROM in place of the RAM at the low addresses until the ROM program turns it off.

Source: Amiga Hardware Reference Manual, chapter 7, "Reset and Early Startup Operation" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0171.html)).

## The overlay line

- OVL is port A bit 0 (pin PA0) of CIA-A, register `$BFE001`, bit 0. Source: Amiga Hardware Reference Manual, Appendix F, CIA-A address map ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html)).
- OVL high: the ROM answers at the low addresses. OVL low: chip RAM answers there. Source: the model A decoder listing, which selects the ROM at address zero only "if OVL = H" and the RAM "if OVL = L" (A500/A2000 Technical Reference Manual, section 7.3).
- A reset of the 8520 makes all port pins inputs. An input pin with nothing driving it reads high because of the pull-up inside the chip. So after any reset OVL is high without anything being written. Source: Amiga Hardware Reference Manual, Appendix F, "RES - reset input" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0153.html)).
- The system sets the direction register of port A, `$BFE201`, to `$03`: bits 0 (OVL) and 1 (LED) are outputs, bits 7-2 inputs. Source: Appendix F, CIA-A address map.
- To turn the overlay off the ROM program writes bit 0 of `$BFE001` as 0 and makes the pin an output.

The manual says about the RAM while OVL is high: on some models parts of the RAM still answer, on others none does, and a program must not count on any RAM. Source: chapter 7, "Reset and Early Startup Operation".

!!! info "Not in the Commodore documents"
    What the decoder does with OVL, on all three models:

    - The level that counts is the level of the pin, not the value in the port register. The pin level is: the register bit when the direction bit is 1 (output), and high when the direction bit is 0 (input). So writing the direction register can change the overlay too.
    - OVL high: the ROM is seen through all of `$000000`-`$1FFFFF`. It repeats every 512 KB, so a 256 KB ROM appears eight times and its first word is at `$000000`. Reads of that area give ROM. Writes to it do nothing; they do not reach the chip RAM underneath.
    - OVL low: chip RAM is seen there as described on the memory map page.
    - The switch acts at once, on the access after the write to the CIA.
    - On the Amiga 1000 the start ROM is what appears at address zero while it is switched in.
    - Only the processor's view changes. The custom chips keep reading and writing chip RAM while OVL is high.

    Source: [WinUAE, cia.cpp lines 1469 to 1481](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1469-L1481), [WinUAE, memory.cpp lines 2932 to 2944](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L2932-L2944).

The model A decoder listing differs in the size of the area: it selects the ROM for `$000000`-`$07FFFF` and `$180000`-`$1FFFFF` with OVL high (A500/A2000 Technical Reference Manual, section 7.3, preliminary listing). The value used here is the whole `$000000`-`$1FFFFF`.

Sources for the box: [WinUAE memory.cpp, lines 2881-2953](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L2881-L2953) (the routine that puts ROM or chip RAM at the low addresses) and [FS-UAE memory.cpp, lines 2878-2950](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L2878-L2950). Commodore's Gary specification agrees on the size: its ROM select covers `$000000`-`$1FFFFF` while the overlay input is high ([A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt), "Address Decoding").

### Where the ROM itself sits: `$FC0000` or `$F80000`

The start address in the ROM decides where the ROM program runs after the first jump, so it matters where the ROM answers.

- **The manual.** The memory map in the Hardware Reference Manual, Appendix D, gives a 256 KB ROM at `$FC0000`-`$FFFFFF` and marks `$F00000`-`$FBFFFF` reserved ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html)).
- **WinUAE.** The ROM answers in all of `$F80000`-`$FFFFFF`, and a 256 KB ROM is put there twice, at `$F80000` and at `$FC0000` ([memory.cpp, line 3307](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3307) and [lines 1783-1788](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1783-L1788)).
- **FS-UAE.** The same ([memory.cpp, line 3302](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3302) and [lines 1780-1785](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L1780-L1785)).
- **What the search found.** Commodore's Gary specification gives the ROM select for the top of memory as wider than 256 KB and calls the ROM a 2 megabit (256 KB) part, so the part shows twice ([A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt)); the model A decoder listing selects the ROM for `$F80000`-`$FFFFFF`. No memory dump of `$F80000` from a real Amiga 500 with a 256 KB ROM was found. The full list is in the ROM section of [Memory map](memory-map.md#fc0000-only-or-f80000-as-well).
- **Value used here.** `$F80000`-`$FFFFFF`, a 256 KB ROM seen twice. A 256 KB Kickstart still runs at `$FC0000`, because that is the address in its own start vector; the copy at `$F80000` is only there to be read.

## The kinds of reset

```mermaid
flowchart TD
    P["Power-on<br/>reset line low about 1 second"]
    K["Keyboard reset<br/>Ctrl + both Amiga keys"]
    I["68000 RESET instruction<br/>reset line low about 17 microseconds"]
    L["Reset line of the board<br/>RST"]
    C["68000 restarts<br/>reads $000000 and $000004"]
    D["CIAs, custom chips, drives,<br/>expansion cards go to reset state"]
    O["OVL reads high<br/>ROM at address zero"]

    P --> L
    K --> L
    I --> D
    L --> C
    L --> D
    D --> O

    style P fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style K fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style I fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style L fill:#E0F7FA,stroke:#00838F,color:#00838F
    style C fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style D fill:#FFF3E0,stroke:#E65100,color:#E65100
    style O fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
```

The reset line of the board is one wire shared by the 68000 reset pin, the reset pins of Agnus (pin RES* or RST*), Paula (RES*) and both 8520s (RES), the expansion connector (pin 53, RST) and, buffered, the outside connectors. The 68000 can both be reset by it and drive it. Source: Amiga Hardware Reference Manual, Appendix J pin lists ([Agnus](https://amigadev.grimore.org/Hardware_Manual_guide/node023b.html), [Paula](https://amigadev.grimore.org/Hardware_Manual_guide/node023d.html)), Appendix E, expansion connector ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00fe.html)); A500/A2000 Technical Reference Manual, section 3.4, "System Reset".

Where the buffered reset goes out of the machine:

| Connector | Pin | Name | Models |
|---|---|---|---|
| External disk | 10 | DRESB* | all |
| Parallel port | 16 | RESET* | 500, 2000 |
| Parallel port | 25 | RESET* | 1000 |
| Serial port | 25 | RESB* | 1000 |
| 86-pin expansion | 53 | RST (not buffered, both directions) | all |
| 100-pin slot | 53 and 94 | /RST (both directions) and /BUSRST (buffered, out only) | 2000 |

Source: Amiga Hardware Reference Manual, Appendix E ([serial](https://amigadev.grimore.org/Hardware_Manual_guide/node00f5.html), [parallel](https://amigadev.grimore.org/Hardware_Manual_guide/node00f6.html), [external disk](https://amigadev.grimore.org/Hardware_Manual_guide/node00fb.html)); A500/A2000 Technical Reference Manual, section 3.4.

How long the buffered reset stays low, measured at the disk connector (Amiga Hardware Reference Manual, Appendix H, DRESB- ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node01aa.html))):

| Cause | Time low |
|---|---|
| Power-on | about 1 second |
| 68000 RESET instruction | about 17 microseconds |
| Keyboard reset | as long as the keys are held |

### Power-on

1. The reset line is held low for about one second while the supply settles.
2. The chips take their reset state (next section). OVL reads high.
3. The line goes high. The 68000 reads the long word at `$000000` as its stack pointer and the long word at `$000004` as its start address. Both come from the ROM, because of the overlay. The ROM begins with an identity word, then `$4EF9` (a jump instruction) and the address to jump to; those last two words are the long word at `$000004`. Source: chapter 7, "Reset and Early Startup Operation".
4. The ROM program runs from its real address (`$FC0000` or `$F80000` and up), turns OVL off, and from then on chip RAM is at address zero.

!!! info "Not in the Commodore documents"
    Power-on differs from the other resets in these ways: the long-picture bit (LOF) starts at 0, memory contents are not defined, and the serial data registers of the 8520s are cleared (the other resets leave them).

    Source: [WinUAE, custom.cpp line 7012](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7012), [WinUAE, cia.cpp lines 2396 to 2412](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2396-L2412).

### Keyboard reset

Amiga 1000 and 2000: the keyboard is a separate unit with its own processor. When Ctrl and both Amiga keys are pressed the keyboard can first send a "reset warning" key code twice so the system can finish disk writes; this warning is on some 1000 and 2000 keyboards only. Then the keyboard pulls its clock line KCLK low and holds it low for at least 500 milliseconds, and for as long as the keys stay down. A circuit on the board sees KCLK low for that long and pulls the reset line low. Source: Amiga Hardware Reference Manual, Appendix G, "Reset Warning" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0178.html)) and "Hard Reset" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0179.html)).

The warning in steps:

1. The keyboard sends the reset warning code. The computer must answer it like any key code (pull KDAT low for at least 85 microseconds), or the keyboard goes straight to the hard reset.
2. The keyboard sends the code a second time. The computer must pull KDAT low within 250 milliseconds, or the keyboard goes straight to the hard reset.
3. The computer may now keep KDAT low for up to 10 seconds while it finishes its work.
4. When the computer lets KDAT go high, or after 10 seconds, the keyboard does the hard reset.

!!! info "Not in the Commodore documents"
    The reset warning key code is `$78`. It is sent by Amiga 1000 and Amiga 2000 keyboards and not by the Amiga 500 or 500 Plus.

    Source: [WinUAE, include/keyboard.h line 125](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/include/keyboard.h#L125), [WinUAE, cia.cpp lines 1025 to 1029](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1025-L1029), [WinUAE, cfgfile.cpp line 9923](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9923), [WinUAE, cfgfile.cpp lines 9989 to 9998](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9989-L9998).

Amiga 500: the three keys are wired to the reset circuit directly. No warning code is sent. Source: A500/A2000 Technical Reference Manual, section 1, "A500 Reset"; Appendix G, "Hard Reset" (valid for all keyboards except the Amiga 500).

A keyboard reset is a full reset of the board: the 68000 restarts from the ROM as at power-on, but memory keeps its contents.

After the reset the keyboard restarts itself and sends its power-up key stream again (`$FD`, any keys held, `$FE`). Source: Appendix G, "Hard Reset".

### The 68000 RESET instruction

The RESET instruction makes the 68000 pull the reset line low itself. The processor is not reset: it goes on with the next instruction, with all its registers kept. Everything else on the line is reset: "all memory and Autoconfig cards disappear, and the ROM image appears at location zero". Source: chapter 7, "Reset and Early Startup Operation".

This matters for the program that runs the instruction. If it sits in chip RAM at a low address, the memory under it turns into ROM in the middle of the program. The manual's own restart routine is placed so that the instruction after RESET is at the same place in the ROM copy. Source: same page, with its "ColdReboot" listing.

!!! info "Not in the Commodore documents"
    The RESET instruction does the same to the chips as a keyboard reset does: both 8520s, the custom chips, the disk drives and the expansion cards are reset, OVL goes high, and on the Amiga 1000 the start ROM is switched back in. It does not touch the 68000 registers or any memory contents.

    Source: [WinUAE, newcpu.cpp lines 8291 to 8300](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/newcpu.cpp#L8291-L8300), [WinUAE, newcpu.cpp lines 5580 to 5592](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/newcpu.cpp#L5580-L5592), [WinUAE, devices.cpp lines 263 to 291](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/devices.cpp#L263-L291).

## Reset state of the chips

8520, both chips (Amiga Hardware Reference Manual, Appendix F, "RES - reset input"):

| Part | State after reset |
|---|---|
| Port A and B direction registers | 0: every pin an input |
| Port A and B data registers | 0. A read of the pins gives all ones, from the pull-ups |
| Timer A and B latches | `$FFFF` |
| Control registers A and B | 0: timers stopped |
| All other registers | 0 |

What that means on the board: OVL high (ROM at zero); the power light line high, which is the "dim" state and the sound filter state for a high line (see [Amiga 500](../machines/a500/index.md)); all disk select, motor, step and side lines high (nothing selected, motor off); DTR and RTS high.

!!! info "Not in the Commodore documents"
    Further 8520 reset details: the timer counters are also `$FFFF`; the interrupt mask and the interrupt flags are 0; the event counter (time of day) and its alarm are 0; the serial data register keeps its value on a keyboard reset or RESET instruction and is cleared only at power-on.

    Source: [WinUAE, cia.cpp lines 2393 to 2412](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2393-L2412).

Custom chips:

!!! info "Not in the Commodore documents"
    After any reset these registers are 0: DMACON (all chip memory access off), INTENA (all interrupts off), INTREQ (no interrupt asked for), ADKCON, and the collision register CLXDAT. All sprites are switched off. The copper control bit is 0. The manual adds for BPLCON0 that the light pen, interlace and external sync bits are cleared at power-up ([BPLCON0](https://amigadev.grimore.org/Hardware_Manual_guide/node0022.html)). Not known: the reset value of every other register, the colour and pointer registers included; a test on a real machine that reads back what can be read after a reset would settle part of it.

    Source: [WinUAE, custom.cpp lines 7015 to 7024](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7015-L7024), [WinUAE, custom.cpp line 7095](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7095).

Disk drives: a drive must clear its motor latch and write-protect itself when DRESB* is low. Source: Appendix H.

Expansion cards: every card goes back to the unplaced state and has to be placed again through `$E80000`. Source: chapter 7, "Reset and Early Startup Operation".

Battery clock: not reset; it runs on its battery.

## Amiga 1000

The Amiga 1000 has a small start ROM and loads Kickstart from a disk into 256 KB of memory that is then write-protected. Each reset switches the start ROM back in; the start ROM then finds the Kickstart still in place and starts it without loading again. The details are on the [Amiga 1000 page](../machines/a1000/index.md) and in the ROM section of [Memory map](memory-map.md).

## Sources

- Amiga Hardware Reference Manual, third edition: [chapter 7, reset](https://amigadev.grimore.org/Hardware_Manual_guide/node0171.html), [Appendix F](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html), [Appendix G](https://amigadev.grimore.org/Hardware_Manual_guide/node0172.html), [Appendix H](https://amigadev.grimore.org/Hardware_Manual_guide/node01a8.html), [Appendix E](https://amigadev.grimore.org/Hardware_Manual_guide/node00f3.html), [Appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html).
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, [scan with text](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual): sections 1, 3.4 and 7.3.
