# PAL and NTSC

An Amiga is built for one of two television standards: NTSC (North America, Japan) or PAL (most of Europe). The two differ in the crystal on the board, in the number of lines in a picture, and in the original chip set also in the Agnus chip. This page lists every number that differs.

Short names used for sources:

- **HRM** = Amiga Hardware Reference Manual, third edition, as web pages.
- **TRM** = Commodore Amiga A500/A2000 Technical Reference Manual.
- **AA spec** = Commodore's specification for the Advanced Amiga (AA) chip set, retyped text.

Links are under [Sources](#sources).

## Clocks

Everything on the board runs from one crystal. Fat Agnus takes the crystal clock on its 28MHZ pin and puts out the clocks 7MHZ, CCK, CCKQ and CDAC* (TRM section 6, table 6-1). The pin list in [HRM appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html) calls 7MHZ the 28 MHz clock divided by four. The divider 8 for the colour clock is worked out from the printed frequencies (28.63636 / 8 = 3.579545). The thin Agnus of the A1000 and the A2000 model A does not divide anything: it is given the colour clock on its CCK and CCKQ pins ([HRM appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023b.html)).

| Clock | Divider | NTSC | PAL | Source |
|-------|---------|------|-----|--------|
| Crystal (master clock) | 1 | 28.63636 MHz | 28.37516 MHz | TRM, clock description at figure 3.2 |
| Processor clock (7M) | crystal / 4 | 7.15909 MHz | 7.09379 MHz | TRM; [HRM chapter 1](https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html) |
| Colour clock (C1, CCK) | crystal / 8 | 3,579,545 Hz | 3,546,895 Hz | TRM; [HRM chapter 2, Vertical Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004d.html) |
| One colour clock period | | 279.365 ns | 281.937 ns | [HRM chapter 5, Limitations on Selection of Sampling Period](https://amigadev.grimore.org/Hardware_Manual_guide/node00de.html) |
| Colour carrier of the video signal | | 3.579545 MHz, the colour clock itself | 4.43361875 MHz, made by a separate circuit as five fourths of the colour clock | TRM, clock description at figure 3.2 |

The other clocks made from these (TRM, clock description at figure 3.2): C2, C3 and C4 are the colour clock moved by 45, 90 and 135 degrees; the processor clock is C1 exclusive-or C3; CDAC is the processor clock moved by 90 degrees. The Fat Agnus pin CCKQ is CCK moved by 90 degrees.

When the machine is locked to outside video (a genlock), the clock comes from outside and can be off by about 2% (HRM chapter 2, Vertical Beam Position).

Anything timed by counting colour clocks or processor clocks runs about 0.9% slower on a PAL machine (3,546,895 / 3,579,545 = 0.9909).

## Lines and pictures

| | NTSC | PAL | Source |
|--|------|-----|--------|
| Colour clocks on a line, as the copper sees them | 227 and 228 by turns (counts $00-$E2 and $00-$E3) | 227 on every line ($00-$E2) | [HRM chapter 2, Horizontal Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004c.html) |
| Colour clocks on a line, as the display sees them | 227.5 | 227.5 | same |
| Lines in a short picture | 262 | 312 | HRM chapter 2, Vertical Beam Position |
| Lines in a long picture | 263 | 313 | same |
| Lines in the two pictures of an interlaced display | 525 | 625 | [HRM chapter 2, Using the Copper In Interlaced Mode](https://amigadev.grimore.org/Hardware_Manual_guide/node005c.html) |
| Pictures a second, about | 60 | 50 | [HRM chapter 3, How Amiga's Video Display is Produced](https://amigadev.grimore.org/Hardware_Manual_guide/node0063.html); HRM chapter 5 |
| Lines of vertical blank at the least | 20 (lines 0 to 20) | 25 (lines 0 to 25) | [HRM chapter 7, Vertical Blanking Interrupt](https://amigadev.grimore.org/Hardware_Manual_guide/node0169.html) |
| "Vertical blank stop" in the display size table | $15 (21) | $1D (29) | [HRM chapter 3, Maximum Display Window Size](https://amigadev.grimore.org/Hardware_Manual_guide/node0085.html), table 3-13 |
| Lines normally shown, without and with interlace | 200, 400 | 256, 512 | [HRM chapter 3, Selecting Horizontal and Vertical Resolution](https://amigadev.grimore.org/Hardware_Manual_guide/node0069.html), table 3-6 |
| Most lines that can be shown, without and with interlace | 241, 483 | 283, 567 | HRM chapter 3, table 3-13 |
| Long lines | yes, every other line | no | HRM chapter 2 |

Agnus tells Denise about each long line with the STRLONG strobe ([HRM appendix A, STREQU](https://amigadev.grimore.org/Hardware_Manual_guide/node0042.html)).

Rates worked out from the numbers above (not printed in the manuals):

| | NTSC | PAL |
|--|------|-----|
| Lines a second | 3,579,545 / 227.5 = 15,734.26 | 3,546,895 / 227 = 15,625.09 |
| Pictures a second, no interlace | 15,734.26 / 262 = 60.05 | 15,625.09 / 312 = 50.08 |
| Pictures a second, interlace | 15,734.26 / 262.5 = 59.94 | 15,625.09 / 312.5 = 50.00 |

!!! info "Not in the Commodore documents"
    - The counters inside Agnus, PAL: 227 colour clocks on every line, 312 lines in a short picture, 313 in a long one. NTSC: 227 and 228 colour clocks by turns, 262 lines in a short picture, 263 in a long one.
    - The vertical blank inside the chip ends on line 25 (PAL) or line 20 (NTSC); the first line that can carry bitplane or sprite fetches is 26 (PAL) or 21 (NTSC). These, not the $15 and $1D of table 3-13, are the values to build.
    - The last line with an equalising strobe and the lines of vertical sync also differ between the two standards by one or two lines; see [Beam counters and memory access](../chips/agnus/beam-and-dma.md#strobes).

    Source: [WinUAE, include/custom.h lines 117 to 133](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/include/custom.h#L117-L133), [WinUAE, custom.cpp lines 11482 to 11487](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L11482-L11487), [WinUAE, custom.cpp lines 10535 to 10538](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10535-L10538), [WinUAE, custom.cpp lines 10559 to 10562](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10559-L10562).

## Display values that differ

The horizontal values are the same in both standards. Only the bottom edge of the display window moves ([HRM chapter 3, Setting Display Window Stopping Position](https://amigadev.grimore.org/Hardware_Manual_guide/node0071.html), table 3-9; [Maximum Display Window Size](https://amigadev.grimore.org/Hardware_Manual_guide/node0085.html)):

| Register | NTSC | PAL |
|----------|------|-----|
| DIWSTRT ($08E), normal | $2C81 | $2C81 |
| DIWSTOP ($090), normal | $F4C1 (line 244) | $2CC1 (line 300, written as $2C) |
| DDFSTRT ($092), normal, low and high resolution | $38, $3C | $38, $3C |
| DDFSTOP ($094), normal, low and high resolution | $D0, $D4 | $D0, $D4 |

244 - 44 = 200 lines and 300 - 44 = 256 lines.

For the copper: a list that must reach the lines past 255 has 6 or 7 such lines in NTSC (256 to 261 or 262) and 56 or 57 in PAL (256 to 311 or 312) ([HRM chapter 2, Vertical Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004d.html)). See [Copper](../chips/agnus/copper.md).

## Other numbers that follow the clock

| What | NTSC | PAL | Source |
|------|------|-----|--------|
| Sound: samples a second = clock constant / period | constant 3,579,545 | constant 3,546,895 | HRM chapter 5, Limitations on Selection of Sampling Period |
| Sound: smallest period that still works with automatic fetching | 124 | 123 | same |
| Blitter: time for a job in microseconds = clocks per word x height x width in words / | 7.16 | 7.09 | [HRM chapter 6, Blitter Speed](https://amigadev.grimore.org/Hardware_Manual_guide/node012a.html) |
| Processor clock | 7.15909 MHz | 7.09379 MHz | HRM chapter 1 |

The two 8520 chips, the serial port and the disk also take their timing from these clocks; their pages give the numbers.

## Chips that differ

| Chip set | NTSC | PAL | How the standard is picked |
|----------|------|-----|----------------------------|
| Original, thin Agnus | 8361 | 8367 | By the chip fitted. The crystal must match. |
| Original, Fat Agnus | 8370 | 8371 | By the chip fitted. The crystal must match. |
| Enhanced, 8372A and its later versions | same chip | same chip | Pin 41 (NTSC/PAL) of the chip, set by a jumper on the board. Chips from the US factory are set for NTSC; a PAL board may need its jumpers changed. Software can then switch with BEAMCON0 bit 5. |
| Enhanced, 8375 | one part number for each | one part number for each | Inside the chip, by part number (catalogue note, see below). Software can switch with BEAMCON0 bit 5. |
| Advanced, Alice 8374 | same chip | same chip | See "Not known" below. Software can switch with BEAMCON0 bit 5. |

Sources: [HRM chapter 1, Amiga Memory System](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html) ("ECS Fat Agnus supports both the NTSC and PAL video standards on a single chip"); [HRM appendix C](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html) (factory setting and jumpers); [HRM appendix J, Fat Agnus Pin Assignment](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html) (pin 41); [HRM appendix C, Determining Chip Revisions](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html) (chip numbers); [Big Book of Amiga Hardware, Agnus](https://bigbookofamigahardware.com/bboah/product.aspx?id=1478) (the 8375 note and its PAL and NTSC part numbers). All versions and part numbers are on the [Agnus](../chips/agnus/index.md) page.

The Amiga Hardware Database says the same from the machine side: an A500 or A2000 with the original chip set shows either PAL or NTSC screen modes, not both.

Denise and Paula: the catalogue pages opened for this site list one Denise part and one Paula part for both standards. Denise learns the line type from the strobes Agnus sends, and Paula only counts colour clocks. No Commodore page opened for this site says in so many words that these two chips are the same for PAL and NTSC.

### Switching by software (enhanced and advanced sets)

BEAMCON0 ($DFF1DC), bit 5 (PAL): 1 makes Agnus use the PAL line and picture counts, 0 the NTSC counts. The manual warns that such a switch needs the fixed sync and blank of the chips and that programs should leave the register to the system software ([HRM appendix C, New BEAMCON0 Register](https://amigadev.grimore.org/Hardware_Manual_guide/node00a7.html)). The crystal does not change: a PAL machine switched to the NTSC counts still runs its colour clock at 3,546,895 Hz, so its line and picture rates are not exactly those of a real NTSC machine. All bits of BEAMCON0 are on [Beam counters and memory access](../chips/agnus/beam-and-dma.md#beamcon0-1dc-write-only).

Worked out from the clock values (not printed in the manuals):

| Machine | Counts in use | Lines a second | Pictures a second, no interlace |
|---------|---------------|----------------|---------------------------------|
| PAL crystal | NTSC (227.5 a line, 262 lines) | 15,590.75 | 59.51 |
| NTSC crystal | PAL (227 a line, 312 lines) | 15,768.92 | 50.54 |

## How a program tells which it runs on

Read VPOSR ($DFF004). Bit 12 (the $10 in the identity bits 14-8) is 1 on an NTSC Agnus or an Agnus in NTSC mode and 0 for PAL:

| Bits 14-8 of VPOSR | Meaning |
|--------------------|---------|
| $00 | original Agnus, PAL |
| $10 | original Agnus, NTSC |
| $20 | enhanced Agnus, PAL |
| $30 | enhanced Agnus, NTSC |
| $22 or $23 | Alice, PAL |
| $32 or $33 | Alice, NTSC |

Sources: HRM appendix C, Determining Chip Revisions; AA spec, VPOSR entry. More on [Identifying the chip set](identifying.md) and [Agnus, identity bits](../chips/agnus/index.md#identity-bits).

A program can also count: wait for line 0, then watch the highest line number that VPOSR and VHPOSR ever show. 261 or 262 means NTSC counts, 311 or 312 means PAL counts.

!!! info "Not in the Commodore documents"
    The NTSC identity bit shows the standard the machine is set for by its board. It does not follow BEAMCON0 bit 5.
    Source: [WinUAE, custom.cpp lines 2553 to 2555](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2553-L2555).

Not known:

- How Alice picks the standard at power-on. The A1200 and A4000 schematics (a jumper to an Alice pin) settle it.

## Sources

- Amiga Hardware Reference Manual, third edition, as web pages: the pages linked in the text, mainly [chapter 2, Horizontal Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004c.html) and [Vertical Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004d.html), [chapter 3, Maximum Display Window Size](https://amigadev.grimore.org/Hardware_Manual_guide/node0085.html), [chapter 5, Limitations on Selection of Sampling Period](https://amigadev.grimore.org/Hardware_Manual_guide/node00de.html), [chapter 7, Vertical Blanking Interrupt](https://amigadev.grimore.org/Hardware_Manual_guide/node0169.html), [appendix C](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html) and [appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html).
- [Commodore Amiga A500/A2000 Technical Reference Manual](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual): the clock description at figure 3.2 (crystal values, how each clock is made, the PAL colour carrier), section 6 "Fat Agnus Chip" (clock pins).
- [Specification for the Advanced Amiga (AA) chip set, retyped text](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc): VPOSR identity values for Alice, BEAMCON0 PAL bit.
- [Big Book of Amiga Hardware, Agnus](https://bigbookofamigahardware.com/bboah/product.aspx?id=1478) and [Retro Isle, Amiga Custom Chips](https://www.retroisle.com/commodore/amiga/Technical/Firmware/customchips.php): part numbers per standard, single Denise and Paula parts.
- [Amiga Hardware Database, A500](https://amiga.resource.cx/mod/a500.html) and [A2000](https://amiga.resource.cx/mod/a2000.html): original chip set machines show one standard only.
