# Denise and Lisa

Denise is the video output chip. It takes the bitplane words and sprite words that [Agnus](../agnus/index.md) fetches from chip memory, turns them into a stream of dots, decides which object is in front at each dot, looks the result up in the colour registers and drives the red, green and blue pins. It also holds the collision detector and the four mouse counters.

Denise does not read memory itself and has no address bus. It sees only the 16-bit data bus and the 8-bit register address bus (RGA) that Agnus drives. Every bitplane or sprite word reaches Denise as a write to one of its registers.

This page covers all three generations: the first Denise, the ECS Denise, and Lisa of the AGA set. Sprites have their own page: [Sprites](sprites.md). When the bitplane words are fetched, and from where, is on [Beam counters and DMA](../agnus/beam-and-dma.md) and [Memory access slots](../../components/memory-access-slots.md).

Short names for the sources are used after each section. The full list with links is at the end.

## Versions

| Name | Chip number | Commodore part number | Machines | Chip set | Source |
|------|-------------|-----------------------|----------|----------|--------|
| Denise (first version, also sold under the name Daphne) | 8362 R5 | not given | Early Amiga 1000, NTSC | [OCS](../../chipsets/ocs.md) | BBoAH Denise, BBoAH Daphne |
| Denise | 8362 R6 | 252126-01 | Amiga 1000 | OCS | BBoAH Denise |
| Denise | 8362 R8 | 252126-02 | Amiga 500, 1000, 2000, CDTV | OCS | BBoAH Denise |
| ECS Denise (also called Super Denise, HiRes Denise) | 8373 R4 | 390433-02 | Amiga 500 Plus, 2000, 3000 | [ECS](../../chipsets/ecs.md) | BBoAH Denise |
| ECS Denise | 8373 R4 | 391061-01 and 391081-01 | Amiga 600 | ECS | BBoAH Denise |
| Lisa | 1204 R0, 1207 R0, 4203 R2 | 391227-01 | Amiga 4000 (1204 R0). The catalogue gives "AA3000" for 1207 R0 and no machine for 4203 R2 | [AGA](../../chipsets/aga.md) | BBoAH Lisa |

The Hardware Reference Manual names the ECS Denise "8373-R3" and the first Denise "8362" (HRM appendix C). The catalogue lists revision R4 for the 8373. Both are given here; no test has been run to see which revisions were sold.

What differs between the versions:

| Feature | 8362 R5 | 8362 R6, R8 | 8373 | Lisa |
|---------|---------|-------------|------|------|
| Bitplanes | 6 | 6 | 6 | 8 |
| Colour registers | 32, 12 bits | 32, 12 bits | 32, 12 bits | 256, 24 bits plus one genlock bit |
| Extra half-bright | no | yes | yes, can be switched off (KILLEHB) | yes, can be switched off |
| Hold-and-modify | 6 planes, low resolution only | same | same | 6 or 8 planes, every resolution |
| Dual playfield | 3 + 3 planes | same | same | 4 + 4 planes |
| Dot widths | 140 ns, 70 ns | same | 140 ns, 70 ns, 35 ns (SuperHires, 2 planes) | 140 ns, 70 ns, 35 ns, up to 8 planes |
| Identity register at `$DFF07C` | none | none | low byte `$FC` | low byte `$F8` |
| Display window | 8-bit start and stop with fixed top bits | same | DIWHIGH gives the top bits | DIWHIGH also gives 70 ns and 35 ns steps |
| Sprite width | 16 dots | 16 dots | 16 dots | 16, 32 or 64 dots |
| Sprites outside the display window | no | no | no | yes (BRDRSPRT) |
| Genlock: border and key choices | none | none | BPLCON2 and BPLCON3 bits | same, plus one bit per colour |

Sources: the "no EHB" note for the 8362 R5 is from BBoAH Denise. The rest of the table is from HRM chapter 3, HRM appendix C and the AA specification, as detailed in the sections below.

The catalogue says the ECS Denise works only together with an ECS Agnus (8372 or 8375 series).

