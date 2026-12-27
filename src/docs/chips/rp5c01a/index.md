# RP5C01A clock chip

The Ricoh RP5C01A (also sold as RF5C01A in a smaller package) is a clock and calendar chip with an alarm and 26 small memory cells. It counts from a 32.768 kHz crystal and keeps going on a battery. It has 16 register addresses of 4 bits each; the first 13 show one of four "pages", picked by the MODE register.

It is the battery clock of the A3000, A3000T, A4000 and A4000T. The address in the Amiga is on the [Battery clock](../../components/battery-clock.md) page.

All chip facts on this page are from the Ricoh data sheet unless another source is named.

## Pins (18-pin DIP)

| Pin | Name | Direction | Function |
|---|---|---|---|
| 1 | /CS | in | Chip select, active low. Wired to the computer's address decoder |
| 2 | CS | in | Chip select, active high. Wired to the power supply's power-down detector, so the chip is shut off from the bus when the power fails |
| 3 | ADJ | in | Seconds adjust. A high level sets seconds 00-29 to 00; seconds 30-59 to 00 with the minute going up by one. Works without the processor |
| 4 | A0 | in | Register address bit 0 |
| 5 | A1 | in | Register address bit 1 |
| 6 | A2 | in | Register address bit 2 |
| 7 | A3 | in | Register address bit 3 |
| 8 | /RD | in | Read strobe, active low |
| 9 | GND | | Ground |
| 10 | /WR | in | Write strobe, active low |
| 11 | D0 | in/out | Data bit 0 |
| 12 | D1 | in/out | Data bit 1 |
| 13 | D2 | in/out | Data bit 2 |
| 14 | D3 | in/out | Data bit 3 |
| 15 | /ALARM | out, open drain | Alarm signal, and the 16 Hz and 1 Hz pulses |
| 16 | OSCIN | in | Crystal, 32.768 kHz |
| 17 | OSCOUT | out | Crystal |
| 18 | VCC | | +5 V |

The chip is selected when CS is high and /CS is low.

In the Amiga, A0-A3 of the chip are wired to address lines A2-A5 of the computer.

## Register list

Addresses D, E and F are the same in every mode. Addresses 0 to C depend on bits 1 and 0 of the MODE register.

| Address | MODE 00: time | Bits | MODE 01: alarm and settings | Bits | MODE 10 | MODE 11 |
|---|---|---|---|---|---|---|
| 0 | Seconds, ones | 4 | not used | | Memory block 10, cell 0 | Memory block 11, cell 0 |
| 1 | Seconds, tens | 3 | not used | | cell 1 | cell 1 |
| 2 | Minutes, ones | 4 | Alarm minutes, ones | 4 | cell 2 | cell 2 |
| 3 | Minutes, tens | 3 | Alarm minutes, tens | 3 | cell 3 | cell 3 |
| 4 | Hours, ones | 4 | Alarm hours, ones | 4 | cell 4 | cell 4 |
| 5 | Hours, tens | 2 | Alarm hours, tens | 2 | cell 5 | cell 5 |
| 6 | Day of the week | 3 | Alarm day of the week | 3 | cell 6 | cell 6 |
| 7 | Day of the month, ones | 4 | Alarm day, ones | 4 | cell 7 | cell 7 |
| 8 | Day of the month, tens | 2 | Alarm day, tens | 2 | cell 8 | cell 8 |
| 9 | Month, ones | 4 | not used | | cell 9 | cell 9 |
| A | Month, tens | 1 | 12/24 hour select | 1 | cell 10 | cell 10 |
| B | Year, ones | 4 | Leap year counter | 2 | cell 11 | cell 11 |
| C | Year, tens | 4 | not used | | cell 12 | cell 12 |
| D | MODE register | 4 | MODE register | 4 | MODE register | MODE register |
| E | TEST register | 4 | TEST register | 4 | TEST register | TEST register |
| F | RESET register | 4 | RESET register | 4 | RESET register | RESET register |

