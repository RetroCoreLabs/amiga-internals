# Power and connectors

Every connector on the outside of the Amiga 1000, 500 and 2000 with its pin list, the power each one may give, and the connectors inside that matter to the board logic. A `*` after a name means the line is active when low.

Where each line ends on the board (which 8520 pin, which Paula pin) is given with each list. Signal behaviour of the floppy lines, the keyboard protocol and the serial port registers are on the pages [Floppy drive](floppy-drive.md), [Keyboard](keyboard.md) and [Serial port](serial-port.md); only the wiring is here.

## Which model has which connector

| Connector | Amiga 1000 | Amiga 500, 500 Plus | Amiga 2000 |
|---|---|---|---|
| Serial, 25-pin D | sockets (female) | pins (male) | pins (male) |
| Parallel, 25-pin D | pins (male) | sockets (female) | sockets (female) |
| Video, 23-pin D, pins | yes | yes | yes |
| Composite video jack | colour | black and white | black and white (model B; none on model A) |
| TV modulator socket, 8-pin DIN | yes | no | no |
| Sound, two RCA jacks | yes | yes | yes |
| Controller ports, two 9-pin D, pins | yes | yes | yes |
| External disk, 23-pin D, sockets | yes | yes | yes |
| Keyboard | modular plug socket | keyboard is built in | 5-pin DIN |
| 86-pin expansion edge | on the right side | on the left side | inside, as the processor slot |
| Memory cartridge | 60-pin edge in the front | trapdoor header underneath | none |
| Power in | mains | square 5-pin DIN from an outside supply | mains |

Sources: Amiga Hardware Reference Manual, Appendix E ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00f4.html)) and chapter 8, "Display Output Connections" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node01a7.html)); A500/A2000 Technical Reference Manual, section 1, "External System I/O"; Amiga Hardware Database ([A1000](https://amiga.resource.cx/mod/a1000.html), [A500](https://amiga.resource.cx/mod/a500.html), [A2000](https://amiga.resource.cx/mod/a2000.html)).

## Serial port

25-pin D connector. Data in and out come from Paula (TXD pin 40, RXD pin 41); the control lines come from CIA-B port A.

| Pin | Amiga 1000 | Amiga 500, 2000 | Direction | Goes to |
|---|---|---|---|---|
| 1 | Frame ground | Frame ground | | |
| 2 | TXD | TXD | out | Paula TXD |
| 3 | RXD | RXD | in | Paula RXD |
| 4 | RTS | RTS | out | CIA-B PA6 (`$BFD000` bit 6), low = on |
| 5 | CTS | CTS | in | CIA-B PA4 (bit 4), low = on |
| 6 | DSR | DSR | in | CIA-B PA3 (bit 3), low = on |
| 7 | Signal ground | Signal ground | | |
| 8 | CD | CD | in | CIA-B PA5 (bit 5), low = on |
| 9 | - | +12 V | | |
| 10 | - | -12 V | | |
| 11 | - | AUDO, sound out | out | Left sound channel (channels 0 and 3) |
| 12 | - | - | | |
| 13 | - | - | | |
| 14 | -5 V | - | | |
| 15 | AUDO, sound out | - | out | Left sound channel |
| 16 | AUDI, sound in | - | in | Mixed into the right sound output |
| 17 | EB, buffered E clock (716 kHz) | - | out | |
| 18 | INT2* | AUDI, sound in | in | 1000: the INT2* line. 500, 2000: mixed into the right sound output |
| 19 | - | - | | |
| 20 | DTR | DTR | out | CIA-B PA7 (bit 7), low = on |
| 21 | +5 V | - | | |
| 22 | - | RI, ring | in | Tied to the parallel port SEL line, CIA-B PA2 |
| 23 | +12 V | - | | |
| 24 | C2*, 3.58 MHz clock | - | out | |
| 25 | RESB*, buffered reset | - | out | |

Sources: Amiga Hardware Reference Manual, Appendix E, "RS232 and MIDI Port" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00f5.html)) and "Serial Interface Specification, Pin Assignment" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0106.html)); CIA-B bits from Appendix F ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html)). The web copy of the first table prints "RXD" in the pin 2 cells of the Amiga columns; its own description column says "transmit data", and the same table in the A500/A2000 Technical Reference Manual, section 1, prints TxD. TXD is used here.

Notes:

