# AGA, the advanced graphics set

The third set. Commodore's own papers call it "AA" (Advanced Amiga); "AGA" (Advanced Graphics Architecture) is the name it was sold under. It keeps everything of [ECS](ecs.md) and adds to the picture side. Sound, disk and serial are not changed.

Main source for this page: "Specification for the Advanced Amiga (AA) Chip Set", a Commodore paper that was retyped and passed around in 1993. It is called "the AA specification" below. The retyped text has typing errors and one missing page (its page 19, the end of BEAMCON0 and the start of the blitter entries). Where a typing error touches a fact, this page says so.

## What the set consists of

| Chip | Number | Takes the place of | Job added | Page |
|---|---|---|---|---|
| Alice | 8374 | Agnus | Fetches 8 bitplanes, 32 or 64 bits at a time; scan doubling | [Agnus](../chips/agnus/index.md) |
| Lisa | see the Denise page | Denise | 8 bitplanes, 256 colours of 24 bits, HAM with 8 planes, wider and finer sprites, finer scroll | [Denise](../chips/denise/index.md) |
| Paula | unchanged | | None | [Paula](../chips/paula/index.md) |

Sources: the AA specification, entry VPOSR ("8374 (Alice)") and its register lists, where the chip columns read "Agnus/Alice" and "Denise/Lisa" and Paula is listed as before. Big Book of Amiga Hardware, "Alice": 8374, part number 391010-01.

How the chips are wired differently from ECS (AA specification, section 1):

- A 32-bit data path between chip memory and Lisa, so bitplane and sprite data can come 32 bits at a time, or 64 bits with two memory accesses in one slot ("double CAS", for page-mode memory).
- A 28 MHz clock into Lisa. Alice's clocks are made from Lisa's 14 MHz and SCLK outputs. The genlock clock pins XCLK and XCLKEN of Agnus are gone; a switch outside the chips does that job.
- A reset pin on Lisa that clears every bit of BPLCON3, BPLCON4, CLXCON2, DIWHIGH and FMODE.
- The mouse and joystick lines no longer go to pins of their own on the picture chip. A shift register outside Lisa sends the four quadrature lines of each control port to Lisa as a serial stream (pins MDAT, MLD, SCLK), with 8 more bits that show up in the high byte of LISAID.

## Which machines have this set

| Machine | Chip memory | Source |
|---|---|---|
| Amiga 1200 | 2 MB | Amiga Hardware Database, A1200 |
| Amiga 4000 | 2 MB (1 or 2 MB on the early boards with a memory socket) | Amiga Hardware Database, A4000 |
| Amiga 4000T | 2 MB | Amiga Hardware Database, A4000T |
| CD32 | 2 MB | Amiga Hardware Database, CD32 |

All four carry Alice 8374 (Big Book of Amiga Hardware, "Alice"). The machines themselves are under [Machines](../machines/index.md).

## Registers added or changed against ECS

"New" means the address had no register in ECS. Source for the whole section: the AA specification, sections 2, 3 and 4.

