# Keyboard processor

Every Amiga keyboard has a single-chip processor with its own ROM program. It scans the key grid, keeps a short list of waiting key codes, drives the Caps Lock light, and talks to the computer over the two lines KCLK and KDAT. What it sends, and when, is on the [Keyboard](../../components/keyboard.md) page. This page is about the chip itself.

Little of this is in Commodore's programming manuals. The part lists below come from another site, named with each table.

## Which chip in which keyboard

| Keyboard | Chip | Commodore part number | Package |
|---|---|---|---|
| A1000 | 6570-033 (a 6500/1 with Commodore's program) | 328191-01 | 40-pin DIP |
| A500 | 6570-036 (a 6500/1 with Commodore's program) | 328191-02 | 40-pin DIP, position IC1 on the keyboard board |
| A2000 (Hi-Tek and Mitsumi makes) | 6570-036 | 328191-02 | 40-pin DIP |
| A2000 (Cherry make) | not a 6570-036 | | |
| A3000 | 6570-036 | 328191-02 | 40-pin DIP |
| A600 | 6571 (6571R4PL or 6571R6PL), on the main board at U13 | 391079-01 | 44-pin PLCC |
| A1200 | MC68HC05C4A (4 KB ROM) or MC68HC05C12 (12 KB ROM), on the main board at U13 | 391508-01 (Commodore), 391508-02 (Amiga Technologies) | 44-pin PLCC |

Source: amiga-stuff.com, the pages [6500/1 (6570, 6571)][as-6500] and [68HC05][as-hc05] (chip, part number, position). Telcontar.net, [MOS Technology][telc] (6570-036 in the Hi-Tek and Mitsumi A2000 keyboards and in the A500 keyboard, not in the Cherry one).

The 6500/1 is a single-chip computer with a 6502 processor core, ROM, RAM, a timer and four 8-bit ports (PA, PB, PC, PD).

Not known:

- Which processor the Cherry-made A2000 keyboard uses. A photo of the keyboard board or its service sheet would settle it.
- Which processor the A4000 keyboard uses.
- The ROM size, RAM size and clock rate of each 6570 version. The 6500/1 data sheet from MOS Technology would settle it; it has not been opened for this page.
- The ROM program of each version. No Commodore listing has been found.

## The A1000 and A500 versions are not alike

The 6570-033 (A1000) and the 6570-036 (A500) have KCLK and KDAT on swapped pins:

| Pin | Port bit | A1000 keyboard | A500 keyboard |
|---|---|---|---|
| 37 | PA1 | KDAT | KCLK |
| 38 | PA0 | KCLK | KDAT |

A 6570-036 can replace a 6570-033 in an A1000 keyboard when those two lines are swapped. Commodore described this repair in a service note (Techtopics 18/3-4.1, as quoted on the same page).

Source: amiga-stuff.com, [6500/1 (6570, 6571)][as-6500].

## Pins of the 6570 in the A1000 and A500 keyboards

| Pin | Name | A1000 keyboard | A500 keyboard |
|---|---|---|---|
| 1 | VRR | +5 V | +5 V |
| 2 | PD7 | not used | to a 74LS123 chip, not to a key (column 15 of the grid holds only spare places) |
| 3-9 | PD6-PD0 | key grid columns 14-8 | key grid columns 14-8 |
| 10 | XTI | crystal | crystal |
| 11 | XTO | | |
| 12 | GND | ground | ground |
| 13-20 | PC7-PC0 | key grid columns 7-0 | key grid columns 7-0 |
| 21 | CNTR | not used | ground |
| 22 | PB7 | Caps Lock light | Caps Lock light |
| 23 | PB6 | Left Amiga key | Left Amiga key |
| 24 | PB5 | Left Alt key | Left Alt key |
| 25 | PB4 | Left Shift key | Left Shift key |
| 26 | PB3 | Ctrl key | Ctrl key |
| 27 | PB2 | Right Amiga key | Right Amiga key |
| 28 | PB1 | Right Alt key | Right Alt key |
| 29 | PB0 | Right Shift key | Right Shift key |
| 30 | VCC | +5 V | +5 V |
| 31-36 | PA7-PA2 | key grid rows 5-0 | key grid rows 5-0 |
| 37 | PA1 | KDAT | KCLK |
| 38 | PA0 | KCLK | KDAT |
| 39 | /RES | reset circuit (NE556) | reset circuit (74LS27) |
| 40 | /NMI | +5 V | +5 V |

Source: amiga-stuff.com, [6500/1 (6570, 6571)][as-6500], for the pins. The column and row numbers beside PD, PC and PA are from the matrix table in the Amiga Hardware Reference Manual, appendix G, which names the columns PD.7-PD.0 and PC.7-PC.0, the rows "bit 7" to "bit 2", and the seven single keys "bit 6" to "bit 0". That fits ports PD and PC for the columns, PA7-PA2 for the rows and PB6-PB0 for the single keys. The manual does not name the ports of the rows and the single keys; the fit with the pin list is our reading.

## The key grid

The grid has 16 columns (15 to 0) and 6 rows (5 to 0). Each crossing holds one key. The number is the key code in hex; the name is the print on the USA keyboard.

| Column | Port bit | Row 5 | Row 4 | Row 3 | Row 2 | Row 1 | Row 0 |
|---|---|---|---|---|---|---|---|
| 15 | PD.7 | 0E spare | 1C spare | 2C spare | 47 spare | 48 spare | 49 spare |
| 14 | PD.6 | 5D pad `*` (1) | 30 key in left Shift (2) | 62 Caps Lock | 42 Tab | 00 `` ` `` | 45 Esc |
| 13 | PD.5 | 5E pad `+` (1) | 31 Z | 20 A | 10 Q | 01 `1` | 5A pad `(` (1) |
| 12 | PD.4 | 3F pad 9 | 32 X | 21 S | 11 W | 02 `2` | 50 F1 |
| 11 | PD.3 | 2F pad 6 | 33 C | 22 D | 12 E | 03 `3` | 51 F2 |
| 10 | PD.2 | 1F pad 3 | 34 V | 23 F | 13 R | 04 `4` | 52 F3 |
| 9 | PD.1 | 3C pad `.` | 35 B | 24 G | 14 T | 05 `5` | 53 F4 |
| 8 | PD.0 | 3E pad 8 | 36 N | 25 H | 15 Y | 06 `6` | 54 F5 |
| 7 | PC.7 | 2E pad 5 | 37 M | 26 J | 16 U | 07 `7` | 5B pad `)` (1) |
| 6 | PC.6 | 1E pad 2 | 38 `,` | 27 K | 17 I | 08 `8` | 55 F6 |
| 5 | PC.5 | 43 pad Enter | 39 `.` | 28 L | 18 O | 09 `9` | 5C pad `/` (1) |
| 4 | PC.4 | 3D pad 7 | 3A `/` | 29 `;` | 19 P | 0A `0` | 56 F7 |
| 3 | PC.3 | 2D pad 4 | 3B spare | 2A `'` | 1A `[` | 0B `-` | 57 F8 |
| 2 | PC.2 | 1D pad 1 | 40 Space | 2B key in Return (2) | 1B `]` | 0C `=` | 58 F9 |
| 1 | PC.1 | 0F pad 0 | 41 Backspace | 46 Del | 44 Return | 0D `\` | 59 F10 |
| 0 | PC.0 | 4A pad `-` | 4D Cursor down | 4E Cursor right | 4F Cursor left | 4C Cursor up | 5F Help |

(1) A500, A2000 and A3000 keyboards only. (2) International keyboards only.

Seven keys are not in the grid. Each has its own input and can always be read on its own:

| Bit | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|
| Key | Left Amiga | Left Alt | Left Shift | Ctrl | Right Amiga | Right Alt | Right Shift |
| Code | 66 | 64 | 60 | 63 | 67 | 65 | 61 |

Source: Amiga Hardware Reference Manual, appendix G, [Matrix Table][g-matrix].

Not known: whether the processor drives the columns and reads the rows or the other way round, the scan rate, and how long a key must be steady before its code is sent. The ROM program or a measurement on a keyboard would settle it.

## What the program must do

All of this is from the Amiga Hardware Reference Manual, appendix G, and is described on the [Keyboard](../../components/keyboard.md) page:

- self-test at start (ROM checksum, RAM test, watchdog timer test) and the blink codes on failure
- sending single 1 bits until the first handshake
- the `$FD` ... `$FE` list of keys held at start
- sending each code highest key-code bit first with the up/down bit last, about 60 microseconds a bit
- waiting up to 143 milliseconds for the handshake, then getting back in step and sending `$F9` and the code again
- a waiting list of 10 key codes, `$FA` on overflow
- Caps Lock: one code per push, the light toggled by the keyboard itself
- reset warning (`$78` twice) on keyboards that have it, then KCLK low for at least 500 milliseconds

From the A500 keyboard on, the program also holds back codes while three keys form a rectangle in the grid, so that no false fourth key is sent. The A1000 program sends the false key. Source: Amiga Hardware Reference Manual, chapter 8, [Limitations of the Keyboard][c8-limits].

## The A600 and A1200

On these two the keyboard is a bare key grid on a ribbon cable, and the processor sits on the main board (U13). It talks to CIA-A over the same two lines, named /KB_CLOCK and /KB_DATA there.

| | A600 | A1200 |
|---|---|---|
| Chip | 6571, 44-pin PLCC | MC68HC05C4A or MC68HC05C12, 44-pin PLCC |
| Data line | PA0 = /KB_DATA | PB0 = /KB_DATA (also on the TCAP input) |
| Clock line | PA1 = /KB_CLOCK | PB1 = /KB_CLOCK |
| Reset out | | TCMP pin = /KB_RESET |
| Key grid | ports PA, PB, PC, PD to connector CN13 | ports PA, PB, PC, PD to connector CN13 |
| Caps Lock light | PB7, through a transistor | PC7, through a resistor |

Source: amiga-stuff.com, [6500/1 (6570, 6571)][as-6500] and [68HC05][as-hc05].

Not known: whether the A600 and A1200 processors send the reset warning code, and the exact timing of their reset output. The main board schematics of the A600 and A1200 would settle the wiring; the timing needs a measurement or the ROM program.

## Machines

A1000, A500, A2000, A3000: processor inside the keyboard. A600, A1200: processor on the main board. See [Machines](../../machines/index.md).

## Sources

- amiga-stuff.com, Ronald van Dijk: [6500/1 (6570, 6571) used in Commodore and Amiga equipment][as-6500], [68HC05 used in Commodore and Amiga equipment][as-hc05].
- Telcontar.net, Daniel Beardsmore: [MOS Technology][telc], section "Keyboard controllers".
- Amiga Hardware Reference Manual, appendix G: [Matrix Table][g-matrix]; chapter 8: [Limitations of the Keyboard][c8-limits].

[as-6500]: https://amiga-stuff.com/hardware/6500_1.html
[as-hc05]: https://amiga-stuff.com/hardware/68hc05.html
[telc]: https://telcontar.net/KBK/MOS_Technology/
[g-matrix]: https://amigadev.grimore.org/Hardware_Manual_guide/node017a.html
[c8-limits]: https://amigadev.grimore.org/Hardware_Manual_guide/node019e.html
