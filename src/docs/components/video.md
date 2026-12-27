# Video output

This page follows the picture from a colour number inside Denise to the plug for the monitor: the colour registers, the special colour modes, the genlock bits, interlace, the PAL/NTSC choice and the pins of the video connectors. How the colour number itself is made from bitplanes and sprites is the job of the Denise and Agnus pages.

"HRM" is the Amiga Hardware Reference Manual, "TRM" the A500/A2000 Technical Reference Manual. Sources are listed at the end.

```mermaid
flowchart LR
    BP["Bitplanes and sprites: colour number 0-31"] --> CT["32 colour registers: 12 bits each"]
    CT --> MODE["HAM or half-bright change, if on"]
    MODE --> DAC["Resistor ladder: 4 bits to a voltage, three times"]
    DAC --> RGB["RED, GREEN, BLUE pins"]
    MODE --> DIG["DR, DG, DB, DI pins"]
    BP --> ZD["ZD: 'this dot is background'"]
    AG["Agnus: sync signals"] --> SY["HSYNC, VSYNC, CSYNC pins"]
    RGB --> MONO["Mono video jack (A500, A2000)"]
    style BP fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style CT fill:#E0F7FA,stroke:#00838F,color:#00838F
    style MODE fill:#E0F7FA,stroke:#00838F,color:#00838F
    style DAC fill:#FFF3E0,stroke:#E65100,color:#E65100
    style RGB fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style DIG fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style ZD fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style AG fill:#E0F7FA,stroke:#00838F,color:#00838F
    style SY fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style MONO fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
```

## Colour registers

32 write-only registers in Denise: COLOR00 at `$DFF180`, COLOR01 at `$DFF182`, and so on up to COLOR31 at `$DFF1BE` (address = `$DFF180 + 2 * n`).

| Bits | Content |
|---|---|
| 15-12 | Not used |
| 11-8 | Red, 0-15 |
| 7-4 | Green, 0-15 |
| 3-0 | Blue, 0-15 |

That gives 16 * 16 * 16 = 4,096 colours. `$000` is black, `$FFF` is white.

For each dot, the colour number picks one register and the 12 bits go to Denise's output pins R3-R0 (pins 23-20), G3-G0 (pins 31-28) and B3-B0 (pins 27-24). COLOR00 is the background: it shows wherever no bitplane or sprite has a dot, and in the border round the picture.

Which registers are used for what:

| Registers | Used by |
|---|---|
| 0-31 | A single playfield with up to 5 bitplanes: the bits of the planes, plane 1 lowest, form the number |
| 0-7 | Playfield 1 in dual playfield mode |
| 8-15 | Playfield 2 in dual playfield mode |
| 16-31 | Sprites: 16-19 sprites 0 and 1, 20-23 sprites 2 and 3, 24-27 sprites 4 and 5, 28-31 sprites 6 and 7. The first of each four is not shown (it stands for "see-through") |

Source: HRM appendix A, [COLORxx][a-color]; HRM chapter 3, [The Color Table][c3-table], [Color Selection in Low Resolution Mode][c3-low]; HRM chapter 4, [Sprite Color][c4-color]; HRM appendix J, [Denise pin assignment][j-denise].

Not known: how many dots after the write a new colour value shows on the screen. A test that writes a colour register at a known beam position settles it.

## Two modes that change the colour after the register

Both need six bitplanes (BPLCON0 bits 14-12 = 6) and single playfield mode (bit 10 = 0).

### Extra half-bright

BPLCON0 bit 11 (HOMOD) = 0. Planes 1-5 pick a colour register 0-31. If plane 6 has a 1 at that dot, each of the three colour parts is halved (shifted right by one bit). That gives 64 colours.

### Hold-and-modify (HAM)

BPLCON0 bit 11 (HOMOD) = 1. Planes 6 and 5 say what to do, planes 4-1 hold a 4-bit value:

| Plane 6 | Plane 5 | The dot's colour |
|---|---|---|
| 0 | 0 | Colour register 0-15, picked by planes 4-1 |
| 0 | 1 | Red and green as in the dot to the left; blue = planes 4-1 |
| 1 | 0 | Green and blue as in the dot to the left; red = planes 4-1 |
| 1 | 1 | Red and blue as in the dot to the left; green = planes 4-1 |

The text above table 3-19 in the manual says the mode needs "bit 10" of BPLCON0. The register tables in the same manual give HOMOD as bit 11 and DBLPF as bit 10; bit 11 is right.

Source: HRM chapter 3, [Color Selection in Hold-And-Modify Mode][c3-ham], [Color Selection in Extra Half Brite Mode][c3-ehb]; HRM appendix A, [BPLCON0][a-bplcon].

Not known: the colour "to the left" for the first dot of a line in HAM. A test picture settles it.

## BPLCON0 bits that reach the monitor

BPLCON0, `$DFF100`, write-only, Agnus and Denise.

| Bit | Name | Meaning for video output |
|---|---|---|
| 15 | HIRES | 640 dots per line instead of 320 |
| 14-12 | BPU2-0 | Number of bitplanes, 0 to 6 |
| 11 | HOMOD | Hold-and-modify |
| 10 | DBLPF | Dual playfield |
| 9 | COLOR | 1 = send the colour burst, so that the composite output is in colour. Has no effect on the RGB pins |
| 8 | GAUD | Genlock audio enable: a sound signal for the genlock is put on the background pin (ZD) during vertical blanking |
| 3 | LPEN | Light pen latch on |
| 2 | LACE | Interlace on |
| 1 | ERSY | External sync: the HSYNC and VSYNC pins become inputs, and the beam counters follow the outside signal |
| 0 | ENBPLCN3 | Enhanced chip set only: 1 = the new BPLCON3 bits are in use |

LPEN, LACE and ERSY are 0 after power-up. The other bits of the register are not used on the original chip set.

Source: HRM appendix A, [BPLCON0, BPLCON1, BPLCON2, BPLCON3][a-bplcon]; HRM chapter 3, [Enabling the Color Display][c3-color]; HRM appendix C, [Genlock Extensions][ecs-genlock].

## Genlock

A genlock is a box on the video connector that mixes the Amiga picture with an outside video picture (camera, video recorder). Three things in the computer serve it:

1. **The background signal.** Denise pin 33, ZD ("background indicator"), goes to pin 14 of the video connector. It is active (low) for each dot that shows colour 0, the background. The genlock shows the outside picture for those dots and the Amiga picture for all others.
2. **Outside sync.** With BPLCON0 bit 1 (ERSY) = 1, the HSYNC and VSYNC pins are inputs. The genlock supplies them, so the Amiga draws its picture in step with the outside video.
3. **Outside clock.** Pin 1 (XCLK) of the video connector takes a clock from the genlock, and pin 2 (XCLKEN, active low) makes the computer use it instead of its own crystal. The whole machine then runs from the genlock's clock.

Original chip set: only colour 0 is see-through.

Enhanced chip set (enhanced Denise), more choices, in use only when BPLCON0 bit 0 = 1:

| Register | Bit | Name | Meaning |
|---|---|---|---|
| BPLCON2 `$DFF104` | 14-12 | ZDBPSEL2-0 | Which bitplane is the key |
| | 11 | ZDBPEN | 1 = that bitplane says where the outside picture shows (a 1 bit in the plane = see-through) |
| | 10 | ZDCTEN | 1 = the choice is by colour: each colour register carries a see-through bit (bit 15 of the colour value) |
| | 9 | KILLEHB | 1 = extra half-bright is turned off |
| BPLCON3 `$DFF106` | 5 | BRDRBLNK | 1 = the border round the picture is black (blanked) instead of colour 0 |
| | 4 | BRDNTRAN | 1 = the border is not see-through |

The manual gives only the names and one-line meanings of these bits ("use BITPLANEKEY", "use COLORKEY"). The exact rules are in the box below.

