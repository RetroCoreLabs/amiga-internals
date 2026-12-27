# 8520 CIA

The 8520 Complex Interface Adapter is a 40-pin port and timer chip. Every Amiga has two of them, called CIA-A and CIA-B. One chip holds:

- two 8-bit ports (A and B), each pin settable as input or output
- two 16-bit down-counting timers (A and B)
- one 24-bit event counter with an alarm (called "time of day", TOD)
- one 8-bit serial shift register
- one handshake output pin (PC) and one edge-detecting input pin (FLAG)
- one interrupt output with a mask register

Sources for this page are listed at the end. "HRM" is the Amiga Hardware Reference Manual, "TRM" is the A500/A2000 Technical Reference Manual.

## Versions

| Part | Used in | Difference |
|---|---|---|
| 6526 | Commodore 64, Commodore 128 | Time of day is a clock in hours, minutes, seconds and tenths, in BCD, fed with 50 or 60 Hz. Control register A bit 7 picks 50 or 60 Hz. |
| 8520 | Amiga, Commodore 1581 drive | Time of day is a plain 24-bit binary counter. Register $B is not used. Control register A bit 7 is not used. |

Source: Wikipedia, "MOS Technology CIA" (the 8520 changes the time-of-day clock to a 24-bit binary counter, other behaviour is similar). The register lists come from HRM appendix F.

The TRM section on the 8520 still lists control register A bit 7 as "TODIN" (50 Hz or 60 Hz). HRM appendix F says bit 7 is unused. The TRM text is the 6526 text carried over; see the box under "Control register A".

Not known: the part numbers of each 8520 revision (8520, 8520A-1, 8520PD and others) and which board carries which. The board schematics and service manuals would settle it.

## Pins

The TRM shows the package drawing (figure 6.6 and the pin drawing before it). The left side lists, top to bottom: VSS, PA0-PA7, PB0-PB7, PC, TOD, VCC. The right side lists, top to bottom: CNT, SP, RS0-RS3, RES, DB0-DB7, the clock input, FLAG, CS, R/W, IRQ. With the usual numbering of a 40-pin package (left side 1 to 20 downward, right side 40 to 21 downward) that gives the table below. The pin numbers are worked out from that drawing order; the scan does not show the printed numbers clearly.

| Pin | Name | Direction | What it does |
|---|---|---|---|
| 1 | VSS | | Ground |
| 2-9 | PA0-PA7 | in/out | Port A |
| 10-17 | PB0-PB7 | in/out | Port B. PB6 and PB7 can carry the timer A and timer B output |
| 18 | PC | out | Handshake pulse, goes low after an access to port B |
| 19 | TOD | in | Clock input of the 24-bit event counter. Counts on the rising edge. Has a passive pull-up |
| 20 | VCC | | +5 V |
| 21 | IRQ | out | Interrupt request, low when active, open drain |
| 22 | R/W | in | High = read, low = write |
| 23 | CS | in | Chip select, low when active |
| 24 | FLAG | in | Falling edge sets the FLAG interrupt bit |
| 25 | clock (written "02" in the manuals, phase 2) | in | Chip clock. On the Amiga this is the E clock of the 68000 |
| 26-33 | DB7-DB0 | in/out | Data bus |
| 34 | RES | in | Reset, low when active |
| 35-38 | RS3-RS0 | in | Register select |
| 39 | SP | in/out | Serial data, open drain as output |
| 40 | CNT | in/out | Serial clock, and outside clock for the timers. Open drain as output |

Source: TRM, "The 8520 Chip" (drawing and "Interface signals"); HRM appendix F, [Interface Signals][f-sig] and the pages under it, [Time of Day Clock][f-tod], [Bidirectional Feature][f-bidir].

Signal rules from HRM appendix F:

- CS low while the clock is high makes the chip take R/W and RS3-RS0.
- The data pins are inputs unless CS is low and R/W and the clock are high; then the chip drives the chosen register onto the data bus.
- IRQ is open drain. An outside pull-up holds it high, so several IRQ outputs can share one line.
- RES low: see "Reset".

## Clock

The chip clock is the 68000 E clock. E is the CPU clock divided by 10.

| | NTSC | PAL |
|---|---|---|
| Crystal | 28.63636 MHz | 28.37516 MHz |
| E clock = timer count rate | 715,909 Hz | 709,379 Hz |
| One count | 1.3968255 microseconds | 1.4097 microseconds (1 / 709,379) |

The E clock is the crystal divided by 40 (28,636,360 / 40 = 715,909).

