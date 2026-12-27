# ECS, the enhanced chip set

The second set. It keeps everything of [OCS](ocs.md) and adds to Agnus and Denise. Paula is not changed.

## What the set consists of

| Chip | Number | Job added | Page |
|---|---|---|---|
| ECS Agnus (also "Fat Agnus", "hires Agnus") | 8372, 8372A, 8372B, 8375 | More chip memory, programmable sync and line length, PAL and NTSC in one chip, bigger blitter jobs | [Agnus](../chips/agnus/index.md) |
| ECS Denise (also "Super Denise", "hires Denise") | 8373 | SuperHires pixels, wider display window, border and genlock controls, an identity register | [Denise](../chips/denise/index.md) |
| Paula | unchanged | None | [Paula](../chips/paula/index.md) |

Sources: Hardware Reference Manual, appendix C, first page (the set is "the Agnus (8372-R3) and Denise (8373-R3)"); chapter 1, "Amiga Memory System" (ECS Fat Agnus 8372A, pin compatible with the 8370 and 8371). Numbers 8372B and 8375: Big Book of Amiga Hardware, "Agnus".

The Hardware Reference Manual, appendix C, "Determining Chip Revisions", also names an "8368 (hr)" beside the "8372 (fat-hr)", which would be an ECS Agnus in the old DIP package. No machine in the other sources carries one.

### Agnus versions and chip memory

| Number | Chip memory it reaches | Machines | Source |
|---|---|---|---|
| 8372 and 8372A | 1 MB | Amiga 500 (board revision 6), Amiga 2000 (revision 6.1 on) | Hardware Reference Manual, chapter 1; Big Book of Amiga Hardware; Amiga Hardware Database |
| 8372B (also marked 8372AB) | 2 MB | Amiga 3000, Amiga 3000T | Hardware Reference Manual, chapter 1 (2 MB in the Amiga 3000); Big Book of Amiga Hardware |
| 8375 | 2 MB (1 MB for the spare-part versions with the 8372A pin layout) | Amiga 500 Plus, Amiga 600 | Big Book of Amiga Hardware; Amiga Hardware Database |

The 8375 comes as separate PAL and NTSC part numbers (Big Book of Amiga Hardware). The 8372A is one chip for both; pin 41 selects PAL or NTSC (Hardware Reference Manual, appendix J, "Fat Agnus Pin Assignment"). Part numbers are on the [Agnus](../chips/agnus/index.md) page.

## Which machines have this set

| Machine | Agnus | Denise | Source |
|---|---|---|---|
| Amiga 3000, Amiga 3000T | 8372B | 8373 | Hardware Reference Manual, appendix C ("The ECS is standard in the A3000"); Big Book of Amiga Hardware |
| Amiga 500 Plus (board revision 8) | 8375 | 8373 | Amiga Hardware Database, A500 |
| Amiga 600 | 8375 | 8373 | Big Book of Amiga Hardware; Amiga Hardware Database, A600 |
| Amiga 2000, board revision 6.5 | Fat Agnus | Super Denise | Amiga Hardware Database, A2000 |
| Amiga 500 and 2000 with the chips swapped | 8372A | 8373 | Hardware Reference Manual, appendix C: the two chips plug into the sockets of the old ones |

An ECS Agnus with an OCS Denise is on [Mixed sets](mixed-sets.md). The machines themselves are under [Machines](../machines/index.md).

## Registers added or changed against OCS

The list is from the Hardware Reference Manual, appendix C, "ECS Registers". "New" means the address had no register in OCS. The bits follow below the table.