- "Bits" is how many bits of the register exist, counted from bit 0. Bits that do not exist read 0, and writes to them do nothing.
- All digits are plain binary numbers 0-9 (BCD).
- Addresses 0 to D can be read and written. E and F can only be written.
- Each memory cell is 4 bits. Two blocks of 13 cells give 26 cells (104 bits).

## The time registers (MODE 00)

| Address | Bit 3 | Bit 2 | Bit 1 | Bit 0 | Range |
|---|---|---|---|---|---|
| 0 | s8 | s4 | s2 | s1 | 0-9 |
| 1 | 0 | s40 | s20 | s10 | 0-5 |
| 2 | mi8 | mi4 | mi2 | mi1 | 0-9 |
| 3 | 0 | mi40 | mi20 | mi10 | 0-5 |
| 4 | h8 | h4 | h2 | h1 | 0-9 |
| 5 | 0 | 0 | h20 or PM | h10 | 0-2 |
| 6 | 0 | w4 | w2 | w1 | 0-6 |
| 7 | d8 | d4 | d2 | d1 | 0-9 |
| 8 | 0 | 0 | d20 | d10 | 0-3 |
| 9 | mo8 | mo4 | mo2 | mo1 | 0-9 |
| A | 0 | 0 | 0 | mo10 | 0-1 |
| B | y8 | y4 | y2 | y1 | 0-9 |
| C | y80 | y40 | y20 | y10 | 0-9 |

**Hours.** In 24-hour mode, bit 1 of address 5 is the "20 hours" bit and the hours run 00-23. In 12-hour mode, bit 1 of address 5 is the PM bit (1 = PM, 0 = AM) and bit 0 is the "10 hours" bit.

**Day of the week.** A counter 0-6. The Linux driver uses 0 = Sunday.

**Year.** Two digits. The chip does not work out leap years from the year digits; it uses the leap year counter (below).

## Alarm and settings (MODE 01)

**Alarm registers (addresses 2 to 8).** Same layout as the time registers at the same addresses: minutes, hours, day of the week, day of the month. There is no alarm register for seconds, month or year. The data sheet says the /ALARM pin gives the alarm signal when Alarm EN is 1; the copy read for this page does not spell out the match rule.

**12/24 hour select (address A).** Bit 0: 1 = 24-hour mode, 0 = 12-hour mode. The other bits do not exist.

**Leap year counter (address B).** Bits 1 and 0. The counter goes up by one each time the year goes up: 0, 1, 2, 3, 0 and so on. The year in which the counter is 0 is a leap year. So software sets it to (year modulo 4).

Not known: what happens to an alarm digit that was never written (whether it counts as "matches any"). The data sheet copy read for this page does not say; a fuller Ricoh application note settles it.

## Memory (MODE 10 and MODE 11)

Two blocks of 13 cells, 4 bits each, at addresses 0 to C. They keep their content on battery. The chip does nothing with them.

The Linux driver says how the Amiga system uses them: as 13 bytes, with the high 4 bits of each byte in block 10 and the low 4 bits in block 11.

Not known: what the Amiga system keeps in those 13 bytes. The system ROM's battery memory code (the "battmem" resource) settles it.

## MODE register (address D)

| Bit | Name | Meaning |
|---|---|---|
| 3 | Timer EN | 1 = the clock counts. 0 = the seconds counter and everything above it stand still. The divider below one second keeps running; if it carries while Timer EN is 0, the carry is kept and added when Timer EN goes back to 1. So nothing is lost if the stop lasts less than one second |
| 2 | Alarm EN | 1 = the alarm may pull the /ALARM pin low. 0 = it may not. The 16 Hz and 1 Hz pulses are not changed by this bit |
| 1, 0 | M1, M0 | Which page shows at addresses 0-C: 00 = time, 01 = alarm and settings, 10 = memory block 10, 11 = memory block 11 |

All four bits can be read back.

## TEST register (address E)

Four test bits for the factory. Write only. Must be written as 0 for normal use.

## RESET register (address F)

Write only.

| Bit | Meaning |
|---|---|
| 3 | 0 = the 1 Hz pulse is put on the /ALARM pin. 1 = it is off |
| 2 | 0 = the 16 Hz pulse is put on the /ALARM pin. 1 = it is off |
| 1 | Write 1 to reset the divider stages below one second |
| 0 | Write 1 to reset all alarm registers |