!!! info "Not in the Commodore documents"
    An ECS Denise beside an OCS Agnus is a working set: the two chips are told apart separately by software, and each brings its own new registers. The catalogue's statement above disagrees; this page follows the working reference code. See [Mixed sets](../../chipsets/mixed-sets.md).
    Source: [WinUAE, include/custom.h lines 36 to 44](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/include/custom.h#L36-L44).

Which machines carry Lisa: the Amiga 1200, Amiga 4000 and CD32 have the AGA set (Wikipedia, "Amiga Advanced Graphics Architecture"). The chip number of Lisa in the Amiga 1200 and CD32 was not found in an opened source. Not known; a board photo or the service manual of each machine would settle it.

Machine pages: [Machines](../../machines/index.md).

## Pins

Denise 8362 and ECS Denise 8373, 48 pins. Source: HRM appendix J, "Denise Pin Assignment".

| Pin | Name | Direction | Meaning |
|-----|------|-----------|---------|
| 1-7 | D6-D0 | in/out | Data bus bits 6 down to 0 (pin 1 is D6) |
| 8 | M1H | in | Mouse port 1, horizontal pair, two signals taking turns |
| 9 | M0H | in | Mouse port 0, horizontal pair |
| 10-17 | RGA8-RGA1 | in | Register address bus (pin 10 is RGA8) |
| 18 | BURST* | out | Colour burst gate for the composite video circuit |
| 19 | VCC | in | +5 V |
| 20-23 | R0-R3 | out | Red, 4 bits |
| 24-27 | B0-B3 | out | Blue, 4 bits |
| 28-31 | G0-G3 | out | Green, 4 bits |
| 32 | /CSYNC | in | Composite sync |
| 33 | ZD* | out | Background indicator for a genlock: says "this dot is background" |
| 34 | not connected (8362) / CDAC (8373) | in | On the ECS Denise this is the CDAC clock |
| 35 | 7M | in | 7.15909 MHz clock (NTSC value; the manual gives only this one) |
| 36 | CCK | in | Colour clock |
| 37 | VSS | in | Ground |
| 38 | M0V | in | Mouse port 0, vertical pair |
| 39 | M1V | in | Mouse port 1, vertical pair |
| 40-48 | D15-D7 | in/out | Data bus bits 15 down to 7 (pin 40 is D15) |

Denise has no reset pin and no chip-select pin. A register is addressed when its number is on RGA8-RGA1.

Lisa pins: the AA specification names some of them in passing: a reset input (RST), 8 bits per colour out, the ZD pin, an SOG output, a BLANK output, 14 MHz and SCLK clock outputs that Alice uses, and a serial mouse input (MDAT, with an MLD output that loads an outside shift register). A full pin list was not found in an opened source. Not known; the Amiga 1200 or Amiga 4000 schematic would settle it.

## Clocks and dot widths

| Name | Width of one dot | Dots per colour clock | Source |
|------|------------------|-----------------------|--------|
| Low resolution (Lores) | 140 ns | 2 | HRM appendix A, BPLCON0 ("HIRES = 70 ns pixels"); AA spec, SPRES table |
| High resolution (Hires) | 70 ns | 4 | same |
| SuperHires (ECS Denise and Lisa) | 35 ns | 8 | HRM appendix C, "SuperHires Mode" |

One colour clock (CCK) is one memory cycle of about 280 ns (HRM chapter 6, "Blitter Operations and System DMA"). The crystal and the dividers are on [PAL and NTSC](../../chipsets/pal-and-ntsc.md).

Horizontal positions in the Denise registers (display window, sprite start) count low resolution dots. A sprite is shown one dot after its position, see [One dot after HSTART](sprites.md#one-dot-after-hstart). The beam counter that the processor reads in VHPOSR counts colour clocks, so one step there is two low resolution dots (HRM chapter 8, "Reading the Light Pen Registers").

How Denise keeps its own horizontal counter in step with Agnus: the manual says only that Agnus puts one of the strobe addresses STREQU, STRVBL or STRHOR on the register address bus in the first refresh slot of every line, and STRLONG in the second refresh slot of a long (228 colour clock) NTSC line, and that Denise receives all four (HRM appendix A, "STREQU, STRHOR, STRLONG, STRVBL"). The exact dot at which Denise's counter is set by the strobe is not given. Not known; a logic analyser trace of RGA and the video pins on a real machine would settle it.

## Registers

All addresses are `$DFF000` plus the offset. "Set" says where the register or the change first appears. Denise acts on these registers; several are also read by Agnus at the same time (marked "also Agnus").

| Offset | Name | Access | Set | Meaning |
|--------|------|--------|-----|---------|
| `$00A` | JOY0DAT | read | OCS | Mouse and joystick counters, port 0 |
| `$00C` | JOY1DAT | read | OCS | Mouse and joystick counters, port 1 |
| `$00E` | CLXDAT | read, clears on read | OCS | Collision bits |
| `$036` | JOYTEST | write | OCS | Loads the upper 6 bits of all four mouse counters |
| `$038` | STREQU | strobe | OCS | Line strobe during vertical blank with equalising pulses |
| `$03A` | STRVBL | strobe | OCS | Line strobe during vertical blank |
| `$03C` | STRHOR | strobe | OCS | Line strobe on other lines (also Paula) |
| `$03E` | STRLONG | strobe | OCS | Marks a long line |
| `$07C` | DENISEID (LISAID) | read | ECS | Identity |
| `$08E` | DIWSTRT | write | OCS | Display window start (also Agnus) |
| `$090` | DIWSTOP | write | OCS | Display window stop (also Agnus) |
| `$098` | CLXCON | write | OCS | Collision control |
| `$100` | BPLCON0 | write | OCS, more bits in ECS and AGA | Number of planes, resolution, modes (also Agnus) |
| `$102` | BPLCON1 | write | OCS, wider in AGA | Scroll delay |
| `$104` | BPLCON2 | write | OCS, more bits in ECS and AGA | Priorities, genlock keys |
| `$106` | BPLCON3 | write | ECS, more bits in AGA | Border, colour bank, sprite resolution |
| `$10C` | BPLCON4 | write | AGA | Colour number masks |
| `$10E` | CLXCON2 | write | AGA | Collision control for planes 7 and 8 |
| `$110`-`$11A` | BPL1DAT-BPL6DAT | write | OCS | Bitplane data, one register per plane, 2 bytes apart |
| `$11C`, `$11E` | BPL7DAT, BPL8DAT | write | AGA | Bitplane data for planes 7 and 8 |
| `$140`-`$17E` | SPRxPOS, SPRxCTL, SPRxDATA, SPRxDATB | write | OCS | Sprites, see [Sprites](sprites.md) (POS and CTL also Agnus) |
| `$180`-`$1BE` | COLOR00-COLOR31 | write (read on AGA with RDRAM) | OCS | Colour table |
| `$1C4` | HBSTRT | write | AGA for Lisa | Programmed horizontal blank start (also Agnus/Alice) |
| `$1C6` | HBSTOP | write | AGA for Lisa | Programmed horizontal blank stop (also Agnus/Alice) |
| `$1E4` | DIWHIGH | write | ECS | Top bits of the display window (also Agnus) |
| `$1FC` | FMODE | write | AGA | Width of bitplane and sprite data, scan doubling (also Alice) |

Sources: HRM appendix B for the OCS and ECS rows; HRM appendix C, "ECS Registers"; AA spec section 3 for BPLCON4, CLXCON2, BPL7DAT, BPL8DAT, FMODE and the chip columns of HBSTRT and HBSTOP. The AA specification prints `$10C` for CLXCON2 in its alphabetical list and `$10E` in its address list; `$10E` is used here because `$10C` is BPLCON4 in both lists.

HRM appendix A marks DIWSTRT and DIWSTOP as Agnus registers only; HRM appendix C and the AA specification mark them as Agnus and Denise. Both chips need them: Agnus for the lines on which bitplanes are fetched, Denise for where the picture is cut off left and right.

The complete list of all chips' registers is on [Register list](../../reference/register-list.md).

### BPLCON0, `$DFF100`, write

| Bit | Name | Set | Meaning |
|-----|------|-----|---------|
| 15 | HIRES | OCS | 1 = high resolution dots (70 ns). Must be 0 when SHRES is 1 on ECS |
| 14-12 | BPU2-BPU0 | OCS | Number of bitplanes in use, 0 to 6. Value 7 is "not used" in the manual. On AGA, together with BPU3, 0 to 8 |
| 11 | HOMOD (HAM) | OCS | 1 = hold-and-modify |
| 10 | DBLPF (DPF) | OCS | 1 = dual playfield |
| 9 | COLOR | OCS | 1 = colour burst on for composite video. Does not change the RGB pins. Only the Amiga 1000 has colour composite output on the board |
| 8 | GAUD | OCS | Genlock audio enable. This level appears on the ZD pin during blanking |
| 7 | UHRES | ECS | Ultra high resolution pointers on (an Agnus function for outside video memory) |
| 6 | SHRES | ECS | 1 = SuperHires dots (35 ns) |
| 5 | BPLHWRM | ECS only | Named in the manual without a description |
| 5 | BYPASS | AGA | 1 = the 8-bit plane value skips the colour table and appears on the 8 red pins |
| 4 | SPRHWRM | ECS only | Named in the manual without a description |
| 4 | BPU3 | AGA | Top bit of the bitplane count; `1000` binary = 8 planes |
| 3 | LPEN | OCS | Light pen enable (acts in Agnus) |
| 2 | LACE | OCS | Interlace enable (acts in Agnus) |
| 1 | ERSY | OCS | External sync: the sync pins of Agnus become inputs |
| 0 | ENBPLCN3 (ECSENA on AGA) | ECS | 1 = the border and blank bits of BPLCON3 take effect. See BPLCON3 |

All 16 bits are written together; there is no set-and-clear scheme. LPEN, LACE and ERSY are cleared at power-up. The AGA bits BYPASS, BPU3 and ECSENA are 0 after reset.

Sources: HRM appendix A, "BPLCON0, BPLCON1, BPLCON2, BPLCON3"; HRM chapter 3, "Summary of Playfield Registers" and "Enabling the Color Display"; HRM appendix C, "SuperHires Mode" and "Genlock Extensions"; AA spec, BPLCONx entry.

What the modes need:

| Mode | Condition | Source |
|------|-----------|--------|
| Hold-and-modify, 6 planes (OCS, ECS) | HOMOD = 1, DBLPF = 0, HIRES = 0, BPU = 5 or 6 | HRM chapter 3, "Hold-And-Modify Mode" |
| Hold-and-modify, 6 planes (AGA) | HOMOD = 1, BPU = 6, any resolution | AA spec section 2 |
| Hold-and-modify, 8 planes (AGA) | HOMOD = 1, BPU = 8, any resolution | AA spec section 2 |
| Extra half-bright (OCS, ECS) | HOMOD = 0, DBLPF = 0, BPU = 6 | HRM chapter 3, "Color Selection in Extra Half Brite (EHB) Mode" |
| Extra half-bright (AGA) | SHRES = HIRES = HOMOD = DBLPF = 0, BPU = 6, KILLEHB = 0 | AA spec section 2 |
| Dual playfield | DBLPF = 1 | HRM chapter 3, "Activating Dual-Playfield Mode" |
| SuperHires (ECS) | SHRES = 1, HIRES = 0, BPU = 1 or 2, not with hold-and-modify | HRM appendix C, "SuperHires Mode" |

Limits on OCS and ECS: at most 4 planes in high resolution (HRM chapter 3, "Selecting Horizontal and Vertical Resolution"), at most 2 in SuperHires.

!!! info "Not in the Commodore documents"
    - The first Denise takes no notice of BPLCON0 bits 7 to 4 and bit 0. The ECS Denise takes no notice of bits 7, 5 and 4, so UHRES, BPLHWRM and SPRHWRM change nothing inside Denise.
    - BPU = 7 on OCS and ECS in low resolution: Agnus fetches only planes 1 to 4, and Denise works as in the six-plane modes, so half-bright applies unless HOMOD or DBLPF is set. Planes 5 and 6 then show whatever was last written to BPL5DAT and BPL6DAT.
    - More planes than the resolution allows: Denise shows no planes at all, only the background. That is 5 or more planes in high resolution and 3 or more in SuperHires on OCS and ECS. On AGA the limit depends on the bitplane width in FMODE: with 16-bit fetches the limits are the same as on ECS; with 32-bit fetches SuperHires allows 4 planes; with 64-bit fetches there is no limit below 8.
    - HOMOD and DBLPF both 1 on OCS and ECS: the hold-and-modify logic is used, fed with the colour number that the dual playfield logic produced. In SuperHires on the ECS Denise the DBLPF bit is not acted on.
    Source: [WinUAE, drawing.cpp lines 3503 to 3511](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3503-L3511), [WinUAE, drawing.cpp lines 3304 to 3316](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3304-L3316), [WinUAE, drawing.cpp lines 3009 to 3013](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3009-L3013), [WinUAE, custom.cpp lines 1036 to 1042](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1036-L1042), [WinUAE, drawing.cpp lines 4588 to 4612](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4588-L4612).

### BPLCON1, `$DFF102`, write

Scroll delay. Each playfield's dots are held back by the given number of dots before they enter the priority logic.

OCS and ECS:

| Bits | Name | Meaning |
|------|------|---------|
| 15-8 | | Not used |
| 7-4 | PF2H3-PF2H0 | Delay of playfield 2 (planes 2, 4, 6), 0 to 15 low resolution dots |
| 3-0 | PF1H3-PF1H0 | Delay of playfield 1 (planes 1, 3, 5), 0 to 15 low resolution dots |

In single playfield use both fields must hold the same value, or the odd and even planes no longer line up. In high resolution the delay still counts 140 ns steps, so the picture moves two high resolution dots per step.

To have something to show in the gap that the delay opens at the left edge, one extra word must be fetched before the normal start. That is set up in Agnus, see [Beam counters and DMA](../agnus/beam-and-dma.md).

Sources: HRM chapter 3, "Horizontal Scrolling" and "Specifying Amount of Delay"; HRM appendix A.

AGA: each playfield has an 8-bit delay PFxH7-PFxH0 where one step is 35 ns. The old four bits are the middle of the new value (old PF1H0 is now PF1H2), so old software gets the same delay as before.

| Bit | 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|-----|----|----|----|----|----|----|---|---|---|---|---|---|---|---|---|---|
| Name | PF2H7 | PF2H6 | PF2H1 | PF2H0 | PF1H7 | PF1H6 | PF1H1 | PF1H0 | PF2H5 | PF2H4 | PF2H3 | PF2H2 | PF1H5 | PF1H4 | PF1H3 | PF1H2 |

Bits 15-8 are 0 after reset. Source: AA spec, BPLCONx entry and "Horizontal Comparators".

### BPLCON2, `$DFF104`, write

| Bit | Name | Set | Meaning |
|-----|------|-----|---------|
| 15 | | | Not used |
| 14-12 | ZDBPSEL2-0 | ECS | Which bitplane drives the ZD pin when ZDBPEN is 1. 0 = plane 1, 7 = plane 8 |
| 11 | ZDBPEN | ECS | 1 = the ZD pin follows the chosen bitplane. Added (OR) to the other ZD sources |
| 10 | ZDCTEN | ECS | 1 = the ZD pin follows the transparency bit of the colour in use, in place of "colour 0 is transparent" |
| 9 | KILLEHB | ECS | 1 = extra half-bright off |
| 8 | RDRAM | AGA | 1 = accesses to the colour table addresses read the table |
| 7 | SOGEN | AGA | 1 = the SOG output pin goes high |
| 6 | PF2PRI | OCS | 1 = playfield 2 in front of playfield 1 |
| 5-3 | PF2P2-PF2P0 | OCS | Place of playfield 2 among the sprite pairs |
| 2-0 | PF1P2-PF1P0 | OCS | Place of playfield 1 among the sprite pairs |

Sources: HRM chapter 7, "Setting the Priority Control Register"; HRM appendix C, "Genlock Extensions"; AA spec, BPLCONx entry. The use of these bits is under "Priority" and "Genlock output" below.

### BPLCON3, `$DFF106`, write, ECS and AGA

| Bit | Name | Set | Value after reset | Meaning |
|-----|------|-----|-------------------|---------|
| 15-13 | BANK2-BANK0 | AGA | 0 | Which block of 32 colours the addresses `$180`-`$1BE` reach |
| 12-10 | PF2OF2-PF2OF0 | AGA | 3 | Offset added to the colour number of playfield 2 in dual playfield |
| 9 | LOCT | AGA | 0 | 1 = colour writes go to the low 4 bits of each part |
| 8 | | | | Not used |
| 7-6 | SPRES1-SPRES0 | AGA | 0 | Sprite dot width, see [Sprites](sprites.md) |
| 5 | BRDRBLNK | ECS | 0 | 1 = the border is blanked (black, no video) in place of colour 0 |
| 4 | BRDNTRAN | ECS | 0 | 1 = the border is not transparent for a genlock (ZD low in the border) |
| 3 | | | | Not used |
| 2 | ZDCLKEN | AGA spec | 0 | 1 = ZD puts out a 14 MHz clock whose falling edge lines up with the 7 MHz video data. Switches all other ZD uses off |
| 1 | BRDRSPRT | AGA | 0 | 1 = sprites are shown outside the display window |
| 0 | EXTBLKEN | AGA spec | 0 | 1 = the BLANK output follows the programmed blank (HBSTRT, HBSTOP and the vertical ones) in place of the fixed one |

Bits 5, 4, 2, 1 and 0 can always be written, but they act only while bit 0 of BPLCON0 (ENBPLCN3, ECSENA) is 1. With that bit 0 the chip behaves as if all five were 0. This lets one screen made for the old set and one made for the new set share a picture: each screen's copper list writes BPLCON0 anyway.

"Border" is everything outside the display window.

The Hardware Reference Manual documents only bits 5 and 4 for the ECS Denise. The AA specification's text on genlock lists ZDCLKEN among the features "added to ECS Denise and carried over to Lisa", so bit 2 may exist on the 8373 as well. Whether bits 2 and 0 exist on the ECS Denise is not known; a test on an 8373 (set the bit, watch the ZD and blank pins) would settle it.

Sources: HRM appendix C, "Genlock Extensions"; AA spec, BPLCONx entry and section 2 "Compatibility".

### BPLCON4, `$DFF10C`, write, AGA only

| Bits | Name | Value after reset | Meaning |
|------|------|-------------------|---------|
| 15-8 | BPLAM7-BPLAM0 | 0 | Exclusive-OR mask for the 8-bit colour number that the bitplanes give |
| 7-4 | ESPRM7-ESPRM4 | 1 | Upper 4 bits of the colour number for even sprites (0, 2, 4, 6) |
| 3-0 | OSPRM7-OSPRM4 | 1 | Upper 4 bits of the colour number for odd sprites (1, 3, 5, 7), and for attached pairs |

With the reset values the sprites use colours 16-31 as on the older chips. Source: AA spec, BPLCONx entry.

### FMODE, `$DFF1FC`, write, AGA only

Shared with Alice. The bits that change what Lisa does:

| Bit | Name | Meaning |
|-----|------|---------|
| 15 | SSCAN2 | Sprite scan doubling on, see [Sprites](sprites.md) |
| 14 | BSCAN2 | Bitplane scan doubling (acts in Alice: which modulo is used on which line) |
| 13-4 | | Not used |
| 3 | SPAGEM | Sprite data width, with SPR32 |
| 2 | SPR32 | Sprite data width |
| 1 | BPAGEM | Bitplane data width, with BPL32 |
| 0 | BPL32 | Bitplane data width |

| BPAGEM | BPL32 | Bits loaded into each BPLxDAT per fetch |
|--------|-------|------------------------------------------|
| 0 | 0 | 16 |
| 0 | 1 | 32 |
| 1 | 0 | 32 |
| 1 | 1 | 64 |

The sprite pair SPAGEM, SPR32 works the same way for SPRxDATA and SPRxDATB. FMODE is cleared by the reset pin. Source: AA spec, FMODE entry and section 2.

## From bitplane words to dots

BPL1DAT to BPL6DAT (BPL8DAT on AGA) are holding registers, one per plane. Agnus writes the fetched words into them; the processor or the copper may write them too.

A write to BPL1DAT is the signal that all planes of this group of dots are in. At that moment every holding register is copied into its shift register, and the shift registers start to send out one bit per dot, highest bit first, so the highest bit is the leftmost dot. This is why Agnus always fetches plane 1 last in each group. Source: HRM appendix A, "BPLxDAT".

Each shift register sends 16 dots per load on OCS and ECS. On AGA a load is 16, 32 or 64 dots as set by FMODE (AA spec, BPLxDAT entry).

The dot rate follows HIRES and SHRES in BPLCON0. After the shift registers, the BPLCON1 delay is applied separately to the odd planes and the even planes.

The time from the first fetch to the first dot on the screen is fixed. The manual gives it as the difference between the display window start and the data fetch start: 4.5 colour clocks. With the horizontal window start `$81` in low resolution dots, half of that is `$40.5` colour clocks; the normal fetch start `$38` is 8.5 colour clocks before it in low resolution (8 for one fetch group, 0.5 for the rest), and `$3C` is 4.5 before it in high resolution. Source: HRM chapter 3, "Telling the System How to Fetch and Display Data".

```mermaid
flowchart LR
    A[Agnus writes BPLxDAT and SPRxDATA/B] --> B[Shift registers, one bit per dot]
    B --> C[Scroll delay BPLCON1]
    C --> D[Priority and collision logic]
    D --> E[Colour table, HAM, half-bright]
    E --> F[Red, green, blue pins]
    D --> G[CLXDAT]
    style A fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style B fill:#E0F7FA,stroke:#00838F,color:#00838F
    style C fill:#E0F7FA,stroke:#00838F,color:#00838F
    style D fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style E fill:#FFF3E0,stroke:#E65100,color:#E65100
    style F fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style G fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
```

!!! info "Not in the Commodore documents"
    - A write to BPL1DAT copies all the holding registers, not only those of the planes switched on in BPU. If the plane count is lowered in the middle of a line, the bits already loaded into the higher planes are still shifted out.
    - A plane above the highest plane count used so far on the line is not drawn, whatever its holding register holds. So a word left in BPL3DAT by an earlier picture is not seen on a line with two planes.
    - On each line, bitplane dots are shown only from the first write to BPL1DAT on that line. Sprites are let through from the same write, one low resolution dot earlier than the bitplanes. On a line with no BPL1DAT write nothing but the border is shown, sprites included (AGA with BRDRSPRT set shows sprites anyway).
    - On the first Denise this "line has started" state is dropped again half a colour clock later if the write falls while the colour burst gate is active. The burst gate is normally active only inside horizontal blanking, so this is not seen in normal use.
    Source: [WinUAE, drawing.cpp lines 3958 to 3966](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3958-L3966), [WinUAE, drawing.cpp lines 3927 to 3955](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3927-L3955), [WinUAE, drawing.cpp lines 3866 to 3880](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3866-L3880), [WinUAE, drawing.cpp lines 3278 to 3294](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3278-L3294), [WinUAE, drawing.cpp lines 6912 to 6914](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L6912-L6914) and [WinUAE, drawing.cpp lines 7017 on](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L7017) (unused planes).

Not known: what happens when BPL1DAT is written by the processor while a group is still being shifted out. A test program that writes BPLxDAT by hand with bitplane DMA off would settle it.

## Display window

The display window is the rectangle in which bitplanes and sprites are shown. Outside it Denise shows the border: colour 0, or black with BRDRBLNK. Sprites are cut off at the window edge too, except on AGA with BRDRSPRT.

Positions are counted from (0,0) at the top left of the whole scanned area, in low resolution dots and single lines, whatever resolution or interlace the bitplanes use. The normal window starts at (`$81`, `$2C`). Source: HRM chapter 3, "Defining the Size of the Display Window".

A sprite whose first dot should lie on window dot `$81` has HSTART `$80`: see [One dot after HSTART](sprites.md#one-dot-after-hstart).

### DIWSTRT `$DFF08E` and DIWSTOP `$DFF090`, write

| Bits | DIWSTRT | DIWSTOP |
|------|---------|---------|
| 15-8 | V7-V0 of the first line | V7-V0 of the line after the last |
| 7-0 | H7-H0 of the first dot | H7-H0 of the dot after the last |

On OCS the missing top bits are fixed:

| Value | Top bit | Range | 
|-------|---------|-------|
| Start, vertical | V8 = 0 | lines 0 to 255 |
| Start, horizontal | H8 = 0 | dots 0 to 255 |
| Stop, vertical | V8 = the opposite of V7 | lines 128 to 383 (`$80` means 128, `$7F` means 383) |
| Stop, horizontal | H8 = 1 | dots 256 to 511 |

Normal values: DIWSTRT `$2C81` for both PAL and NTSC; DIWSTOP `$F4C1` for NTSC (line 244, dot `$1C1`) and `$2CC1` for PAL (line `$12C` = 300, dot `$1C1`).

Sources: HRM appendix A, "DIWHIGH, DIWSTOP, DIWSTRT"; HRM chapter 3, "Setting Display Window Stopping Position", table 3-9.

The picture cannot be wider than the horizontal blanking allows: 368 low resolution dots. Lines inside vertical blanking show nothing: the blank ends at line `$15` (21) on NTSC and `$1D` (29) on PAL. Source: HRM chapter 3, "Maximum Display Window Size".

### DIWHIGH, `$DFF1E4`, write, ECS and AGA

Gives the top bits of all four values directly.

| Bit | ECS | AGA |
|-----|-----|-----|
| 15-14 | 0 | 0 |
| 13 | H8 of stop | H10 of stop (same bit, new name) |
| 12 | 0 | H1 of stop, 70 ns step |
| 11 | 0 | H0 of stop, 35 ns step |
| 10-8 | V10-V8 of stop | V10-V8 of stop |
| 7-6 | 0 | 0 |
| 5 | H8 of start | H10 of start |
| 4 | 0 | H1 of start, 70 ns step |
| 3 | 0 | H0 of start, 35 ns step |
| 2-0 | V10-V8 of start | V10-V8 of start |

On AGA the horizontal bits are renamed so that bit 0 is one 35 ns step: the old H0 is now H2 and the old H8 is H10. The values in DIWSTRT and DIWSTOP keep their weight.

The order of writes matters. A write to DIWSTRT or DIWSTOP puts the chip back to the OCS rule (fixed top bits). A write to DIWHIGH after them replaces the top bits with the written ones. So DIWHIGH must be written last. On AGA the reset pin also clears DIWHIGH.

The Hardware Reference Manual's bit table for DIWHIGH labels bits 2-0 "vertical stop" like bits 10-8; from the layout and from the AA specification bits 2-0 belong to the start.

Sources: HRM appendix C, "Display Window Specification"; AA spec, DIWHIGH entry and section 2 "Compatibility".

!!! info "Not in the Commodore documents"
    The horizontal window is one on/off latch. At every dot the horizontal counter is compared with the start value and then with the stop value. Equal to start switches the window on; equal to stop switches it off; when both are equal at the same dot the window ends up off. Nothing else changes the latch, so a stop value that the counter never reaches leaves the window open into the following lines, and a start value never reached leaves it closed. The first Denise and the ECS Denise compare in low resolution dots; Lisa compares in 35 ns steps.

    In the first Denise the start value always has H8 = 0 and the stop value H8 = 1. The same holds on ECS and AGA until DIWHIGH is written.
    Source: [WinUAE, drawing.cpp lines 5582 to 5587](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5582-L5587), [WinUAE, drawing.cpp lines 7112 to 7117](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L7112-L7117), [WinUAE, drawing.cpp lines 5330 to 5338](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5330-L5338), [WinUAE, drawing.cpp lines 2718 to 2746](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L2718-L2746).

## Colour registers

### OCS and ECS

32 registers, COLOR00 at `$DFF180` to COLOR31 at `$DFF1BE`, 2 bytes apart, write only.

| Bits | Meaning |
|------|---------|
| 15-12 | Not used |
| 11-8 | Red, 0 to 15 |
| 7-4 | Green, 0 to 15 |
| 3-0 | Blue, 0 to 15 |

COLOR00 is the background: it shows where no object is and in the border. With a genlock, the outside video replaces the background. Source: HRM chapter 3, "The Color Table"; HRM appendix A, "COLORxx".

!!! info "Not in the Commodore documents"
    The first Denise stores only bits 11-0 of a colour write. The ECS Denise also stores bit 15: it is the transparency bit of that colour for a genlock (see "Genlock output" below). The colour registers of OCS and ECS cannot be read; a read of their addresses is a read of a write-only register.

    A colour write shows sooner than a write to the other registers. A word that Denise receives in slot H (count as in VHPOSR, for a copper MOVE the slot of its second word) shows from this window dot on:

    | Register written, OCS and ECS | First dot with the new value |
    |-------------------------------|------------------------------|
    | COLORxx | 2H - 8 |
    | BPLCON1, BPLCON2, CLXCON, DIWSTRT, DIWSTOP | 2H - 6 |

    So a colour changed by a copper MOVE whose second word is read at count `$44` changes at window dot `$80`. On AGA a colour change comes one high resolution dot later than on the older chips. The dot numbers were worked out from the order of the steps in the code, with the strobe at count 3 setting the dot counter to 2; they are not measured.
    Source: [WinUAE, drawing.cpp lines 5476 to 5489](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5476-L5489), [WinUAE, drawing.cpp lines 4027 to 4045](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4027-L4045), [WinUAE, drawing.cpp line 4172](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4172-L4172), [WinUAE, drawing.cpp lines 4282 to 4392](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4282-L4392), [FS-UAE, drawing.cpp lines 5432 to 5440](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/drawing.cpp#L5432-L5440).
    Source: [WinUAE, drawing.cpp lines 3851 to 3861](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3851-L3861), [WinUAE, custom.cpp lines 4208 to 4211](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4208-L4211).

### SuperHires colours on the ECS Denise

In SuperHires the ECS Denise can show only 2 bits each of red, green and blue, 64 colours, and software must write the 4 colours of a 2-plane picture in a mixed form into COLOR00-COLOR15, and the sprite colours 16-19 into COLOR16-COLOR31.

Let c0 to c3 be the four wanted colours, each with a 2-bit red, 2-bit green and 2-bit blue part. Register number n (0 to 15) is loaded so that, in each of the three 4-bit fields:

- the upper 2 bits hold that part of colour c(n AND 3),
- the lower 2 bits hold that part of colour c(n divided by 4, whole number).

Example: register 6 has n AND 3 = 2 and n / 4 = 1, so each field holds the part of colour 2 in its upper bits and the part of colour 1 in its lower bits. Registers 0, 5, 10 and 15 hold one colour twice.

The sprite colours 16, 17, 18, 19 are written into registers 16 to 31 by the same rule with n counted from 16.

Source: HRM appendix C, "SuperHires Mode and the Denise Color Registers". The manual gives the tables but not how the chip picks the dots out of these registers. Not known; the likely reason is that two neighbouring 35 ns dots are looked up together as one 70 ns colour number. Lisa does not need this encoding (AA spec, "Color Lookup Table").

### AGA

256 colours of 8 bits red, 8 bits green, 8 bits blue and one transparency bit T. They are reached through the same 32 addresses:

- BANK2-BANK0 in BPLCON3 pick which 32 colours: bank 0 is colours 0-31, bank 1 is 32-63, up to bank 7 for 224-255.
- LOCT in BPLCON3 picks which half of each 8-bit part is written.

| LOCT | Bit 15 | Bits 11-8 | Bits 7-4 | Bits 3-0 |
|------|--------|-----------|----------|----------|
| 0 | T | Red bits 7-4 | Green bits 7-4 | Blue bits 7-4 |
| 1 | not used | Red bits 3-0 | Green bits 3-0 | Blue bits 3-0 |

A write with LOCT = 0 loads the upper half and also copies the same 4 bits into the lower half. So old software that writes `$0F80` gets red `$FF`, green `$88`, blue `$00`. To set a full 24-bit colour, write the upper half with LOCT = 0 first, then the lower half with LOCT = 1.

The T bit exists only in the upper-half write. When ZDCTEN is 1, the ZD pin follows the T bit of the colour being shown.

With RDRAM = 1 in BPLCON2, an access to a colour address reads the table.

Source: AA spec, "Color Lookup Table" and COLORxx entry.

!!! info "Not in the Commodore documents"
    - Every one of the 256 colours has its own T bit.
    - While RDRAM is 1, writes to the colour addresses are ignored.
    - A read with RDRAM = 1 gives the colour picked by BANK in the same layout as a write: with LOCT = 0 the upper halves in bits 11-0 and the T bit in bit 15; with LOCT = 1 the lower halves in bits 11-0. The other bits read 0.
    - A read with RDRAM = 0 gives `$FFFF`.
    Source: [WinUAE, drawing.cpp lines 3812 to 3837](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3812-L3837), [WinUAE, custom.cpp lines 4208 to 4227](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4208-L4227).

## Which colour a dot gets

The plane bits of one dot form a number: plane 1 is bit 0, plane 2 is bit 1, and so on, the highest plane in use being the highest bit. Source: HRM chapter 3, "How Amiga's Video Display is Produced", figures 3-3 and 3-4.

### Single playfield

The number picks the colour register directly: 1 plane gives colours 0-1, 5 planes give 0-31. Number 0 is the background and counts as "no playfield here" for priority: a sprite behind the playfield shows through.

On AGA the 8-bit number is first exclusive-ORed with BPLAM in BPLCON4, then used as the colour number 0-255 (AA spec).

### Extra half-bright

Six planes, HOMOD = 0, DBLPF = 0. Planes 1-5 pick one of COLOR00-COLOR31. When the plane 6 bit is 1, that colour is shown at half brightness. This gives 64 colours. Source: HRM chapter 3, "Color Selection in Extra Half Brite (EHB) Mode". The manual's words are that the register output is "shifted to half-intensity".

!!! info "Not in the Commodore documents"
    - Half brightness is each part of the colour shifted right by one place: on OCS and ECS red, green and blue each go from 4 bits to 3 (15 becomes 7, 1 becomes 0); on AGA each 8-bit part is shifted right by one (255 becomes 127).
    - The first Denise without half-bright (8362 R5) leaves plane 6 out of the colour number in this mode, so the picture uses COLOR00-COLOR31 at full brightness.
    - With KILLEHB set, plane 6 is left out in the same way.
    - On AGA, half-bright is on whenever there are 6 planes, HOMOD = 0, DBLPF = 0 and KILLEHB = 0, in every resolution. The AA specification gives two answers (its section 2 asks for low resolution, its section 5 lists half-bright in high resolution and SuperHires); this page follows the working reference code, which agrees with section 5.
    - On AGA, BPLAM is applied to the plane number first; bit 5 of the result is the half-bright bit and bits 4-0 pick the colour.
    - On AGA, switching half-bright on or off takes effect one high resolution dot later than other mode changes.
    Source: [WinUAE, drawing.cpp lines 4686 to 4693](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4686-L4693), [WinUAE, drawing.cpp lines 4654 to 4662](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4654-L4662), [WinUAE, drawing.cpp lines 3383 to 3383](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3383-L3383), [WinUAE, drawing.cpp lines 4668 to 4672](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4668-L4672), [WinUAE, drawing.cpp lines 3009 to 3013](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3009-L3013), [WinUAE, drawing.cpp lines 3049 to 3058](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3049-L3058).

### Hold-and-modify with 6 planes

Planes 6 and 5 say what to do; planes 4-1 give a 4-bit value.

| Plane 6 | Plane 5 | Result |
|---------|---------|--------|
| 0 | 0 | The value picks COLOR00-COLOR15; that colour is shown |
| 0 | 1 | Take the colour of the dot to the left; replace its blue part with the value |
| 1 | 0 | Take the colour of the dot to the left; replace its red part with the value |
| 1 | 1 | Take the colour of the dot to the left; replace its green part with the value |

With only 5 planes switched on, plane 6 counts as 0, so only "pick a register" and "replace blue" can occur.

Source: HRM chapter 3, "Hold-And-Modify Mode" and table 3-19. Table 3-19 in the manual says the mode needs "bit 10 of BPLCON0 = 1"; that is a misprint for bit 11 (HOMOD), as the text of the same chapter and appendix A show.

On AGA the same 6-plane mode works in all resolutions, and the 4-bit value replaces the upper 4 bits of the 8-bit part (AA spec section 2 gives the same table; where the 4 bits go in the 8-bit part is not spelled out for 6 planes).

!!! info "Not in the Commodore documents"
    - The held colour is set to COLOR00 on every line at the dot where the horizontal display window opens. So the colour "to the left" of the first dot of a line is the background colour.
    - The held colour follows the bitplane dots only. A sprite shown in front of a dot does not change the colour that the next bitplane dot starts from.
    - When HOMOD is switched from 0 to 1 in the middle of a line, the held colour starts as the colour register picked by the last bitplane dot shown.
    - On AGA with 6 planes, the 4-bit value is put into both halves of the 8-bit part (value 9 gives `$99`), so the old 16 steps cover the full range.
    - On AGA, BPLAM is applied to the two control bits and to the number that picks a base colour, but not to the value that replaces a colour part.
    Source: [WinUAE, drawing.cpp lines 5330 to 5338](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5330-L5338), [WinUAE, drawing.cpp lines 3450 to 3457](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3450-L3457), [WinUAE, drawing.cpp lines 3513 to 3515](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3513-L3515), [WinUAE, drawing.cpp lines 7143 to 7149](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L7143-L7149), [WinUAE, drawing.cpp lines 4561 to 4585](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4561-L4585).

### Hold-and-modify with 8 planes (AGA)

HOMOD = 1 and BPU = 8. Planes 2 and 1 say what to do; planes 8-3 give a 6-bit value.

| Plane 2 | Plane 1 | Result |
|---------|---------|--------|
| 0 | 0 | The 6-bit value picks one of 64 base colours; that colour is shown |
| 0 | 1 | Hold red and green, replace the upper 6 bits of blue with the value |
| 1 | 0 | Hold green and blue, replace the upper 6 bits of red |
| 1 | 1 | Hold red and blue, replace the upper 6 bits of green |

The lower 2 bits of the replaced part stay as they were. Source: AA spec section 2. The retyped specification prints "0 1" for the first row as well; it is taken as "0 0" by comparison with the 6-plane table above it, and the working reference code agrees.

!!! info "Not in the Commodore documents"
    Lisa uses the 8-plane form of hold-and-modify when HOMOD = 1 and the plane count is 7 or 8, and the 6-plane form for every lower count. BPLAM is applied to planes 2 and 1 (the control bits) and to the base colour number, not to the 6-bit value that replaces a colour part.
    Source: [WinUAE, drawing.cpp lines 4561 to 4585](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4561-L4585).

### Dual playfield

DBLPF = 1. The odd planes form playfield 1, the even planes playfield 2. Within each, the lowest plane is bit 0.

| Playfield | Planes (lowest first) | Number 0 | Other numbers, OCS and ECS |
|-----------|------------------------|----------|----------------------------|
| 1 | 1, 3, 5 | transparent | COLOR01-COLOR07 |
| 2 | 2, 4, 6 | transparent | COLOR09-COLOR15 (8 + number) |

With fewer planes the playfields are filled in turn: 1 plane = playfield 1 only; 2 = one each; 3 = two and one; up to 6 = three each. In high resolution on OCS and ECS each playfield has at most 2 planes and uses colours 1-3 and 9-11.

Where both playfields are transparent, the background COLOR00 (or a sprite behind them) shows. Where both have a dot, PF2PRI decides which is seen.

Sources: HRM chapter 3, "Bitplane Assignment in Dual-Playfield Mode", "Color Registers in Dual-Playfield Mode", tables 3-10 to 3-12, 3-17, 3-18.

On AGA each playfield can have 4 planes (1, 3, 5, 7 and 2, 4, 6, 8), in every resolution. The colour number of playfield 2 is its own number plus an offset chosen by PF2OF in BPLCON3:

| PF2OF | Offset |
|-------|--------|
| 0 | none |
| 1 | 2 |
| 2 | 4 |
| 3 | 8 (value after reset, same as the older chips) |
| 4 | 16 |
| 5 | 32 |
| 6 | 64 |
| 7 | 128 |

Source: AA spec, BPLCONx entry, PF2OF table. The specification's heading for the table says the offset applies "when playfield 2 has priority in dual playfield mode"; section 2 of the same document says simply that the bits "determine second playfield's offset into the color table".

!!! info "Not in the Commodore documents"
    The offset is added at every dot where playfield 2 is the playfield shown, whatever PF2PRI says. BPLAM is applied after the offset has been added.
    Source: [WinUAE, drawing.cpp lines 4644 to 4652](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4644-L4652).

## Priority

For priority the eight sprites are four pairs: 0-1, 2-3, 4-5, 6-7. Among sprites the order is fixed: sprite 0 is in front, sprite 7 at the back. PF1P and PF2P put each playfield somewhere in that order.

| PF1P or PF2P value | Order, front to back (PF = that playfield) |
|--------------------|---------------------------------------------|
| 0 | PF, sprites 0-1, sprites 2-3, sprites 4-5, sprites 6-7 |
| 1 | sprites 0-1, PF, sprites 2-3, sprites 4-5, sprites 6-7 |
| 2 | sprites 0-1, sprites 2-3, PF, sprites 4-5, sprites 6-7 |
| 3 | sprites 0-1, sprites 2-3, sprites 4-5, PF, sprites 6-7 |
| 4 | sprites 0-1, sprites 2-3, sprites 4-5, sprites 6-7, PF |

PF2PRI decides only which playfield covers the other where both have a dot. Each playfield keeps its own place among the sprites.

Example from the manual: PF2PRI = 1, PF2P = 2, PF1P = 0 gives, front to back: playfield 1, sprites 0-1, sprites 2-3, playfield 2, sprites 4-5, sprites 6-7; and playfield 2 still covers playfield 1 where they overlap and no sprite 0-3 is in front of playfield 2.

In single playfield mode the manual says PF2P (bits 5-3) is the field that places the playfield. PF1P then does nothing.

!!! info "Not in the Commodore documents"
    Where both playfields have a dot, only the one in front (PF2PRI) counts against the sprites. The place of the one behind is not looked at. That can turn the order round: with PF1P = 4, PF2P = 0 and PF2PRI = 0, sprite 0 is behind playfield 2 where that playfield is alone, but in front of both where playfield 1 covers it.

    | Dots at this place | Place used |
    |--------------------|------------|
    | Playfield 1 only | PF1P |
    | Playfield 2 only | PF2P |
    | Both, PF2PRI = 0 | PF1P |
    | Both, PF2PRI = 1 | PF2P |
    | None | none: every sprite shows |

    In high resolution each of the two bitplane dots under one sprite dot is judged on its own.
    Source: [WinUAE, drawing.cpp lines 4731 to 4741](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4731-L4741), [WinUAE, drawing.cpp lines 3361 to 3368](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3361-L3368), [WinUAE, drawing.cpp lines 7427 to 7446](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L7427-L7446).

The dot shown is the frontmost object that is not transparent at that dot; if all are transparent, COLOR00.

Sources: HRM chapter 7, "Fixed Sprite Priorities", "How Sprites are Grouped", "Understanding Video Priorities", "Setting the Priority Control Register", tables 7-1 and 7-2.

!!! info "Not in the Commodore documents"
    Values 5, 6 and 7 in PF1P or PF2P:

    - Against the sprites they act like 4: the playfield is behind all four sprite pairs.
    - On OCS and ECS, single playfield with 5 or more planes and PF2P at 5 or more: at every dot where the plane 5 bit is 1, the other planes are left out and the colour number is 16. Dots with the plane 5 bit at 0 are shown as usual.
    - On OCS and ECS, dual playfield: a playfield whose own value is 5 or more shows COLOR00 wherever it has a dot. It still covers the other playfield there as usual.
    - On AGA neither of the last two happens.
    Source: [WinUAE, drawing.cpp lines 3364 to 3367](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3364-L3367), [WinUAE, drawing.cpp lines 3066 to 3078](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3066-L3078), [WinUAE, drawing.cpp lines 4614 to 4636](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4614-L4636).

## Collisions

Denise watches every dot for objects that overlap and keeps one bit per kind of overlap in CLXDAT. The bits stay set until CLXDAT is read; the read clears all of them, so a program that needs more than one bit must keep the value it read.

### CLXDAT, `$DFF00E`, read

| Bit | Set when these overlap |
|-----|------------------------|
| 15 | no overlap: not used, reads 1 (see below) |
| 14 | sprite 4 (or 5) and sprite 6 (or 7) |
| 13 | sprite 2 (or 3) and sprite 6 (or 7) |
| 12 | sprite 2 (or 3) and sprite 4 (or 5) |
| 11 | sprite 0 (or 1) and sprite 6 (or 7) |
| 10 | sprite 0 (or 1) and sprite 4 (or 5) |
| 9 | sprite 0 (or 1) and sprite 2 (or 3) |
| 8 | even planes and sprite 6 (or 7) |
| 7 | even planes and sprite 4 (or 5) |
| 6 | even planes and sprite 2 (or 3) |
| 5 | even planes and sprite 0 (or 1) |
| 4 | odd planes and sprite 6 (or 7) |
| 3 | odd planes and sprite 4 (or 5) |
| 2 | odd planes and sprite 2 (or 3) |
| 1 | odd planes and sprite 0 (or 1) |
| 0 | even planes and odd planes |

"Odd planes" and "even planes" are the same planes in single and dual playfield mode. But the odd-plane bits 4-1 are worked out differently in the two modes: see the box under CLXCON.

!!! info "Not in the Commodore documents"
    - Bit 15 always reads 1. In the photos of [vAmigaTS, Denise/Sprites/collision](https://github.com/dirkwhoffmann/vAmigaTS/tree/119af0adc097a93ce5b6d3bfd30f72efd44f0fa8/Denise/Sprites/collision) on an A500 with original chips and on one with ECS chips it is 1, and the notes there say the same for the A500 Plus and the A1200.
    - A write to `$00E` also clears the bits.
    Source: [WinUAE, custom.cpp lines 4183 to 4185](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4183-L4185), [WinUAE, custom.cpp line 7523](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7523-L7523), [FS-UAE, custom.cpp lines 4191 to 4193](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L4191-L4193).

### CLXCON, `$DFF098`, write

| Bit | Name | Meaning |
|-----|------|---------|
| 15 | ENSP7 | 1 = sprite 7 counts together with sprite 6 |
| 14 | ENSP5 | 1 = sprite 5 counts together with sprite 4 |
| 13 | ENSP3 | 1 = sprite 3 counts together with sprite 2 |
| 12 | ENSP1 | 1 = sprite 1 counts together with sprite 0 |
| 11-6 | ENBP6-ENBP1 | 1 = this plane takes part: its bit must equal the match value |
| 5-0 | MVBP6-MVBP1 | Match value for planes 6 to 1 |

How it is worked out at each dot:

- A sprite pair "is there" when the even sprite has a dot, or, with its ENSP bit set, when the odd sprite has a dot.
- The odd planes "are there" when every odd plane whose ENBP bit is 1 has a bit equal to its MVBP bit. Planes with ENBP = 0 are left out. The even planes work the same way.
- A CLXDAT bit is set when both of its two objects are there at the same dot.

If all planes of a group are left out, that group is there at every dot, so its collisions with anything are reported all the time.

Sources: HRM chapter 7, "How Collisions are Determined", "How To Interpret the Collision Data", "How Collision Detection is Controlled"; HRM appendix A, "CLXCON" and "CLXDAT".

!!! info "Not in the Commodore documents"
    - A sprite "has a dot" where its two data bits are not both 0.
    - Bit 0 of CLXDAT is set at a dot where every plane with ENBP = 1, odd and even taken together, equals its match value.
    - Sprite against planes, with DBLPF = 1: the even-plane bits (8-5) need the even planes to match, the odd-plane bits (4-1) need the odd planes to match, each on its own.
    - Sprite against planes, with DBLPF = 0: the even-plane bits (8-5) need the even planes to match. The odd-plane bits (4-1) are set only when the even planes and the odd planes both match. Seen on real machines: the test programs [vAmigaTS, Denise/Sprites/collision/sprcoll8](https://github.com/dirkwhoffmann/vAmigaTS/tree/119af0adc097a93ce5b6d3bfd30f72efd44f0fa8/Denise/Sprites/collision/sprcoll8) and [vAmigaTS, Denise/Sprites/collision/sprcoll8d](https://github.com/dirkwhoffmann/vAmigaTS/tree/119af0adc097a93ce5b6d3bfd30f72efd44f0fa8/Denise/Sprites/collision/sprcoll8d) differ only in DBLPF, with CLXCON `$F0C0` (planes 1 and 2 must both be 0). The photos show bits 15, 10 and 0 with one playfield and bits 15, 10, 3, 1 and 0 with two, both on an A500 with the original chips.
    - In high resolution one sprite dot covers two bitplane dots; on OCS and ECS only the first of the two is compared with the sprite. Bit 0, planes against planes, looks at every bitplane dot.
    - Attached or not makes no difference: each sprite of the pair counts by its own two bits and by its ENSP bit.
    - Only dots inside the display window count, and on a line only those after the first BPL1DAT write. Priority does not matter: a sprite hidden behind a playfield still collides.
    - On OCS and ECS, at the dot where the horizontal display window opens, a sprite dot that lies just left of the window is tested once against planes whose bits all count as 0.
    - Where Denise blanks the picture, horizontally or vertically, no collision is recorded.
    Source: [WinUAE, drawing.cpp lines 7357 to 7446](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L7357-L7446), [FS-UAE, drawing.cpp lines 5279 to 5289](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/drawing.cpp#L5279-L5289), [WinUAE, drawing.cpp lines 4793 to 4806](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4793-L4806), [WinUAE, drawing.cpp lines 4702 to 4727](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4702-L4727), [WinUAE, drawing.cpp lines 3605 to 3626](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3605-L3626), [WinUAE, drawing.cpp lines 5364 to 5375](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5364-L5375).

### CLXCON2, `$DFF10E`, write, AGA only

| Bit | Name | Meaning |
|-----|------|---------|
| 15-8 | | Not used |
| 7 | ENBP8 | 1 = plane 8 takes part |
| 6 | ENBP7 | 1 = plane 7 takes part |
| 5-2 | | Not used |
| 1 | MVBP8 | Match value for plane 8 |
| 0 | MVBP7 | Match value for plane 7 |

A write to CLXCON clears CLXCON2, so a program written for the old chips leaves planes 7 and 8 out. The reset pin clears it too. CLXDAT is unchanged on AGA. Source: AA spec, "Collision", CLXCON and CLXCON2 entries.

A write to CLXCON clears CLXCON2:

- **The Commodore documents.** The AA specification says so twice: in its compatibility notes ("CLXCON2 is reset by a write to CLXCON, so that old game programs will be able to correctly detect collisions") and in the CLXCON entry. The Lisa chip specification (Commodore part 391227-01, 15 August 1991) lists CLXCON2 at `$10E` among the registers cleared by the reset pin and says nothing about CLXCON clearing it ([scan](https://oldcrap.org/wp-content/uploads/2023/04/amiga-all-spec-lisa-391227.pdf)).
- **WinUAE.** The part that works out collisions sets its copy of CLXCON2 to 0 each time CLXCON is written, and takes a new CLXCON2 value only from a write to `$10E` ([drawing.cpp, lines 3628-3638](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3628-L3638)). A second copy of the register, kept only for saving the machine state, is not cleared ([custom.cpp, lines 4164-4172](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4164-L4172)); it takes no part in collisions.
- **FS-UAE.** The same ([drawing.cpp, lines 3536-3546](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/drawing.cpp#L3536-L3546); [custom.cpp, lines 4172-4180](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L4172-L4180)).
- **What the search found.** Only copies of the AA specification text; no test on a real machine.
- **Value used here.** A write to CLXCON clears CLXCON2. The AA specification and both programs agree; there is no disagreement. A program that uses planes 7 and 8 in collisions must write CLXCON first and CLXCON2 after it.

Not known, and what would settle it:

- Whether the planes above the BPU count are seen as 0 by the detector. A test on a real machine that writes `$FFFF` to BPL6DAT by hand with BPU = 1, and asks for plane 6 = 1 in CLXCON.
- Whether a real machine records collisions during the vertical blank; the code above does not. A test that arms two overlapping sprites by hand on line 0, reads CLXDAT on line 20 and shows the value.
- Whether the test of the sprite dot just left of the window is there on a real machine. [vAmigaTS, Denise/Sprites/collision/sprcollbrd1](https://github.com/dirkwhoffmann/vAmigaTS/tree/119af0adc097a93ce5b6d3bfd30f72efd44f0fa8/Denise/Sprites/collision/sprcollbrd1) and `sprcollbrd2` have a sprite across the window edge and one 16 dots away from it, not one that ends exactly at the edge. The same program with the sprite's last dot just before the window start would settle it.

## Genlock output (ZD pin)

The ZD pin tells a genlock, dot by dot, where the Amiga picture is "background" so that outside video can be shown there.

| Chip | Rule |
|------|------|
| 8362 | ZD marks dots that show the background colour. During blanking the pin carries the GAUD bit of BPLCON0 |
| 8373 and Lisa | As above by default. ZDCTEN = 1: ZD follows the transparency bit of the colour in use. ZDBPEN = 1: ZD also follows the bitplane chosen by ZDBPSEL. BRDNTRAN = 1: the border is not marked as background. ZDCLKEN = 1: ZD is a 14 MHz clock and nothing else |

Sources: HRM chapter 3, "The Color Table" and "Summary of Playfield Registers" (GAUD on pin ZD); HRM appendix C, "New Genlock Capabilities" and "Genlock Extensions"; AA spec, "Genlock".

On the ECS Denise the manual says "any color register" can control the overlay (ChromaKey) but does not say where the transparency bit of a colour is written. On Lisa it is bit 15 of the colour write with LOCT = 0 (AA spec; one place in that document calls it "bit 31", another "bit #15").

!!! info "Not in the Commodore documents"
    On the ECS Denise the transparency bit of a colour is bit 15 of the value written to COLORxx. The first Denise does not store that bit. On Lisa, ZDCLKEN acts only while ECSENA (bit 0 of BPLCON0) is 1.
    Source: [WinUAE, drawing.cpp lines 3851 to 3856](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3851-L3856), [WinUAE, drawing.cpp lines 3081 to 3099](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3081-L3099).

## Mouse and joystick counters

Denise holds four 8-bit counters: horizontal and vertical for each of the two control ports. The eight port lines reach Denise on four pins; each pin carries two signals, one read at each half of the colour clock.

| Port pin | Joystick use (low = pressed) | Mouse use | Denise pin | Read at |
|----------|------------------------------|-----------|------------|---------|
| Port 0, pin 1 | forward | V | 38, M0V | CCK |
| Port 0, pin 3 | left | VQ | 38, M0V | CCK* |
| Port 0, pin 2 | back | H | 9, M0H | CCK |
| Port 0, pin 4 | right | HQ | 9, M0H | CCK* |
| Port 1, pin 1 | forward | V | 39, M1V | CCK |
| Port 1, pin 3 | left | VQ | 39, M1V | CCK* |
| Port 1, pin 2 | back | H | 8, M1H | CCK |
| Port 1, pin 4 | right | HQ | 8, M1H | CCK* |

### JOY0DAT `$DFF00A`, JOY1DAT `$DFF00C`, read

| Bits | Meaning |
|------|---------|
| 15-8 | Vertical counter, Y7-Y0 |
| 7-0 | Horizontal counter, X7-X0 |

The two lowest bits of each counter are not stored; they show the two input lines directly. For the vertical counter, from the manual's figure 8-2:

| V | VQ | Y1 | Y0 |
|---|----|----|----|
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |

So Y1 is the opposite of VQ, and Y0 is V exclusive-OR VQ. The horizontal counter works the same way with H and HQ. The upper six bits count up or down when the two-bit value wraps: up when the mouse moves right or toward the user, down for left or away. The counters wrap at 8 bits.

A joystick is read from the same bits:

| Direction | Bits |
|-----------|------|
| Forward | bit 9 exclusive-OR bit 8 |
| Left | bit 9 |
| Back | bit 1 exclusive-OR bit 0 |
| Right | bit 1 |

A result of 1 means pressed.

### JOYTEST, `$DFF036`, write

One write loads all four counters. Bits 15-10 go to the upper six bits of both vertical counters, bits 7-2 to the upper six bits of both horizontal counters. Bits 9, 8, 1 and 0 are not stored, because those counter bits come from the pins.

Sources: HRM appendix A, "JOY0DAT, JOY1DAT" and "JOYTEST"; HRM chapter 8, "Reading Mouse/Trackball Controllers" and figure 8-2.

On Lisa the eight mouse lines arrive as a serial stream from an outside shift register (input MDAT, clocked by SCLK, loaded by MLD), followed by 8 more bits that appear in the upper byte of LISAID. The registers read the same as before. Source: AA spec, JOY0DAT entry.

Fire buttons are not in Denise: they go to the 8520 chips and to Paula's POT pins.

## Identity register

DENISEID (LISAID on AGA), `$DFF07C`, read.

| Chip | What a read gives |
|------|-------------------|
| 8362 | There is no such register. The read returns whatever was last on the data bus |
| 8373 | Lower 8 bits `$FC`. Upper 8 bits reserved |
| Lisa | Lower 8 bits `$F8`. Upper 8 bits come from the serial mouse stream and are reserved |

Lower byte, bit by bit:

| Bit | Meaning |
|-----|---------|
| 7-4 | Revision. `$F` is the first; later revisions count down |
| 3 | Kept at 1 |
| 2 | 0 = AGA features present (Lisa) |
| 1 | 0 = ECS features present (ECS Denise or Lisa) |
| 0 | Kept at 1 |

Sources: HRM appendix C, "Determining Chip Revisions"; AA spec, LISAID entry.

!!! info "Not in the Commodore documents"
    The whole 16-bit word reads `$FFFC` on an ECS Denise, `$FCF8` on Lisa in an Amiga 4000 and `$00F8` on Lisa in the other AGA machines. The upper byte of Lisa's value is the 8 extra bits of the serial mouse stream, which differ between the boards. On the first Denise the read is a read of an address with no register.
    Source: [WinUAE, custom.cpp lines 2339 to 2360](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2339-L2360).

How software uses this register, and why an OCS Denise must be detected by reading several times, is on [Identifying the chip set](../../chipsets/identifying.md).

## Reset

The 8362 and 8373 have no reset pin (HRM appendix J). What their registers hold after power-on is not stated in the manual, apart from LPEN, LACE and ERSY in BPLCON0 being cleared at power-up (these act in Agnus). Not known for the others; a test on a real machine at power-on, with a start ROM that shows the picture before writing any register, would settle it.

Lisa has a reset pin. It clears every bit that is new since OCS, namely in BPLCON3, BPLCON4, CLXCON2, DIWHIGH and FMODE, to the reset values given in the tables above. Source: AA spec section 1 and section 2 "Compatibility".

## Display modes of Lisa

The AA specification's list, with the memory speed each needs (the FMODE setting: 1 = 16 bits per fetch, 2 = 32 bits, 4 = 64 bits):

| Resolution | Planes | Colours | Fetch width needed |
|------------|--------|---------|--------------------|
| Low | 1-8, hold-and-modify 6 or 8, dual playfield 4 + 4 | up to 256, or any of 16.7 million | 1 |
| High | 1-4 | up to 16 | 1 |
| High | 5-8, half-bright, hold-and-modify 6 or 8 | up to 256 | 2 |
| High | dual playfield 4 + 4 | 16 + 16 | 1 or 2 |
| SuperHires and 640 x 480 | 1-2 | 4 | 1 |
| SuperHires and 640 x 480 | 3-4 | 8, 16 | 2 |
| SuperHires and 640 x 480 | 5-8, half-bright, hold-and-modify 6 or 8 | up to 256 | 4 |
| SuperHires and 640 x 480 | dual playfield 4 + 4 | 16 + 16 | 2 or 4 |

Source: AA spec section 5. That section marks the three speeds with the signs "!", "@" and "$" in most tables and "1X", "2X", "4X" in the last; the signs are read here as the same three speeds. They agree with the plane limits given in the box under BPLCON0.

## Sources

- **vAmigaTS**: test programs for the Amiga with photos of real machines, by Dirk Hoffmann: [vAmigaTS, Denise/Sprites/collision](https://github.com/dirkwhoffmann/vAmigaTS/tree/119af0adc097a93ce5b6d3bfd30f72efd44f0fa8/Denise/Sprites/collision).

- **HRM**: Amiga Hardware Reference Manual, third edition, as web pages.
    - Chapter 1, "The MC68000 and the Amiga Custom Chips": <https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html>
    - Chapter 3, Playfield Hardware, start: <https://amigadev.grimore.org/Hardware_Manual_guide/node0061.html>. Pages used: "How Amiga's Video Display is Produced" (node0063), "The Color Table" (node0067), "Selecting the Number of Bitplanes" (node0068), "Selecting Horizontal and Vertical Resolution" (node0069), "Defining the Size of the Display Window" (node006f to node0071), "Telling the System How to Fetch and Display Data" (node0072), "Enabling the Color Display" (node0076), "Basic Playfield Summary" (node0077), dual playfield (node0078 to node007d), "Maximum Display Window Size" (node0085), "Horizontal Scrolling" (node0088, node008b), "Hold-And-Modify Mode" (node008f), "Using an External Video Source" (node0091), "Summary of Playfield Registers" (node0092), colour selection tables (node0093 to node0098).
    - Chapter 6, "Blitter Operations and System DMA": <https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html>
    - Chapter 7, video priorities and collision detection: <https://amigadev.grimore.org/Hardware_Manual_guide/node0155.html> to node015d.
    - Chapter 8, "Reading Mouse/Trackball Controllers": <https://amigadev.grimore.org/Hardware_Manual_guide/node017f.html> to node0181; "Reading the Light Pen Registers": <https://amigadev.grimore.org/Hardware_Manual_guide/node018a.html>
    - Appendix A, register summary: BPLCON0-3 <https://amigadev.grimore.org/Hardware_Manual_guide/node0022.html>, BPLxDAT (node0023), CLXCON (node0025), CLXDAT (node0026), COLORxx (node0027), DENISEID (node002d), DIWHIGH, DIWSTOP, DIWSTRT (node002e), JOY0DAT, JOY1DAT (node0038), JOYTEST (node0039), the strobes (node0042).
    - Appendix B, register summary in address order: <https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html>
    - Appendix C, Enhanced Chip Set: <https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html> to node00ad.
    - Appendix J, "Denise Pin Assignment": <https://amigadev.grimore.org/Hardware_Manual_guide/node023c.html>
- **AA spec**: "Specification for the Advanced Amiga Chip Set (AA)", a Commodore document as retyped and passed around in 1993. The copy has typing errors and one missing page; where a table is plainly mistyped this page says so. <https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc>
- **BBoAH Denise**: Big Book of Amiga Hardware, "Denise". <https://bigbookofamigahardware.com/bboah/product.aspx?id=1487>
- **BBoAH Daphne**: Big Book of Amiga Hardware, "Daphne". <https://bigbookofamigahardware.com/bboah/product.aspx?id=1486>
- **BBoAH Lisa**: Big Book of Amiga Hardware, "Lisa". <https://bigbookofamigahardware.com/bboah/product.aspx?id=1493>
- Wikipedia, "Amiga Advanced Graphics Architecture", for the list of machines with the AGA set. <https://en.wikipedia.org/wiki/Amiga_Advanced_Graphics_Architecture>
- The Amiga 500 and 2000 Technical Reference Manual text on archive.org was opened and searched for Denise part numbers; it gave none that could be read from the scan, so nothing on this page rests on it.
- The boxes headed "Not in the Commodore documents" hold details taken from working technical reference code, as described on [How facts are sourced](../../about/sourcing.md).