- AUDI is only mixed with the analogue sound; the computer cannot read it. Source: "Serial Interface Specification".
- When RI is driven on a 500 or 2000, the parallel port SEL line is pulled low. Source: A500/A2000 Technical Reference Manual, section 1, "EIA Ring Indicate Support".
- Levels: outputs swing between -2.5 to -13.2 V and +8 to +13.2 V; an input with nothing connected reads as a positive level. Source: Appendix E, "Electrical Characteristics" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0108.html)).
- Power on the 500: 20 mA from pin 9 and 20 mA from pin 10, each through a 47 ohm resistor. Amiga 2000: 25 mA each. Source: A500/A2000 Technical Reference Manual, section 7.2.

## Parallel port

25-pin D connector. The eight data lines are CIA-A port B (`$BFE101`, direction `$BFE301`).

| Pin | Amiga 1000 | Amiga 500, 2000 | Direction | Goes to |
|---|---|---|---|---|
| 1 | DRDY* | STROBE* | out | CIA-A PC pin: pulses low after each access of port B |
| 2 | Data 0 | Data 0 | both | CIA-A PB0 |
| 3 | Data 1 | Data 1 | both | CIA-A PB1 |
| 4 | Data 2 | Data 2 | both | CIA-A PB2 |
| 5 | Data 3 | Data 3 | both | CIA-A PB3 |
| 6 | Data 4 | Data 4 | both | CIA-A PB4 |
| 7 | Data 5 | Data 5 | both | CIA-A PB5 |
| 8 | Data 6 | Data 6 | both | CIA-A PB6 |
| 9 | Data 7 | Data 7 | both | CIA-A PB7 |
| 10 | ACK* | ACK* | in | CIA-A FLAG pin: a falling edge sets the FLG interrupt flag |
| 11 | BUSY | BUSY | both | CIA-B PA0 (`$BFD000` bit 0) and CIA-B SP pin |
| 12 | POUT, paper out | POUT | both | CIA-B PA1 (bit 1) and CIA-B CNT pin |
| 13 | SEL | SEL | both | CIA-B PA2 (bit 2) |
| 14 | Ground | +5 V through a pull-up | | |
| 15 | Ground | Not connected | | |
| 16 | Ground | RESET* | out | Buffered reset line |
| 17 | Ground | Ground | | |
| 18-22 | Ground | Ground | | |
| 23 | +5 V | Ground | | |
| 24 | Not connected | Ground | | |
| 25 | RESET* | Ground | out (1000) | Buffered reset line |

Sources: Amiga Hardware Reference Manual, Appendix E, "Parallel Port" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00f6.html)), "Parallel Interface Specification, Pin Assignment" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0102.html)) and "Port Signal Assignments for 8520 CIAs" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0117.html)). The PC pin "will go low on the third cycle after a port B access": Appendix F, "Handshaking" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0132.html)).

Power: 10 mA from pin 14 on the 500 and 2000, through a 47 ohm resistor. Source: A500/A2000 Technical Reference Manual, section 7.2.

## Video

23-pin D connector with pins. The same on all three models except pin 21.

| Pin | Name | Direction | What it is |
|---|---|---|---|
| 1 | XCLK* | in | Master clock from outside (genlock) |
| 2 | XCLKEN* | in | Low: the machine runs on XCLK |
| 3 | RED | out | Analogue red |
| 4 | GREEN | out | Analogue green |
| 5 | BLUE | out | Analogue blue |
| 6 | DI | out | Digital intensity |
| 7 | DB | out | Digital blue |
| 8 | DG | out | Digital green |
| 9 | DR | out | Digital red |
| 10 | CSYNC* | out | Composite sync |
| 11 | HSYNC* | both | Horizontal sync |
| 12 | VSYNC* | both | Vertical sync |
| 13 | GNDRTN | | Return for XCLKEN* |
| 14 | ZD* | out | "Zero detect": low while the background colour is shown |
| 15 | C1* | out | Colour clock |
| 16-20 | Ground | | |
| 21 | -5 V (1000, 2000) or -12 V (500) | | |
| 22 | +12 V | | |
| 23 | +5 V | | |

Source: Amiga Hardware Reference Manual, Appendix E, "Video" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00f8.html)). HSYNC* and VSYNC* become inputs when the external sync bit of BPLCON0 is set (Appendix J, Agnus pins HSY* and VSY*). ZD* is Denise pin 33 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node023c.html)). The sync outputs are not buffered (chapter 8, "Display Output Connections").

