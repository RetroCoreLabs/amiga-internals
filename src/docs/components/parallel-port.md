# Parallel port

The parallel port is a 25-pin connector, mostly used for a printer. It is not a chip of its own: it is port B of CIA-A (8 data lines), the two handshake pins of CIA-A (strobe out, acknowledge in) and three pins of CIA-B port A (busy, paper out, select). All 8 data lines and the three status lines can be inputs or outputs, so the port also works for input and for two-way devices.

"HRM" is the Amiga Hardware Reference Manual. The chip itself is described on the [8520 CIA](../chips/cia-8520/index.md) page. Sources are listed at the end.

## Registers and bits

| Signal | Chip pin | Register | Bit | Direction |
|---|---|---|---|---|
| Data 7-0 | CIA-A PB7-PB0 | PRB `$BFE101` | 7-0 | Set by DDRB `$BFE301`: 1 = output |
| Strobe (/DRDY) | CIA-A PC | none: pulses by itself | | Output |
| Acknowledge (/ACK) | CIA-A FLAG | ICR `$BFED01` | 4 (FLG) | Input |
| Busy (BUSY) | CIA-B PA0, and CIA-B SP | PRA `$BFD000` | 0 | Set by DDRA `$BFD200` |
| Paper out (POUT) | CIA-B PA1, and CIA-B CNT | PRA `$BFD000` | 1 | Set by DDRA `$BFD200` |
| Select (SEL) | CIA-B PA2 | PRA `$BFD000` | 2 | Set by DDRA `$BFD200` |

- BUSY, POUT and SEL are plain port pins. Their printer meanings (buffer full, out of paper, printer selected) are only the usual use. A 1 on the pin reads as 1.
- BUSY and POUT are also wired to the serial data pin (SP) and serial clock pin (CNT) of CIA-B, so CIA-B's serial register can be used over these two lines.
- On the A500 and A2000, SEL is shared with the ring indicator pin of the serial port.

Source: HRM appendix F, first page and port list (see the CIA page); HRM appendix E, [Port Signal Assignments for 8520 CIAs][e-portsig], [Parallel pin assignment][e-pins].

## Sending a byte (output)

1. Software sets DDRB to `$FF` (all data lines outputs) once.
2. Software writes the byte to PRB (`$BFE101`). The data lines change.
3. The CIA pulses the strobe line low by itself: PC goes low on the third chip clock after the access to PRB and stays low for one chip clock.
4. The printer takes the byte and pulses /ACK low.
5. The falling edge of /ACK sets bit 4 (FLG) in CIA-A's ICR. If that bit is enabled in the CIA's mask, CIA-A pulls its IRQ line low: interrupt request bit 3 (PORTS), level 2.
6. Software reads the ICR (which clears it) and sends the next byte.

Timing from the manual, in microseconds:

| | Min | Typical | Max | Meaning |
|---|---|---|---|---|
| T1 | 4.3 | | 5.3 | From data valid to strobe low |
| T3 | | 1.4 | | Width of the strobe pulse |
| T2 | | | set by software | Data stays valid after the strobe ends, until the next write |
| T4 | 0 | | set by the device | From strobe low to /ACK low |
| T5 | | | set by the device | Width of /ACK |

One chip clock is 1.397 microseconds (NTSC) or 1.410 microseconds (PAL), so T3 is one chip clock and T1 is about three to four.

Source: HRM chapter 8, [Parallel I/O Interface][c8-par]; HRM appendix F, Handshaking (see the CIA page); HRM appendix E, [Interface Timing, Output Cycle][e-out].

## Reading a byte (input)

1. Software sets DDRB to `$00` (all data lines inputs).
2. The device puts a byte on the data lines and pulses /ACK low ("data ready").
3. The falling edge sets ICR bit 4 as above.
4. Software reads PRB (`$BFE101`).
5. The read is an access to port B, so the CIA pulses the strobe line low by itself, one chip clock wide (1.4 microseconds). Here it means "data taken".

Source: HRM appendix E, [Interface Timing, Input Cycle][e-in]; HRM appendix F, Handshaking.

The strobe pulse comes after every access to PRB, read or write. It cannot be switched off.

!!! info "Not in the Commodore documents"
    A read of PRB gives, for each line set as output, the value last written, and for each line set as input, the level on the pin; a line with nothing connected reads 1.

    Source: [WinUAE, cia.cpp lines 1953 to 1992](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1953-L1992).