Source: HRM appendix F, [Clock input][f-clk]; HRM example [8520_timing.asm][f-timing] (crystal values and the NTSC time per count). The PAL time per count is worked out from the PAL rate.

!!! info "Not in the Commodore documents"
    Every access to a CIA register is lined up with the E clock. The 68000 waits until a fixed point of the 10-clock E period, and the access then ends with the last 6 CPU clocks of that E period. So a CIA access takes a varying number of CPU clocks, depending on where in the E period it starts. The exact bus rule is the 6800-type peripheral cycle (VPA and E) in the Motorola 68000 manual.

    Source: [WinUAE, cia.cpp lines 2503 to 2617](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2503-L2617).

## Address decoding in the Amiga

- The CIAs are selected when the top three address bits (A23-A21) are 101.
- CIA-A is selected when A12 is low and A13 is high. CIA-A is on data bits 7-0, so it is read and written at odd addresses.
- CIA-B is selected when A13 is low and A12 is high. CIA-B is on data bits 15-8, so it is read and written at even addresses.
- A11-A8 are the register number (RS3-RS0).
- All other address bits are not looked at.
- Commodore's chosen addresses: CIA-A register r at `$BFEr01`, CIA-B register r at `$BFDr00`. Software must use byte accesses at these addresses only.

Source: HRM appendix F, [Hardware Connection Details][f-hw]; HRM appendix D, [A1000, A500 and A2000 Memory Map][d-map] (8520-B at `$BFD000`-`$BFDF00` even bytes only, 8520-A at `$BFE001`-`$BFEF01` odd bytes only). The A3000 memory map gives `$BF0000`-`$BFFFFF` to the CIAs ([A3000 Memory Map][d-a3000]).

The same HRM page prints two binary address patterns whose last bit is the other way round (CIA-A ending in 0, CIA-B ending in 1). That disagrees with the addresses `$BFEr01` and `$BFDr00`, with the data bit numbers on the same page, and with appendix D. The addresses are right; the last bit of the two printed patterns is swapped.

!!! info "Not in the Commodore documents"
    On machines with the Gary chip (A500, A2000, A1000-type decoding) an address in the CIA area with both A12 and A13 low selects both chips at once: a word access then reaches CIA-B on the high byte and CIA-A on the low byte. On machines with Gayle (A600, A1200) or Fat Gary (A3000, A4000) no CIA is selected when both lines are low. On Gayle machines the CIAs answer only in the two 4096-byte blocks `$BFD000`-`$BFDFFF` and `$BFE000`-`$BFEFFF`.

    Source: [WinUAE, cia.cpp lines 2622 to 2664](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2622-L2664), [WinUAE, cia.cpp lines 2740 to 2819](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2740-L2819).

### Register addresses

| Reg | Name | CIA-A | CIA-B | Use |
|---|---|---|---|---|
| 0 | PRA | `$BFE001` | `$BFD000` | Port A data |
| 1 | PRB | `$BFE101` | `$BFD100` | Port B data |
| 2 | DDRA | `$BFE201` | `$BFD200` | Port A direction |
| 3 | DDRB | `$BFE301` | `$BFD300` | Port B direction |
| 4 | TALO | `$BFE401` | `$BFD400` | Timer A low byte |
| 5 | TAHI | `$BFE501` | `$BFD500` | Timer A high byte |
| 6 | TBLO | `$BFE601` | `$BFD600` | Timer B low byte |
| 7 | TBHI | `$BFE701` | `$BFD700` | Timer B high byte |
| 8 | TODLO | `$BFE801` | `$BFD800` | Event counter bits 7-0 |
| 9 | TODMID | `$BFE901` | `$BFD900` | Event counter bits 15-8 |
| A | TODHI | `$BFEA01` | `$BFDA00` | Event counter bits 23-16 |
| B | - | `$BFEB01` | `$BFDB00` | Not used |
| C | SDR | `$BFEC01` | `$BFDC00` | Serial data register |
| D | ICR | `$BFED01` | `$BFDD00` | Interrupt control |
| E | CRA | `$BFEE01` | `$BFDE00` | Control register A |
| F | CRB | `$BFEF01` | `$BFDF00` | Control register B |

Source: HRM appendix F, [first page][f-top] and [Chip Register Map][f-map].

## Registers

### 0 and 1: PRA, PRB (port data), read and write

One bit per pin, bit 7 = pin 7. A write stores the value in the port register; pins set as output drive that value. A read gives the level that is really on the pins, for input pins and output pins alike.

Port pins have pull-ups, so an input pin with nothing connected reads 1.

Any access to PRB also starts the PC handshake pulse (see "Handshake pins").

