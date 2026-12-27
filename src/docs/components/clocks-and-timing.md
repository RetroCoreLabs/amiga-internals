# Clocks and timing

Every clock on the Amiga 1000, 500 and 2000 boards comes from one crystal. This page gives the crystal, each divider, what each clock feeds, and the length of a screen line and of a picture in those clocks.

## One crystal, everything from it

"The entire computer board is run synchronously" to the colour clock; all clocks are divided down from one master crystal oscillator. Source: A500/A2000 Technical Reference Manual, section 3.1 (hardware design guide, the part on clocks).

| | NTSC machine | PAL machine | Source |
|---|---|---|---|
| Crystal | 28.63636 MHz | 28.37516 MHz | [T1] |
| Processor clock (7M) = crystal / 4 | 7.15909 MHz | 7.09379 MHz | [T1][T2][H1] |
| Colour clock (C1, CCK) = crystal / 8 | 3,579,545 Hz | 3,546,895 Hz | [T1][T2][H2] |
| E clock = processor clock / 10 | 715,909 Hz | 709,379 Hz | [H3] |
| One colour clock lasts | 279.365 ns | 281.937 ns | [H4] |
| One processor clock lasts (half a colour clock) | 139.68 ns | 140.97 ns | worked out |
| One crystal period (one eighth of a colour clock) | 34.92 ns | 35.24 ns | worked out |
| One low resolution dot (half a colour clock) | 139.68 ns | 140.97 ns | [H5] |
| One high resolution dot (a quarter colour clock) | 69.84 ns | 70.48 ns | [H5] |