The four digital lines on the Amiga 2000 model A video slot are named B0 = DI, B3 = DB, G3 = DG, R3 = DR: the top bit of each colour, and the lowest blue bit as intensity. Source: A500/A2000 Technical Reference Manual, section 3.4, "Video Slot Pinouts".

Power on the 500: 100 mA from pin 23, 100 mA from pin 22, 10 mA from pin 21, with no current limit. Source: same manual, section 7.2.

Other video outputs:

- Amiga 500 and Amiga 2000 model B: an RCA jack with black-and-white composite video, 16 grey levels, mixed as 30% red, 60% green, 10% blue. Sources: chapter 8, "Display Output Connections"; A500/A2000 Technical Reference Manual, section 1, "Monochrome Composite Video".
- Amiga 1000: an RCA jack with colour composite video, and the modulator socket below.

### TV modulator socket (Amiga 1000 only)

8-pin DIN, board name J2.

| Pin | Signal |
|---|---|
| 1 | Not connected |
| 2 | Ground |
| 3 | Sound left |
| 4 | Composite video |
| 5 | Ground |
| 6 | Not connected |
| 7 | +12 V |
| 8 | Sound right |

Source: Appendix E, "RF Monitor" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00fa.html)).

## Sound

Two RCA jacks, left and right. Left carries channels 0 and 3 (Paula pin 31, AUDA); right carries channels 1 and 2 (Paula pin 30, AUDB). Sources: Appendix E, serial pin notes ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0106.html)); Appendix J, Paula pins ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node023d.html)).

On the Amiga 500 and Amiga 2000 model B a low-pass filter sits before the jacks and is switched by the power light line (CIA-A PA1, `$BFE001` bit 1): line low = light bright = filter in; line high = light dim = filter out. The manuals opened do not say this for the Amiga 1000 or the Amiga 2000 model A; there the line is only the power light. Sources: A500/A2000 Technical Reference Manual, section 1, "Audio Filter Cut-out" and section 3.4, "Filter Cutoff (/LED)"; Appendix E, "Port Signal Assignments for 8520 CIAs".

## Controller ports

Two 9-pin D connectors with pins. Port 0 (board name J12, the left one, normally the mouse) is read through JOY0DAT (`$DFF00A`) and POT0DAT (`$DFF012`); port 1 (J11) through JOY1DAT (`$DFF00C`) and POT1DAT (`$DFF014`).

| Pin | Joystick | Mouse | Paddle | Light pen | Goes to |
|---|---|---|---|---|---|
| 1 | Forward* | V pulses | Extra button | - | Denise M0V / M1V; JOYxDAT bits 15-8 |
| 2 | Back* | H pulses | - | - | Denise M0H / M1H; JOYxDAT bits 7-0 |
| 3 | Left* | VQ pulses | Left button | - | Same counters as pin 1 |
| 4 | Right* | HQ pulses | Right button | - | Same counters as pin 2 |
| 5 | - | Middle button* | POT X | Pen pressed* | Paula POT0X (pin 32) / POT1X (pin 35) |
| 6 | Fire* | Left button* | - | Pen trigger* | CIA-A PA6 (port 0), PA7 (port 1); light pen input of Agnus |
| 7 | +5 V | +5 V | +5 V | +5 V | |
| 8 | Ground | Ground | Ground | Ground | |
| 9 | - | Right button* | POT Y | - | Paula POT0Y (pin 33) / POT1Y (pin 36) |

As a joystick the four direction lines are read from JOYxDAT: right = bit 1, left = bit 9, back = bit 1 exclusive-or bit 0, forward = bit 9 exclusive-or bit 8.