### 2 and 3: DDRA, DDRB (direction), read and write

One bit per pin. 1 = the pin is an output, 0 = the pin is an input.

Source for 0-3: HRM appendix F, [I/O Ports][f-ports].

### 4 to 7: timer A and timer B, read and write

A write goes to the 16-bit timer latch (write-only). A read gives the 16-bit counter as it is now (read-only). Registers 4 and 6 are the low bytes, 5 and 7 the high bytes. See "The two timers".

### 8, 9, A: event counter (TOD), read and write

A read always gives the counter. A write goes to the counter when CRB bit 7 is 0 and to the alarm when CRB bit 7 is 1. The alarm cannot be read. See "The 24-bit event counter".

### B: not used

!!! info "Not in the Commodore documents"
    Register `$B` reads `$FF`. A write to it does nothing.

    Source: [WinUAE, cia.cpp lines 1619 to 1636](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1619-L1636), [WinUAE, cia.cpp lines 1845 to 1855](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1845-L1855).

### C: SDR (serial data), read and write

Eight bits, moved in or out highest bit first. See "Serial register".

### D: ICR (interrupt control)

Read (the DATA register):

| Bit | Name | Meaning |
|---|---|---|
| 7 | IR | 1 when any bit 4-0 is set that is also enabled in the mask. The IRQ pin is low while this is 1 |
| 6, 5 | - | Always 0 |
| 4 | FLG | A falling edge was seen on the FLAG pin |
| 3 | SP | The serial register has received or sent 8 bits |
| 2 | ALRM | The event counter reached the alarm value |
| 1 | TB | Timer B counted past 0 |
| 0 | TA | Timer A counted past 0 |

Reading the register clears all its bits and lets the IRQ pin go high again. Bits 4-0 are set by their event whether or not the mask enables them.

Write (the MASK register):

| Bit | Name | Meaning |
|---|---|---|
| 7 | S/C | 1 = every bit 4-0 written as 1 is set in the mask. 0 = every bit 4-0 written as 1 is cleared in the mask. Bits written as 0 are left alone |
| 6, 5 | - | Not used |
| 4-0 | FLG, SP, ALRM, TB, TA | Which events may pull IRQ low |

Example from the manual: writing `$7E` clears mask bits 1-6; writing `$81` sets mask bit 0 (timer A) and changes nothing else.

Source: HRM appendix F, [Interrupt Control Register][f-icr], [read][f-icr-r], [write][f-icr-w].

### E: CRA (control register A), read and write

| Bit | Name | Meaning |
|---|---|---|
| 7 | - | Not used. A write does not change it, a read gives 0 |
| 6 | SPMODE | 1 = serial register is an output (CNT gives the shift clock). 0 = serial register is an input (an outside shift clock is needed) |
| 5 | INMODE | 1 = timer A counts rising edges on the CNT pin. 0 = timer A counts chip clocks |
| 4 | LOAD | Writing 1 copies the latch into timer A at once. This bit is not stored: it always reads 0, and writing 0 does nothing |
| 3 | RUNMODE | 1 = one-shot. 0 = continuous |
| 2 | OUTMODE | 1 = the PB6 output toggles. 0 = the PB6 output gives a pulse |
| 1 | PBON | 1 = timer A output appears on PB6. 0 = PB6 is a normal port pin |
| 0 | START | 1 = timer A runs. 0 = timer A is stopped. The chip clears this bit itself when a one-shot timer counts past 0 |

Source: HRM appendix F, [Control Register A][f-cra], [bitmap][f-cra-map].

!!! info "Not in the Commodore documents"
    The TRM lists CRA bit 7 as TODIN (1 = 50 Hz, 0 = 60 Hz on the TOD pin). That is the 6526. On the 8520, bit 7 of CRA is not stored and always reads 0.

    Source: [WinUAE, cia.cpp lines 1714 to 1721](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1714-L1721).

### F: CRB (control register B), read and write

| Bit | Name | Meaning |
|---|---|---|
| 7 | ALARM | 1 = a write to registers 8, 9, A sets the alarm. 0 = a write sets the counter. Reads of 8, 9, A give the counter either way |
| 6, 5 | INMODE | 00 = timer B counts chip clocks. 01 = timer B counts rising edges on CNT. 10 = timer B counts timer A underflows. 11 = timer B counts timer A underflows while CNT is high |
| 4 | LOAD | Writing 1 copies the latch into timer B at once. Not stored, always reads 0 |
| 3 | RUNMODE | 1 = one-shot. 0 = continuous |
| 2 | OUTMODE | 1 = the PB7 output toggles. 0 = the PB7 output gives a pulse |
| 1 | PBON | 1 = timer B output appears on PB7. 0 = PB7 is a normal port pin |
| 0 | START | 1 = timer B runs. 0 = timer B is stopped. Cleared by the chip when a one-shot timer counts past 0 |