| Address | Name | New or changed | Chip | What |
|---|---|---|---|---|
| `$DFF004` | VPOSR | changed | Agnus | Identity value; long-line bit; two more line counter bits |
| `$DFF012`, `$DFF014` | POT0DAT, POT1DAT | changed | Paula | Same register. The counts change when the line rate is not the standard one |
| `$DFF020` | DSKPTH | changed | Agnus | 5 high address bits, was 3 |
| `$DFF02E` | COPCON | changed | Agnus | CDANG now opens every register to the copper |
| `$DFF03E` | STRLONG | changed | Denise | Can be switched off by LOLDIS in BEAMCON0 |
| `$DFF042` | BLTCON1 | changed | Agnus | Bit 7, DOFF |
| `$DFF048`, `$DFF04C`, `$DFF050`, `$DFF054` | BLTxPTH | changed | Agnus | 5 high address bits, was 3 |
| `$DFF05A` | BLTCON0L | new | Agnus | Low 8 bits of BLTCON0 |
| `$DFF05C` | BLTSIZV | new | Agnus | Blitter height, 15 bits |
| `$DFF05E` | BLTSIZH | new | Agnus | Blitter width, 11 bits, and start |
| `$DFF07C` | DENISEID | new | Denise | Identity of Denise |
| `$DFF080`, `$DFF084` | COP1LCH, COP2LCH | changed | Agnus | 5 high address bits, was 3 |
| `$DFF0A0`, `$DFF0B0`, `$DFF0C0`, `$DFF0D0` | AUDxLCH | changed | Agnus | 5 high address bits, was 3 |
| `$DFF0A6`, `$DFF0B6`, `$DFF0C6`, `$DFF0D6` | AUDxPER | changed | Paula | Same register. The largest useful period changes when the line rate is not the standard one |
| `$DFF100` | BPLCON0 | changed | Agnus, Denise | SHRES and other new bits |
| `$DFF104` | BPLCON2 | changed | Denise | Genlock key bits, KILLEHB |
| `$DFF106` | BPLCON3 | new | Denise | Border bits |
| `$DFF142` and every 8 up to `$DFF17A` | SPRxCTL | changed | Agnus, Denise | Finer horizontal position bits |
| `$DFF1C0` | HTOTAL | new | Agnus | Line length |
| `$DFF1C2` | HSSTOP | new | Agnus | End of horizontal sync |
| `$DFF1C4` | HBSTRT | new | Agnus | Start of horizontal blank |
| `$DFF1C6` | HBSTOP | new | Agnus | End of horizontal blank |
| `$DFF1C8` | VTOTAL | new | Agnus | Number of lines |
| `$DFF1CA` | VSSTOP | new | Agnus | End of vertical sync |
| `$DFF1CC` | VBSTRT | new | Agnus | Start of vertical blank |
| `$DFF1CE` | VBSTOP | new | Agnus | End of vertical blank |
| `$DFF1DC` | BEAMCON0 | new | Agnus | Beam counter control |
| `$DFF1DE` | HSSTRT | new | Agnus | Start of horizontal sync |
| `$DFF1E0` | VSSTRT | new | Agnus | Start of vertical sync |
| `$DFF1E2` | HCENTER | new | Agnus | Position of vertical sync on the long picture of an interlaced pair |
| `$DFF1E4` | DIWHIGH | new | Agnus, Denise | Top bits of the display window |

The manual's list leaves out the bitplane and sprite pointers (BPLxPTH, SPRxPTH). They are widened too; see the note on pointer width in the [Register list](../reference/register-list.md).

