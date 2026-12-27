# OCS, the original chip set

The first set of Amiga custom chips. "OCS" (Original Chip Set) is the name used after the later sets came; the Hardware Reference Manual calls it "the standard chip set" or "the original chip set".

## What the set consists of

Three chips. Source: Hardware Reference Manual, chapter 1, "The MC68000 and the Amiga Custom Chips".

| Chip | Job | Page |
|---|---|---|
| Agnus | Beam counters, all memory access for the other chips (DMA), copper, blitter | [Agnus](../chips/agnus/index.md) |
| Denise | Bitplanes to picture, sprites, colours, priorities, collisions, mouse counters | [Denise](../chips/denise/index.md) |
| Paula | Interrupts, sound, disk data, serial port, pot inputs | [Paula](../chips/paula/index.md) |

The two 8520 chips are not part of the set; they are ordinary port and timer chips.

### Versions of the chips in this set

| Chip | Number | Package | PAL or NTSC | Machines | Source |
|---|---|---|---|---|---|
| Agnus | 8361 | DIP, 48 pins | NTSC | Amiga 1000 (NTSC), Amiga 2000 "A" board (NTSC) | 1, 2, 3 |
| Agnus | 8367 | DIP, 48 pins | PAL | Amiga 1000 (PAL), Amiga 2000 "A" board (PAL) | 1, 3 |
| Fat Agnus | 8370 | square, 84 pins | NTSC | Amiga 500 (board revision 5), Amiga 2000 "B" board | 1, 2, 3, 4 |
| Fat Agnus | 8371 | square, 84 pins | PAL | the same, PAL | 1, 2, 3, 4 |
| Denise | 8362 R5 | DIP | both | early NTSC Amiga 1000. No half-bright mode | 3, 4 |
| Denise | 8362 R6 | DIP | both | Amiga 1000 | 3, 4 |
| Denise | 8362 R8 | DIP | both | Amiga 500, 1000, 2000, CDTV | 3 |
| Paula | see the Paula page | DIP | both | all | |

Sources for the table:

1. Hardware Reference Manual, appendix C, "Determining Chip Revisions": 8361 and 8370 are the NTSC Agnus, 8367 and 8371 the PAL Agnus; "regular" and "fat".
2. Hardware Reference Manual, chapter 1, "Amiga Memory System": the Amiga 1000 has the original Agnus (8361); early Amiga 500 and 2000 have Fat Agnus (8370/8371).
3. Big Book of Amiga Hardware, pages "Agnus" and "Denise": numbers, packages and machines.
4. Amiga Hardware Database, pages A1000, A500 and A2000: which board revision carries which chip.

Pin counts: Hardware Reference Manual, appendix J (the original Agnus list ends at pin 48, the Fat Agnus list at pin 84).

The difference between Agnus and Fat Agnus is not in the registers. The pin lists in appendix J show it: the original Agnus takes the colour clock in and gives 9 memory address lines out; Fat Agnus takes the 28 MHz clock in, gives the 7 MHz clock and the colour clock out, and has the processor address lines and the memory strobes on its own pins. So Fat Agnus holds the clock dividers and memory address logic that sit outside the chip on an Amiga 1000. Fat Agnus also allows 512 KB of "slow" memory at `$C00000`, which only the processor can use, but which shares the memory lines with chip memory (Hardware Reference Manual, chapter 1, "Amiga Memory System"). The pins of both are on the [Agnus](../chips/agnus/index.md) page.

### What is special in the Amiga 1000

- **Agnus in a DIP package** (8361 or 8367), with the clock and memory logic outside the chip. Sources 2 and 3 above.
- **Early Denise without half-bright.** The 8362 R5 in early NTSC machines has no Extra Half-Brite mode. PAL machines and later NTSC machines have the R6, which has it. Sources 3 and 4 above.

    !!! info "Not in the Commodore documents"
        On a Denise without half-bright, six bitplanes with HAM off and dual playfield off show 32 colours: bitplane 6 is left out of the colour number, so the colour comes from planes 1 to 5 alone and is never halved.
        Source: [WinUAE, drawing.cpp line 3383](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3383).

- **Colour composite output.** The Amiga 1000 makes a colour composite signal, and the COLOR bit (BPLCON0 bit 9) must be 1 for the colour to be in it. The RGB output does not depend on the bit. Other models have no colour composite output of their own. Source: Hardware Reference Manual, chapter 3, "Enabling the Color Display".
- **Chip memory:** 256 KB in the base machine, 512 KB at most. Source: Hardware Reference Manual, chapter 1, table 1-1.
- The Enhanced Chip Set cannot be fitted to an Amiga 1000. Source: Hardware Reference Manual, appendix C, first page.

## Which machines have this set

| Machine | Agnus | Denise | Source |
|---|---|---|---|
| Amiga 1000 | 8361 or 8367 | 8362 R5 or R6 | Amiga Hardware Database, A1000 |
| Amiga 2000 "A" board | 8361 or 8367 (DIP) | 8362 | Amiga Hardware Database, A2000; Big Book of Amiga Hardware, Agnus |
| Amiga 500, board revision 5 (revision 3 is listed there without a chip number) | 8370 or 8371 | 8362 R8 | Amiga Hardware Database, A500 |
| Amiga 2000 "B" board up to revision 6.0 | 8370 or 8371 | 8362 R8 | Amiga Hardware Database, A2000 |

Later Amiga 500 and 2000 boards carry an ECS Agnus beside the OCS Denise; that is a mixed set, see [Mixed sets](mixed-sets.md). The machines themselves are under [Machines](../machines/index.md).

## Registers