## Interrupt

| Event | CIA-A ICR bit | INTREQ bit | Level |
|---|---|---|---|
| Falling edge on /ACK | 4 (FLG) | 3 (PORTS) | 2 |

The ICR bit is set whether or not the mask enables it, so software can also poll it. Reading the ICR clears all its bits, including those of the two timers and the keyboard, so the reader must act on every bit it finds.

Source: HRM appendix E, [Parallel pin assignment][e-pins] (the ACK note); HRM appendix F, Interrupt Control Register (see the CIA page).

## Connector

25-pin D connector. With pins (male) on the A1000; with sockets (female) on the A500 and A2000, like on IBM-type computers.

| Pin | A1000 | A500, A2000, A3000 | Chip pin |
|---|---|---|---|
| 1 | /DRDY | /STROBE | CIA-A PC |
| 2 | Data 0 | Data 0 | CIA-A PB0 |
| 3 | Data 1 | Data 1 | CIA-A PB1 |
| 4 | Data 2 | Data 2 | CIA-A PB2 |
| 5 | Data 3 | Data 3 | CIA-A PB3 |
| 6 | Data 4 | Data 4 | CIA-A PB4 |
| 7 | Data 5 | Data 5 | CIA-A PB5 |
| 8 | Data 6 | Data 6 | CIA-A PB6 |
| 9 | Data 7 | Data 7 | CIA-A PB7 |
| 10 | /ACK | /ACK | CIA-A FLAG |
| 11 | BUSY (serial data) | BUSY | CIA-B PA0 and SP |
| 12 | POUT (serial clock) | POUT | CIA-B PA1 and CNT |
| 13 | SEL | SEL | CIA-B PA2 |
| 14 | Ground | +5 V through a pull-up | |
| 15 | Ground | not connected | |
| 16 | Ground | /RESET (system reset, output) | |
| 17 | Ground | Ground | |
| 18-22 | Ground | Ground | |
| 23 | +5 V | Ground | |
| 24 | not connected | Ground | |
| 25 | /RESET (system reset, output) | Ground | |

The pin use is like Centronics but not the same; pins 14 to 25 differ from an IBM-type printer port (which has auto feed on 14, error on 15, init on 16, select in on 17). An A1000 cable must not be used on a later model or the other way round, because +5 V and ground change places on pin 23.

Source: HRM appendix E, [Parallel Port][e-conn], [Parallel Interface Specification][e-spec], [Pin assignment (J8)][e-pins].

Not known: the value of the pull-up on pin 14 and the buffer parts between the CIA pins and the connector on each board. The board schematics settle it.

## Sources

- Amiga Hardware Reference Manual, chapter 8: [Parallel I/O Interface][c8-par].
- Amiga Hardware Reference Manual, appendix E: [Parallel Port][e-conn], [Parallel Interface Specification][e-spec], [Pin assignment (J8)][e-pins], [Interface Timing, Output Cycle][e-out], [Interface Timing, Input Cycle][e-in], [Port Signal Assignments for 8520 CIAs][e-portsig].
- Amiga Hardware Reference Manual, appendix F "8520 Complex Interface Adapters": [address maps][f-top], [Handshaking][f-hs], [Interrupt Control Register][f-icr], [Port Signal Assignments][f-portsig].

[c8-par]: https://amigadev.grimore.org/Hardware_Manual_guide/node01a6.html
[e-conn]: https://amigadev.grimore.org/Hardware_Manual_guide/node00f6.html
[e-spec]: https://amigadev.grimore.org/Hardware_Manual_guide/node0101.html
[e-pins]: https://amigadev.grimore.org/Hardware_Manual_guide/node0102.html
[e-out]: https://amigadev.grimore.org/Hardware_Manual_guide/node0103.html
[e-in]: https://amigadev.grimore.org/Hardware_Manual_guide/node0104.html
[e-portsig]: https://amigadev.grimore.org/Hardware_Manual_guide/node0117.html
[f-top]: https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html
[f-hs]: https://amigadev.grimore.org/Hardware_Manual_guide/node0132.html
[f-icr]: https://amigadev.grimore.org/Hardware_Manual_guide/node0142.html
[f-portsig]: https://amigadev.grimore.org/Hardware_Manual_guide/node014a.html
