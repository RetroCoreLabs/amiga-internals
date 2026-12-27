# Video slot (Amiga 2000)

The video slot is a slot inside the Amiga 2000 for cards that work on the picture: modulators, genlocks, flicker removers. It is not a bus slot. A card in it cannot be read or written by the processor through this connector and does not take part in [Autoconfig](autoconfig.md). It gets the picture signals of the machine, some clocks, sound and power.

There are two connectors in a row:

- The **first connector**, 36 pins, is on every Amiga 2000. It gives about the same signals as the 23-pin video plug on the back. It has the form of the 36-pin extension connector of a PC-AT slot.
- The **second connector**, 36 pins, directly in front of the first, is only on the later main board (called "B2000" in the manual). It adds the rest of the digital picture bits, the printer port lines, raw sound and more.

A card that uses only the first connector fits both boards.

Source for this whole page: A500/A2000 Technical Reference Manual (Commodore, 1987), "The Amiga 2000 Video Slot", [scan at archive.org](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual). The manual was read as the text of the scan.

## First connector: signals

| Signal | Pin | Direction | What it is |
|---|---|---|---|
| Video ground | 9, 12, 13, 17, 20, 21, 24, 32 | | Ground for the picture circuits. On the first main board it is separate from digital ground; on the later board the two are joined. |
| +5 V | 6, 8 | to card | About 2 A for the video slot. |
| -5 V | 31 | to card | Small loads only. |
| +12 V | 10 | to card | Small loads only. |
| `/C1` | 34 | to card | 3.58 MHz (NTSC) or 3.55 MHz (PAL) clock, in step with the falling edge of the 7.16 MHz system clock. Also called `/CCK`. |
| `/C4` | 19 | to card | 3.58 MHz (NTSC) or 3.55 MHz (PAL) clock, in step with the rising edge of the `CDAC` clock. |
| `XCLK` | 33 | from card | Outside master clock, in place of the 28.64 MHz crystal of the machine. Should be very close to 28.64 MHz. Used only while `/XCLKEN` is low. |
| `/XCLKEN` | 16 | from card | Low: the whole machine runs from `XCLK`. This is how a genlock ties the Amiga to an outside picture. |
| Analog red | 7 | to card | 0.7 V peak to peak, 47 ohm. |
| Analog green | 11 | to card | 0.7 V peak to peak, 47 ohm. |
| Analog blue | 15 | to card | 0.7 V peak to peak, 47 ohm. |
| R3 (digital red) | 29 | to card | Highest bit of the 4-bit red value. 47 ohm. |
| G3 (digital green) | 27 | to card | Highest bit of green. |
| B3 (digital blue) | 25 | to card | Highest bit of blue. |
| B0 (digital intensity) | 23 | to card | Lowest bit of blue, used as the "intensity" line for 4-bit digital monitors. |
| `/HSYNC` | 22 | both ways | Line sync, active low, 47 ohm. |
| `/VSYNC` | 26 | both ways | Frame sync, active low, 47 ohm. |
| `/CSYNC` | 14 | to card | Combined sync, digital level, no series resistor. |
| COMP SYNC | 28 | to card | Combined sync, buffered TTL. |
| BURST | 18 | to card | Colour burst clock. For PAL the card must multiply it by 1.25 (3.55 MHz × 1.25 = 4.433 MHz). |
| `/PIXELSW` | 30 | to card | Low while the pixel being shown is the background colour (colour 0). A genlock uses it to switch to the outside picture. 47 ohm. |
| Left audio | 3 | to card | Left sound channel. |
| Right audio | 4 | to card | Right sound channel. |
| Reserved | 1, 2, 5, 35, 36 | | Not to be used. |

There is no fixed timing between `XCLK` and the clocks and picture that come out. A card must line itself up with the clocks and picture it gets back.

## First connector: pin list

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | Reserved | 2 | Reserved |
| 3 | Left audio | 4 | Right audio |
| 5 | Reserved | 6 | +5 V |
| 7 | Analog red | 8 | +5 V |
| 9 | Video ground | 10 | +12 V |
| 11 | Analog green | 12 | Video ground |
| 13 | Video ground | 14 | `/CSYNC` |
| 15 | Analog blue | 16 | `/XCLKEN` |
| 17 | Video ground | 18 | BURST |
| 19 | `/C4` | 20 | Video ground |
| 21 | Video ground | 22 | `/HSYNC` |
| 23 | B0 (digital intensity) | 24 | Video ground |
| 25 | B3 (digital blue) | 26 | `/VSYNC` |
| 27 | G3 (digital green) | 28 | COMP SYNC |
| 29 | R3 (digital red) | 30 | `/PIXELSW` |
| 31 | -5 V | 32 | Video ground |
| 33 | `XCLK` | 34 | `/C1` |
| 35 | Reserved | 36 | Reserved |