- [T1] A500/A2000 Technical Reference Manual, section 3.1: master crystal 28.63636 MHz; a PAL Amiga has a main clock of 28.37516 MHz, divided to 7M = 7.09379 MHz and C1 = 3.546895 MHz.
- [T2] Same manual, section 6, Table 6-1 (Fat Agnus pins): CCK is the 28 MHz clock divided by eight, 7MHZ is the 28 MHz clock divided by four.
- [H1] Amiga Hardware Reference Manual, chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html)): 68000 clock 7.15909 MHz NTSC, 7.09379 MHz PAL.
- [H2] Amiga Hardware Reference Manual, chapter 2, "Vertical Beam Position" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node004d.html)): one horizontal count takes one cycle of the system clock, NTSC 3,579,545 Hz, PAL 3,546,895 Hz, and the processor clock is twice that.
- [H3] Amiga Hardware Reference Manual, Appendix F, "Clock input" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node014d.html)).
- [H4] Amiga Hardware Reference Manual, chapter 5, "Sampling period", clock values table ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00de.html)).
- [H5] Amiga Hardware Reference Manual, BPLCON0 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0022.html)): high resolution means 70 ns dots; the horizontal counter counts in units of 280 ns, 1/160 of the screen width ([VHPOSR](https://amigadev.grimore.org/Hardware_Manual_guide/node0044.html)). Half and quarter of the colour clock are worked out from that.

```mermaid
flowchart TD
    X["Crystal<br/>28.63636 MHz NTSC / 28.37516 MHz PAL"]
    M["7M processor clock<br/>crystal / 4"]
    D["CDAC<br/>7M moved 90 degrees"]
    C["C1 colour clock (CCK)<br/>crystal / 8"]
    Q["C3 (CCKQ)<br/>C1 moved 90 degrees"]
    E["E clock<br/>7M / 10, made by the 68000"]
    CPU["68000"]
    CH["Agnus, Denise, Paula"]
    CIA["8520 CIA-A and CIA-B<br/>timers"]
    H["Line counter in Agnus<br/>one step per colour clock"]

    X --> M
    X --> C
    M --> D
    C --> Q
    M --> CPU
    CPU --> E
    E --> CIA
    C --> CH
    Q --> CH
    D --> CH
    C --> H

    style X fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style M fill:#E0F7FA,stroke:#00838F,color:#00838F
    style D fill:#E0F7FA,stroke:#00838F,color:#00838F
    style C fill:#E0F7FA,stroke:#00838F,color:#00838F
    style Q fill:#E0F7FA,stroke:#00838F,color:#00838F
    style E fill:#E0F7FA,stroke:#00838F,color:#00838F
    style CPU fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style CH fill:#FFF3E0,stroke:#E65100,color:#E65100
    style CIA fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style H fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
```

## The clock lines on the board

| Name | Also called | What it is | Where it goes |
|---|---|---|---|
| 28MHZ | | The crystal clock | Fat Agnus pin 34; 86-pin slot pin 9 on the Amiga 2000 only |
| XCLK | | A second master clock from outside (a genlock) | Video connector pin 1; Fat Agnus pin 35 |
| XCLKEN* | | Low: use XCLK in place of the crystal | Video connector pin 2; Fat Agnus pin 36 |
| C1 | CCK, /C1 on connectors | Colour clock | Agnus, Denise, Paula; video connector pin 15 (C1*); expansion pin 16 |
| C2 | | C1 moved 45 degrees later | Inside the board |
| C3 | CCKQ, /C3 on connectors | C1 moved 90 degrees later | Agnus, Paula; expansion pin 14 |
| C4 | | C1 moved 135 degrees later | Inside the board |
| 7M | 7MHZ | Processor clock. 7M = C1 exclusive-or C3 | 68000 clock pin; Denise pin 35; Fat Agnus pin 38 (output) |
| CDAC | DAC, CDAC* | 7M moved 90 degrees (about 70 ns) | Enhanced Denise pin 34; expansion pin 15 |
| E | | 68000 E clock | Both 8520s (their clock input); expansion pin 50 |

Sources: A500/A2000 Technical Reference Manual, section 3.1 (the C1 to C4, 7M and DAC table) and section 3.4 ("Clocks": /C1 is in step with the falling edge of the 7 MHz clock, /C3 with its rising edge, CDAC leads the 7 MHz clock by about 70 ns; the E clock is "six clocks high, four clocks low"); Amiga Hardware Reference Manual, Appendix J pin lists ([Fat Agnus](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html), [Denise](https://amigadev.grimore.org/Hardware_Manual_guide/node023c.html), [Paula](https://amigadev.grimore.org/Hardware_Manual_guide/node023d.html)) and Appendix E ([video](https://amigadev.grimore.org/Hardware_Manual_guide/node00f8.html), [expansion](https://amigadev.grimore.org/Hardware_Manual_guide/node00fe.html)).

Who makes the clocks:

- Amiga 500 and Amiga 2000 model B: Fat Agnus takes the 28 MHz clock in and puts out 7MHZ, CCK, CCKQ and CDAC*. With XCLKEN* low it uses XCLK. Source: A500/A2000 Technical Reference Manual, section 6, Table 6-1.
- Amiga 1000 and Amiga 2000 model A: the first Agnus (8361, 8367) has no crystal input. It gets CCK and CCKQ as inputs (pins 25 and 26), so the dividers are separate parts on the board. Source: Amiga Hardware Reference Manual, Appendix J, "Original Agnus Pin Assignment" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node023b.html)). Not known: which parts divide the crystal on those two boards; the Amiga 1000 schematic would show it.

With a genlock the clock comes from outside and can be up to about 2% off the normal value. Source: chapter 2, "Vertical Beam Position".

PAL colour: the PAL colour carrier is 4.43361875 MHz, which is five fourths of C1; a separate circuit makes it. Source: A500/A2000 Technical Reference Manual, section 3.1. It feeds only the colour video coder and no chip.

## Processor clock and chip memory

One colour clock is one chip memory access slot and equals two processor clocks. A 68000 bus cycle takes at least four processor clocks, so the 68000 needs a memory slot only every second colour clock; the chips use the others. Source: Amiga Hardware Reference Manual, chapter 6, "Blitter Operations and System DMA" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html)).

A bus cycle that starts in step with the chip memory cycle (address strobe falling while C1 and C3 are both low) runs as a normal cycle of four processor clocks. One that starts out of step (C1 and C3 both high) is held by a wait so that it lines up. Source: A500/A2000 Technical Reference Manual, section 3.4, "/DTACK".

!!! info "Not in the Commodore documents"
    A processor access to chip RAM, slow RAM or a custom chip register first lines up with a colour clock and then needs one slot that no chip is using. The least cost is 2 colour clocks (4 processor clocks). Every slot that is taken by a chip while the processor waits adds 1 colour clock (2 processor clocks). Accesses to ROM, to memory on expansion cards and to empty addresses do not wait for a slot.

    Source: [WinUAE, custom.cpp lines 12789 to 12806](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12789-L12806), [WinUAE, custom.cpp lines 12827 to 12899](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12827-L12899).

Which chip gets which slot on a line is on the page [Memory access slots](memory-access-slots.md).

## The E clock and the 8520s

The 68000 makes the E clock: one period is 10 processor clocks. The 8520s use it as their clock, so their timers count at 715,909 Hz (NTSC) or 709,379 Hz (PAL) when set to count the clock. Source: Appendix F, "Clock input" and the CIA address maps ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html)).