| Address | Name | New or changed | Chip | What |
|---|---|---|---|---|
| `$DFF004` | VPOSR | changed | Alice | Identity value |
| `$DFF07C` | LISAID (was DENISEID) | changed | Lisa | Identity value; high byte now in use |
| `$DFF00A`, `$DFF00C` | JOY0DAT, JOY1DAT | changed inside | Lisa | Same bits; now fed from the serial stream |
| `$DFF098` | CLXCON | changed | Lisa | A write also clears CLXCON2 (see below) |
| `$DFF0F8` to `$DFF0FE` | BPL7PTH, BPL7PTL, BPL8PTH, BPL8PTL | new | Alice | Pointers for bitplanes 7 and 8 |
| `$DFF100` | BPLCON0 | changed | Alice, Lisa | BPU3, BYPASS |
| `$DFF102` | BPLCON1 | changed | Lisa | 8 scroll bits for each playfield |
| `$DFF104` | BPLCON2 | changed | Lisa | RDRAM, SOGEN |
| `$DFF106` | BPLCON3 | changed | Lisa | Colour bank, LOCT, playfield 2 offset, sprite resolution, sprites in the border, and more |
| `$DFF108`, `$DFF10A` | BPL1MOD, BPL2MOD | changed | Alice | Second meaning with scan doubling |
| `$DFF10C` | BPLCON4 | new | Lisa | Colour number mask, sprite colour bank |
| `$DFF10E` | CLXCON2 | new | Lisa | Collision control for planes 7 and 8 |
| `$DFF11C`, `$DFF11E` | BPL7DAT, BPL8DAT | new | Lisa | Data of bitplanes 7 and 8 |
| `$DFF110` to `$DFF11E` | BPLxDAT | changed | Lisa | 16, 32 or 64 bits wide inside |
| `$DFF140` and every 8 | SPRxPOS | changed | Alice, Lisa | Top horizontal bit has a second meaning with scan doubling |
| `$DFF142` and every 8 | SPRxCTL | changed | Alice, Lisa | Bit 3 now built; bits 6 and 5 listed |
| `$DFF144`, `$DFF146` and every 8 | SPRxDATA, SPRxDATB | changed | Lisa | 16, 32 or 64 bits wide inside |
| `$DFF180` to `$DFF1BE` | COLORxx | changed | Lisa | Reach 256 colours of 25 bits through BPLCON3 |
| `$DFF1C4`, `$DFF1C6` | HBSTRT, HBSTOP | changed | Alice, Lisa | Three finer bits |
| `$DFF1DC` | BEAMCON0 | changed | Alice | Bit 3 no longer used |
| `$DFF1E4` | DIWHIGH | changed | Alice, Lisa | Finer horizontal bits |
| `$DFF1FC` | FMODE | new | Alice, Lisa | Fetch width, scan doubling |

Every pointer register has 5 high bits (2 MB), as in ECS.

### VPOSR, `$DFF004`, read

Bits as in ECS. The identity in bits 14 to 8, from the AA specification, entry VPOSR:

| Alice | PAL | NTSC |
|---|---|---|
| 8374 up to revision 2 | `$22` | `$32` |
| 8374 revisions 3 and 4 | `$23` | `$33` |

### LISAID, `$DFF07C`, read

| Bit | Meaning |
|---|---|
| 15 to 8 | Loaded from the serial mouse stream; kept for later hardware |
| 7 to 4 | Revision of the chip, counting down: `$F` is the first revision |
| 3 | Always 1 |
| 2 | 0 = the chip has the AA features (Lisa) |
| 1 | 0 = the chip has the ECS features (Lisa or ECS Denise) |
| 0 | Always 1 |

Lisa reads `$F8` in the low byte; ECS Denise reads `$FC`.

!!! info "Not in the Commodore documents"
    The whole word reads `$00F8` on the Amiga 1200 and `$FCF8` on the Amiga 4000. The high byte differs because it comes from the board's shift register, not from Lisa.
    Source: [WinUAE, custom.cpp lines 2339 to 2359](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2339-L2359).

### BPLCON0, `$DFF100`, write

| Bit | Name | Meaning |
|---|---|---|
| 15 | HIRES | High resolution, 70 ns pixels |
| 14 to 12 | BPU2 to BPU0 | Low three bits of the number of bitplanes |
| 11 | HAM | Hold-and-modify, with 6 or with 8 planes |
| 10 | DPF | Dual playfield, now in every resolution |
| 9 | COLOR | Colour burst on |
| 8 | GAUD | Genlock sound enable |
| 7 | UHRES | Ultra-high-resolution pointers on (as ECS) |
| 6 | SHRES | SuperHires, 35 ns pixels |
| 5 | BYPASS | New. The colour table is skipped: the 8-bit colour number, after scroll and priority, goes straight out on the red lines R7 to R0 |
| 4 | BPU3 | New. Top bit of the number of bitplanes. 8 planes is BPU3 = 1 with BPU2 to BPU0 = 0 |
| 3 | LPEN | Light pen enable |
| 2 | LACE | Interlace |
| 1 | ERSY | Sync from outside |
| 0 | ECSENA | Called ENBPLCN3 in ECS. 0 (after reset): the BPLCON3 bits BRDRBLNK, BRDNTRAN, ZDCLKEN, BRDSPRT and EXTBLKEN are held off. They can still be written; they act once ECSENA is 1 |