Sources: Amiga Hardware Reference Manual, Appendix E, "Joy Sticks" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00ff.html)) and the pages of "Game Controller Interface Specification" ([mouse](https://amigadev.grimore.org/Hardware_Manual_guide/node010a.html), [joystick](https://amigadev.grimore.org/Hardware_Manual_guide/node010b.html), [fire buttons](https://amigadev.grimore.org/Hardware_Manual_guide/node010c.html), [paddles](https://amigadev.grimore.org/Hardware_Manual_guide/node010d.html), [light pen](https://amigadev.grimore.org/Hardware_Manual_guide/node010e.html)); Appendix J for the chip pins.

The fire button table in the manual says "PRA bit 7 = left controller port, bit 6 = right controller port" in one place and "PA7 = game port 1, PA6 = game port 0" in another. Port 0 on bit 6 and port 1 on bit 7 is what the CIA-A address map and the drawing with `$BFE001` show, and is used here.

Light pen: on the Amiga 1000 the trigger is pin 6 of port 0. On the Amiga 500 and Amiga 2000 model B it is pin 6 of port 1; the model B has a jumper to move it back to port 0. Source: A500/A2000 Technical Reference Manual, section 1, "Light Pen" and section 7.4 (jumper J200).

Power: 125 mA at most from pin 7, both ports together (manual, Appendix E); the 500's own budget says 50 mA for both. The 1000 limits the current; the 500 and 2000 do not. Source: A500/A2000 Technical Reference Manual, sections 1 and 7.2.

## External disk

23-pin D connector with sockets.

| Pin | Name | Direction | What it is | Goes to |
|---|---|---|---|---|
| 1 | RDY* | in | Motor on: disk in and at speed. Motor off: one bit of the drive's identity | CIA-A PA5 (`$BFE001` bit 5) |
| 2 | DKRD* | in | Read data | Paula DKRD* (pin 37) |
| 3-7 | Ground | | | |
| 8 | MTRXD* | out | Motor on or off; a drive takes the value over at the moment its select line goes low | CIA-B PB7 (`$BFD100` bit 7) |
| 9 | SEL2B* (500, 1000); SEL3B* (2000) | out | Select | CIA-B PB5 on the 500 and 1000; PB6 on the 2000 |
| 10 | DRESB* | out | Buffered reset | Reset line |
| 11 | CHNG* | in | Low: disk was taken out; cleared by a step with a disk in | CIA-A PA2 (bit 2) |
| 12 | +5 V | | 270 mA, 410 mA surge | |
| 13 | SIDEB* | out | Low: side 1 (upper head). High: side 0 | CIA-B PB2 (bit 2) |
| 14 | WPRO* | in | Low: disk is write-protected | CIA-A PA3 (bit 3) |
| 15 | TK0* | in | Low: head is on track 0 | CIA-A PA4 (bit 4) |
| 16 | DKWEB* | out | Write gate | Paula DKWE (pin 39) |
| 17 | DKWDB* | out | Write data | Paula DKWD* (pin 38) |
| 18 | STEPB* | out | Step pulse | CIA-B PB0 (bit 0) |
| 19 | DIRB | out | Step direction: low = towards the centre (higher tracks), high = outwards | CIA-B PB1 (bit 1) |
| 20 | SEL3B* (500, 1000); not used (2000) | out | Select | CIA-B PB6 on the 500 and 1000 |
| 21 | SEL1B* (500, 1000); SEL2B* (2000) | out | Select | CIA-B PB4 on the 500 and 1000; PB5 on the 2000 |
| 22 | INDEX* | in | One pulse per turn of the disk | CIA-B FLAG pin |
| 23 | +12 V | | 160 mA, 540 mA surge | |

The select lines move one place at each drive in the chain: the drive nearest the computer uses the first select line and passes the others on, one position down. The Amiga 2000 keeps the first two selects (drives 0 and 1) inside the case, so its outside connector starts with drive 2 and can take two drives; the 500 and 1000 can take three.

Sources: Amiga Hardware Reference Manual, Appendix E, "External Disk" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00fb.html)) and "External Disk Interface Specification, Pin Assignment" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0110.html)); Appendix H ([summary](https://amigadev.grimore.org/Hardware_Manual_guide/node01a9.html), [signals](https://amigadev.grimore.org/Hardware_Manual_guide/node01aa.html)); A500/A2000 Technical Reference Manual, section 1, "External Disk Connector Pin Assignment". Which CIA-B bit drives which select: Appendix F, "Port Signal Assignments" (PB3 = internal drive, PB4 to PB6 = first to third external drive); the bit for each Amiga 2000 pin is worked out from that and the shifted pin names.

Drive identity. The manual gives the steps: turn the motor on and off once, then select and deselect the drive 32 times and read RDY* each time while the drive is selected. The first bit read is the highest (Appendix H, "Device I.D." ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node01ab.html)); Appendix E, "Identification Mode" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0111.html))).

Which 32-bit value means which drive is where the sources differ. There are two ways to write the value, and the manual mixes them:

- **Line low = 1.** The line is true when low, so a low line counts as a 1. Appendix E says to turn the bits over like this.
- **As read.** The bit is written as it comes from the CIA: a low line is a 0. The system include file `resources/disk.h` does this.

