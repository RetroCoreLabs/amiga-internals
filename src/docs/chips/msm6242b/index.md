# MSM6242B clock chip

The OKI MSM6242B is a clock and calendar chip. It counts seconds, minutes, hours, day, month, year and day of the week from a 32.768 kHz crystal, and keeps counting on a battery when the computer is off. It has 16 registers of 4 bits each. Every digit of the time has its own register.

It is the battery clock of the A2000, the A500 Plus and the CDTV, and of the A501 memory board for the A500. Which model has which chip, and the address, is on the [Battery clock](../../components/battery-clock.md) page.

All register facts on this page are from the OKI data sheet unless another source is named.

## Versions

The MSM6242B comes in an 18-pin plastic DIP (the data sheet's "RS" pin column) and a 24-pin plastic small outline package ("GS").

Not known: which package and which maker's part sits on each Amiga board. Photos of the boards or the schematics settle it.

## Pins (18-pin DIP)

| Pin | Name | Direction | Function |
|---|---|---|---|
| 1 | STD.P | out, open drain | Fixed-period pulse or interrupt output |
| 2 | /CS0 | in | Chip select, active low |
| 3 | ALE | in | Address latch enable. Tied high when the address is steady during the access |
| 4 | A0 | in | Register address bit 0 |
| 5 | A1 | in | Register address bit 1 |
| 6 | A2 | in | Register address bit 2 |
| 7 | A3 | in | Register address bit 3 |
| 8 | /RD | in | Read strobe, active low |
| 9 | GND | | Ground |
| 10 | /WR | in | Write strobe, active low |
| 11 | D3 | in/out | Data bit 3 |
| 12 | D2 | in/out | Data bit 2 |
| 13 | D1 | in/out | Data bit 1 |
| 14 | D0 | in/out | Data bit 0 |
| 15 | CS1 | in | Chip select, active high. Wired to a "power is good" signal: when it is low the chip cannot be accessed, and HOLD and REST are forced to 0 |
| 16 | XT | in | Crystal, 32.768 kHz |
| 17 | /XT | out | Crystal |
| 18 | VDD | | +5 V; the chip keeps time down to 2.0 V on battery |

In the Amiga, A0-A3 of the chip are wired to address lines A2-A5 of the computer, and D0-D3 to the low four data bits of the odd byte. See the address table on the Battery clock page.

## Register list

| Register | Name | Bit 3 | Bit 2 | Bit 1 | Bit 0 | Range | Content |
|---|---|---|---|---|---|---|---|
| 0 | S1 | s8 | s4 | s2 | s1 | 0-9 | Seconds, ones |
| 1 | S10 | 0 | s40 | s20 | s10 | 0-5 | Seconds, tens |
| 2 | MI1 | mi8 | mi4 | mi2 | mi1 | 0-9 | Minutes, ones |
| 3 | MI10 | 0 | mi40 | mi20 | mi10 | 0-5 | Minutes, tens |
| 4 | H1 | h8 | h4 | h2 | h1 | 0-9 | Hours, ones |
| 5 | H10 | 0 | PM/AM | h20 | h10 | 0-2 or 0-1 | Hours, tens, and the PM bit |
| 6 | D1 | d8 | d4 | d2 | d1 | 0-9 | Day of the month, ones |
| 7 | D10 | 0 | 0 | d20 | d10 | 0-3 | Day of the month, tens |
| 8 | MO1 | mo8 | mo4 | mo2 | mo1 | 0-9 | Month, ones |
| 9 | MO10 | 0 | 0 | 0 | mo10 | 0-1 | Month, tens |
| A | Y1 | y8 | y4 | y2 | y1 | 0-9 | Year, ones |
| B | Y10 | y80 | y40 | y20 | y10 | 0-9 | Year, tens |
| C | W | 0 | w4 | w2 | w1 | 0-6 | Day of the week |
| D | CD | 30 sec ADJ | IRQ FLAG | BUSY | HOLD | | Control register D |
| E | CE | t1 | t0 | ITRPT/STND | MASK | | Control register E |
| F | CF | TEST | 24/12 | STOP | REST | | Control register F |

- All digits are plain binary numbers 0-9 (BCD). A 1 bit is a 1.
- Bits shown as 0 do not exist. They read 0 and writes to them do nothing.
- Writing a value outside the range of a digit gives wrong readings later.

## The time and date registers (0 to C)

**Hours (4 and 5).** In 24-hour mode the hours run 00-23 and the PM/AM bit reads 0 and is ignored on write. In 12-hour mode the hours run 01-12, the PM/AM bit is 1 for PM and 0 for AM, and h20 must be written as 0. Software must mask the PM/AM bit off when it reads the tens of hours.

**Day, month, year (6 to B).** The chip knows the length of each month and leap years by itself. The year is two digits. If a date that does not exist is written (for example 31 November), it changes to the first of the next month when the day next rolls over.

**Day of the week (C).** A counter 0-6. The data sheet's example table uses 0 = Sunday, 1 = Monday ... 6 = Saturday, and the Linux driver uses the same.

## Control register D

| Bit | Name | Read/write | Meaning |
|---|---|---|---|
| 3 | 30 sec ADJ | read/write | Write 1 to round the time to the nearest minute: seconds 00-29 become 00; seconds 30-59 become 00 and the minute goes up by one. The bit goes back to 0 by itself 125 microseconds later. Do not read or write the time registers during those 125 microseconds |
| 2 | IRQ FLAG | read; can only be written to 0 | 1 while the STD.P output is low (active). Set by the chip, see register E. Write this bit as 1 whenever writing HOLD or 30 sec ADJ, so that a pending flag is not cleared by accident |
| 1 | BUSY | read only | 1 = the counters are about to change or are changing; do not read or write registers 0-C now. Only has meaning while HOLD = 1 |
| 0 | HOLD | read/write | 1 = hold back the one-second carry into the seconds counter, so that the registers stand still while they are read or written. If a second passes while HOLD is 1, it is added when HOLD goes back to 0. That works for one second only: HOLD must not stay 1 for longer than a second. HOLD is forced to 0 when CS1 is low |

## Control register E

| Bit | Name | Meaning |
|---|---|---|
| 3, 2 | t1, t0 | Period of the STD.P output: 00 = 1/64 second, 01 = 1 second, 10 = 1 minute, 11 = 1 hour |
| 1 | ITRPT/STND | 0 = standard pulse mode: STD.P gives a fixed wave with the chosen period; it is low for 7.8125 milliseconds each period, and the IRQ FLAG clears by itself after that time. 1 = interrupt mode: STD.P goes low at the chosen moment and stays low until software writes the IRQ FLAG to 0 |
| 0 | MASK | 0 = STD.P output is in use. 1 = STD.P is off (open) and the IRQ FLAG is not set |

With the 1-second, 1-minute and 1-hour periods, STD.P goes low when that counter carries.

## Control register F

| Bit | Name | Meaning |
|---|---|---|
| 3 | TEST | 0 for normal use. With 1 the seconds counter is fed from an earlier divider stage and counts at 5.4163 kHz instead of 1 Hz, and STOP and REST no longer stop the counting. Must be written as 0 |
| 2 | 24/12 | 1 = 24-hour mode, 0 = 12-hour mode. Can only be changed while REST = 1: write REST = 1, then the new 24/12 bit with REST still 1, then REST = 0. |
| 1 | STOP | 1 = stop the clock: no carry goes into the divider chain from the 8192 Hz stage on. 0 = run. Takes up to 122 microseconds to act |
| 0 | REST | 1 = hold the divider stages below one second at zero for as long as the bit is 1. Write 0 to let them run. Forced to 0 when CS1 is low |

## Reading the time

The data sheet's way with HOLD:

1. Write register D = `5` (HOLD = 1, IRQ FLAG written as 1).
2. Read register D. If BUSY (bit 1) is 1: write register D = `4` (HOLD = 0), wait a short while (see the note below), and go back to step 1.
3. Read registers 0 to C.
4. Write register D = `4` (HOLD = 0).

The data sheet's way without HOLD: read all digits twice and use them only if both readings are the same.

Turning the digits into a time:

| Value | Formula |
|---|---|
| Seconds | S10 * 10 + S1 |
| Minutes | MI10 * 10 + MI1 |
| Hours, 24-hour mode | (H10 AND 3) * 10 + H1 |
| Hours, 12-hour mode | ((H10 AND 1) * 10 + H1), with 12 counted as 0, plus 12 if the PM bit (H10 bit 2) is 1 |
| Day | D10 * 10 + D1 |
| Month | MO10 * 10 + MO1 (1 = January) |
| Year | Y10 * 10 + Y1, plus the century chosen by software |
| Day of the week | W |

Source for the steps: OKI data sheet, "Reading method" flow charts; Linux driver [rtc-msm6242.c][linux-msm], which does the same steps, waits 70 microseconds between tries and gives up after 5 tries.

The data sheet's flow chart prints the wait in step 2 as "62 ms or more", next to a remark that the chip looks at HOLD at about 16 kHz, which would fit 62 microseconds. Not known which is meant; a second printing of the data sheet settles it.

## Setting the time

1. Take HOLD as in steps 1 and 2 above.
2. Write registers 0 to C with the new digits. In 12-hour mode set the PM bit in register 5.
3. Write register D = `4` (HOLD = 0).

To change between 12-hour and 24-hour mode: register F = `5` or `1` (REST = 1 with the new 24/12 bit), then register F = `4` or `0`.

## How the Amiga uses it

!!! info "Not in the Commodore documents"
    - Of register D only bits 3 and 0 (30 sec ADJ and HOLD) keep a written value.
    - The year digits hold the year minus 1900, and the tens register is used as a plain 4-bit number: 1999 is tens 9, ones 9; 2000 is tens 10 (`$A`), ones 0; 2025 is tens 12 (`$C`), ones 5. Measured with `SetClock` of Workbench 1.3 in the RetroCore emulator: it writes and reads the year this way, and reads the plain digits 2 and 6 as 1978 (see the [A501](../../expansion/cards/a501.md)). Some add-on boards store the year as two normal digits (2000 = 0, 0) instead.

    Source: [WinUAE, rtc.cpp lines 14 to 86](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rtc.cpp#L14-L86), [WinUAE, a2091.cpp line 4660](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L4660).

Not known: the exact steps the Amiga system ROM uses to read and set the chip, and how it finds out that the chip is there. Reading the system ROM's battery clock code settles it.

## Electrical

- Supply 5 V plus or minus 10% in use, down to 2.0 V for time keeping on battery.
- Crystal 32.768 kHz.
- CS1 has a hold time of 1000 nanoseconds in the data sheet's timing tables, far longer than the other strobes; it is meant for a "power is good" signal, not for an address decoder.

## Machines

A2000, A500 Plus, CDTV; A500 with the A501. See [Machines](../../machines/index.md).

## Sources

- OKI Semiconductor, "MSM6242B Direct Bus Connected CMOS Real Time Clock/Calendar" data sheet. [Copy at amigaportal.cz][ds].
- Linux kernel, [drivers/rtc/rtc-msm6242.c][linux-msm] (register names, bit values, read and write steps).
- NetBSD, [sys/dev/ic/msm6242breg.h][nb-reg] (register numbers and bit names).

[ds]: https://www.amigaportal.cz/download/datasheet/MSM6242B.pdf
[linux-msm]: https://github.com/torvalds/linux/blob/master/drivers/rtc/rtc-msm6242.c
[nb-reg]: https://github.com/NetBSD/src/blob/trunk/sys/dev/ic/msm6242breg.h
