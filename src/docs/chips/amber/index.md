# Amber

Amber is the control chip of the display enhancer on the Amiga 3000 board. The display enhancer takes the 15 kHz picture that the custom chips make and puts out a 31 kHz picture on a second video plug, the 15-pin VGA-type plug, so that an ordinary multiscan or VGA monitor can show it without flicker.

Commodore's words: Amber is the gate array that controls the display enhancer and, together with some special video memories, gives a de-interlacer at low cost. Source: A3000 System Schematics, April 1990, "Custom chips".

Amber has no registers. A program cannot read or write anything in it, and it does not change what the custom chips do. A machine model that only has to run programs can leave Amber out and show the picture of the custom chips; only the second video plug needs it.

## Versions

| Name | Chip number | Commodore part number | Used in | Source |
|---|---|---|---|---|
| Amber | 51 | 390538-03 | A3000, A3000 tower, the A2320 card | Big Book of Amiga Hardware |

The A2320 is a card for the video slot of the Amiga 2000 that carries the same chip and the same circuit as the Amiga 3000 board. Source: Amiga Hardware Database, A2320.

Not known: the pin list. The A3000 schematic sheets show it; the scan has no usable text.

## What the display enhancer does

- Every picture at 15 kHz line rate (PAL 50 Hz or NTSC 60 Hz, interlaced or not) is put out at twice the line rate, about 31 kHz. Source: notes on the A3000 by Dave Haynie ("all of the 15 kHz modes are translated to 31 kHz modes for VGA compatibility at the 15 pin video port"); Amiga Hardware Database, A2320 ("doubles all 15.75 kHz screen modes to 31.5 kHz").
- A picture that is not interlaced has each line shown twice.
- An interlaced picture has its two fields put together: the enhancer keeps the lines of the field before in memory and puts them out between the lines of the field that is coming in, so every output picture holds all lines. Source: A3000 System Schematics ("D-interlacer"); Amiga Hardware Database, A2320 (a bank of dual-port memory, where new video is written and stored video is read at the same time).
- Modes with 35 ns pixels (1280 pixels across) come out with every second pixel lost. All other 15 kHz modes come out complete. Source: notes on the A3000 by Dave Haynie.
- A mode that the custom chips already make at 31 kHz does not need doubling. The A2320 card has a switch to turn the enhancer off for such modes; on that card some doubled modes of the later chip set are doubled a second time by mistake when the switch is left on. Source: Amiga Hardware Database, A2320. Not known: how the Amiga 3000 board tells a 31 kHz mode from a 15 kHz one. The schematic sheets would settle it.
- The enhancer stores 12 bits of colour for each pixel, 4 for each of red, green and blue, which is all that the chip set of the Amiga 3000 gives. Source: Amiga Hardware Database, A2320, which says the card takes 12 bits and, on an Amiga 4000, uses only the upper 12 of the 24 colour bits.

## Parts beside Amber

The parts list of the Amiga 3000 board (assembly 313310 rev D) names two memory types next to Amber. Source: A3000 System Schematics, parts list.

| Part | What it is |
|---|---|
| MSM514221RS-6 | Video memory |
| UPD42101C-2 | Video memory |

Not known: how many of each are fitted, which one holds a field and which one holds a line, and the clock that reads them out. The schematic sheets would settle it.

## Machines

- [Amiga 3000](../../machines/a3000/index.md) and the tower. The Amiga 4000 has no display enhancer.

## Sources

- A3000 System Schematics, Commodore part number 314677-02, April 1990: <https://archive.org/details/a-3000-system-schematics-pn-314677-02-1990-apr>. Text pages and parts lists read; schematic sheets not.
- Notes on the A3000 by Dave Haynie: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/a3000.des.txt>. Read in full.
- Amiga Hardware Database, page A2320: <https://amiga.resource.cx/exp/a2320>. Read.
- Big Book of Amiga Hardware, page "Amber": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1481>. Read.