The number of planes is 0 to 8.

### BPLCON1, `$DFF102`, write

Each playfield has an 8-bit scroll value, PFxH7 to PFxH0. One step is 35 ns (one SuperHires pixel). The old 4-bit value is now bits H5 to H2 of the new one, and stays where it was in the register:

| Register bit | 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Playfield | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 1 |
| Scroll bit | H7 | H6 | H1 | H0 | H7 | H6 | H1 | H0 | H5 | H4 | H3 | H2 | H5 | H4 | H3 | H2 |

All new bits are 0 after reset. The range is 256 steps of 35 ns: 64 low-resolution pixels, which is what 64-bit-wide fetches need.

### BPLCON2, `$DFF104`, write

Bits 14 to 9 and 6 to 0 are as in ECS. New:

| Bit | Name | Meaning |
|---|---|---|
| 8 | RDRAM | 1: every access to a colour register address is a read of the colour table, not a write |
| 7 | SOGEN | 1: the SOG pin (sync on green) goes high |

ZDBPSEL (bits 14 to 12) now chooses among 8 planes: 0 is plane 1, 7 is plane 8.

!!! info "Not in the Commodore documents"
    With RDRAM = 1, a read of `$DFF180` to `$DFF1BE` gives the colour of the bank chosen in BPLCON3. With LOCT = 0 the word holds the high 4 bits of red, green and blue in bits 11 to 0, and the colour's genlock bit in bit 15. With LOCT = 1 it holds the low 4 bits of each. With RDRAM = 0 the read gives `$FFFF`. Writes to the colour registers are ignored while RDRAM is 1.
    Source: [WinUAE, custom.cpp lines 4208 to 4234](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4208-L4234).

### BPLCON3, `$DFF106`, write

| Bit | Name | After reset | Meaning |
|---|---|---|---|
| 15 to 13 | BANK2 to BANK0 | 0 | Which 32 of the 256 colours the registers COLOR00 to COLOR31 reach: colour number = bank × 32 + register number |
| 12 to 10 | PF2OF2 to PF2OF0 | 3 | Number added to the colour number of playfield 2 in dual playfield mode (table below) |
| 9 | LOCT | 0 | 0: a colour write sets the high 4 bits of red, green, blue. 1: it sets the low 4 bits |
| 8 | | | Not used |
| 7, 6 | SPRES1, SPRES0 | 0 | Sprite pixel width (table below) |
| 5 | BRDRBLNK | 0 | Border is blanked instead of colour 0. Needs ECSENA |
| 4 | BRDNTRAN | 0 | Border is not see-through. Needs ECSENA |
| 3 | | | Not used |
| 2 | ZDCLKEN | 0 | The genlock key pin gives a 14 MHz clock and nothing else. Needs ECSENA |
| 1 | BRDSPRT | 0 | Sprites show in the border, outside the display window. Needs ECSENA |
| 0 | EXTBLKEN | 0 | The blank output is the programmable one. Needs ECSENA |

So BPLCON3 holds `$0C00` after reset.

Playfield 2 offset:

| PF2OF | Number added |
|---|---|
| 0 | 0 |
| 1 | 2 |
| 2 | 4 |
| 3 | 8 (after reset; this is what OCS and ECS do) |
| 4 | 16 |
| 5 | 32 |
| 6 | 64 |
| 7 | 128 |