!!! info "Not in the Commodore documents"
    With ZDCTEN = 1, the see-through bit of a colour is bit 15 of the value written to its colour register. With ZDBPEN = 1, a dot is see-through where the chosen bitplane holds a 1. With both bits 0, a dot is see-through where the colour number is 0.

    Source: [WinUAE, drawing.cpp lines 1263 to 1295](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L1263-L1295), [WinUAE, drawing.cpp lines 3083 to 3095](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3083-L3095), [WinUAE, custom.cpp line 8078](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L8078).

Source: HRM chapter 3, [Using an External Video Source][c3-genlock]; HRM appendix J, [Denise pin assignment][j-denise]; HRM appendix C, [New Genlock Capabilities][ecs-newgen], [Genlock Extensions][ecs-genlock]; HRM appendix E, [Video connector][e-video].

Not known: the exact timing of ZD against the RGB pins, and the form of the sound signal sent with GAUD. A genlock's service manual or a measurement settles it.

## Lines, pictures and interlace

| | NTSC | PAL |
|---|---|---|
| Lines per picture, short | 262 | 312 |
| Lines per picture, long | 263 | 313 |
| Lines normally shown | 200 | 256 |
| Pictures per second | about 60 | about 50 |
| Colour clocks per line | 227.5 on average | 227 |

Without interlace (BPLCON0 bit 2 = 0) every picture has the same number of lines, and each picture is drawn on top of the last.

With interlace (LACE = 1):

- Agnus makes the pictures by turns long and short. A long picture has one line more.
- That shifts every other picture down by half a line on the monitor, so the lines of one picture fall between the lines of the other. Two pictures together give twice the number of lines (400 on NTSC, 512 on PAL), and the full image comes 30 or 25 times a second.
- The manual counts 524 lines for interlaced NTSC and 625 for interlaced PAL.
- Bit 15 of VPOSR (`$DFF004`), LOF, tells which kind the present picture is: 1 = long. It can be set with VPOSW (`$DFF02A`).
- The hardware does not change the bitplane pointers by itself. Software (normally the Copper list) must point at the odd lines of the image in one picture and at the even lines in the other, and so needs two Copper lists, changed each vertical blank by looking at LOF.