The AA specification marks twelve more registers as new with the ECS chips. They belong to an "ultra-high-resolution" feature that needs video memory and logic outside the chips, which no machine in the sources has: SPRHDAT `$DFF078` (this one is also in the manual's appendix B), BPLHDAT `$DFF07A`, SPRHSTRT `$DFF1D0`, SPRHSTOP `$DFF1D2`, BPLHSTRT `$DFF1D4`, BPLHSTOP `$DFF1D6`, HHPOSW `$DFF1D8`, HHPOSR `$DFF1DA`, BPLHMOD `$DFF1E6`, SPRHPTH `$DFF1E8`, SPRHPTL `$DFF1EA`, BPLHPTH `$DFF1EC`, BPLHPTL `$DFF1EE`. The Hardware Reference Manual calls `$DFF1D0` to `$DFF1DA` reserved. They are listed in the [Register list](../reference/register-list.md).

### VPOSR, `$DFF004`, read

| Bit | Name | Meaning |
|---|---|---|
| 15 | LOF | Long picture, as in OCS |
| 14 to 8 | I6 to I0 | Identity of Agnus: `$20` PAL, `$30` NTSC |
| 7 | LOL | New. 1 while the present line is a long line (228 colour clocks) |
| 6 to 3 | | Not used |
| 2 | V10 | New. Line counter bit 10 |
| 1 | V9 | New. Line counter bit 9 |
| 0 | V8 | Line counter bit 8, as in OCS |

Source: Hardware Reference Manual, appendix C, "Determining Chip Revisions"; the AA specification, entry VPOSR, for LOL ("when low, it indicates short raster line") and for V9 and V10 being in the ECS chips only.

The AA specification gives two identity pairs for the 8372: `$20` PAL and `$30` NTSC "thru rev 4", and `$22` PAL and `$31` NTSC for "rev 5".

!!! info "Not in the Commodore documents"
    Every ECS Agnus reads `$20` (PAL) or `$30` (NTSC). A "rev 5" that reads `$22` or `$31` is not known to exist. Bit 12 (the `$10`) tells whether the machine is NTSC as built or as set by the PAL/NTSC pin; it does not follow the PAL bit of BEAMCON0.
    Source: [WinUAE, custom.cpp lines 2530 to 2566](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2530-L2566).

### BEAMCON0, `$DFF1DC`, write

| Bit | Name | Meaning |
|---|---|---|
| 15 | | Not used |
| 14 | HARDDIS | Switch off the fixed limits of vertical and horizontal blank (the fixed limits of the display window) |
| 13 | LPENDIS | 0: with the light pen enabled (BPLCON0 bit 3), VPOSR and VHPOSR read the latched pen position. 1: they always read the beam counters |
| 12 | VARVBEN | Take vertical blank from VBSTRT and VBSTOP. Also switches off the fixed vertical stop of the display window |
| 11 | LOLDIS | Switch off the change between long and short lines |
| 10 | CSCBEN | Send the programmable composite sync out on the horizontal sync pin and the programmable composite blank out on the vertical sync pin. Bits 9 and 8 win over this bit |
| 9 | VARVSYEN | Take vertical sync from VSSTRT and VSSTOP. It starts and stops at horizontal position HSSTRT on short pictures and at HCENTER on long pictures |
| 8 | VARHSYEN | Take horizontal sync from HSSTRT and HSSTOP |
| 7 | VARBEAMEN | Use HTOTAL and VTOTAL as the ends of the line and the picture. Also switches off the fixed display window limits in both directions |
| 6 | DUAL | Run the horizontal comparisons from the second horizontal counter (ultra-high-resolution feature) |
| 5 | PAL | 1: PAL line and picture counts. 0: NTSC. With VARBEAMEN = 1 this bit switches off the long and short line change |
| 4 | VARCSYEN | Take composite sync from the programmable registers |
| 3 | BLANKEN | Composite blank goes out on the composite sync pin |
| 2 | CSYTRUE | Polarity of the composite sync pin |
| 1 | VSYTRUE | Polarity of the vertical sync pin |
| 0 | HSYTRUE | Polarity of the horizontal sync pin |

Source: bit names from the Hardware Reference Manual, appendix C, "New BEAMCON0 Register"; the meanings from the AA specification, entry BEAMCON0, which describes the same bits at more length. Details of what each bit does to the counters are on the [Agnus beam counters and DMA](../chips/agnus/beam-and-dma.md) page.

!!! info "Not in the Commodore documents"
    After reset BEAMCON0 holds `$0020` (PAL bit set) on a PAL machine and `$0000` on an NTSC machine. An OCS Agnus has no such register and ignores the write.
    Source: [WinUAE, custom.cpp line 7044](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7044), [WinUAE, custom.cpp lines 3555 to 3575](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3555-L3575).

### The programmable beam registers

All write only, all in Agnus. Source: Hardware Reference Manual, appendix C, "Multi-Sync and Bi-Sync Monitors"; the AA specification, entries HTOTAL and VTOTAL.

| Address | Name | Value | Meaning |
|---|---|---|---|
| `$DFF1C0` | HTOTAL | bits 7 to 0 = h8 to h1, in colour clocks (280 ns) | The line has this many colour clocks plus 1. When long lines are on, every other line has one more |
| `$DFF1C2` | HSSTOP | as HTOTAL | Colour clock where horizontal sync ends |
| `$DFF1C4` | HBSTRT | as HTOTAL | Colour clock where horizontal blank starts |
| `$DFF1C6` | HBSTOP | as HTOTAL | Colour clock where horizontal blank ends |
| `$DFF1DE` | HSSTRT | as HTOTAL | Colour clock where horizontal sync starts |
| `$DFF1E2` | HCENTER | as HTOTAL | Colour clock where vertical sync changes on a long picture |
| `$DFF1C8` | VTOTAL | bits 10 to 0 = line number | The line at which the line counter goes back to 0. A picture has this many lines plus 1; with interlace on, the long picture has plus 2 |
| `$DFF1CA` | VSSTOP | line number | Line where vertical sync ends |
| `$DFF1CC` | VBSTRT | line number | Line where vertical blank starts |
| `$DFF1CE` | VBSTOP | line number | Line where vertical blank ends |
| `$DFF1E0` | VSSTRT | line number | Line where vertical sync starts |

HTOTAL and VTOTAL act only when VARBEAMEN is 1. The manual gives this rule for a usable composite sync: put HCENTER half a line after HSSTRT, HBSTOP at (HSSTOP - HSSTRT) before HCENTER, and HBSTRT at (HSSTOP - HSSTRT) before HSSTRT.

The three line rates the system software sets up (appendix C, same section):

| Name | Lines per two pictures | Colour clocks per line |
|---|---|---|
| NTSC | 525 | 227.5 |
| PAL | 625 | 227.5 |
| VGA | 525 | 114.0 |

### BPLCON0, `$DFF100`, write

Bits 15 to 8 and 3 to 1 are as in OCS. New:

| Bit | Name | Chip | Meaning |
|---|---|---|---|
| 7 | UHRES | Agnus | Switch on the ultra-high-resolution pointers. Also switches off the fixed display window limits |
| 6 | SHRES | Agnus, Denise | SuperHires: 35 ns pixels. HIRES (bit 15) must be 0 |
| 5 | BPLHWRM | Agnus | Named in the manual without a meaning. The AA specification has a bit of this name in BPLHSTOP instead |
| 4 | SPRHWRM | Agnus | The same, for SPRHSTOP |
| 0 | ENBPLCN3 | Denise | 1: the bits of BPLCON3 act. 0: they are held at 0 (the AA specification calls this bit ECSENA) |

Source: Hardware Reference Manual, appendix C, "SuperHires Mode" and "Genlock Extensions"; the AA specification, entry BPLCON0, for UHRES and ECSENA.

!!! info "Not in the Commodore documents"
    Which chip keeps which of the low bits of BPLCON0:

    - OCS Agnus: ignores bits 7 to 4.
    - ECS Agnus: keeps bits 7 and 6, ignores bits 5 and 4.
    - OCS Denise: ignores bits 7 to 4 and bit 0.
    - ECS Denise: keeps bit 6 and bit 0, ignores bits 7, 5 and 4.

    Source: [WinUAE, custom.cpp lines 3674 to 3682](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3674-L3682), [WinUAE, drawing.cpp lines 3503 to 3510](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3503-L3510).

### BPLCON2, `$DFF104`, write

Bits 6 to 0 are as in OCS. New, all in Denise:

| Bit | Name | Meaning |
|---|---|---|
| 14 to 12 | ZDBPSEL2 to ZDBPSEL0 | Which bitplane drives the genlock key pin when ZDBPEN is 1 (0 = plane 1) |
| 11 | ZDBPEN | The genlock key pin follows the chosen bitplane |
| 10 | ZDCTEN | The genlock key pin follows bit 15 of the colour register in use, instead of "colour 0 is see-through" |
| 9 | KILLEHB | Switch off half-bright mode, so six planes give 64 colour numbers |

Source: Hardware Reference Manual, appendix C, "Genlock Extensions"; the AA specification, entry BPLCON2, for the meanings.

!!! info "Not in the Commodore documents"
    An OCS Denise keeps only bits 6 to 0 of BPLCON2. An ECS Denise keeps bit 15 of each colour register (the key bit for ZDCTEN); an OCS Denise keeps only bits 11 to 0.
    Source: [WinUAE, custom.cpp lines 1166 to 1184](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1166-L1184), [WinUAE, custom.cpp lines 4262 to 4264](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4262-L4264).

### BPLCON3, `$DFF106`, write

| Bit | Name | Meaning |
|---|---|---|
| 5 | BRDRBLNK | The border around the display window is black (blanked) instead of colour 0 |
| 4 | BRDNTRAN | The border is not see-through for a genlock |
| others | | Not used in ECS |

Both act only while BPLCON0 bit 0 is 1. Source: Hardware Reference Manual, appendix C, "Genlock Extensions".

!!! info "Not in the Commodore documents"
    The ECS Denise also has bit 0 of BPLCON3 (EXTBLKEN in the AA specification): with it and BPLCON0 bit 0 both 1, Denise's blanking is the programmable one, not the one from its own fixed positions.
    Source: [WinUAE, drawing.cpp lines 3270 to 3274](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3270-L3274), [WinUAE, custom.cpp lines 1166 to 1184](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1166-L1184).

### DIWHIGH, `$DFF1E4`, write

| Bit | Name | Chip | Meaning |
|---|---|---|---|
| 13 | H8 | Denise | Display window horizontal stop, top bit |
| 10 to 8 | V10 to V8 | Agnus | Display window stop line, top 3 bits |
| 5 | H8 | Denise | Display window horizontal start, top bit |
| 2 to 0 | V10 to V8 | Agnus | Display window start line, top 3 bits |
| others | | | Write as 0 |

Source: Hardware Reference Manual, appendix C, "Display Window Specification". The manual's table labels bits 2 to 0 "vertical stop" a second time; the AA specification's drawing of the same register marks the low byte as start and the high byte as stop.

Rule of use, from the same section and from the AA specification, section 2, "Compatibility":

- A write to DIWSTRT or DIWSTOP puts the window back on the OCS rule (the missing top bits are made up as in [OCS](ocs.md)).
- A write to DIWHIGH after them makes all the top bits come from DIWHIGH.

!!! info "Not in the Commodore documents"
    The ECS Agnus has one more line bit than the table shows: bits 3 and 11 of DIWHIGH are a fourth top bit (V11) of the start and stop line. Alice does not have them. Each chip takes its own half of DIWHIGH: the line bits need an ECS Agnus, the horizontal bits need an ECS Denise.
    Source: [WinUAE, custom.cpp lines 2286 to 2296](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2286-L2296), [WinUAE, drawing.cpp lines 2725 to 2731](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L2725-L2731).

### SPRxCTL, `$DFF142` and every 8 up to `$DFF17A`, write

Bits 15 to 8, 7, 2, 1 and 0 are as in OCS. New:

| Bit | Name | Meaning |
|---|---|---|
| 4 | SHSH1 | Horizontal start, one step of 70 ns (half a low-resolution sprite step). Use only in SuperHires mode |
| 3 | SHSH0 | Horizontal start, one step of 35 ns. Not built in ECS |

Source: Hardware Reference Manual, appendix C, "SuperHires 70ns Sprite Positioning".

!!! info "Not in the Commodore documents"
    - In the ECS Denise only sprites 0 to 3 have bit 4. Sprites 4 to 7 ignore it.
    - The ECS Agnus also has bits 6 and 5 of SPRxCTL: bit 6 is bit 9 of the sprite's start line, bit 5 is bit 9 of its stop line. The AA specification lists the two bits (SV9, EV9) for AGA; the Hardware Reference Manual does not list them for ECS.

    Source: [WinUAE, drawing.cpp lines 2988 to 2993](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L2988-L2993), [WinUAE, custom.cpp lines 4112 to 4122](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4112-L4122).

### Blitter: BLTCON1 bit 7, BLTCON0L, BLTSIZV, BLTSIZH

| Register | Bits | Meaning |
|---|---|---|
| BLTCON1 `$DFF042` bit 7, DOFF | 1 bit | The blitter runs as usual, with the D slot, but puts nothing into memory |
| BLTCON0L `$DFF05A` | bits 7 to 0 | Writes the logic function (low 8 bits of BLTCON0) and leaves the high 8 bits as they are |
| BLTSIZV `$DFF05C` | bits 14 to 0 = height in lines | Does not start the blitter |
| BLTSIZH `$DFF05E` | bits 10 to 0 = width in words | Starts the blitter |

BLTSIZV is written first, then BLTSIZH. BLTSIZV keeps its value, so a second job of the same height needs only BLTSIZH. The old BLTSIZE still works. The largest job is 32768 by 32768 pixels.

Source: Hardware Reference Manual, appendix C, "Big Blits" and "Other ECS Modifications"; the AA specification, entries BLTCON1 (DOFF: the D slot is used but the data lines are left alone) and BLTSIZV. More on the [Blitter](../chips/agnus/blitter.md) page.

### COPCON, `$DFF02E`

Still one bit, CDANG, bit 1. With CDANG = 1 the ECS copper may write every register; in OCS it opened only `$DFF040` to `$DFF07E`. The table is in the [Register list](../reference/register-list.md).

### DENISEID, `$DFF07C`, read

The low 8 bits read `$FC`. The high 8 bits are reserved. Source: Hardware Reference Manual, appendix C, "Determining Chip Revisions".

!!! info "Not in the Commodore documents"
    The whole word reads `$FFFC` on an ECS Denise.
    Source: [WinUAE, custom.cpp lines 2339 to 2359](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2339-L2359).

### STRLONG, `$DFF03E`

Agnus sends this strobe to Denise in a refresh slot of each long line. With LOLDIS = 1 in BEAMCON0 there are no long lines and the strobe is not sent. Source: Hardware Reference Manual, appendix C, "Other ECS Modifications"; appendix A, STRLONG.

## New display modes

### SuperHires

Source: Hardware Reference Manual, appendix C, "SuperHires Mode" and "SuperHires Mode and Denise Color Registers".

- Set by SHRES (BPLCON0 bit 6) with HIRES = 0.
- 35 ns pixels: twice the high-resolution rate, four times the low-resolution rate. About 1280 pixels across a normal picture.
- 1 or 2 bitplanes. Two SuperHires planes use as much memory time as four high-resolution planes.
- HAM does not work with it. Dual playfield, interlace and the light pen do.
- Sprite pixels are 70 ns wide in this mode (140 ns in the other two), and sprites can be placed in 70 ns steps (SPRxCTL bit 4). Source for the width: the AA specification, entry BPLCON3, table of SPRES, row "ECS defaults".

**Colours in SuperHires.** Each colour has only 2 bits each of red, green and blue, so 64 colours to choose from. The four bitplane colours are spread over colour registers 0 to 15, and the four sprite colours over registers 16 to 31, in this way. Call the 2-bit red, green and blue values of bitplane colour n (n = 0 to 3) Rn, Gn, Bn. Then register number (4 × i + j), for i and j from 0 to 3, must hold:

| Register bits | Holds |
|---|---|
| 11, 10 | Rj |
| 9, 8 | Ri |
| 7, 6 | Gj |
| 5, 4 | Gi |
| 3, 2 | Bj |
| 1, 0 | Bi |

Example: register 1 (i = 0, j = 1) holds R1 in bits 11 and 10, R0 in bits 9 and 8, G1 in 7 and 6, G0 in 5 and 4, B1 in 3 and 2, B0 in 1 and 0. Registers 16 to 31 follow the same rule for the four sprite colours. The manual gives this as a full table of all 32 registers; the rule above is that table in short form.

### Productivity and other line rates

With the programmable beam registers and a monitor that can follow, the set gives 640 by 480 without interlace, in up to 4 colours out of 64. The VGA line rate in the table above (114 colour clocks per line) is the one used for it; 4 colours out of 64 is the same colour limit as SuperHires. Source: Hardware Reference Manual, appendix C, "New Monitor Scan Rates"; chapter 1.

A genlock works only at the PAL and NTSC line rates (appendix C, "Genlock Extensions").

### PAL and NTSC by software

The PAL bit of BEAMCON0 changes the line and picture counts between PAL and NTSC without changing the chip. Source: Hardware Reference Manual, appendix C, "New BEAMCON0 Register". The clock crystal on the board stays what it is; see [PAL and NTSC](pal-and-ntsc.md).

### Border and genlock controls

Four new ways to drive the genlock key pin and the border: any colour register can be see-through (ZDCTEN and bit 15 of the colour), one bitplane can be the key (ZDBPEN), the border can be blanked (BRDRBLNK), the border can be made not see-through (BRDNTRAN). Source: Hardware Reference Manual, appendix C, "New Genlock Capabilities".

## Limits

| Limit | OCS | ECS | Source |
|---|---|---|---|
| Chip memory | 512 KB | 1 MB (8372A) or 2 MB (8372B, 8375) | Hardware Reference Manual, chapter 1; Big Book of Amiga Hardware |
| Largest blitter job | 1024 × 1024 | 32768 × 32768 | appendix C, "Big Blits" |
| Line counter | 9 bits | 11 bits | appendix C, VPOSR |
| Display window | top bits made up | top bits in DIWHIGH | appendix C, "Display Window Specification" |
| Pixel rates | 140 ns, 70 ns | 140 ns, 70 ns, 35 ns | appendix C, "SuperHires Mode" |
| Bitplanes | 6 low resolution, 4 high resolution | the same, and 2 SuperHires | the same |
| Colour registers | 32 of 12 bits | 32 of 12 bits, plus a key bit (bit 15) | appendix C; box under BPLCON2 above |
| Sprites | 8, 16 pixels wide | the same | no change listed in appendix C |
| Sound, disk, serial | | no change | Paula is the same chip |

## Sources

- Amiga Hardware Reference Manual, appendix C, "Enhanced Chip Set": [first page](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html); "New Monitor Scan Rates": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node009e.html); "New Genlock Capabilities": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node009f.html); "Determining Chip Revisions": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html); "SuperHires Mode": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a3.html); "SuperHires Mode and Denise Color Registers": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a4.html); "SuperHires 70ns Sprite Positioning": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a5.html); "Multi-Sync and Bi-Sync Monitors": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a6.html); "New BEAMCON0 Register": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a7.html); "Display Window Specification": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a8.html); "Genlock Extensions": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a9.html); "Big Blits": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00aa.html); "Other ECS Modifications": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00ab.html); "Interpretational Differences": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00ac.html); "ECS Registers": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00ad.html).
- Amiga Hardware Reference Manual, chapter 1, "Amiga Memory System": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html). Appendix A, STRLONG: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0042.html). Appendix B: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html). Appendix J, "Fat Agnus Pin Assignment": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html).
- "Specification for the Advanced Amiga (AA) Chip Set", Commodore, as retyped in 1993; it carries the ECS registers too, marked "h": [file](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc).
- Big Book of Amiga Hardware, "Agnus": [page](https://bigbookofamigahardware.com/bboah/product.aspx?id=1478). "Denise": [page](https://bigbookofamigahardware.com/bboah/product.aspx?id=1487).
- Amiga Hardware Database: [A500](https://amiga.resource.cx/mod/a500.html), [A2000](https://amiga.resource.cx/mod/a2000.html), [A3000](https://amiga.resource.cx/mod/a3000.html), [A600](https://amiga.resource.cx/mod/a600.html).
