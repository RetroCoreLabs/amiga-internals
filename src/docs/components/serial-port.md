# Serial port

The serial port is a 25-pin RS-232 connector. The data lines (transmit and receive) belong to a UART inside Paula. The control lines (DTR, RTS, CTS, DSR, CD) are plain port pins on CIA-B and have no effect on the UART.

"HRM" is the Amiga Hardware Reference Manual. Sources are listed at the end.

## Registers

| Register | Address | Access | Use |
|---|---|---|---|
| SERDATR | `$DFF018` | read | Received data and status |
| SERDAT | `$DFF030` | write | Data to send, with its stop bits |
| SERPER | `$DFF032` | write | Bit rate and 8 or 9 data bits |
| ADKCON | `$DFF09E` | write | Bit 11 forces the transmit line low (break) |
| ADKCONR | `$DFF010` | read | Read-back of ADKCON |
| INTREQ / INTREQR | `$DFF09C` / `$DFF01E` | write / read | Bit 0 TBE, bit 11 RBF |
| INTENA / INTENAR | `$DFF09A` / `$DFF01C` | write / read | The same bits as enables |
| CIA-B PRA | `$BFD000` | read, write | Control lines |

Source: HRM appendix B, [register summary in address order][b-sum]; HRM appendix A, [SERDAT, SERDATR][a-serdat], [SERPER][a-serper], [ADKCON][a-adkcon].

## SERPER (`$DFF032`, write)

| Bits | Name | Meaning |
|---|---|---|
| 15 | LONG | 1 = the receiver takes 9 data bits before it reports "full". 0 = 8 data bits |
| 14-0 | RATE | Bit rate divider N |

One bit lasts N + 1 colour clocks.

| | NTSC | PAL |
|---|---|---|
| Colour clock | 3,579,545 Hz (279.36 ns) | 3,546,895 Hz (281.94 ns) |
| Bit rate | 3,579,545 / (N + 1) | 3,546,895 / (N + 1) |
| N for a wanted rate | (3,579,545 / rate) - 1 | (3,546,895 / rate) - 1 |

Example from the manual: 9600 bits per second on NTSC needs N = 371.

The UART can go from 110 to over 1,000,000 bits per second. With a cable, 150,000 to 250,000 is the most that works. The connector specification gives 19,200 as the highest rate for RS-232 use and 31,250 for MIDI with an adapter.

The same rate is used for sending and receiving.

Source: HRM chapter 8, [Setting the Baud Rate][c8-baud], [Setting the Receive Mode][c8-mode], [Introduction to Serial Circuitry][c8-intro]; HRM appendix A, [SERPER][a-serper]; HRM appendix E, [Serial Interface Timing][e-timing].

## SERDAT (`$DFF030`, write)

| Bits | Content |
|---|---|
| 15-10 | 0 |
| 9 | Stop bit (1), when 9 data bits are sent |
| 8 | Stop bit (1), or data bit 8 when 9 data bits are sent |
| 7-0 | Data bits 7-0 |

The word holds the data bits with 1 bits above them as stop bits. The number of data bits sent is set only by where the 1 bits are; the LONG bit of SERPER does not matter for sending. Typical values: `$0100 + byte` for 8 data bits and one stop bit, `$0300 + byte` for 8 data bits and two stop bits.

How sending works:

1. A write to SERDAT puts the word in the transmit buffer.
2. As soon as the transmit shift register is free, the word moves from the buffer into it. The buffer is then free again: the TBE bit goes to 1 and interrupt request bit 0 is set.
3. The shift register first sends one start bit (line low) on its own. The start bit is not part of the written word.
4. It then sends the word lowest bit first, one bit per N + 1 colour clocks, shifting zeros in from the top.
5. It stops when all 1 bits have gone out, that is when the last 1 bit has been sent and the rest of the shift register is 0. That last 1 bit is the stop bit and leaves the line high (idle). The TSRE bit then goes to 1, unless another word is waiting in the buffer.

A word of all zeros starts no transmission.

Source: HRM chapter 8, [How Output Data is Transmitted][c8-out], [Specifying the Register Contents][c8-reg]; HRM appendix A, [SERDAT, SERDATR][a-serdat].

## SERDATR (`$DFF018`, read)

| Bit | Name | Meaning |
|---|---|---|
| 15 | OVRUN | Overrun: a new word arrived before the last one was taken. Cleared by clearing interrupt request bit 11 (RBF) |
| 14 | RBF | Receive buffer full. A copy of interrupt request bit 11. Cleared by clearing that interrupt request bit |
| 13 | TBE | Transmit buffer empty: SERDAT can take the next word |
| 12 | TSRE | Transmit shift register empty: everything has been sent and the line is idle. Goes to 0 when SERDAT is written |
| 11 | RXD | The level on the receive pin of Paula right now. 1 = idle (line at rest) |
| 10 | | Not used, reads 0 |
| 9 | STP | Stop bit, when 9 data bits are received |
| 8 | STP / DB8 | Stop bit when 8 data bits are received, data bit 8 when 9 are received |
| 7-0 | DB7-DB0 | Received data. A 1 on the line reads as 1 |