Source: HRM chapter 3, [How Amiga's Video Display is Produced][c3-how], [Selecting Horizontal and Vertical Resolution][c3-res]; HRM chapter 2, [Using the Copper in Interlaced Mode][c2-lace]; HRM appendix A, [VPOSR, VPOSW][a-vposr].

!!! info "Not in the Commodore documents"
    - The LOF bit flips at the end of every picture while LACE = 1. With LACE = 0 it keeps its last value, so a machine can stay in "long" pictures (263 or 313 lines) for good.
    - On NTSC the lines are by turns 227 and 228 colour clocks long. On PAL every line is 227.

    Source: [WinUAE, custom.cpp lines 11437 to 11449](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L11437-L11449), [WinUAE, custom.cpp line 2176](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2176).

## PAL or NTSC

Original chip set: the Agnus chip is made as an NTSC part or a PAL part, and the crystal on the board fits it. Software cannot change it.

Enhanced chip set: BEAMCON0, `$DFF1DC`, write-only, in Agnus.

| Bit | Name | Meaning |
|---|---|---|
| 14 | HARDDIS | Turn off the fixed blanking limits |
| 13 | LPENDIS | Do not freeze the beam position for the light pen |
| 12 | VARVBEN | Use the programmable vertical blank |
| 11 | LOLDIS | Turn off the long line / short line change |
| 10 | CSCBEN | Send composite sync out on another pin |
| 9 | VARVSYEN | Programmable vertical sync |
| 8 | VARHSYEN | Programmable horizontal sync |
| 7 | VARBEAMEN | Programmable line length and picture length |
| 6 | DUAL | Special very-high-resolution mode |
| 5 | PAL | 1 = PAL line and picture counts, 0 = NTSC |
| 4 | VARCSYEN | Programmable composite sync |
| 3 | BLANKEN | Send composite blank out on another pin |
| 2 | CSYTRUE | Level of the composite sync pin |
| 1 | VSYTRUE | Level of the vertical sync pin |
| 0 | HSYTRUE | Level of the horizontal sync pin |

Writing `$0020` gives a PAL picture, `$0000` an NTSC picture. The crystal does not change, so the colour clock stays that of the board.

The manual warns that wrong values in this register can harm a monitor.

Source: HRM appendix C, [New BEAMCON0 Register][ecs-beamcon]; HRM appendix A, [BEAMCON0][a-beamcon].

## From 4 bits to a voltage

Denise gives 4 logic outputs for each of red, green and blue. On the board, resistors turn each group of 4 into one voltage and a buffer drives the connector pin. The TRM gives each of the three analogue outputs on the A2000 video slot as 0.7 V peak to peak with 47 ohm termination.

The four digital pins of the video connector are taken straight from Denise's bits:

| Connector signal | Denise bit |
|---|---|
| DR (digital red) | R3 |
| DG (digital green) | G3 |
| DB (digital blue) | B3 |
| DI (digital intensity) | B0 |

Source: TRM, B2000 video slot description ("Analog Video", "Digital Video"); HRM chapter 8, [Display Output Connections][c8-display].

Not known: the resistor values of the ladder on each board and so the exact voltage for each of the 16 steps. The board schematics settle it.

## Video connector (all models)

23-pin D connector with pins (male) on the computer.

| Pin | Signal | Direction | Meaning |
|---|---|---|---|
| 1 | XCLK* | in | Outside system clock |
| 2 | XCLKEN* | in | Low = use the outside clock |
| 3 | RED | out | Analogue red |
| 4 | GREEN | out | Analogue green |
| 5 | BLUE | out | Analogue blue |
| 6 | DI | out | Digital intensity |
| 7 | DB | out | Digital blue |
| 8 | DG | out | Digital green |
| 9 | DR | out | Digital red |
| 10 | CSYNC* | out | Composite sync |
| 11 | HSYNC* | out, or in with ERSY | Horizontal sync |
| 12 | VSYNC* | out, or in with ERSY | Vertical sync |
| 13 | GNDRTN | | Ground return for XCLKEN* |
| 14 | ZD* | out | Background indicator for a genlock |
| 15 | C1* | out | Clock from the computer |
| 16-20 | GND | | Ground |
| 21 | -5 V (A1000, A2000, A3000); -12 V (A500) | out | Power |
| 22 | +12 V | out | Power |
| 23 | +5 V | out | Power |

The sync outputs are not buffered; a device that loads them much needs its own buffers.

Source: HRM appendix E, [Video connector][e-video]; HRM chapter 8, [Display Output Connections][c8-display]. The directions are from the signal meanings in the same pages and in the TRM video slot text.

## Other video plugs

| Model | Plug | What it carries |
|---|---|---|
| A1000 | Composite video jack | Colour composite video. Needs BPLCON0 bit 9 = 1 for colour |
| A1000 | 8-pin DIN for a television modulator | 1 not connected, 2 ground, 3 audio left, 4 composite video, 5 ground, 6 not connected, 7 +12 V, 8 audio right |
| A500, A2000 | Mono video jack | Composite video without colour: brightness = 30% red + 60% green + 10% blue. 16 grey levels (TRM) |
| A2000, A3000 | Video slot inside the case | All signals of the 23-pin connector and more (all 12 digital colour bits, colour burst, light pen, raw sound, clocks) |
| A3000 | 15-pin connector of the display enhancer | A second picture output for a monitor with a higher line rate. Only named here; the display enhancer is its own subject |

The A500, A2000 and A3000 have no colour composite output of their own. An adapter on the 23-pin connector (for the A500, the A520) makes colour composite video and a television signal.

Source: HRM chapter 8, [Display Output Connections][c8-display]; HRM chapter 3, [Enabling the Color Display][c3-color]; HRM appendix E, [RF Monitor][e-rf], [Video Display Enhancer][e-enh]; TRM chapter 1 (monochrome output, A520).

## Sources

- Amiga Hardware Reference Manual, chapter 3 "Playfield Hardware": [How Amiga's Video Display is Produced][c3-how], [The Color Table][c3-table], [Selecting Horizontal and Vertical Resolution][c3-res], [Enabling the Color Display][c3-color], [Using an External Video Source][c3-genlock], [Summary of Playfield Register Usage][c3-sum], [Color Selection in Low Resolution Mode][c3-low], [Color Selection in Hold-And-Modify Mode][c3-ham], [Color Selection in Extra Half Brite Mode][c3-ehb]; chapter 4: [Sprite Color][c4-color].
- Amiga Hardware Reference Manual, chapter 2: [Using the Copper in Interlaced Mode][c2-lace].
- Amiga Hardware Reference Manual, appendix A: [COLORxx][a-color], [BPLCON0-BPLCON3][a-bplcon], [BEAMCON0][a-beamcon], [VPOSR, VPOSW][a-vposr].
- Amiga Hardware Reference Manual, appendix C "Enhanced Chip Set": [New Genlock Capabilities][ecs-newgen], [New BEAMCON0 Register][ecs-beamcon], [Genlock Extensions][ecs-genlock].
- Amiga Hardware Reference Manual, chapter 8: [Display Output Connections][c8-display]; appendix E: [Video connector][e-video], [Video Display Enhancer][e-enh], [RF Monitor][e-rf]; appendix J: [Denise pin assignment][j-denise].
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987: chapter 1, and the B2000 video slot description. [Text of the scan on archive.org][trm].

[c3-how]: https://amigadev.grimore.org/Hardware_Manual_guide/node0063.html
[c3-table]: https://amigadev.grimore.org/Hardware_Manual_guide/node0067.html
[c3-res]: https://amigadev.grimore.org/Hardware_Manual_guide/node0069.html
[c3-color]: https://amigadev.grimore.org/Hardware_Manual_guide/node0076.html
[c3-genlock]: https://amigadev.grimore.org/Hardware_Manual_guide/node0091.html
[c3-sum]: https://amigadev.grimore.org/Hardware_Manual_guide/node0092.html
[c3-low]: https://amigadev.grimore.org/Hardware_Manual_guide/node0095.html
[c4-color]: https://amigadev.grimore.org/Hardware_Manual_guide/node00b7.html
[c3-ham]: https://amigadev.grimore.org/Hardware_Manual_guide/node0097.html
[c3-ehb]: https://amigadev.grimore.org/Hardware_Manual_guide/node0098.html
[c2-lace]: https://amigadev.grimore.org/Hardware_Manual_guide/node005c.html
[a-color]: https://amigadev.grimore.org/Hardware_Manual_guide/node0027.html
[a-bplcon]: https://amigadev.grimore.org/Hardware_Manual_guide/node0022.html
[a-beamcon]: https://amigadev.grimore.org/Hardware_Manual_guide/node0018.html
[a-vposr]: https://amigadev.grimore.org/Hardware_Manual_guide/node0045.html
[ecs-newgen]: https://amigadev.grimore.org/Hardware_Manual_guide/node009f.html
[ecs-beamcon]: https://amigadev.grimore.org/Hardware_Manual_guide/node00a7.html
[ecs-genlock]: https://amigadev.grimore.org/Hardware_Manual_guide/node00a9.html
[c8-display]: https://amigadev.grimore.org/Hardware_Manual_guide/node01a7.html
[e-video]: https://amigadev.grimore.org/Hardware_Manual_guide/node00f8.html
[e-enh]: https://amigadev.grimore.org/Hardware_Manual_guide/node00f9.html
[e-rf]: https://amigadev.grimore.org/Hardware_Manual_guide/node00fa.html
[j-denise]: https://amigadev.grimore.org/Hardware_Manual_guide/node023c.html
[trm]: https://archive.org/download/CommodoreAmigaA500A2000TechnicalReferenceManual/Commodore%20Amiga%20A500-A2000%20Technical%20Reference%20Manual_text.pdf