The OCS registers are all the rows marked "OCS" in the [Register list](../reference/register-list.md). There are 196 of them between `$DFF000` and `$DFF1BE`, plus the no-register address `$DFF1FE`. Nothing above `$DFF1BE` exists in OCS except that address.

Source: Hardware Reference Manual, appendix B; the rows without the ECS mark.

## Display modes

Source for this section: Hardware Reference Manual, chapter 3 ("Selecting the Number of Bitplanes", "Selecting Horizontal and Vertical Resolution", "Hold-And-Modify Mode", "Color Selection in Extra Half Brite (EHB) Mode") and chapter 1. The bits are on the [Denise](../chips/denise/index.md) page.

| Mode | Set by | Pixels across a normal picture | Bitplanes | Colours |
|---|---|---|---|---|
| Low resolution | BPLCON0 bit 15 = 0 | 320 | 1 to 5 | 2 to 32 |
| High resolution | BPLCON0 bit 15 = 1 | 640 | 1 to 4 | 2 to 16 |
| Extra half-bright | low resolution, 6 planes, HAM bit 0, dual playfield bit 0 | 320 | 6 | 64: 32 from the colour registers and the same 32 at half brightness |
| Hold-and-modify (HAM) | low resolution, 6 planes, BPLCON0 bit 11 = 1 | 320 | 6 | 4096 |
| Dual playfield | BPLCON0 bit 10 = 1 | 320 or 640 | odd planes make playfield 1, even planes playfield 2 | see the Denise page |

Lines in a normal picture, without overscan:

| | NTSC | PAL |
|---|---|---|
| Not interlaced | 200 | 256 |
| Interlaced (BPLCON0 bit 2 = 1) | 400 | 512 |

The whole picture has about 262 lines in NTSC and 312 in PAL; the exact counts are on [PAL and NTSC](pal-and-ntsc.md).

Other fixed numbers of the set:

- 32 colour registers of 12 bits (4 bits each of red, green and blue): 4096 colours to choose from. Source: appendix A, COLORxx.
- 8 sprites, 16 low-resolution pixels wide, two bits per pixel, or up to 15 colours when two are paired. Source: chapter 1.
- 4 sound channels. Source: chapter 1.
- The number of bitplanes is the BPU field, BPLCON0 bits 14 to 12, values 0 to 6. The manual calls 7 "value not used".

## Limits

| Limit | Value | Source |
|---|---|---|
| Chip memory the chips can reach | 512 KB. A pointer has 3 high bits and 15 low bits; the lowest address bit is always 0 | Hardware Reference Manual, chapter 1, "Amiga Memory System"; appendix B |
| Largest blitter job | 1024 pixels wide (6 bits of width in words) by 1024 lines (10 bits) | Hardware Reference Manual, appendix C, "Big Blits" |
| Line counter | 9 bits: V8 in VPOSR bit 0, V7 to V0 in VHPOSR | Hardware Reference Manual, appendix A, VPOSR and VHPOSR |
| Display window start (DIWSTRT) | Line 0 to 255 (V8 taken as 0), horizontal 0 to 255 (H8 taken as 0) | Hardware Reference Manual, appendix A, DIWSTRT |
| Display window stop (DIWSTOP) | V8 is taken as the opposite of V7, so lines 128 to 383; H8 is taken as 1, so horizontal 256 to 511 | the same |
| Copper | May write `$DFF080` and up; `$DFF040` to `$DFF07E` only with CDANG = 1; never below `$DFF040` | Hardware Reference Manual, appendix B; see the [Register list](../reference/register-list.md) |
| PAL or NTSC | Fixed by which Agnus is fitted | Hardware Reference Manual, appendix C, "Determining Chip Revisions" |
| Sync and blank positions | Fixed inside Agnus; no registers | appendix B has no such registers without the ECS mark |

## How software sees this set

- VPOSR (`$DFF004`) bits 14 to 8 read `$00` with a PAL Agnus and `$10` with an NTSC Agnus.
- There is no DENISEID register. A read of `$DFF07C` gives whatever the access before left on the data lines.

Source: Hardware Reference Manual, appendix C, "Determining Chip Revisions". More on [Identifying the chip set](identifying.md).

## Sources

- Amiga Hardware Reference Manual, chapter 1, "The MC68000 and the Amiga Custom Chips": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html). "Amiga Memory System": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html).
- Chapter 3, "Selecting the Number of Bitplanes": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0068.html). "Selecting Horizontal and Vertical Resolution": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0069.html). "How Amiga's Video Display is Produced": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0063.html). "Enabling the Color Display": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0076.html). "Hold-And-Modify Mode": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node008f.html). "Color Selection in Extra Half Brite (EHB) Mode": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0098.html).
- Appendix A, entries COLORxx: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0027.html); DIWHIGH, DIWSTOP, DIWSTRT: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node002e.html); VPOSR: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0045.html); VHPOSR: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0044.html).
- Appendix B, "Register Summary Address Order": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html).
- Appendix C, "Enhanced Chip Set": [first page](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html); "Determining Chip Revisions": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html); "Big Blits": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00aa.html).
- Appendix J, "Original Agnus Pin Assignment": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node023b.html); "Fat Agnus Pin Assignment": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html).
- Big Book of Amiga Hardware, "Agnus": [page](https://bigbookofamigahardware.com/bboah/product.aspx?id=1478). "Denise": [page](https://bigbookofamigahardware.com/bboah/product.aspx?id=1487).
- Amiga Hardware Database: [A1000](https://amiga.resource.cx/mod/a1000.html), [A500](https://amiga.resource.cx/mod/a500.html), [A2000](https://amiga.resource.cx/mod/a2000.html).