How receiving works:

1. The receiver looks at the receive pin every N + 1 colour clocks. It expects one start bit, 8 or 9 data bits (LONG) and at least one stop bit.
2. Bits come in lowest bit first into the receive shift register.
3. When the word is complete it is copied to the receive buffer (SERDATR bits 9-0). RBF goes to 1 and interrupt request bit 11 is set. The shift register is free for the next word at once.
4. Software reads SERDATR and then clears interrupt request bit 11 by writing `$0800` to INTREQ.
5. If the next word is complete before interrupt request bit 11 has been cleared, OVRUN is set.

Source: HRM chapter 8, [Contents of the Receive Data Register][c8-recv] (table 8-9), [Setting the Receive Mode][c8-mode]; HRM appendix A, [SERDAT, SERDATR][a-serdat].

!!! info "Not in the Commodore documents"
    - Reading SERDATR does not clear RBF or OVRUN. Both go to 0 only when interrupt request bit 11 is cleared through INTREQ.
    - TSRE reads 1 only when TBE is also 1: nothing in the buffer and nothing in the shift register.

    Source: [WinUAE, serial.cpp lines 873 to 887](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/serial.cpp#L873-L887), [WinUAE, serial.cpp lines 930 to 937](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/serial.cpp#L930-L937).

Not known: at which point inside a bit the receiver samples the pin, and how it lines up on the start bit. The manual says only "N + 1 colour clocks between samples". A test that feeds bits with a known shift and looks for the first wrong byte would settle it.

## Interrupts

| INTREQ bit | Name | Level | Set when |
|---|---|---|---|
| 0 | TBE | 1 | The transmit buffer has been emptied into the shift register |
| 11 | RBF | 5 | A received word has been copied into the receive buffer |

Both stay set until software clears them by writing the bit to INTREQ with bit 15 = 0.

Source: HRM chapter 7, [Serial Port Interrupts][c7-ser], [interrupt priorities][c7-prio]; HRM appendix A, [INTENA, INTENAR][a-intena].

## Break

ADKCON bit 11 (UARTBRK) = 1 forces the transmit pin to 0. ADKCON is set and cleared like INTENA: bit 15 = 1 sets the bits written as 1, bit 15 = 0 clears them.

Source: HRM chapter 8, [Contents of the Receive Data Register][c8-recv] (the ADKCON part of table 8-9); HRM appendix A, [ADKCON][a-adkcon].

## Control lines on CIA-B

Port A of CIA-B, register `$BFD000`, direction register `$BFD200`.

| Bit | Line | Direction | Connector pin | Level |
|---|---|---|---|---|
| 7 | /DTR | output | 20 | 0 = active |
| 6 | /RTS | output | 4 | 0 = active |
| 5 | /CD | input | 8 | 0 = active |
| 4 | /CTS | input | 5 | 0 = active |
| 3 | /DSR | input | 6 | 0 = active |
| 2 | SEL | | 22 (ring indicator), A500 and A2000 only | shared with the printer's select line |

- These lines are fully under software control. They do not start, stop or gate the UART.
- An input with nothing connected reads the same as a positive voltage on the line.

Source: HRM appendix F, port list (see [8520 CIA](../chips/cia-8520/index.md)); HRM appendix E, [Serial pin assignment][e-pins], [Serial Interface Timing][e-timing], [Electrical Characteristics][e-elec].

## Connector

25-pin D connector. HRM appendix E describes it as a connector with sockets (female). The use of the extra pins differs between the A1000 and the later models.

| Pin | RS-232 name | A1000 | A500, A2000, A3000 | Notes |
|---|---|---|---|---|
| 1 | GND | Frame ground | Frame ground | Not to be joined to signal ground |
| 2 | TXD | TXD | TXD | Transmit data, output from Paula |
| 3 | RXD | RXD | RXD | Receive data, input to Paula |
| 4 | RTS | RTS | RTS | Output, CIA-B PA6 |
| 5 | CTS | CTS | CTS | Input, CIA-B PA4 |
| 6 | DSR | DSR | DSR | Input, CIA-B PA3 |
| 7 | GND | Signal ground | Signal ground | |
| 8 | CD | CD | CD | Input, CIA-B PA5 |
| 9 | | | +12 V | |
| 10 | | | -12 V | |
| 11 | | | AUDO | Sound out, the manual's connector page says "left (channels 0, 3)"; which side that pair is on is discussed on the [Sound](sound.md) page |
| 14 | | -5 V | | 50 mA at most |
| 15 | | AUDO | | Sound out, the manual's connector page says "left (channels 0, 3)"; which side that pair is on is discussed on the [Sound](sound.md) page |
| 16 | | AUDI | | Sound in, the manual's connector page says it is mixed into "right (channels 1, 2)". The computer cannot read it |
| 17 | | EB | | Buffered clock, 716 kHz (the E clock) |
| 18 | | /INT2 | AUDI | A1000: interrupt line. Later models: sound in, mixed into the right output |
| 20 | DTR | DTR | DTR | Output, CIA-B PA7 |
| 21 | | +5 V | | |
| 22 | RI | | RI | Ring indicator, shared with printer select (CIA-B PA2) |
| 23 | | +12 V | | |
| 24 | | /C2 | | 3.58 MHz clock |
| 25 | | /RESB | | Buffered system reset |

Pins 12, 13 and 19 are not connected on any Amiga.

The pin table in the manual prints "RXD" in pin 2 of every computer column. The signal list beside it names TXD as the output and the row is headed "transmit data", so pin 2 is TXD; the table has a misprint.

Because pins 9, 10, 14, 21 and 23 carry power, a straight 25-wire cable to another device can do damage. The manual says to wire only the pins that are used.

Voltages:

| | Min | Max |
|---|---|---|
| Output, negative level | -13.2 V | -2.5 V |
| Output, positive level | 8.0 V | 13.2 V |
| Output current | | 10 mA |
| Input, positive level | 3.0 V | 25 V |
| Input, negative level | -25 V | 0.5 V |

Source: HRM appendix E, [RS232 and MIDI Port][e-conn], [Serial Interface Specification][e-spec], [Pin assignment][e-pins], [Electrical Characteristics][e-elec].

Not known: the line driver and receiver chips on each board and whether they invert (which decides if a 1 bit in SERDAT is a negative or positive voltage on pin 2). The board schematics settle it; by the RS-232 rule the idle line (1) is negative.

## Sources

- Amiga Hardware Reference Manual, chapter 8 "Interface Hardware": [Serial I/O Interface][c8-top], [Introduction to Serial Circuitry][c8-intro], [Setting the Baud Rate][c8-baud], [Setting the Receive Mode][c8-mode], [Contents of the Receive Data Register][c8-recv], [How Output Data is Transmitted][c8-out], [Specifying the Register Contents][c8-reg].
- Amiga Hardware Reference Manual, appendix A: [SERDAT, SERDATR][a-serdat], [SERPER][a-serper], [ADKCON, ADKCONR][a-adkcon], [INTENA, INTENAR][a-intena]; appendix B: [register summary in address order][b-sum].
- Amiga Hardware Reference Manual, chapter 7: [Serial Port Interrupts][c7-ser], [interrupt priorities][c7-prio].
- Amiga Hardware Reference Manual, appendix E: [RS232 and MIDI Port][e-conn], [Serial Interface Specification][e-spec], [Pin assignment (J6)][e-pins], [Timing][e-timing], [Electrical Characteristics][e-elec].

[c8-top]: https://amigadev.grimore.org/Hardware_Manual_guide/node019f.html
[c8-intro]: https://amigadev.grimore.org/Hardware_Manual_guide/node01a0.html
[c8-baud]: https://amigadev.grimore.org/Hardware_Manual_guide/node01a1.html
[c8-mode]: https://amigadev.grimore.org/Hardware_Manual_guide/node01a2.html
[c8-recv]: https://amigadev.grimore.org/Hardware_Manual_guide/node01a3.html
[c8-out]: https://amigadev.grimore.org/Hardware_Manual_guide/node01a4.html
[c8-reg]: https://amigadev.grimore.org/Hardware_Manual_guide/node01a5.html
[a-serdat]: https://amigadev.grimore.org/Hardware_Manual_guide/node003d.html
[a-serper]: https://amigadev.grimore.org/Hardware_Manual_guide/node003e.html
[a-adkcon]: https://amigadev.grimore.org/Hardware_Manual_guide/node0012.html
[a-intena]: https://amigadev.grimore.org/Hardware_Manual_guide/node0036.html
[b-sum]: https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html
[c7-ser]: https://amigadev.grimore.org/Hardware_Manual_guide/node016e.html
[c7-prio]: https://amigadev.grimore.org/Hardware_Manual_guide/node016f.html
[e-conn]: https://amigadev.grimore.org/Hardware_Manual_guide/node00f5.html
[e-spec]: https://amigadev.grimore.org/Hardware_Manual_guide/node0105.html
[e-pins]: https://amigadev.grimore.org/Hardware_Manual_guide/node0106.html
[e-timing]: https://amigadev.grimore.org/Hardware_Manual_guide/node0107.html
[e-elec]: https://amigadev.grimore.org/Hardware_Manual_guide/node0108.html