Source: HRM appendix F, [Control Register B][f-crb], [bitmap][f-crb-map].

## The two timers

Each timer is a 16-bit down counter with a 16-bit latch.

- Writing the low byte (register 4 or 6) changes only the low byte of the latch.
- Writing the high byte (register 5 or 7) changes the high byte of the latch. If the timer is stopped, the whole latch is then also copied into the counter. If the timer is running in continuous mode, only the latch changes.
- In one-shot mode a write to the high byte copies the latch into the counter and starts the timer, whatever the START bit was.
- The latch is copied into the counter: on every underflow, on a write of 1 to the LOAD bit, and on a high-byte write as above.
- The counter counts down one step for each count source event (see INMODE). When it counts past 0 that is an underflow.

On an underflow:

1. The TA or TB bit in the ICR is set (and IRQ goes low if the mask enables it).
2. The latch is copied into the counter.
3. In continuous mode the timer goes on counting. In one-shot mode the timer stops and its START bit becomes 0.
4. Timer A underflows are also the count source for timer B (INMODE 10 and 11) and the shift clock of the serial register in output mode.

!!! info "Not in the Commodore documents"
    The underflow happens when the counter reaches 0. Copying the latch back into the counter takes one chip clock, so a timer in continuous mode with latch value N underflows once every N + 1 chip clocks. The TA or TB bit shows in the ICR one chip clock after the counter reached 0. A load or start write takes effect a few chip clocks after the write, not at once.

    Source: [WinUAE, cia.cpp lines 498 to 686](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L498-L686).

Timer output on port B:

- PBON = 1 puts the timer output on PB6 (timer A) or PB7 (timer B). This wins over the DDRB bit: the pin becomes an output.
- OUTMODE = 0: at each underflow the pin gives one positive pulse, one chip clock long.
- OUTMODE = 1: at each underflow the pin changes level. The toggle output is set high whenever the timer is started and set low by reset.

Uses the manual names: long delays (timer B counting timer A underflows), pulses of chosen width, pulse trains, counting outside pulses on CNT, measuring pulse width (INMODE 11).

Source: HRM appendix F, [Interval Timers][f-timers] and the pages under it ([start/stop][f-t1], [PB on/off][f-t2], [toggle/pulse][f-t3], [one-shot/continuous][f-t4], [force load][f-t5], [Input Modes][f-inmodes]).

Worked example from the manual ([8520_timing.asm][f-timing]): for a 3 millisecond wait on NTSC, set one-shot mode in CRA, write 2148 (3000 / 1.3968255) low byte first, then high byte; the high-byte write starts the timer; wait for ICR bit 0.

The timer period, checked four ways:

| Where | Time between underflows for latch value N |
|---|---|
| HRM appendix F and Commodore's 1988 developer conference note on 8520 timing ([copy][devcon-8520]) | Both only say "divide the wanted time by the tick length", which treats it as N chip clocks. Neither speaks of an extra clock |
| [WinUAE, cia.cpp lines 498 to 686](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L498-L686) | N + 1 chip clocks in continuous mode: the reload takes one clock |
| [FS-UAE, cia.cpp lines 506 to 679](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/cia.cpp#L506-L679) | The same: N + 1 |
| A written model of the 6526, checked against test programs for that chip ([A Software Model of the CIA6526][model-6526]) | When the counter is loaded from the latch, by underflow or by force load, the next clock is dropped. That is the same extra clock |

This page uses N + 1. The manuals give a rule of thumb for long waits, where one clock in some thousands does not matter; WinUAE, FS-UAE and the 6526 model describe the counter itself and agree with each other.

Not known: what a read of the counter gives in the same chip clock as an underflow, and the exact number of chip clocks between each kind of load or start write and the first count. A test program that starts a timer with a known latch value and reads the counter back after a fixed number of E clocks would settle it.

## The 24-bit event counter (TOD)

What the manual says:

- The counter is 24 bits, binary. Each rising edge on the TOD pin adds 1.
- Registers 8, 9 and A are bits 7-0, 15-8 and 23-16.
- The alarm is a second 24-bit value at the same three addresses. With CRB bit 7 = 1 a write goes to the alarm. The alarm is write-only.
- When the counter equals the alarm, ICR bit 2 (ALRM) is set.
- Writing the counter stops it. It starts again after a write to register 8 (the low byte). So the counter is set by writing A, 9, 8 in that order.
- Reading register A (the high byte) freezes the values that reads return. They stay frozen until register 8 is read. The counter itself goes on counting while the read values are frozen. So the counter is read in the order A, 9, 8.
- A single register can be read on its own; a read of register A must still be followed by a read of register 8.

Source: HRM appendix F, [Time of Day Clock][f-tod], [bit names][f-tod-bits].

!!! info "Not in the Commodore documents"
    Exact rules, per register:

    - Read of `$A`: if the read values are not frozen, the counter is copied to a holding register and the holding register is frozen. If CRB bit 7 (ALARM) is 1 at that moment, the copy is made but nothing stays frozen. The read returns bits 23-16 of the holding register.
    - Read of `$9`: returns bits 15-8 of the holding register when frozen, else of the counter. Does not change the frozen state.
    - Read of `$8`: returns bits 7-0 of the holding register when frozen, else of the counter, and ends the frozen state.
    - Write of `$A` with CRB bit 7 = 0: sets bits 23-16 of the counter and stops the counter.
    - Write of `$9` with CRB bit 7 = 0: sets bits 15-8. Does not stop or start the counter.
    - Write of `$8` with CRB bit 7 = 0: sets bits 7-0, starts the counter, and compares the counter with the alarm at once (ALRM is set if they are equal).
    - Writes with CRB bit 7 = 1 change only the alarm byte. They do not stop or start the counter.
    - The alarm is compared each time the counter steps, and at a write of `$8`.
    - The counter wraps from `$FFFFFF` to 0.

    Source: [WinUAE, cia.cpp lines 1585 to 1618](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1585-L1618), [WinUAE, cia.cpp lines 1815 to 1844](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1815-L1844), [WinUAE, cia.cpp lines 1127 to 1146](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1127-L1146).

!!! info "Not in the Commodore documents"
    Older 8520 parts have a fault in the counter. When the low 12 bits roll over from `$FFF` to `$000`, the upper 12 bits change a moment later. For that moment the counter holds the old upper 12 bits with the low 12 bits at 0, and the alarm is compared with that value too. Example: stepping from `$002FFF` to `$003000` also sets ALRM when the alarm is `$002000`. The fault is present in the A1000, A500, A500+, A600, A2000 and CDTV-CR. It is not present in the A1200, A3000 and A4000.

    Source: [WinUAE, cia.cpp lines 832 to 849](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L832-L849), [WinUAE, cfgfile.cpp lines 9937 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9937-L10087).

### What clocks each event counter

| Chip | Source | Rate |
|---|---|---|
| CIA-B | Horizontal sync: one count per screen line | About 15,734 Hz NTSC, 15,625 Hz PAL |
| CIA-A | Either vertical sync (one count per picture) or the mains tick from the power supply | 50 or 60 Hz |

Source: HRM appendix F, [first page][f-top] (CIA-A "VSync or line tick", CIA-B "Horizontal sync"). The line rates are not on that page; they are the colour clock divided by the line length and are on the page [Clocks and timing](../../components/clocks-and-timing.md).

Per model:

| Model | CIA-A counter source | Source of this fact |
|---|---|---|
| A500 | Vertical sync | TRM, differences list: the A500 ties the time of day to VSYNC, not to the power line. With a genlock that gives 30 Hz, the clock runs at half speed |
| A2000 | Mains tick (50 or 60 Hz) in the normal jumper position; vertical sync in the other position | TRM, jumper list and the video slot signal "TICK" |
| A1000 | Mains tick | See box |
| A3000, A3000T | Mains tick | See box |
| A500+, A600, A1200, A4000, A4000T | Vertical sync | See box |

!!! info "Not in the Commodore documents"
    The A1000, A3000 and A3000T count the 50 or 60 Hz mains tick on CIA-A. The A500+, A600, A1200, A4000 and A4000T count vertical sync, like the A500.

    Source: [WinUAE, cia.cpp lines 933 to 953](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L933-L953), [WinUAE, cfgfile.cpp lines 9937 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9937-L10087).

## Serial register

Register C plus an 8-bit shift register behind it, the SP pin (data) and the CNT pin (clock). CRA bit 6 picks the direction.

Input mode (CRA bit 6 = 0):

- At each rising edge on CNT the level on SP is shifted in.
- After 8 CNT pulses the 8 bits are copied to register C and ICR bit 3 (SP) is set.
- The first bit that arrives ends up as bit 7.

Output mode (CRA bit 6 = 1):

- Timer A gives the bit rate. It must run in continuous mode.
- Data moves out on SP at half the timer A underflow rate. The fastest rate is the chip clock divided by 4.
- A write to register C starts sending. The byte is copied to the shift register and shifted out on SP, bit 7 first. The clock made from timer A comes out on CNT.
- A data bit becomes valid at a falling edge of CNT and stays until the next falling edge.
- After 8 CNT pulses ICR bit 3 (SP) is set.
- If register C was written again before that, the new byte is loaded and sent without a gap.
- If nothing more is to be sent, CNT goes back high and SP stays at the level of the last bit.

Both SP and CNT are open drain as outputs, so several chips can share the two lines.

In the Amiga, CIA-A's serial register is the keyboard input (see [Keyboard](../../components/keyboard.md)). The answer to the keyboard uses the pin without sending a byte: setting CRA bit 6 to 1 pulls SP low, setting it back to 0 lets it go. CIA-B's serial register is not used by the system; its SP and CNT pins are wired to the BUSY and POUT pins of the parallel port.

Source: HRM appendix F, [Serial Shift Register][f-sdr], [input mode][f-sdr-in], [output mode][f-sdr-out], [bidirectional feature][f-bidir]. The answer to the keyboard: HRM chapter 8, see [Keyboard, Handshake](../../components/keyboard.md#handshake). Watched in an emulator: Kickstart 1.3 and 3.1.4 set bit 6 and clear it again after each code. Not known: the level on SP when bit 6 is set while the last byte sent ended in a 1 bit; a test on a real machine would settle it.

!!! info "Not in the Commodore documents"
    A change of CRA bit 6 clears the count of bits shifted so far. In output mode a write to register C starts sending only when timer A is started and CRA bit 6 is 1; one byte takes 16 timer A underflows.

    Source: [WinUAE, cia.cpp lines 1777 to 1782](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1777-L1782), [WinUAE, cia.cpp lines 1856 to 1866](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1856-L1866), [WinUAE, cia.cpp lines 573 to 589](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L573-L589).

## Handshake pins

- PC goes low on the third chip clock after any access (read or write) to port B (register 1), for one chip clock. It can mean "data ready" after a write or "data taken" after a read. For 16-bit transfers over both ports, port A is accessed first, then port B.
- FLAG is an input. Each falling edge sets ICR bit 4 (FLG).

Source: HRM appendix F, [Handshaking][f-hs]. The pulse width (one clock, typically 1.4 microseconds) is from the parallel port timing table in HRM appendix E, [Interface Timing, Output Cycle][e-par-out].

## Reset

A low level on RES:

- makes all port pins inputs (DDRA and DDRB = 0) and clears the port registers; a read of the ports gives all ones because of the pull-ups
- clears both control registers
- sets both timer latches to `$FFFF`
- clears all other registers

Source: HRM appendix F, [RES][f-res].

!!! info "Not in the Commodore documents"
    The timer counters are also `$FFFF` after reset. The interrupt mask and the interrupt data register are 0. The 68000 RESET instruction resets both CIAs the same way as the reset line. The serial data register keeps its value over a reset that is not a power-on.

    Source: [WinUAE, cia.cpp lines 2372 to 2434](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2372-L2434).

## The two chips in the Amiga

### Interrupts

- CIA-A's IRQ goes to INT2. It shows up as bit 3 (PORTS) of INTREQ, 68000 interrupt level 2.
- CIA-B's IRQ goes to INT6. It shows up as bit 13 (EXTER) of INTREQ, 68000 interrupt level 6.

Source: HRM appendix F, [first page][f-top]; HRM appendix A, [INTENA][a-intena]; HRM chapter 7, [interrupt priorities][c7-prio].

### CIA-A, `$BFEr01`

| Pin | Signal | Direction | Wired to |
|---|---|---|---|
| PA7 | /FIR1 | in | Control port 2 (game port 1), pin 6: fire button. 0 = pressed |
| PA6 | /FIR0 | in | Control port 1 (game port 0), pin 6: fire button, left mouse button. 0 = pressed |
| PA5 | /RDY | in | Disk drive ready. 0 = ready |
| PA4 | /TK0 | in | Disk head is over track 0. 0 = true |
| PA3 | /WPRO | in | Disk is write protected. 0 = true |
| PA2 | /CHNG | in | Disk has been changed or taken out. 0 = true |
| PA1 | /LED | out | Power light. 0 = bright. On the A500 and A2000 also the sound filter: 0 = filter on |
| PA0 | OVL | out | Memory overlay. 1 = the ROM is seen at address 0 |
| PB7-PB0 | P7-P0 | in/out | Parallel port data 7-0 |
| PC | /DRDY | out | Parallel port strobe (connector pin 1) |
| FLAG | /ACK | in | Parallel port acknowledge (connector pin 10) |
| SP | KDAT | in/out | Keyboard data |
| CNT | KCLK | in | Keyboard clock |
| TOD | | in | Vertical sync or mains tick, see above |

The system sets DDRA to `$03` (PA1 and PA0 outputs). DDRB depends on the use of the parallel port.

Source: HRM appendix F, [first page][f-top] and [Port Signal Assignments][f-portsig]; HRM appendix E, [Port Signal Assignments for 8520 CIAs][e-portsig] (the filter note on PA1).

### CIA-B, `$BFDr00`

| Pin | Signal | Direction | Wired to |
|---|---|---|---|
| PA7 | /DTR | out | Serial port DTR (pin 20). 0 = active |
| PA6 | /RTS | out | Serial port RTS (pin 4). 0 = active |
| PA5 | /CD | in | Serial port carrier detect (pin 8). 0 = active |
| PA4 | /CTS | in | Serial port CTS (pin 5). 0 = active |
| PA3 | /DSR | in | Serial port DSR (pin 6). 0 = active |
| PA2 | SEL | in/out | Parallel port select (pin 13). On the A500 and A2000 shared with the serial port ring indicator (pin 22) |
| PA1 | POUT | in/out | Parallel port paper out (pin 12). Also wired to this chip's CNT pin |
| PA0 | BUSY | in/out | Parallel port busy (pin 11). Also wired to this chip's SP pin |
| PB7 | /MTR | out | Disk motor. 0 = on |
| PB6 | /SEL3 | out | Select outside drive 3. 0 = selected |
| PB5 | /SEL2 | out | Select outside drive 2 |
| PB4 | /SEL1 | out | Select outside drive 1 |
| PB3 | /SEL0 | out | Select the built-in drive |
| PB2 | /SIDE | out | Disk side select |
| PB1 | DIR | out | Head step direction |
| PB0 | /STEP | out | Head step pulse (3.0 milliseconds between pulses at least) |
| PC | | | Not used |
| FLAG | /INDEX | in | Disk index pulse |
| SP | BUSY | in/out | See PA0 |
| CNT | POUT | in/out | See PA1 |
| TOD | | in | Horizontal sync |

The register table in HRM appendix F says the system sets both direction registers of CIA-B to `$FF`. The port list on the next pages marks only PA7 and PA6 as driven outputs on port A, and PA5-PA3 are inputs from the serial connector. Not known: the value the system ROM really writes to DDRA of CIA-B. Reading the ROM start-up code settles it.

The drive lines are described on the page [Floppy drive](../../components/floppy-drive.md). The serial lines are on [Serial port](../../components/serial-port.md), the printer lines on [Parallel port](../../components/parallel-port.md).

Source: HRM appendix F, [first page][f-top] and [Port Signal Assignments][f-portsig]; HRM appendix E, [Port Signal Assignments for 8520 CIAs][e-portsig].

!!! info "Not in the Commodore documents"
    On the A600 and A1200 the overlay does not follow PA0 of CIA-A. There the ROM stays at address 0 after reset until the first write to any CIA-A register.

    On all other models the overlay follows the PA0 pin. After reset the pin is an input and reads high, so the overlay is on.

    Source: [WinUAE, cia.cpp lines 2127 to 2130](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2127-L2130), [WinUAE, cia.cpp lines 1469 to 1480](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L1469-L1480), [WinUAE, cfgfile.cpp lines 9937 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9937-L10087).

## Machines

Every Amiga model has two 8520 chips, or the same circuits inside a larger chip. See [Machines](../../machines/index.md).

Not known: which models hold the two CIAs inside another chip (the CD32 is said to have them inside Akiko) and what differs there. The CD32 schematic would settle it.

## Sources

- Amiga Hardware Reference Manual, appendix F "8520 Complex Interface Adapters": [first page with both address maps][f-top], [Chip Register Map][f-map], [I/O Ports][f-ports], [Handshaking][f-hs], [Interval Timers][f-timers], [Input Modes][f-inmodes], [Time of Day Clock][f-tod], [Serial Shift Register][f-sdr], [Interrupt Control Register][f-icr], [Control Register A][f-cra], [Control Register B][f-crb], [Port Signal Assignments][f-portsig], [Hardware Connection Details][f-hw], [Clock input][f-clk], [RES][f-res], example [8520_timing.asm][f-timing].
- Amiga Hardware Reference Manual, appendix D: [A1000, A500 and A2000 Memory Map][d-map], [A3000 Memory Map][d-a3000].
- Amiga Hardware Reference Manual, appendix E: [Port Signal Assignments for 8520 CIAs][e-portsig], [parallel port output timing][e-par-out].
- Amiga Hardware Reference Manual, appendix A [INTENA, INTENAR][a-intena] and chapter 7 [interrupt priorities][c7-prio].
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987: "The 8520 Chip" (package drawing, block diagram, register text), the list of A500 differences (time of day on VSYNC), the A2000 jumper list (time base jumper). [Text of the scan on archive.org][trm].
- Wikipedia, [MOS Technology CIA][wiki-cia], for the difference between the 6526 and the 8520.

[f-top]: https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html
[f-map]: https://amigadev.grimore.org/Hardware_Manual_guide/node012f.html
[f-ports]: https://amigadev.grimore.org/Hardware_Manual_guide/node0131.html
[f-hs]: https://amigadev.grimore.org/Hardware_Manual_guide/node0132.html
[f-timers]: https://amigadev.grimore.org/Hardware_Manual_guide/node0133.html
[f-t1]: https://amigadev.grimore.org/Hardware_Manual_guide/node0134.html
[f-t2]: https://amigadev.grimore.org/Hardware_Manual_guide/node0135.html
[f-t3]: https://amigadev.grimore.org/Hardware_Manual_guide/node0136.html
[f-t4]: https://amigadev.grimore.org/Hardware_Manual_guide/node0137.html
[f-t5]: https://amigadev.grimore.org/Hardware_Manual_guide/node0138.html
[f-inmodes]: https://amigadev.grimore.org/Hardware_Manual_guide/node0139.html
[f-tod]: https://amigadev.grimore.org/Hardware_Manual_guide/node013c.html
[f-tod-bits]: https://amigadev.grimore.org/Hardware_Manual_guide/node013d.html
[f-sdr]: https://amigadev.grimore.org/Hardware_Manual_guide/node013e.html
[f-sdr-in]: https://amigadev.grimore.org/Hardware_Manual_guide/node013f.html
[f-sdr-out]: https://amigadev.grimore.org/Hardware_Manual_guide/node0140.html
[f-bidir]: https://amigadev.grimore.org/Hardware_Manual_guide/node0141.html
[f-icr]: https://amigadev.grimore.org/Hardware_Manual_guide/node0142.html
[f-icr-r]: https://amigadev.grimore.org/Hardware_Manual_guide/node0143.html
[f-icr-w]: https://amigadev.grimore.org/Hardware_Manual_guide/node0144.html
[f-cra]: https://amigadev.grimore.org/Hardware_Manual_guide/node0146.html
[f-cra-map]: https://amigadev.grimore.org/Hardware_Manual_guide/node0147.html
[f-crb]: https://amigadev.grimore.org/Hardware_Manual_guide/node0148.html
[f-crb-map]: https://amigadev.grimore.org/Hardware_Manual_guide/node0149.html
[f-portsig]: https://amigadev.grimore.org/Hardware_Manual_guide/node014a.html
[f-hw]: https://amigadev.grimore.org/Hardware_Manual_guide/node014b.html
[f-sig]: https://amigadev.grimore.org/Hardware_Manual_guide/node014c.html
[f-clk]: https://amigadev.grimore.org/Hardware_Manual_guide/node014d.html
[f-res]: https://amigadev.grimore.org/Hardware_Manual_guide/node0153.html
[f-timing]: https://amigadev.grimore.org/Hardware_Manual_guide/node02e1.html
[d-map]: https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html
[d-a3000]: https://amigadev.grimore.org/Hardware_Manual_guide/node00d4.html
[e-portsig]: https://amigadev.grimore.org/Hardware_Manual_guide/node0117.html
[e-par-out]: https://amigadev.grimore.org/Hardware_Manual_guide/node0103.html
[a-intena]: https://amigadev.grimore.org/Hardware_Manual_guide/node0036.html
[c7-prio]: https://amigadev.grimore.org/Hardware_Manual_guide/node016f.html
[devcon-8520]: https://discmaster.textfiles.com/view/18/Amiga%20Developer%20CD%20v2.1.iso/Reference/DevCon/Washington_1988/Devcon_Extras/Tech_Articles/8520_Timing
[model-6526]: https://ist.uwaterloo.ca/~schepers/MJK/cia6526.html
[trm]: https://archive.org/download/CommodoreAmigaA500A2000TechnicalReferenceManual/Commodore%20Amiga%20A500-A2000%20Technical%20Reference%20Manual_text.pdf
[wiki-cia]: https://en.wikipedia.org/wiki/MOS_Technology_CIA