Sprite pixel width:

| SPRES1 | SPRES0 | Sprite pixel |
|---|---|---|
| 0 | 0 | As ECS: 140 ns in low and high resolution, 70 ns in SuperHires |
| 0 | 1 | 140 ns (low resolution) |
| 1 | 0 | 70 ns (high resolution) |
| 1 | 1 | 35 ns (SuperHires) |

### BPLCON4, `$DFF10C`, write

| Bit | Name | After reset | Meaning |
|---|---|---|---|
| 15 to 8 | BPLAM7 to BPLAM0 | 0 | XORed with the 8-bit colour number that the bitplanes give, before the colour table |
| 7 to 4 | ESPRM7 to ESPRM4 | 1 | Top 4 bits of the colour number for even sprites (0, 2, 4, 6) |
| 3 to 0 | OSPRM7 to OSPRM4 | 1 | Top 4 bits of the colour number for odd sprites (1, 3, 5, 7). Attached pairs use this field |

So BPLCON4 holds `$0011` after reset: sprite colours start at colour 16, as in OCS.

The AA specification's section 2 prints the register name once as "BPLCON14"; BPLCON4 is meant.

### COLORxx, `$DFF180` to `$DFF1BE`, write

There are 256 colours, each with 8 bits of red, green and blue and one genlock bit T: 25 bits. The 32 register addresses reach them through BANK and LOCT in BPLCON3.

| LOCT | Bit 15 | Bits 14 to 12 | Bits 11 to 8 | Bits 7 to 4 | Bits 3 to 0 |
|---|---|---|---|---|---|
| 0 | T | not used | R7 to R4 | G7 to G4 | B7 to B4 |
| 1 | not used | not used | R3 to R0 | G3 to G0 | B3 to B0 |

A write with LOCT = 0 also copies the same 4 bits into the low half of each colour part, so an old program that writes `$0RGB` gets the 24-bit colour `$RRGGBB`. To set a full 24-bit colour: write the high halves with LOCT = 0 first, then the low halves with LOCT = 1.

When a colour with T = 1 is shown, the genlock key pin goes high (with ZDCTEN on).

The SuperHires colour trick of ECS is gone: in SuperHires each colour number has its own full colour.

### CLXCON2, `$DFF10E`, write

| Bit | Name | Meaning |
|---|---|---|
| 7 | ENBP8 | Bitplane 8 takes part in collisions |
| 6 | ENBP7 | Bitplane 7 takes part in collisions |
| 1 | MVBP8 | The value bitplane 8 must have to count as a hit |
| 0 | MVBP7 | The value bitplane 7 must have to count as a hit |
| others | | Not used |

All bits are 0 after reset. CLXDAT is not changed. A plane that is not enabled can never stop a collision, so with all planes off the playfield "hits" all the time.

A write to CLXCON clears CLXCON2:

- **The Commodore documents.** The AA specification says so twice: in its compatibility notes ("CLXCON2 is reset by a write to CLXCON, so that old game programs will be able to correctly detect collisions") and in the CLXCON entry. The Lisa chip specification (Commodore part 391227-01, 15 August 1991) lists CLXCON2 at `$10E` among the registers cleared by the reset pin and says nothing about CLXCON clearing it ([scan](https://oldcrap.org/wp-content/uploads/2023/04/amiga-all-spec-lisa-391227.pdf)).
- **WinUAE.** The part that works out collisions sets its copy of CLXCON2 to 0 each time CLXCON is written, and takes a new CLXCON2 value only from a write to `$10E` ([drawing.cpp, lines 3628-3638](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3628-L3638)). A second copy of the register, kept only for saving the machine state, is not cleared ([custom.cpp, lines 4164-4172](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4164-L4172)); it takes no part in collisions.
- **FS-UAE.** The same ([drawing.cpp, lines 3536-3546](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/drawing.cpp#L3536-L3546); [custom.cpp, lines 4172-4180](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L4172-L4180)).
- **What the search found.** Only copies of the AA specification text; no test on a real machine.
- **Value used here.** A write to CLXCON clears CLXCON2. The AA specification and both programs agree; there is no disagreement. A program that uses planes 7 and 8 in collisions must write CLXCON first and CLXCON2 after it.

The AA specification's alphabetical list prints the address of CLXCON2 as `10C`; its address list and the box above agree on `$10E`.

### FMODE, `$DFF1FC`, write

| Bit | Name | Meaning |
|---|---|---|
| 15 | SSCAN2 | Sprite scan doubling on |
| 14 | BSCAN2 | Bitplane scan doubling on |
| 13 to 4 | | Not used |
| 3 | SPAGEM | Sprites: two memory accesses per slot ("double CAS") |
| 2 | SPR32 | Sprites: 32-bit wide access |
| 1 | BPAGEM | Bitplanes: two memory accesses per slot |
| 0 | BPL32 | Bitplanes: 32-bit wide access |

All bits are 0 after reset.

| Page-mode bit | 32-bit bit | Bytes fetched per slot | Data width in BPLxDAT or SPRxDATA/B |
|---|---|---|---|
| 0 | 0 | 2 | 16 bits, as before |
| 0 | 1 | 4 | 32 bits |
| 1 | 0 | 4 | 32 bits |
| 1 | 1 | 8 | 64 bits |

The same table holds for bits 1 and 0 (bitplanes) and for bits 3 and 2 (sprites). A sprite is 16, 32 or 64 pixels wide to match, and its two control words grow with it: 2 words, 2 long words, or 2 double long words (source for the control word sizes: the "How to code" guide, AGA chapter).

**Bitplane scan doubling (BSCAN2).** Each line is shown twice, to put a 15 kHz picture on a 31 kHz monitor. On a line whose lowest line counter bit equals the lowest line bit of DIWSTRT, BPL1MOD is added to all bitplane pointers at the end of the line. On the other lines BPL2MOD is added to all of them. So the two modulo registers no longer belong to the odd and the even planes, and a dual playfield picture with different modulos does not come out right.

**Sprite scan doubling (SSCAN2).** With SSCAN2 = 1, the top horizontal bit of each SPRxPOS (register bit 7) is no longer compared; it becomes the switch for that one sprite. For a sprite with the switch on: on a line whose lowest line counter bit equals the lowest start line bit of the sprite, the data is fetched as usual; on the other lines nothing is fetched and Lisa shows the data of the line before. The start and stop lines of such a sprite must both be even or both be odd.

### SPRxPOS and SPRxCTL

SPRxPOS (`$DFF140` and every 8): bits 15 to 8 are the start line bits 7 to 0; bits 7 to 0 are the horizontal start bits SH10 to SH3.

SPRxCTL (`$DFF142` and every 8):

| Bit | Name | Meaning |
|---|---|---|
| 15 to 8 | EV7 to EV0 | Stop line, low 8 bits |
| 7 | ATT | Attach (odd sprites only) |
| 6 | SV9 | Start line bit 9 |
| 5 | EV9 | Stop line bit 9 |
| 4 | SH1 | Horizontal start, 70 ns step |
| 3 | SH0 | Horizontal start, 35 ns step |
| 2 | SV8 | Start line bit 8 |
| 1 | EV8 | Stop line bit 8 |
| 0 | SH2 | Horizontal start, 140 ns step |

The AA specification renames the horizontal bits: what OCS calls H0 (140 ns) is H2 here, so that H0 is always 35 ns. The same renaming is used for DIWSTRT, DIWSTOP, DIWHIGH and BPLCON1.

A write to SPRxCTL switches the sprite off; a write to SPRxDATA arms it. That is as in OCS.

### DIWHIGH, `$DFF1E4`, write

| Bit | Name | Meaning |
|---|---|---|
| 15, 14 | | Write as 0 |
| 13 | H10 | Horizontal stop, top bit (the bit ECS calls H8) |
| 12 | H1 | Horizontal stop, 70 ns step. New |
| 11 | H0 | Horizontal stop, 35 ns step. New |
| 10 to 8 | V10 to V8 | Stop line, top bits |
| 7, 6 | | Write as 0 |
| 5 | H10 | Horizontal start, top bit |
| 4 | H1 | Horizontal start, 70 ns step. New |
| 3 | H0 | Horizontal start, 35 ns step. New |
| 2 to 0 | V10 to V8 | Start line, top bits |

A write to DIWSTRT or DIWSTOP clears DIWHIGH, as in ECS.

### HBSTRT and HBSTOP, `$DFF1C4` and `$DFF1C6`, write

Bits 7 to 0 are the position in colour clocks (280 ns), as in ECS. Lisa adds bits 10 to 8 for finer steps: bit 10 is 140 ns, bit 9 is 70 ns, bit 8 is 35 ns.

### BEAMCON0, `$DFF1DC`

As in ECS, but bit 3 (BLANKEN) is marked "unused, formerly BLANKEN".

### JOY0DAT and JOY1DAT

Same bits as before. Lisa loads the counters from the serial stream: 8 bits per round, in this order: port 0 horizontal, port 0 horizontal quadrature, port 0 vertical, port 0 vertical quadrature, then the same four for port 1. They are clocked in on the rising edge of SCLK; MLD loads the outside shift register.

## New display modes

Source: the AA specification, sections 2 and 5.

- **8 bitplanes in every resolution**: 256 colours out of 16,777,216.
- **HAM with 8 planes (HAM8)**, set by HAM = 1 with 8 planes. Planes 1 and 2 are the control bits, planes 3 to 8 are the 6 data bits:

    | Plane 2 | Plane 1 | Effect |
    |---|---|---|
    | 0 | 0 | Take the colour from colour register 0 to 63 (the 6 data bits are the number) |
    | 0 | 1 | Keep red and green of the pixel to the left; put the 6 data bits into the top 6 bits of blue |
    | 1 | 0 | Keep green and blue; put the 6 data bits into the top 6 bits of red |
    | 1 | 1 | Keep red and blue; put the 6 data bits into the top 6 bits of green |

    The low 2 bits of the changed part stay as they were.

    The retyped AA specification prints the first row as "0 1" like the second, which cannot be right. The "How to code" guide says the code for a new colour is 00.

    !!! info "Not in the Commodore documents"
        The table above is what the chip does: control 0 takes a new colour, 1 changes blue, 2 changes red, 3 changes green, and only the top 6 bits of the part are replaced.
        Source: [WinUAE, drawing.cpp lines 4522 to 4531](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4522-L4531).

- **HAM with 6 planes** works as in OCS, and now also in high resolution and SuperHires.
- **Half-bright** is still there, for programs that use it: 6 planes with HAM and DPF both 0. KILLEHB (BPLCON2 bit 9) switches it off to get 64 true colours. The AA specification gives two answers on resolution: its section 2 says half-bright needs SHRES and HIRES both 0, its section 5 lists half-bright among the high resolution and SuperHires modes. The [Denise](../chips/denise/index.md) page has the rule the chip follows (every resolution).
- **Dual playfield with 4 planes each**, in every resolution, 16 colours each. Playfield 2 can take its colours from another part of the table (PF2OF).
- **SuperHires and the 31 kHz modes with up to 8 planes**, with true colours.
- **Sprites**: 16, 32 or 64 pixels wide; pixel width chosen apart from the playfield; attached pairs in every resolution; any 16-colour part of the table for even and for odd sprites; may show in the border.
- **Scroll, display window and sprite position in 35 ns steps** in every resolution.

### Which fetch width each mode needs

The AA specification, section 5, marks each mode with `!`, `@` or `$` (and, in its last list, with 1X, 2X or 4X in the same places). The key to the marks is not in the retyped text. The "How to code" guide gives the same list with the least fetch width as 1, 2 or 4, and the two lists match mark for mark, so `!` = 16-bit fetch, `@` = 32-bit, `$` = 64-bit.

| Mode | Planes | Least fetch width |
|---|---|---|
| Low resolution (140 ns) | 1 to 8, HAM8, dual playfield | 16 bits |
| High resolution (70 ns) | 1 to 4 | 16 bits (as ECS) |
| High resolution | 5 to 8, half-bright, HAM, HAM8 | 32 bits |
| High resolution, dual playfield | up to 4 + 4 | 16 or 32 bits, by plane count |
| SuperHires (35 ns) and the 31 kHz modes | 1, 2 | 16 bits |
| SuperHires and the 31 kHz modes | 3, 4 | 32 bits |
| SuperHires and the 31 kHz modes | 5 to 8, half-bright, HAM, HAM8 | 64 bits |

The rule behind the table: a line has room to fetch a fixed number of words per pixel time, the same room that gives 6 planes in low resolution, 4 in high resolution and 2 in SuperHires on ECS. Fetching 32 bits at a time doubles the planes that fit, 64 bits doubles them again. The slot pattern is on the [Memory access slots](../components/memory-access-slots.md) page.

With 32-bit or 64-bit fetches, bitplane and sprite data must start at an address that is a multiple of 4 or 8 bytes, and each bitplane line must be a multiple of 4 or 8 bytes long ("How to code" guide, AGA chapter, "Alignment Restrictions").

## Limits

| Limit | ECS | AGA | Source |
|---|---|---|---|
| Chip memory | up to 2 MB | 2 MB | AA specification (5 high pointer bits); Amiga Hardware Database |
| Bitplanes | 6, 4 or 2 by resolution | 8 in every resolution | AA specification, section 1 |
| Colours on screen without HAM | 32 (64 with half-bright) | 256 | the same |
| Colours to choose from | 4096 | 16,777,216 | the same |
| HAM | 4096 colours, low resolution only | 6-plane HAM in every resolution; HAM8 with all 16,777,216 | AA specification, section 2 |
| Sprite width | 16 | 16, 32, 64 | AA specification, FMODE |
| Finest horizontal step | 140 ns (70 ns for sprites in SuperHires) | 35 ns | AA specification, "Horizontal Comparators" |
| Scroll range | 16 low-resolution pixels | 64 low-resolution pixels | AA specification, BPLCON1 |
| Blitter, copper, sound, disk, serial | | no change listed | AA specification, sections 3 and 4 |

The VHPOSW register is the one horizontal comparison that keeps its 280 ns step (AA specification, "Horizontal Comparators").

## Sources

- "Specification for the Advanced Amiga (AA) Chip Set", Commodore, as retyped and passed around in 1993: [file](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc). Section 1 for the summary, section 2 for bitplanes, sprites, the reset pin, genlock, the colour table, collisions and the comparators, sections 3 and 4 for the registers, section 5 for the modes.
- "How to code", AGA chapter (a programmers' guide passed around in 1993; it warns that it is not a Commodore paper): [page](https://jvaltane.kapsi.fi/amiga/howtocode/aga.html). Used for the fetch width per mode, the alignment rule, the sprite control word sizes and the HAM8 code 00.
- Big Book of Amiga Hardware, "Alice": [page](https://bigbookofamigahardware.com/bboah/product.aspx?id=1480).
- Amiga Hardware Database: [A1200](https://amiga.resource.cx/mod/a1200.html), [A4000](https://amiga.resource.cx/mod/a4000.html), [A4000T](https://amiga.resource.cx/mod/a4000t.html), [CD32](https://amiga.resource.cx/mod/cd32.html).