| Drive | Line during the 32 reads | Value, line low = 1 | Value, as read | Name in `resources/disk.h` |
|---|---|---|---|---|
| No drive on that select line | stays high | `$00000000` | `$FFFFFFFF` | DRT_EMPTY |
| 3.5 inch double density | stays low | `$FFFFFFFF` | `$00000000` | DRT_AMIGA |
| 3.5 inch high density, with a high density disk in it | high, low, high, low, ... | `$55555555` | `$AAAAAAAA` | DRT_150RPM |
| 5.25 inch, 40 tracks | low, high, low, high, ... | `$AAAAAAAA` | `$55555555` | DRT_37422D2S |

What each source says:

- **The manual.** Appendix E lists `$00000000` no drive, `$FFFFFFFF` Amiga standard 3.5 inch, `$55555555` 5.25 inch (48 tracks per inch, double sided), and says the bits must be turned over to fit the list. Appendix H has the same three, but calls `$00000000` "Reserved", adds `$AAAAAAAA` as "Reserved", and does not say that the bits are turned over. So the manual's first two values are written with line low = 1, and its `$55555555` for the 5.25 inch drive is the value as read. The manual has no high density drive.
- **WinUAE.** A drive that is not there keeps the line high; a double density drive keeps it low; a high density drive answers as a double density drive while it is empty or holds a double density disk, and gives the changing pattern only with a high density disk in it ([disk.cpp, lines 161-174](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L161-L174) and [lines 700-760](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L700-L760)). The motor going off sets the bit counter back, each new select moves it one step, and a 1 in the pattern pulls the line low ([disk.cpp, lines 2012-2014](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2012-L2014), [lines 3645-3668](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3645-L3668), [lines 3754-3758](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3754-L3758)). Worked through with the manual's steps, the first bit read from a high density drive is a high line and the first bit from a 5.25 inch drive is a low line, which gives the table above. (The program keeps its patterns one step turned round, so the numbers in its own list are not the numbers a program on the machine reads.)
- **FS-UAE.** The same ([disk.cpp, lines 164-177](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L164-L177), [lines 703-763](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L703-L763), [lines 2039-2041](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L2039-L2041), [lines 3719-3742](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L3719-L3742), [lines 3828-3832](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L3828-L3832)).
- **What the search found.**
    - The Linux floppy driver for the Amiga, which runs on real machines, reads the 32 bits with line low = 1 and lists: `$00000000` no unit, `$FFFFFFFF` 3.5 inch double density, `$55555555` 3.5 inch high density, `$AAAAAAAA` 5.25 inch double density ([amiflop.c, lines 226-229 and 623-670](https://github.com/torvalds/linux/blob/v6.8/drivers/block/amiflop.c#L226-L229)). This is the "line low = 1" column.
    - The include file gives DRT_AMIGA `$00000000`, DRT_37422D2S `$55555555`, DRT_EMPTY `$FFFFFFFF`, DRT_150RPM `$AAAAAAAA` ([resources/disk.h, as shipped in the MorphOS kit](https://morphos-team.net/sdk/includes/resources/disk.html)). This is the "as read" column.
    - A 1994 mailing list thread of the NetBSD Amiga port found the same two lists and that the two Commodore books give values turned over against each other ([amiga-dev, 11 April 1994](https://mail-index.netbsd.org/amiga-dev/1994/04/11/0018.html)).
- **Values used here.** The table above. Both programs, the Linux driver and the include file agree on it once the way of writing is taken into account.

!!! info "Not in the Commodore documents"
    Written with line low = 1: `$00000000` no drive, `$FFFFFFFF` 3.5 inch double density drive, `$55555555` 3.5 inch high density drive while a high density disk is in it, `$AAAAAAAA` 5.25 inch drive. A high density drive that is empty or holds a double density disk answers `$FFFFFFFF`. Sources: the program links, the Linux driver and the include file in the list above.

The drive built into the machine (drive 0):

- **The manual.** It describes the identity only for drives on the outside connector and says nothing about the built-in drive.
- **WinUAE.** The built-in drive of an Amiga 500 has no identity circuit: with the motor off its line just follows "disk ready", which reads as no drive. On every other model, the 1000 and 2000 included, the built-in drive answers like an outside double density drive ([cfgfile.cpp, lines 9922 and 9989-9990](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9989-L9990); [disk.cpp, lines 3754-3768](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3754-L3768)). A note at the top of the same file says something else: that the built-in drive of the 500 and of the 2000 never identifies ([disk.cpp, lines 161-169](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L161-L169)).
- **FS-UAE.** The same, with the same note ([cfgfile.cpp, lines 10048 and 10115-10116](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/cfgfile.cpp#L10115-L10116); [disk.cpp, lines 3828-3842](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L3828-L3842); [disk.cpp, lines 164-172](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L164-L172)).
- **What the search found.** The Linux driver carries the remark that drive 0 of at least the Amiga 500 and the Amiga 2000 does not identify itself, and takes drive 0 as a 3.5 inch double density drive when it reads "no drive" ([amiflop.c, lines 657-668](https://github.com/torvalds/linux/blob/v6.8/drivers/block/amiflop.c#L657-L668)). Commodore's Gary specification, which covers both the 500 and the 2000, has an output that holds the motor state for drive 0, a job an outside drive does with its own latch ([A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt), pin MTR0D). Both point to a built-in drive without the identity circuit on the 2000 as well.
- **Value used here.** Amiga 500: no identity, as all sources agree. Amiga 1000 and Amiga 2000: the built-in drive answers as a double density drive, which is what the programs do when set up as those models. For the Amiga 2000 this is not settled, because the Linux remark and the note in the programs say the opposite. What would settle it: run the identity steps on drive 0 of a real Amiga 2000 and of a real Amiga 1000. The system software does not care either way; it takes drive 0 as present.

## Keyboard

Two wires carry everything: KCLK (clock, driven by the keyboard) and KDAT (data, driven by both sides). KDAT goes to the SP pin of CIA-A and KCLK to its CNT pin. Source: Appendix E, "Port Signal Assignments for 8520 CIAs" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0117.html)).

| Pin | Amiga 1000, modular plug | Amiga 2000, 5-pin DIN |
|---|---|---|
| 1 | +5 V | KCLK |
| 2 | KCLK | KDAT |
| 3 | KDAT | Not connected |
| 4 | Ground | Ground |
| 5 | | +5 V |

Source: Appendix E, "Keyboard" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00f7.html)). The Amiga 2000 keyboard port may give about 250 mA (A500/A2000 Technical Reference Manual, section 7.2).

The Amiga 500 keyboard is inside the case on a cable to the board. Not known: the pin list of that header; the Amiga 500 schematic would give it. The lines are the same KCLK and KDAT plus the reset line that the three reset keys pull (A500/A2000 Technical Reference Manual, section 1, "A500 Reset").

## 86-pin expansion

An edge connector with 0.1 inch spacing, board name P2: on the side of the Amiga 500 and 1000, and inside the Amiga 2000 as the processor slot. It carries the whole 68000 bus. Columns: 500, 1000, 2000 model A ("A2000" in the manual) and 2000 model B ("A2000B").

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | Ground | 2 | Ground |
| 3 | Ground | 4 | Ground |
| 5 | +5 V | 6 | +5 V |
| 7 | Not connected | 8 | -5 V |
| 9 | Not connected (500, 1000); 28 MHz clock (2000) | 10 | +12 V |
| 11 | Not connected (500, 1000, 2000 model A); /COPCFG (model B) | 12 | CONFIG IN, tied to ground |
| 13 | Ground | 14 | /C3 clock |
| 15 | CDAC clock | 16 | /C1 clock |
| 17 | /OVR | 18 | RDY (XRDY) |
| 19 | /INT2 | 20 | /PALOPE (1000); not connected (500, 2000 model A); /BOSS (model B) |
| 21 | A5 | 22 | /INT6 |
| 23 | A6 | 24 | A4 |
| 25 | Ground | 26 | A3 |
| 27 | A2 | 28 | A7 |
| 29 | A1 | 30 | A8 |
| 31 | FC0 | 32 | A9 |
| 33 | FC1 | 34 | A10 |
| 35 | FC2 | 36 | A11 |
| 37 | Ground | 38 | A12 |
| 39 | A13 | 40 | /IPL0 |
| 41 | A14 | 42 | /IPL1 |
| 43 | A15 | 44 | /IPL2 |
| 45 | A16 | 46 | /BERR |
| 47 | A17 | 48 | /VPA |
| 49 | Ground | 50 | E clock |
| 51 | /VMA | 52 | A18 |
| 53 | /RST | 54 | A19 |
| 55 | /HLT | 56 | A20 |
| 57 | A22 | 58 | A21 |
| 59 | A23 | 60 | /BR (500, 1000, model A); /CBR (model B) |
| 61 | Ground | 62 | /BGACK |
| 63 | D15 | 64 | /BG (500, 1000, model A); /CBG (model B) |
| 65 | D14 | 66 | /DTACK |
| 67 | D13 | 68 | R/W |
| 69 | D12 | 70 | /LDS |
| 71 | D11 | 72 | /UDS |
| 73 | Ground | 74 | /AS |
| 75 | D0 | 76 | D10 |
| 77 | D1 | 78 | D9 |
| 79 | D2 | 80 | D8 |
| 81 | D3 | 82 | D7 |
| 83 | D4 | 84 | D6 |
| 85 | Ground | 86 | D5 |

Source: Amiga Hardware Reference Manual, Appendix E, "Expansion" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00fe.html)). The web copy prints pin 46 as "BEER*"; it is the 68000 bus error line.

What the special lines do (A500/A2000 Technical Reference Manual, section 3.4):

| Line | Meaning |
|---|---|
| /OVR | A card pulls it low to switch off the board's own address decoding and its DTACK for the current access. On the 500 and 2000 model B it may only be used for `$200000`-`$9FFFFF` |
| XRDY | A card pulls it low, within 60 ns of the address strobe, to hold back the board's DTACK and so lengthen the access |
| /INT2, /INT6 | Interrupt request lines, see [Interrupts](interrupts.md) |
| /IPL0-/IPL2 | The coded interrupt level from Paula to the 68000 |
| FC0-FC2 | 68000 function code lines |
| /VPA, /VMA, E | 6800-type bus cycle lines of the 68000 |
| /BR, /BG, /BGACK | 68000 bus request, grant and grant acknowledge, for a card that takes the bus over |
| /RST | The reset line itself, both directions |
| /HLT | 68000 halt line |
| /C1, /C3, CDAC | Clocks, see [Clocks and timing](clocks-and-timing.md) |
| CONFIG IN | Autoconfig chain input; grounded, so the first card on the edge is always asked first |
| /COPCFG, /BOSS, /CBR, /CBG | Model B processor slot only: lines by which a processor card takes the place of the 68000 |

Power on the Amiga 500 edge: 300 mA from pins 5 and 6, 50 mA from pin 10, 10 mA from pin 8, no current limit. The budget list calls pin 8 -12 V; the pin list above, from the other manual, calls it -5 V. The Amiga 500 supply has no -5 V, so -12 V is used here for the 500. Source: same manual, section 7.2.

## Memory cartridge connectors

### Amiga 1000 front cartridge

60-pin edge connector, 0.156 inch spacing, board name P1. It carries the chip memory bus for a second 256 KB.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | Ground | A | Ground |
| 2 | D15 | B | D14 |
| 3 | +5 V | C | +5 V |
| 4 | D12 | D | D13 |
| 5 | Ground | E | Ground |
| 6 | D11 | F | D10 |
| 7 | +5 V | H | +5 V |
| 8 | D8 | J | D9 |
| 9 | Ground | K | Ground |
| 10 | D7 | L | D6 |
| 11 | +5 V | M | +5 V |
| 12 | D4 | N | D5 |
| 13 | Ground | P | Ground |
| 14 | D3 | R | D2 |
| 15 | +5 V | S | +5 V |
| 16 | D0 | T | D1 |
| 17 | Ground | U | Ground |
| 18 | DRA4 | V | DRA3 |
| 19 | DRA5 | W | DRA2 |
| 20 | DRA6 | X | DRA1 |
| 21 | DRA7 | Y | DRA0 |
| 22 | Ground | Z | Ground |
| 23 | RAS* | AA | RRW* |
| 24 | Ground | BB | Ground |
| 25 | Ground | CC | Ground |
| 26 | CASU0* | DD | CASU1* |
| 27 | Ground | EE | Ground |
| 28 | CASL0* | FF | CASL1* |
| 29 | +5 V | HH | +5 V |
| 30 | +5 V | JJ | +5 V |

Source: Appendix E, "RAMEX" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00fd.html)). D0-D15 is the chip data bus, DRA0-DRA7 the memory address lines from Agnus (row and column in turn), RAS* the row strobe, CASU and CASL the column strobes of the upper and lower byte, RRW* the memory write line.

### Amiga 500 trapdoor

A header under a cover on the bottom, for the A501 cartridge: 512 KB of memory and the battery clock. Source: A500/A2000 Technical Reference Manual, section 1, "A500 RAM Expansion". Not known: its pin list. It is on the Amiga 500 schematic, which was not readable in the scan text used.

## Connectors inside

### Internal disk drive

34-pin ribbon header, board name J10. Odd pins 1 to 33 are ground.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 2 | CHNG* | 20 | STEPB* |
| 4 | MTR0D* (drive light) | 22 | DKWDB* |
| 6 | Not connected | 24 | DKWEB* |
| 8 | INDEX* | 26 | TK0* |
| 10 | SEL0B* | 28 | WPRO* |
| 12 | Not connected | 30 | DKRD* |
| 14 | Not connected | 32 | SIDEB* |
| 16 | MTR0D* | 34 | RDY* |
| 18 | DIRB | | |

SEL0B* is CIA-B PB3 (`$BFD100` bit 3). MTR0D* is the motor line of drive 0 alone. Every drive keeps its own motor state and takes it over from the motor bit (CIA-B PB7) at the moment its select line goes low; from the name, the latch for the internal drive is on the board and not in the drive (worked out, not printed). Drive power is a 4-pin header (J13): 1 +12 V, 2 ground, 3 ground, 4 +5 V.

Source: Appendix E, "Internal Disk" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0114.html)) and "Internal Disk Power" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0115.html)); the latch rule is the one the manual gives for every drive (Appendix H, MTRXD-, [page](https://amigadev.grimore.org/Hardware_Manual_guide/node01aa.html)).

### Amiga 2000 slots

The Amiga 2000 has five 100-pin expansion slots, the 86-pin processor slot above, a video slot, and slots of the PC kind that carry only power until a bridge card is fitted. Slot signals that matter to the board logic are on the [Amiga 2000 page](../machines/a2000/index.md). The full 100-pin list belongs on the [Zorro II](../expansion/zorro-ii.md) page.

## Power

### Amiga 500 supply plug

Square 5-pin DIN, like that of the Commodore 128.

| Pin | Signal |
|---|---|
| 1 | +5 V, 4.3 A |
| 2 | Shield ground |
| 3 | +12 V, 1.0 A |
| 4 | Signal ground |
| 5 | -12 V, 0.1 A |

Source: A500/A2000 Technical Reference Manual, section 1, "A500 Power Supply Connector". The Amiga 500 has no -5 V; its video pin 21 carries -12 V instead.

### Amiga 2000 supply

Inside the case, fed from the mains. Limits for the whole machine: +5 V 20 A, +12 V 8 A, -5 V 0.3 A, -12 V 0.3 A, and a protected +5 V for outside ports of 0.5 A. Each 100-pin slot and the processor slot may take 2 A at +5 V as a rule. Source: A500/A2000 Technical Reference Manual, section 7.2. The 50 or 60 Hz tick for the CIA-A event counter comes from this supply (section 7.4, "TICK").

### Amiga 1000 supply

Inside the case, fed from the mains. It gives +5 V, +12 V and -5 V (worked out: all three appear on the 1000's connectors above). Not known: its current limits and the pin list of its plug to the board; the Amiga 1000 service manual would give them.

## Sources

- Amiga Hardware Reference Manual, third edition: [Appendix E](https://amigadev.grimore.org/Hardware_Manual_guide/node00f3.html), [Appendix F](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html), [Appendix H](https://amigadev.grimore.org/Hardware_Manual_guide/node01a8.html), [Appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html), [chapter 8, display output](https://amigadev.grimore.org/Hardware_Manual_guide/node01a7.html).
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, [scan with text](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual): sections 1, 3.4, 7.2 and 7.4.
- Amiga Hardware Database: [A500](https://amiga.resource.cx/mod/a500.html), [A1000](https://amiga.resource.cx/mod/a1000.html), [A2000](https://amiga.resource.cx/mod/a2000.html).
- Drive identity: [Linux kernel 6.8, drivers/block/amiflop.c](https://github.com/torvalds/linux/blob/v6.8/drivers/block/amiflop.c); [resources/disk.h](https://morphos-team.net/sdk/includes/resources/disk.html); [NetBSD amiga-dev list, 11 April 1994](https://mail-index.netbsd.org/amiga-dev/1994/04/11/0018.html); Commodore, [A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt); reference code [WinUAE disk.cpp](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp) and [FS-UAE disk.cpp](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp), with the exact lines linked in the text.