The CIA area answers the 68000 with VPA, which asks for the slow 6800-type bus cycle that is tied to E (model A decoder listing, A500/A2000 Technical Reference Manual, section 7.3). The 68000 then waits for the right point of the E period before it finishes the access.

!!! info "Not in the Commodore documents"
    Cost of one access to an 8520, in processor clocks. Number the 10 processor clocks of an E period 0 to 9. An access that begins at step s first waits until step 2 comes round: 0 clocks when s is 2, (2 - s) clocks when s is below 2, (12 - s) clocks when s is above 2. From step 2 the access takes 10 more clocks: 4 until the chip is read or written, then 6 to the end. So an access costs between 10 and 19 processor clocks.

    Source: [WinUAE, cia.cpp lines 108 to 110](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L108-L110), [WinUAE, cia.cpp lines 776 to 792](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L776-L792), [WinUAE, cia.cpp lines 2542 to 2565](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2542-L2565).

## Line and picture

### One line

- The line counter in Agnus goes up by one each colour clock. It counts from `$00` to `$E2`: 227 colour clocks. Source: Amiga Hardware Reference Manual, chapter 2, "Horizontal Beam Position" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node004c.html)).
- PAL: every line is 227 colour clocks.
- NTSC: every second line is a long line of 228 colour clocks (`$00` to `$E3`), the others are 227. Seen over two lines that is 227.5 per line. Same source.
- Agnus marks a long line by putting the strobe STRLONG (`$03E`) on the register address bus in the second memory refresh slot of that line. Source: Amiga Hardware Reference Manual, Appendix A, strobe addresses ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0042.html)).
- Of the 227.5 slots, 226 can be given to the chips and the processor. Fixed slots per line: 4 for memory refresh, 3 for disk, 4 for sound, 16 for sprites, up to 80 for bitplanes. Source: chapter 6, "Blitter Operations and System DMA".
- Horizontal blanking is from count `$0F` to `$35`. Source: chapter 2, "Horizontal Beam Position".

Line rate, worked out from the figures above: NTSC 3,579,545 / 227.5 = 15,734.26 lines a second; PAL 3,546,895 / 227 = 15,625.09 lines a second.

### One picture

| | NTSC | PAL | Source |
|---|---|---|---|
| Lines in a short picture | 262 | 312 | [H2] |
| Lines in a long picture | 263 | 313 | [H2] |
| With interlace | short and long take turns: 525 lines in two pictures | 625 lines in two pictures | [H2] |
| Vertical blanking, least | lines 0 to 20 | lines 0 to 25 | [H6] |
| First line that can show picture | 21 | 26 | [H6] |

- [H6] Amiga Hardware Reference Manual, chapter 7, "Vertical Blanking Interrupt" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0169.html)).

The line number has 9 bits on the first chip set: V7-V0 in the high byte of VHPOSR (`$DFF006`) and V8 in bit 0 of VPOSR (`$DFF004`). The low byte of VHPOSR is the horizontal count, bits H8-H1, in colour clocks. Bit 15 of VPOSR is LOF, 1 while a long picture is being drawn. VPOSW (`$DFF02A`) and VHPOSW (`$DFF02C`) write the same counters. Source: chapter 7, "Using the Beam Position Counter" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node015f.html)).

On NTSC the long and short lines and the long and short pictures together repeat every four pictures: short picture ending on a short line, long picture ending on a long line, short picture ending on a long line, long picture ending on a short line. Source: [H2].

Picture rate, worked out: NTSC with interlace 15,734.26 / 262.5 = 59.94 a second; NTSC without interlace (262 lines every time) 60.05; PAL with interlace 15,625.09 / 312.5 = 50.00; PAL without interlace (312 lines every time) 50.08.

!!! info "Not in the Commodore documents"
    Where the counters step:

    - The line number goes up when the horizontal count is 1, not when it wraps to 0. So during count 0 of a new line the line number still shows the old line.
    - The line number goes back to 0 when it reaches the picture length: 312 (PAL) or 262 (NTSC), plus 1 while LOF is 1.
    - LOF changes only at the end of a picture and only while the interlace bit (BPLCON0 bit 2) is set; then it flips each picture. With interlace off LOF keeps its value. It is 0 after power-on, so a machine that never turns interlace on draws short pictures only. A program can set LOF by writing VPOSW.
    - At the end of each picture the copper starts again from the address in COP1LC.
    - A long line (NTSC) has one more colour clock at its end, count `$E3`.

    Source: [WinUAE, custom.cpp lines 12606 to 12611](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12606-L12611), [WinUAE, custom.cpp lines 11396 to 11401](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L11396-L11401), [WinUAE, custom.cpp lines 11437 to 11448](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L11437-L11448).