!!! info "Not in the Commodore documents"
    - A read of addresses E and F gives 0.
    - In MODE 01, addresses 0, 1, 9 and C always read 0.
    - The 12/24 hour select register keeps only bit 0, and the leap year counter only bits 1 and 0.
    - A memory cell in block 10 and the cell with the same number in block 11 are fully separate; a write to one does not change the other.

    Source: [WinUAE, rtc.cpp lines 88 to 196](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rtc.cpp#L88-L196).

## Reading the time

1. Write MODE = `0` (Timer EN = 0, page 00). The counters stand still.
2. Read addresses 0 to C.
3. Write MODE = `9` (Timer EN = 1, page 01). The clock runs again, and a second that passed in between is added.

| Value | Formula |
|---|---|
| Seconds | reg 1 * 10 + reg 0 |
| Minutes | reg 3 * 10 + reg 2 |
| Hours, 24-hour mode | reg 5 * 10 + reg 4 |
| Hours, 12-hour mode | (reg 5 AND 1) * 10 + reg 4, plus 12 if bit 1 of reg 5 is 1 |
| Day of the week | reg 6 |
| Day | reg 8 * 10 + reg 7 |
| Month | reg A * 10 + reg 9 (1 = January) |
| Year | reg C * 10 + reg B, plus the century chosen by software |

To know whether the chip is in 12-hour or 24-hour mode, read address A in MODE 01.

Source for the steps: Linux driver [rtc-rp5c01.c][linux-rp]. It leaves the chip in page 01 between accesses, and takes years 00-69 as 2000-2069.

## Setting the time

1. Write MODE = `0`.
2. Write addresses 0 to C with the new digits.
3. Write MODE = `9`.

To set 24-hour mode and the leap year counter: write MODE = `1` (page 01, clock stopped) or `9` (page 01, clock running), then address A = `1` and address B = year modulo 4.

Source: Linux driver [rtc-rp5c01.c][linux-rp] for steps 1 to 3; the Ricoh data sheet for the settings page.

Not known: the exact steps the Amiga system ROM uses, and whether it changes the 12/24 setting or the leap year counter when the user sets the clock. Reading the system ROM's battery clock code settles it.

## Reading and writing the memory

1. Write MODE = `A` (Timer EN + page 10) or `B` (Timer EN + page 11).
2. Read or write addresses 0 to C.
3. Write MODE = `9`.

Source: Linux driver [rtc-rp5c01.c][linux-rp].

## Differences from the MSM6242B

| | [MSM6242B](../msm6242b/index.md) | RP5C01A |
|---|---|---|
| Day of the week | register C | register 6 |
| Day, month, year digits | registers 6 to B | registers 7 to C |
| PM bit | bit 2 of register 5 | bit 1 of register 5 |
| 12/24 select | bit 2 of register F | bit 0 of register A in page 01 |
| Stopping for a read | HOLD bit in register D, with a BUSY bit | Timer EN bit in register D |
| Leap years | worked out from the year | a 2-bit counter set by software |
| Alarm | none (periodic output only) | minutes, hours, weekday, day |
| Memory | none | 26 cells of 4 bits |

## Machines

A3000, A3000T, A4000, A4000T. See [Machines](../../machines/index.md).

## Sources

- Ricoh, "RP/RF5C01A Real-Time Clock" data sheet, document EK-086-9804. [Copy at map.grauw.nl][ds].
- Linux kernel, [drivers/rtc/rtc-rp5c01.c][linux-rp] (register names, bit values, read and write steps, memory use).
- NetBSD, [sys/arch/amiga/dev/rtc.h][nb-rtc] and [a34kbbc.c][nb-a34k] (register layout as used on the A3000 and A4000).

[ds]: http://map.grauw.nl/resources/rtc/ricoh_rp5c01.pdf
[linux-rp]: https://github.com/torvalds/linux/blob/master/drivers/rtc/rtc-rp5c01.c
[nb-rtc]: https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/dev/rtc.h
[nb-a34k]: https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/dev/a34kbbc.c
