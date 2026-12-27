# Beam counters and memory access

This page covers the part of [Agnus](index.md) that counts the video beam position and the part that fetches data for the other chips: the DMACON register, every address pointer, and the fetching of bitplane data.

Short names used for sources:

- **HRM** = Amiga Hardware Reference Manual, third edition, as web pages. Each mention links to the page used.
- **TRM** = Commodore Amiga A500/A2000 Technical Reference Manual, section 6 "Fat Agnus Chip".
- **AA spec** = Commodore's specification for the Advanced Amiga (AA) chip set, retyped text.

Links are under [Sources](#sources). Register addresses are given as the low 9 bits; add $DFF000.

## The clock and the two counters

One step of the horizontal counter is one colour clock: 3,579,545 Hz in NTSC machines, 3,546,895 Hz in PAL machines, about 280 ns. The processor clock is twice that ([HRM chapter 2, Vertical Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004d.html)). One colour clock is also one memory access slot ([HRM chapter 6, Blitter Operations and System DMA](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html)). One colour clock is 2 low resolution dots, 4 high resolution dots or 8 super high resolution dots.

### Horizontal counter

| Video | Counts on a line | Source |
|-------|------------------|--------|
| PAL | Every line has 227 colour clocks, counted $00 to $E2. | [HRM chapter 2, Horizontal Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004c.html) |
| NTSC | Lines take turns: a short line of 227 ($00-$E2), then a long line of 228 ($00-$E3). | same |

The picture circuits treat every line as 227.5 colour clocks. Horizontal blanking covers counts $0F to $35 (same page).

The counter has 9 bits, H8 to H0, where H0 is half a colour clock (one low resolution dot). The processor can read H8-H1 only.

### Vertical counter

| Video | Lines in a short picture | Lines in a long picture | Source |
|-------|--------------------------|-------------------------|--------|
| NTSC | 262 | 263 | [HRM chapter 2, Vertical Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004d.html) |
| PAL | 312 | 313 | same |

- Without interlace every picture has the same length. With interlace (BPLCON0 bit 2, LACE) short and long pictures take turns, which gives 525 lines for two NTSC pictures and 625 for two PAL pictures.
- The "long frame" bit LOF (VPOSR bit 15) says which kind the present picture is. LACE makes it flip by itself each picture ([HRM appendix A, VPOSR](https://amigadev.grimore.org/Hardware_Manual_guide/node0045.html)).
- In NTSC the long and short lines and the long and short pictures together give a pattern that repeats every four pictures: short picture ending on a short line, long picture ending on a long line, short picture ending on a long line, long picture ending on a short line (HRM chapter 2, Vertical Beam Position).
- Original chips have 9 line counter bits, V8-V0. Enhanced chips and Alice have 11, V10-V0 ([HRM appendix C, Determining Chip Revisions](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html)).

!!! info "Not in the Commodore documents"
    - The line counter does not step at horizontal count 0. Read through VHPOSR, the values go: line N count $E1, line N count $E2, line N count $00, line N count $01, line N+1 count $02. So the new line number is first seen at horizontal count 2.
    - A picture ends when the line counter reaches 312 (PAL) or 262 (NTSC), one more when LOF is set. It then goes to 0.
    - LOF flips at that same moment, and only while LACE is set. The copper restart happens at that moment too. With LACE clear it keeps its last value, so a program can leave the machine in "always long" or "always short" pictures by writing VPOSW.
    - On original chips VPOSR bit 0 is the only line bit that reads back; bits 1 and 2 read 0.

    Source: [WinUAE, custom.cpp lines 2496 to 2512](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2496-L2512), [WinUAE, include/custom.h lines 117 to 121](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/include/custom.h#L117-L121), [WinUAE, custom.cpp lines 11444 to 11448](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L11444-L11448), [WinUAE, custom.cpp lines 2558 to 2562](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2558-L2562).

### Vertical blank

The vertical blank starts at line 0. The manual gives two end lines:

| Source | NTSC | PAL |
|--------|------|-----|
| [HRM chapter 7, Vertical Blanking Interrupt](https://amigadev.grimore.org/Hardware_Manual_guide/node0169.html): "starts at line 0 and ends at line 20 for NTSC or line 25 for PAL" | 20 | 25 |
| [HRM chapter 3, Maximum Display Window Size](https://amigadev.grimore.org/Hardware_Manual_guide/node0085.html), table 3-13 "Vertical Blank Stop" | $15 (21) | $1D (29) |

!!! info "Not in the Commodore documents"
    The value used here is the first one: inside the chip the vertical blank ends on line 20 (NTSC) or line 25 (PAL). Bitplane and sprite fetching can run from line 21 (NTSC) or 26 (PAL). Fat Agnus and later chips get ready for the blank on the last line of the picture before, so line 0 is already a blank line. The A1000's Agnus gets ready on line 0, so its first blank line is line 1.
    Source: [WinUAE, custom.cpp lines 10535 to 10538](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10535-L10538), [WinUAE, custom.cpp lines 10559 to 10562](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10559-L10562), [WinUAE, custom.cpp lines 10462 to 10468](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10462-L10468), [WinUAE, include/custom.h lines 123 to 127](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/include/custom.h#L123-L127).

The vertical blank interrupt (INTREQ bit 5, VERTB) is asked for at line 0 (HRM chapter 7, same page). The interrupt registers are in [Paula](../paula/index.md).

!!! info "Not in the Commodore documents"
    Paula sets VERTB when the strobe it sees in the first refresh slot of a line changes from STRHOR to one of the other two (see [Strobes](#strobes)). On Fat Agnus that is the first refresh slot of line 0, horizontal count 3.
    Source: [WinUAE, custom.cpp lines 12219 to 12222](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12219-L12222).

## Beam position registers

| Register | Address | Access | Chip sets | Meaning |
|----------|---------|--------|-----------|---------|
| VPOSR | $004 | read | all | High bits of the line counter, long frame bit, chip identity |
| VHPOSR | $006 | read | all | Low 8 bits of the line counter and the horizontal counter |
| VPOSW | $02A | write | all | Write the same bits as VPOSR |
| VHPOSW | $02C | write | all | Write the same bits as VHPOSR |

VPOSR and VHPOSR can be read together as one 32-bit value at $004; the same for the write pair at $02A ([HRM chapter 7, Using the Beam Position Counter](https://amigadev.grimore.org/Hardware_Manual_guide/node015f.html)).

### VPOSR and VPOSW

| Bit | Name | Original | Enhanced and Alice |
|-----|------|----------|--------------------|
| 15 | LOF | 1 = long picture | same |
| 14-8 | I6-I0 | Chip identity. Reads $00 (PAL) or $10 (NTSC). | Chip identity, see [Agnus, identity bits](index.md#identity-bits) |
| 7 | LOL | not used | 1 = this line is a long line (228 colour clocks) |
| 6-3 | | not used | not used |
| 2 | V10 | not used | Line counter bit 10 |
| 1 | V9 | not used | Line counter bit 9 |
| 0 | V8 | Line counter bit 8 | Line counter bit 8 |

Sources: [HRM appendix A, VPOSR](https://amigadev.grimore.org/Hardware_Manual_guide/node0045.html); HRM appendix C, Determining Chip Revisions; AA spec, VPOSR entry (LOL: "When low, it indicates short raster line").

### VHPOSR and VHPOSW

| Bit | Name | Meaning |
|-----|------|---------|
| 15-8 | V7-V0 | Low 8 bits of the line counter |
| 7-0 | H8-H1 | Horizontal counter in colour clocks, $00-$E2 (or $E3 on a long line) |

Source: [HRM appendix A, VHPOSR](https://amigadev.grimore.org/Hardware_Manual_guide/node0044.html). The manual says the write registers are meant for chip testing.

### Light pen

With BPLCON0 bit 3 (LPEN) set, a pulse on the light pen pin freezes the value that VPOSR and VHPOSR give, at the beam position of that moment. If no pulse comes, the value freezes at the end of the picture. The freeze is let go at the end of the vertical blank, line 20. While frozen, the registers cannot be used to read the running beam ([HRM chapter 8, Reading the Light Pen Registers](https://amigadev.grimore.org/Hardware_Manual_guide/node018a.html)). On enhanced chips BEAMCON0 bit 13 (LPENDIS) makes the registers show the running beam again even with LPEN set (AA spec, BEAMCON0).

## Strobes

In the four memory refresh slots at the start of every line Agnus sends a strobe address on the register address bus. No data moves. Denise and Paula use the strobes to know where the line starts and what kind of line it is ([HRM appendix A, STREQU](https://amigadev.grimore.org/Hardware_Manual_guide/node0042.html)).

| Name | Address | Heard by | Sent in | Meaning |
|------|---------|----------|---------|---------|
| STREQU | $038 | Denise | first refresh slot | Line start, inside vertical blank, on the equalising lines (the lines around vertical sync) |
| STRVBL | $03A | Denise | first refresh slot | Line start, inside vertical blank |
| STRHOR | $03C | Denise, Paula | first refresh slot | Line start, ordinary line |
| STRLONG | $03E | Denise | second refresh slot | This line is a long line (228 colour clocks). Sent on every other line in NTSC. |

Exactly one of the first three is sent in the first refresh slot of each line. A refresh slot with no strobe carries the "no register" address $1FE. On enhanced chips BEAMCON0 bit 11 (LOLDIS) stops the long lines and with them STRLONG ([HRM appendix C, Other ECS Modifications](https://amigadev.grimore.org/Hardware_Manual_guide/node00ab.html)).

!!! info "Not in the Commodore documents"
    - The third and fourth refresh slots always carry $1FE.
    - STRVBL is sent on the vertical blank lines (up to line 20 NTSC, line 25 PAL) that are not equalising lines. STREQU is sent on the equalising lines, which are the first lines of the vertical blank. The chip leaves the equalising state on line 8, or on line 7 in a long picture with the PAL counts.
    - The very first line differs by chip: the A1000's Agnus sends STRHOR on line 0 and STREQU on line 1; Fat Agnus (8370, 8371) sends STRVBL on line 0 and STREQU on line 1; the enhanced Agnus sends STREQU on both.

    Source: [WinUAE, custom.cpp lines 1272 to 1302](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1272-L1302), [WinUAE, custom.cpp lines 10099 to 10120](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10099-L10120), [WinUAE, custom.cpp lines 10307 to 10317](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10307-L10317).

Not known: whether the line on which the chip leaves the equalising state (7 or 8) still gets STREQU or already STRVBL. A logic analyser on the register address bus of a real machine settles it.

## Programmable beam registers (enhanced chips and Alice)

The enhanced Agnus can be told how long a line is, how many lines a picture has, and where sync and blanking start and stop. All are write only and do nothing on original chips. Sources: [HRM appendix C, Multi-Sync and Bi-Sync Monitors](https://amigadev.grimore.org/Hardware_Manual_guide/node00a6.html), [New BEAMCON0 Register](https://amigadev.grimore.org/Hardware_Manual_guide/node00a7.html), [ECS Registers](https://amigadev.grimore.org/Hardware_Manual_guide/node00ad.html); AA spec, entries BEAMCON0, HTOTAL, VTOTAL, HBSTRT.

| Register | Address | Bits used | Meaning |
|----------|---------|-----------|---------|
| HTOTAL | $1C0 | 7-0 = H8-H1 | Highest horizontal count. The line has this many plus 1 colour clocks. If neither the PAL bit nor LOLDIS is set, every other line has one more. Used when VARBEAMEN = 1. |
| HSSTOP | $1C2 | as HTOTAL | Horizontal count where horizontal sync ends |
| HBSTRT | $1C4 | 7-0 = count in colour clocks; Alice also 10-8 = finer steps of 140, 70 and 35 ns | Horizontal count where horizontal blanking starts |
| HBSTOP | $1C6 | as HBSTRT | Horizontal count where horizontal blanking ends |
| VTOTAL | $1C8 | 10-0 = V10-V0 | Highest line number. A picture has this many plus 1 lines. With LACE set, the long picture has this many plus 2 and the short one this many plus 1. Used when VARBEAMEN = 1. |
| VSSTOP | $1CA | 10-0 | Line where vertical sync ends |
| VBSTRT | $1CC | 10-0 | Line where vertical blanking starts |
| VBSTOP | $1CE | 10-0 | Line where vertical blanking ends |
| BEAMCON0 | $1DC | see below | Beam counter control |
| HSSTRT | $1DE | as HTOTAL | Horizontal count where horizontal sync starts |
| VSSTRT | $1E0 | 10-0 | Line where vertical sync starts |
| HCENTER | $1E2 | as HTOTAL | Horizontal count where vertical sync starts and ends in a long picture of an interlaced display. In short pictures HSSTRT is used. |

The standard line lengths the system software uses: NTSC and PAL 227.5 colour clocks a line, "VGA" 114.0 colour clocks a line with 525 lines (HRM appendix C, Multi-Sync and Bi-Sync Monitors).

### BEAMCON0, $1DC, write only

| Bit | Name | Meaning when 1 |
|-----|------|----------------|
| 15 | | not used |
| 14 | HARDDIS | Switch off the fixed limits for the display window (the fixed vertical and horizontal blank). Cleared by reset. |
| 13 | LPENDIS | VPOSR, VHPOSR and HHPOSR show the running beam even when the light pen latch is on |
| 12 | VARVBEN | Use VBSTRT and VBSTOP for the vertical blank inside the chip (strobes to Denise, start of sprites, light pen reset). Also switches off the fixed vertical stop of the display window. |
| 11 | LOLDIS | No long lines: every line has the same length |
| 10 | CSCBEN | Put the programmed composite sync on the HSY pin and the programmed composite blank on the VSY pin. VARVSYEN and VARHSYEN win over this bit. |
| 9 | VARVSYEN | Vertical sync pin from VSSTRT and VSSTOP |
| 8 | VARHSYEN | Horizontal sync pin from HSSTRT and HSSTOP |
| 7 | VARBEAMEN | Use HTOTAL and VTOTAL for the counter lengths. Also switches off the fixed display stops in both directions. |
| 6 | DUAL | Run the horizontal compares from the second horizontal counter (HHPOS); for the never used ultra high resolution mode |
| 5 | PAL | Use the PAL line and picture counts. With VARBEAMEN set, this bit stops the long lines (every line short). |
| 4 | VARCSYEN | Composite sync pin from the programmed values |
| 3 | BLANKEN | HRM: composite blank goes out on the composite sync pin. AA spec: not used any more. |
| 2 | CSYTRUE | Composite sync pin is active high |
| 1 | VSYTRUE | Vertical sync pin is active high |
| 0 | HSYTRUE | Horizontal sync pin is active high |

Bit names from HRM appendix C; the meanings from the AA spec, BEAMCON0 entry. The retyped AA spec breaks off inside the VARCSYEN text (one page is missing), so the meanings of bits 3 to 0 above are from the short text in the HRM table only.

How the programmed composite sync is built (AA spec, VARCSYEN): it is set at every HSSTRT match, and inside vertical sync also at HCENTER; it is cleared at HSSTOP outside vertical sync, and at both HBSTRT and HBSTOP inside vertical sync. A usable signal comes from HCENTER half a line after HSSTRT, HBSTOP at (HSSTOP - HSSTRT) before HCENTER, and HBSTRT at (HSSTOP - HSSTRT) before HSSTRT (also HRM appendix C).

The PAL bit lets software switch an enhanced machine between the PAL and NTSC counts; see [PAL and NTSC](../../chipsets/pal-and-ntsc.md).

### Registers for the unused ultra high resolution mode

The AA spec lists these Agnus registers, marked as added with the enhanced chips. The HRM appendix B lists only SPRHDAT of them and calls $1D0-$1DA "reserved". They belong to a mode that needs outside video memory and that no Amiga model uses.

| Register | Address | Access | Meaning (AA spec wording, shortened) |
|----------|---------|--------|--------------------------------------|
| SPRHDAT | $078 | write | Outside-logic sprite pointer and data identifier |
| BPLHDAT | $07A | not stated | Named in brackets only, no text |
| SPRHSTRT | $1D0 | write | Ultra high resolution sprite vertical start |
| SPRHSTOP | $1D2 | write | Ultra high resolution sprite vertical stop |
| BPLHSTRT | $1D4 | write | Line where the fetch for BPLHPT starts, V10-V0 |
| BPLHSTOP | $1D6 | write | Line where that fetch stops |
| HHPOSW | $1D8 | write | Second horizontal counter (for DUAL mode), write |
| HHPOSR | $1DA | read | Second horizontal counter, read |
| BPLHMOD | $1E6 | write | Ultra high resolution bitplane modulo |
| SPRHPTH, SPRHPTL | $1E8, $1EA | write | Ultra high resolution sprite pointer |
| BPLHPTH, BPLHPTL | $1EC, $1EE | write | Ultra high resolution bitplane pointer |

BPLCON0 bit 7 (UHRES) switches these pointers on; it also needs DMACON bit 9 (AA spec, BPLCON0 and DMACON entries).

## DMACON: which channels may fetch

| Register | Address | Access | Chips that hold a copy |
|----------|---------|--------|------------------------|
| DMACONR | $002 | read | Agnus, Paula |
| DMACON | $096 | write | Agnus, Denise, Paula |

| Bit | Name | Meaning |
|-----|------|---------|
| 15 | SET/CLR | Write only. 1 = every bit written as 1 is set. 0 = every bit written as 1 is cleared. Bits written as 0 stay as they are. Reads 0. |
| 14 | BBUSY | Read only. 1 while the blitter is working. |
| 13 | BZERO | Read only. 1 if every word the blitter has put out in this job was zero. |
| 12, 11 | | not used |
| 10 | BLTPRI | "Blitter nasty". 1 = the blitter never gives way to the processor. 0 = the blitter lets one slot go when the processor has waited for three. |
| 9 | DMAEN | Master switch. Bits 8 to 0 work only while this is 1. |
| 8 | BPLEN | Bitplane fetch |
| 7 | COPEN | Copper fetch |
| 6 | BLTEN | Blitter |
| 5 | SPREN | Sprite fetch, all eight sprites together |
| 4 | DSKEN | Disk transfer |
| 3 | AUD3EN | Sound channel 3 |
| 2 | AUD2EN | Sound channel 2 |
| 1 | AUD1EN | Sound channel 1 |
| 0 | AUD0EN | Sound channel 0 |

Sources: [HRM appendix A, DMACON](https://amigadev.grimore.org/Hardware_Manual_guide/node002f.html); [HRM chapter 7, DMA Control](https://amigadev.grimore.org/Hardware_Manual_guide/node0170.html); the "three slots" rule from HRM chapter 6, Blitter Operations and System DMA.

Example: writing $8380 sets DMAEN, BPLEN and COPEN. Writing $0020 clears SPREN.

!!! info "Not in the Commodore documents"
    - DMACON is 0 after reset.
    - Only bits 10 to 0 are stored. Bits 12 and 11 cannot be set.

    Source: [WinUAE, custom.cpp line 7020](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7020-L7020), [WinUAE, custom.cpp lines 3152 to 3153](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3152-L3153).

Which slots each channel uses is on [Memory access slots](../../components/memory-access-slots.md).

## Address pointers

Every pointer is a pair of registers: a high word (name ends in H) at the lower address and a low word (name ends in L) two bytes after. Both are write only. A 68000 long-word write to the H address sets both ([HRM chapter 2, Location Registers](https://amigadev.grimore.org/Hardware_Manual_guide/node0050.html)). The address must be even and must lie in chip memory ([HRM appendix B](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html), code "+").

Bits that count:

| Chip | High word | Low word | Reach |
|------|-----------|----------|-------|
| Original (8361, 8367, 8370, 8371) | bits 2-0 | bits 15-1 | 512 KB |
| Enhanced | bits 4-0 | bits 15-1 | 1 MB or 2 MB by chip version |
| Alice | bits 4-0 | bits 15-1 | 2 MB |

Sources: HRM appendix A (each pointer entry says "high 3 bits, 5 bits if ECS" and "low 15 bits"); AA spec ("Low word uses DB1-DB15, High word DB0-DB4"). The HRM appendix B marks only some of the high registers with "(E)", but appendix C and the AA spec say the wider pointers apply to all.

Two kinds of pair (HRM appendix B):

- **Pointer** (PTH, PTL): steps forward by itself with every word moved. The program must load it again before each use.
- **Location** (LCH, LCL): a start address that does not move. The chip copies it into a hidden running pointer when needed.

| Pair | High | Low | Kind | Used by | When the program must load it |
|------|------|-----|------|---------|-------------------------------|
| DSKPT | $020 | $022 | pointer | Disk transfer | Before the disk transfer is switched on |
| BLTCPT | $048 | $04A | pointer | Blitter source C | Before each blitter job |
| BLTBPT | $04C | $04E | pointer | Blitter source B | Before each blitter job |
| BLTAPT | $050 | $052 | pointer | Blitter source A | Before each blitter job |
| BLTDPT | $054 | $056 | pointer | Blitter destination D | Before each blitter job |
| COP1LC | $080 | $082 | location | Copper, first list | Once; used again at every vertical blank |
| COP2LC | $084 | $086 | location | Copper, second list | Before COPJMP2 is used |
| AUD0LC | $0A0 | $0A2 | location | Sound channel 0 | Only when another sound block is wanted |
| AUD1LC | $0B0 | $0B2 | location | Sound channel 1 | same |
| AUD2LC | $0C0 | $0C2 | location | Sound channel 2 | same |
| AUD3LC | $0D0 | $0D2 | location | Sound channel 3 | same |
| BPL1PT | $0E0 | $0E2 | pointer | Bitplane 1 | Every picture, in the vertical blank |
| BPL2PT | $0E4 | $0E6 | pointer | Bitplane 2 | same |
| BPL3PT | $0E8 | $0EA | pointer | Bitplane 3 | same |
| BPL4PT | $0EC | $0EE | pointer | Bitplane 4 | same |
| BPL5PT | $0F0 | $0F2 | pointer | Bitplane 5 | same |
| BPL6PT | $0F4 | $0F6 | pointer | Bitplane 6 | same |
| BPL7PT | $0F8 | $0FA | pointer | Bitplane 7, Alice only | same |
| BPL8PT | $0FC | $0FE | pointer | Bitplane 8, Alice only | same |
| SPR0PT | $120 | $122 | pointer | Sprite 0 | Every picture, in the vertical blank |
| SPR1PT | $124 | $126 | pointer | Sprite 1 | same |
| SPR2PT | $128 | $12A | pointer | Sprite 2 | same |
| SPR3PT | $12C | $12E | pointer | Sprite 3 | same |
| SPR4PT | $130 | $132 | pointer | Sprite 4 | same |
| SPR5PT | $134 | $136 | pointer | Sprite 5 | same |
| SPR6PT | $138 | $13A | pointer | Sprite 6 | same |
| SPR7PT | $13C | $13E | pointer | Sprite 7 | same |

Sources: HRM appendix B for every address; HRM appendix A entries [BPLxPTH](https://amigadev.grimore.org/Hardware_Manual_guide/node0024.html), [SPRxPTH](https://amigadev.grimore.org/Hardware_Manual_guide/node0041.html), [BLTxPTH](https://amigadev.grimore.org/Hardware_Manual_guide/node0020.html), [AUDxLCH](https://amigadev.grimore.org/Hardware_Manual_guide/node0014.html), [DSKPTH](https://amigadev.grimore.org/Hardware_Manual_guide/node0033.html), [COP1LCH](https://amigadev.grimore.org/Hardware_Manual_guide/node0028.html); AA spec for BPL7PT and BPL8PT.

Notes:

- The copper's running pointer (its program counter) and the four sound running pointers have no address; they are loaded from the location registers. That makes 27 visible pairs but more pointers inside the chip. The TRM counts "pointer restart (backup) registers and jump registers for six of the channels".
- After a blitter job the blitter pointers hold the last address used plus the step and the modulo (HRM appendix A, BLTxPTH). In line mode BLTAPTL is used as a counter, not as an address; see [Blitter](blitter.md).
- The pointers are updated through a pipeline. One pointer register must not be accessed in two memory cycles in a row, and the processor must take care with a pointer whose channel is running (TRM section 6, note after the register list).
- How the sound and disk channels use their pointers is on the [Paula](../paula/index.md) page; sprites on [Sprites](../denise/sprites.md); the copper on [Copper](copper.md).

### REFPTR, $028, write only

The row address counter for the memory refresh. It is writable only for chip testing and a program must never write it ([HRM appendix A, REFPTR](https://amigadev.grimore.org/Hardware_Manual_guide/node003c.html)). Agnus puts it on the memory address lines in each of the four refresh slots of a line and steps it (TRM section 6, "Memory refresh").

## Bitplane fetch

Agnus fetches the bitplane data and hands each word to [Denise](../denise/index.md) through the registers BPL1DAT ($110) to BPL6DAT ($11A), on Alice up to BPL8DAT ($11E). Denise turns the words into dots.

### What switches the fetch on

Bitplane words are fetched on a line when all of these hold:

1. DMACON has DMAEN and BPLEN set.
2. BPLCON0 asks for at least one bitplane (bits 14-12, BPU).
3. The line is inside the vertical part of the display window: from the line in DIWSTRT bits 15-8 up to, but not with, the line in DIWSTOP bits 15-8. "The vertical bitplane DMA timing is identical to the display windows" ([HRM appendix A, DDFSTOP](https://amigadev.grimore.org/Hardware_Manual_guide/node002c.html)).
4. The horizontal counter is between the data fetch start and stop, DDFSTRT and DDFSTOP.

The horizontal part of the display window does not matter to the fetch. It only tells Denise where to show the dots.

!!! info "Not in the Commodore documents"
    Condition 2 decides only whether words are fetched. With 0 planes the fetch sequence still starts at DDFSTRT and runs to its end without fetching. It then still keeps the sprites out of their slots, see [Sprites lost to the bitplanes](../../components/memory-access-slots.md#sprites-lost-to-the-bitplanes).
    Source: [WinUAE, custom.cpp lines 9839 to 9849](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9839-L9849) (no look at the plane count at the start), [WinUAE, custom.cpp lines 9665 to 9667](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9665-L9667) (the count is looked at for each word), [WinUAE, custom.cpp line 9946](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9946-L9946) (sprites wait for the sequence).

!!! info "Not in the Commodore documents"
    The vertical window is a switch, not a range:

    - It goes on when the line counter equals the start line, and off when it equals the stop line.
    - The last line of the picture (311 in a short PAL picture, 312 in a long one) also turns it off.
    - A start line inside the vertical blank counts. The switch goes on there, and the fetches start on the first line after the blank. Kickstart 1.3 needs this: its "insert disk" screen has DIWSTRT = $0581 (start line 5) and DIWSTOP = $40C1 (stop line 320, which no picture reaches).

    Source: [WinUAE, custom.cpp lines 9881 to 9904](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9881-L9904), [WinUAE, custom.cpp lines 10462 to 10463](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10462-L10463). The DIWSTRT and DIWSTOP values were read from the copper list that Kickstart 1.3 (34.5) builds.

### The registers Agnus shares with Denise

BPLCON0 ($100) is heard by both chips. The bits Agnus needs for fetching:

| Bit | Name | Use in Agnus |
|-----|------|--------------|
| 15 | HIRES | High resolution: 4-slot fetch pattern |
| 14-12 | BPU2-BPU0 | Number of bitplanes to fetch, 0 to 6 (Alice: with bit 4, 0 to 8) |
| 6 | SHRES | Enhanced and Alice: super high resolution, 2-slot fetch pattern |
| 4 | BPU3 | Alice: 1 = 8 bitplanes |
| 3 | LPEN | Light pen latch on |
| 2 | LACE | Interlace: LOF flips every picture |
| 1 | ERSY | The sync pins become inputs, for locking to outside video |

All bits of BPLCON0 are in the table on the [Denise](../denise/index.md) page. Sources: [HRM appendix A, BPLCON0](https://amigadev.grimore.org/Hardware_Manual_guide/node0022.html); AA spec, BPLCON0. Which bits each chip keeps is not stated bit by bit in the manuals; the split above follows from what each chip does.

DIWSTRT ($08E), DIWSTOP ($090) and DIWHIGH ($1E4) are also heard by both chips ([HRM appendix A, DIWSTRT](https://amigadev.grimore.org/Hardware_Manual_guide/node002e.html)):

| Register | Bits 15-8 | Bits 7-0 |
|----------|-----------|----------|
| DIWSTRT | V7-V0 of the first line of the window. V8 is taken as 0. | H7-H0 of the first dot (low resolution dots). H8 is taken as 0. |
| DIWSTOP | V7-V0 of the first line after the window. V8 is taken as the opposite of V7, so $00-$7F mean lines 256-383 and $80-$FF mean lines 128-255. | H7-H0 of the first dot after the window. H8 is taken as 1. |

On enhanced chips DIWHIGH gives the high bits directly: bits 10-8 = V10-V8 of the stop line, bit 13 = H8 of the stop, bits 2-0 = V10-V8 of the start line, bit 5 = H8 of the start. It takes effect when written after DIWSTRT and DIWSTOP; a write to DIWSTRT or DIWSTOP puts the old rule back ([HRM appendix C, Display Window Specification](https://amigadev.grimore.org/Hardware_Manual_guide/node00a8.html); AA spec, "Compatibility"). The usual values are on the [PAL and NTSC](../../chipsets/pal-and-ntsc.md) page; the horizontal part is described with [Denise](../denise/index.md).

### DDFSTRT and DDFSTOP

| Register | Address | Access | Meaning |
|----------|---------|--------|---------|
| DDFSTRT | $092 | write | Horizontal count where the bitplane fetch starts |
| DDFSTOP | $094 | write | Horizontal count where the bitplane fetch is told to stop |

| Bits | Use |
|------|-----|
| 15-8 | not used, write 0 |
| 7-2 | H8-H3 of the horizontal count. The value is in colour clocks, compared with the count that VHPOSR shows, in steps of 4. The words themselves come 4 counts later, see the box below. |
| 1 | not used on original chips. On enhanced chips and Alice it is H2, so the step is 2. |
| 0 | not used |

Sources: HRM appendix A, DDFSTOP (bits 7-2); AA spec, DDFSTRT (bits 7-1). The manual tells programs to use steps of 8 for the start in low resolution and steps of 4 in high resolution ([HRM chapter 3, Telling the System How to Fetch and Display Data](https://amigadev.grimore.org/Hardware_Manual_guide/node0072.html)).

Usual values and limits ([HRM chapter 3, Maximum Display Window Size](https://amigadev.grimore.org/Hardware_Manual_guide/node0085.html), table 3-14; HRM appendix A, DDFSTOP):

| | Low resolution | High resolution |
|--|----------------|-----------------|
| DDFSTRT, normal | $38 | $3C |
| DDFSTOP, normal | $D0 | $D4 |
| Words fetched per plane, normal | 20 | 40 |
| DDFSTRT, earliest the chip allows | $18 | $18 |
| DDFSTOP, latest the chip allows | $D8 | $D8 |
| Most words per plane | 25 | 49 |
| DDFSTRT for a display scrolled sideways (one more word) | $30 | not stated |

The manual's names for the start values: $28 extra wide, $30 wide, $38 normal, $40 narrow; for the stop values: $C8 narrow, $D0 normal, $D8 wide.

How many words are fetched (HRM chapter 3, same page as the fetch registers):

- Low resolution: words = (DDFSTOP - DDFSTRT) / 8 + 1
- High resolution: words = (DDFSTOP - DDFSTRT) / 4 + 2

With the latest stop $D8 in high resolution only one word is fetched at the limit, which is why the most is 49 and not 50.

!!! info "Not in the Commodore documents"
    The rule behind both formulas:

    - The fetch runs in units. With FMODE = 0 a unit is 8 colour clocks in every resolution: one word per plane in low resolution, two in high resolution, four in super high resolution.
    - The first unit starts when the horizontal counter equals DDFSTRT (the compare is made against the value with bit 0 set, so the match falls on an odd count).
    - From the match to the first place of the unit on the memory bus there are 4 counts, taken from the register value: with DDFSTRT = $38 the unit runs from count $3C to $43 as VHPOSR shows it. On the manual's slot chart the same slots are numbered $38 to $3F.
    - When the counter equals DDFSTOP, the unit that is running is finished, and exactly one more unit follows. In that last unit the modulo is added.
    - Two fixed limits sit beside the registers. A start is ignored before count $18. At count $D7 the chip acts as if DDFSTOP had matched, if it has not matched yet. On enhanced chips and Alice the limits are switched off by BEAMCON0 bit 14 (HARDDIS), by BEAMCON0 bit 7 (VARBEAMEN), and by BPLCON0 bit 6 (SHRES) or bit 7 (UHRES).
    - If DDFSTRT never matches on a line, nothing is fetched on that line. If DDFSTOP never matches, the limit at $D7 ends the fetch.
    - A new value written to DDFSTRT or DDFSTOP is used for compares from 2 colour clocks after the write.
    - On original chips a change of BPLEN in DMACON reaches the fetch logic one colour clock later than on enhanced chips.

    Source: [WinUAE, custom.cpp line 962](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L962-L962), [WinUAE, custom.cpp lines 12581 to 12635](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12581-L12635), [WinUAE, custom.cpp lines 9686 to 9745](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9686-L9745), [WinUAE, custom.cpp lines 9675 to 9681](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9675-L9681), [WinUAE, custom.cpp lines 3501 to 3507](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3501-L3507), [WinUAE, custom.cpp lines 3824 to 3842](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3824-L3842), [WinUAE, custom.cpp lines 9792 to 9794](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9792-L9794).

### Order of the planes inside a unit

From the slot chart in the manual ([HRM figure 6-9](https://amigadev.grimore.org/Hardware_Manual_guide/node02d4.html)) and [HRM chapter 6](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html), figures 6-11 and 6-12. Slot 0 is the slot where the unit starts.

| Slot in the unit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|------------------|---|---|---|---|---|---|---|---|
| Low resolution, plane fetched | free | 4 | 6 | 2 | free | 3 | 5 | 1 |
| High resolution, plane fetched | 4 | 2 | 3 | 1 | 4 | 2 | 3 | 1 |

A plane that is not switched on leaves its slot free for the copper, the blitter or the processor. Plane 1 is always the last one fetched. Its arrival in BPL1DAT tells Denise that all planes of that word are there, and Denise then starts to shift the word out ([HRM appendix A, BPLxDAT](https://amigadev.grimore.org/Hardware_Manual_guide/node0023.html)).

!!! info "Not in the Commodore documents"
    - On Alice the two free low resolution slots carry planes 8 and 7: the full order is 8, 4, 6, 2, 7, 3, 5, 1.
    - Super high resolution uses a 2-slot pattern: plane 2, plane 1, repeated four times in a unit.
    - On Alice with FMODE bits 1-0 not zero, each fetch brings 32 or 64 bits, the unit grows, and the slots after the pattern stay free:

    | FMODE bits 1-0 | Resolution | Unit, colour clocks | Pattern repeats every | Planes fetched at the start of each repeat |
    |----------------|------------|---------------------|-----------------------|--------------------------------------------|
    | 0 | low | 8 | 8 | 8, 4, 6, 2, 7, 3, 5, 1 |
    | 0 | high | 8 | 4 | 4, 2, 3, 1 |
    | 0 | super high | 8 | 2 | 2, 1 |
    | 1 or 2 | low | 16 | 16 | 8, 4, 6, 2, 7, 3, 5, 1, then 8 free slots |
    | 1 or 2 | high | 8 | 8 | 8, 4, 6, 2, 7, 3, 5, 1 |
    | 1 or 2 | super high | 8 | 4 | 4, 2, 3, 1 |
    | 3 | low | 32 | 32 | 8, 4, 6, 2, 7, 3, 5, 1, then 24 free slots |
    | 3 | high | 16 | 16 | 8, 4, 6, 2, 7, 3, 5, 1, then 8 free slots |
    | 3 | super high | 8 | 8 | 8, 4, 6, 2, 7, 3, 5, 1 |

    This is why Alice can show 8 planes in high resolution only with FMODE 1 or higher, and in super high resolution only with FMODE 3.

    Source: [WinUAE, custom.cpp lines 962 to 970](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L962-L970).

The dots of a word reach the screen some time after the fetch. The chart note says five clocks must pass: with DDFSTRT = $38 the data is ready for display at count $45. Chapter 3 gives the distance between the window start and the fetch start as 4.5 colour clocks, with the sums $81 / 2 - 8.5 = $38 for low resolution and $81 / 2 - 4.5 = $3C for high resolution. How Denise lines the dots up is on the [Denise](../denise/index.md) page.

### The modulo registers

| Register | Address | Access | Meaning |
|----------|---------|--------|---------|
| BPL1MOD | $108 | write | Number added to the pointers of the odd planes (1, 3, 5, 7) at the end of each line |
| BPL2MOD | $10A | write | The same for the even planes (2, 4, 6, 8) |

The value is 15 bits plus sign, in bytes, and must be even ([HRM appendix B](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html), code MOD; [HRM appendix A, BPL1MOD](https://amigadev.grimore.org/Hardware_Manual_guide/node0021.html)). During a line each pointer goes up by 2 for every word fetched. After the last word of the line the modulo is added once. Examples from [HRM chapter 3](https://amigadev.grimore.org/Hardware_Manual_guide/node0080.html):

| Case | Bytes fetched a line | Modulo |
|------|----------------------|--------|
| Picture in memory as wide as the display, 40 bytes | 40 | 0 |
| Picture in memory 80 bytes wide, display 40 bytes | 40 | 40 |
| The same, scrolled sideways (one more word fetched) | 42 | 38 |
| Interlace, picture 40 bytes wide, lines of both pictures stored one after the other | 40 | 40 |

The pointers are not put back at the end of the picture. The program or the copper must load them again in every vertical blank.

On Alice, with FMODE bit 14 (BSCAN2) set, the modulos change meaning: on lines whose lowest line number bit equals the lowest bit of the DIWSTRT start line, all planes use BPL1MOD; on the other lines all planes use BPL2MOD (AA spec, "Bitplanes" and BPL1MOD entry). This lets every line be shown twice.

### FMODE, $1FC, write only, Alice and Lisa

| Bit | Name | Meaning |
|-----|------|---------|
| 15 | SSCAN2 | Sprite line doubling on. Each sprite is then picked by its SH10 bit in SPRxPOS. |
| 14 | BSCAN2 | Bitplane line doubling: the two modulos are used on alternate lines |
| 13-4 | | not used |
| 3 | SPAGEM | Sprite fetch with two column strobes in one cycle |
| 2 | SPR32 | Sprite fetch 32 bits wide |
| 1 | BPAGEM | Bitplane fetch with two column strobes in one cycle |
| 0 | BPL32 | Bitplane fetch 32 bits wide |

| BPAGEM (or SPAGEM) | BPL32 (or SPR32) | Pointer step per fetch | Bits per fetch | Memory cycle | Bus width |
|--------------------|------------------|------------------------|----------------|--------------|-----------|
| 0 | 0 | 2 bytes | 16 | normal | 16 |
| 0 | 1 | 4 bytes | 32 | normal | 32 |
| 1 | 0 | 4 bytes | 32 | two column strobes | 16 |
| 1 | 1 | 8 bytes | 64 | two column strobes | 32 |

Source: AA spec, FMODE entry. A reset clears FMODE (AA spec, "Compatibility"). With wide fetches the bitplane data must be laid out in memory in 32-bit or 64-bit pieces, and the modulo must fit that.

### Enhanced chips: super high resolution

With BPLCON0 bit 6 (SHRES) set the dots are 35 ns wide, 1280 across a normal line. At most 2 planes can be used, and these two use as many slots as four high resolution planes, which is every slot of the fetch range ([HRM appendix C, SuperHires Mode](https://amigadev.grimore.org/Hardware_Manual_guide/node00a3.html)).

## Sprite, sound and disk fetches

- Sprites: Agnus compares the line counter with each sprite's start and stop line (it keeps its own copy of SPRxPOS and SPRxCTL) and fetches up to two words per sprite per line in fixed slots.
- Sound and disk: Paula asks for slots over the DMAL line; Agnus supplies the address and the slot. As VHPOSR counts, the disk slots are $0B, $0D and $0F, and the slots of sound channels 0 to 3 are $11, $13, $15 and $17. See [Paula](../paula/index.md).
- All slots: [Memory access slots](../../components/memory-access-slots.md).

What Agnus does for sprite n on each line, with counts as VHPOSR shows them:

| Count | Step |
|-------|------|
| $17 + 4n | Compare the line with VSTART, then with VSTOP. On a VSTOP line, and on the last line of the vertical blank, the two words of this line are control words. On a line from VSTART on they are data words. On any other line nothing is fetched. |
| $19 + 4n | Fetch the first word: SPRxPOS or SPRxDATA |
| $1B + 4n | Fetch the second word: SPRxCTL or SPRxDATB |

- The lines are compared also with sprite fetching off and also when a bitplane fetch takes the slot. DMACON and the bitplane fetch are asked for each of the two words on its own, two counts before its slot. These two counts were worked out from the code, not measured.
- A word that is not fetched does not move the pointer.
- One channel can show several sprites below each other, because the VSTOP line reads the next pair of control words. That line can show nothing of this channel, so at least one empty line lies between two sprites of one channel.
- A running bitplane fetch keeps the sprites out. The original Agnus also loses the sprite slot one clock before the fetch starts.

The full rules, with their sources, are on [Sprites](../denise/sprites.md#how-the-data-is-fetched) and [Memory access slots](../../components/memory-access-slots.md#sprites-lost-to-the-bitplanes). The order of the checks: [WinUAE, custom.cpp lines 9905 to 9976](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9905-L9976).

## Sources

- Amiga Hardware Reference Manual, third edition, as web pages:
    - [Chapter 2, Horizontal Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004c.html) and [Vertical Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004d.html): counter ranges, long and short lines and pictures, clock values
    - [Chapter 2, Location Registers](https://amigadev.grimore.org/Hardware_Manual_guide/node0050.html)
    - [Chapter 3, Telling the System How to Fetch and Display Data](https://amigadev.grimore.org/Hardware_Manual_guide/node0072.html), [Specifying the Modulo](https://amigadev.grimore.org/Hardware_Manual_guide/node0080.html), [Maximum Display Window Size](https://amigadev.grimore.org/Hardware_Manual_guide/node0085.html), [Horizontal Scrolling data fetch](https://amigadev.grimore.org/Hardware_Manual_guide/node0089.html)
    - [Chapter 6, Blitter Operations and System DMA](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html) and [figure 6-9, DMA time slot allocation](https://amigadev.grimore.org/Hardware_Manual_guide/node02d4.html)
    - [Chapter 7, Using the Beam Position Counter](https://amigadev.grimore.org/Hardware_Manual_guide/node015f.html), [Vertical Blanking Interrupt](https://amigadev.grimore.org/Hardware_Manual_guide/node0169.html), [DMA Control](https://amigadev.grimore.org/Hardware_Manual_guide/node0170.html)
    - [Chapter 8, Reading the Light Pen Registers](https://amigadev.grimore.org/Hardware_Manual_guide/node018a.html)
    - [Appendix A](https://amigadev.grimore.org/Hardware_Manual_guide/node0011.html), the single register pages linked in the text
    - [Appendix B, register summary in address order](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html)
    - [Appendix C, Enhanced Chip Set](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html) and its pages linked in the text
- [Commodore Amiga A500/A2000 Technical Reference Manual](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual), section 6 "Fat Agnus Chip": refresh channel, pointer pipeline note, the same slot chart.
- [Specification for the Advanced Amiga (AA) chip set, retyped text](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc): VPOSR bits, BEAMCON0 bit meanings, HTOTAL, VTOTAL, HBSTRT, FMODE, bitplanes 7 and 8, line doubling, the ultra high resolution registers. A retyped copy with one page missing.