## Second connector (later main board only): signals

| Signal | Pin | Direction | What it is |
|---|---|---|---|
| Ground | 1, 5, 9, 12, 22, 32 | | Digital and video ground. |
| Audio ground | 34, 36 | | Joined to the sound ground of the main board. |
| R0, R1, R2 | 2, 3, 4 | to card | The three lower bits of red. |
| G0, G1, G2 | 6, 7, 8 | to card | The three lower bits of green. |
| B1, B2 | 10, 11 | to card | The two middle bits of blue. |
| Composite video | 13 | to card | The black-and-white composite picture, as on the composite jack of the later board. |
| TBASE | 14 | to card | The 50 Hz or 60 Hz tick that drives the time-of-day counter. A jumper picks mains frequency or frame sync as its origin. |
| `CDAC` | 15 | to card | 7.16 MHz (NTSC) or 7.09 MHz (PAL) clock, a quarter period away from the system clock. |
| `/C3` | 17 | to card | 3.58 MHz or 3.55 MHz clock, in step with the rising edge of the system clock. Also called `/CCKQ`. |
| `/LPEN` | 19 | from card | Light pen input of Agnus. A low edge stores the beam position. |
| PD0 to PD7 | 23 to 30 | both ways | The eight data lines of the printer port. |
| `/ACK` | 20 | from card | The acknowledge input of the printer port. Can cause a level 2 interrupt through the 8520 it is wired to. |
| BUSY | 18 | both ways | Printer port "busy". Also the clock of the 8520 serial register. |
| POUT | 16 | both ways | Printer port "paper out". Also the data line of the 8520 serial register. |
| SEL | 21 | both ways | Printer port "select". |
| Raw audio left | 33 | to card | Left sound before the low-pass filter. |
| Raw audio right | 35 | to card | Right sound before the low-pass filter. |
| `/LED` | 31 | to card | The line that drives the power light and switches the sound filter. |

With the four bits on the first connector (R3, G3, B3, B0) these give all 12 picture bits that Denise makes: four each for red, green and blue. The manual says the timing of the digital bits is not laid down exactly.

## Second connector: pin list

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | Ground | 2 | R0 |
| 3 | R1 | 4 | R2 |
| 5 | Ground | 6 | G0 |
| 7 | G1 | 8 | G2 |
| 9 | Ground | 10 | B1 |
| 11 | B2 | 12 | Ground |
| 13 | Composite video | 14 | TBASE |
| 15 | `CDAC` | 16 | POUT |
| 17 | `/C3` | 18 | BUSY |
| 19 | `/LPEN` | 20 | `/ACK` |
| 21 | SEL | 22 | Ground |
| 23 | PD0 | 24 | PD1 |
| 25 | PD2 | 26 | PD3 |
| 27 | PD4 | 28 | PD5 |
| 29 | PD6 | 30 | PD7 |
| 31 | `/LED` | 32 | Ground |
| 33 | Raw audio left | 34 | Audio ground |
| 35 | Raw audio right | 36 | Audio ground |

## Power

The manual's power table gives 1.0 A at +5 V for the video slot, and says the connector can carry 4 A if the whole machine's power is planned for it. The signal text says "on the order of 2 Amps". Both are in the same manual.

## Later machines

The Amiga 3000 and Amiga 4000 have a video slot in line with one of their Zorro III slots. The bus manual names it as one of the connectors that can sit in line with a bus slot.

**Not known:** the pin list of the Amiga 3000 and Amiga 4000 video slot, which has more picture bits. The Amiga 3000 service manual or schematics would settle it.

Source for the remark: Amiga Hardware Reference Manual, appendix K, [Multiple Transfer Cycles](https://amigadev.grimore.org/Hardware_Manual_guide/node02aa.html).

## What a model in software needs

Nothing in the address map. A model of a card in this slot works on the picture after it is made: it gets the 12-bit colour of each pixel, the "pixel is colour 0" line and the sync lines, and it may supply the master clock.

## Sources

- A500/A2000 Technical Reference Manual, Commodore-Amiga, 1987, "The Amiga 2000 Video Slot" and "Video Slot Pinouts".
- Amiga Hardware Reference Manual, 3rd edition, appendix K, page linked above.