!!! info "Not in the Commodore documents"
    The first of the four refresh slots of every line carries a strobe address on the register bus that tells Denise and Paula what kind of line it is: STRHOR (`$03C`) on a normal line, and STRVBL (`$03A`) or STREQU (`$038`) on lines inside vertical blanking. With the first Fat Agnus line 0 gets STRVBL and line 1 STREQU; with the Amiga 1000 Agnus line 0 gets STRHOR and line 1 STREQU; with the enhanced Agnus lines 0 and 1 both get STREQU. Paula raises the vertical blank interrupt when a line with another strobe follows a line with STRHOR, which is the first line of the new picture.

    Source: [WinUAE, custom.cpp lines 1274 to 1301](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1274-L1301), [WinUAE, custom.cpp lines 12643 to 12644](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12643-L12644).

## What counts what

| Counter | Counts | Rate |
|---|---|---|
| Horizontal counter (Agnus) | Colour clocks | 3.58 or 3.55 MHz |
| Line counter (Agnus) | Lines | 15.73 or 15.63 kHz |
| 8520 timers A and B, both chips, in clock mode | E clock | 715,909 or 709,379 Hz |
| CIA-B event counter (`$BFD800`, `$BFD900`, `$BFDA00`) | Horizontal sync pulses, one per line | 15.73 or 15.63 kHz |
| CIA-A event counter (`$BFE801`, `$BFE901`, `$BFEA01`) | 50 or 60 Hz ticks, see below | 50 or 60 Hz |
| Sound period counters (Paula) | Colour clocks | sample rate = colour clock / period |
| Serial port bit timer (Paula) | Colour clocks | bit rate = colour clock / (SERPER + 1) |
| Pot counters (Paula) | Lines, starting after line 7 (NTSC) or 8 (PAL) | once a line |

Sources: Appendix F, CIA address maps ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html)); chapter 5 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00de.html)); chapter 8, "Setting the Baud Rate" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node01a1.html)); Appendix E, "Proportional Controllers" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node010d.html)).

The tick of the CIA-A event counter differs by model:

| Model | Tick | Source |
|---|---|---|
| Amiga 1000 | Mains frequency, 50 or 60 Hz, from the power supply | A500/A2000 Technical Reference Manual, section 1, "Time of Day Clock" (the 500 is said to differ from it) |
| Amiga 500, 500 Plus | Vertical sync of the video, once a picture | Same section |
| Amiga 2000 model B | Jumper: mains tick (TICK) as sold, or vertical sync | Same manual, section 7.4 |
| Amiga 2000 model A | Mains tick | see box |

On the Amiga 500 the counter is therefore a little off real time ("several minutes a day"), and with a genlock that gives 30 Hz it runs at half speed. Same section.

!!! info "Not in the Commodore documents"
    Amiga 1000 and Amiga 2000, both models: the CIA-A event counter gets one tick per mains period, 50 a second on a PAL machine and 60 on an NTSC machine, not tied to the picture. Amiga 500 and 500 Plus: the tick comes once a picture, at the moment the vertical sync pulse ends. The CIA-B event counter gets its tick once a line on every model.

    Source: [WinUAE, cia.cpp lines 933 to 943](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L933-L943), [WinUAE, cfgfile.cpp lines 10013 to 10043](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10013-L10043), [WinUAE, custom.cpp lines 10244 to 10274](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10244-L10274).

!!! info "Not in the Commodore documents"
    The 8520s in these three models have a fault in the event counter. When the counter steps to a value whose low 12 bits are all 0, for example from `$002FFF` to `$003000`, it passes for a moment through a value in which the carry has not arrived yet. An alarm set to the new value minus `$1000` (here `$002000`) is therefore raised as well, at that step.

    Source: [WinUAE, cia.cpp lines 832 to 849](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L832-L849).

## Sources

- Amiga Hardware Reference Manual, third edition: [chapter 1](https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html), [chapter 2, beam positions](https://amigadev.grimore.org/Hardware_Manual_guide/node004c.html), [chapter 5](https://amigadev.grimore.org/Hardware_Manual_guide/node00de.html), [chapter 6](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html), [chapter 7](https://amigadev.grimore.org/Hardware_Manual_guide/node015f.html), [Appendix F](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html), [Appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html).
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, [scan with text](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual): sections 1, 3.3, 3.4, 6, 7.3 and 7.4.
