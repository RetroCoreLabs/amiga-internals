# Paula

Paula is the custom chip for the things outside the picture. It does five jobs:

1. It collects the interrupt requests of the whole machine, masks them, and gives the processor one interrupt level from 1 to 6.
2. It plays four sound channels, each with its own 8-bit converter, and mixes them onto two output pins.
3. It moves data to and from the floppy drive, one bit after the other.
4. It is the serial port (a UART).
5. It reads four analogue inputs (two on each controller port) and can use the same four pins as digital inputs and outputs.

Paula does not fetch from memory itself. For sound and disk it asks [Agnus](../agnus/index.md) on one pin, and Agnus does the memory access; the pointer registers for sound and disk are in Agnus.

This page describes the chip as a whole, its pins, the interrupt registers, ADKCON and the POT registers. Sound, disk and serial each have their own page in the Components section: [Sound](../../components/sound.md), [Floppy drive](../../components/floppy-drive.md) and [Serial port](../../components/serial-port.md). What the disk part does inside the chip is on this page, under [The disk part](#the-disk-part).

In the text below "HRM" means the Amiga Hardware Reference Manual, third edition, as web pages. "AA spec" means the Commodore specification for the Advanced Amiga chip set as retyped in 1993 (see Sources).

Source for the list of jobs: HRM chapter 1, "The MC68000 and the Amiga Custom Chips" ([node0004](https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html)); chapter 7, "Interrupts" ([node0160](https://amigadev.grimore.org/Hardware_Manual_guide/node0160.html)); appendix J, Paula pin list ([node023D](https://amigadev.grimore.org/Hardware_Manual_guide/node023d.html)) and Fat Agnus pin list ([node023E](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html)) for the request pin.

## Versions

| Chip marking | Commodore part number | Machines |
|---|---|---|
| 8364 R4 | not listed | Amiga 1000 |
| 8364 R7 | 252127-02 | Amiga 500 Plus, Amiga 2000, Amiga 3000 |
| 8364 R7 | 391077-01 | Amiga 600, Amiga 4000 |

Source: Big Book of Amiga Hardware, page "Paula - Commodore" ([link](https://bigbookofamigahardware.com/bboah/product.aspx?id=1490)). This is a catalogue site, not a Commodore document.

Paula has the same registers in all three chip sets. HRM appendix C lists only two Paula registers as changed for ECS (POT0DAT, POT1DAT and AUDxPER), and for both the change is in the meaning of the numbers when the line rate is changed, not in the chip (see below). The AA spec lists the Paula registers with the same addresses and bits as HRM. See [OCS](../../chipsets/ocs.md), [ECS](../../chipsets/ecs.md), [AGA](../../chipsets/aga.md).

Not known:

- The part number and marking of Paula in the Amiga 500 (not the Plus), the Amiga 1200 and the CD32. The source above does not list them. The board schematics and service manuals of those machines would settle it.
- What differs between R4 and R7 inside the chip. No source opened says.
- The package of 391077-01. The part number differs from 252127-02 while the marking is the same, which fits a different package for the surface-mount boards, but no source opened says so.

Bits 7-1 of POTGOR are set aside for a chip identity number and read 0 ("presently 0", HRM appendix A, [POTGO, POTGOR](https://amigadev.grimore.org/Hardware_Manual_guide/node003b.html)). The AA spec calls these bits "not used". So software has no register that tells Paula versions apart.

Which machine has which chip set: [Machines](../../machines/index.md).

## Pins

48 pins. A star after a name means the line is active when low.

| Pin | Name | Direction | Meaning |
|---|---|---|---|
| 1-7 | D8-D2 | in and out | Data bus lines 8 to 2 |
| 8 | VSS | in | Ground |
| 9-10 | D1-D0 | in and out | Data bus lines 1 and 0 |
| 11 | RES* | in | System reset |
| 12 | DMAL | out | DMA request line: asks Agnus for sound and disk memory cycles |
| 13-15 | IPL0*-IPL2* | out | Interrupt level to the processor, lines 0 to 2 |
| 16 | INT2* | in | Interrupt level 2 request from outside the chip |
| 17 | INT3* | in | Interrupt level 3 request; it comes from Agnus |
| 18 | INT6* | in | Interrupt level 6 request from outside the chip |
| 19-26 | RGA8-RGA1 | in | Register address bus, lines 8 to 1 |
| 27 | VCC | in | +5 volt |
| 28 | CCK | in | Colour clock |
| 29 | CCKQ | in | Colour clock, delayed |
| 30 | AUDB | out | Right sound output |
| 31 | AUDA | out | Left sound output |
| 32 | POT0X | in and out | Analogue input 0X |
| 33 | POT0Y | in and out | Analogue input 0Y |
| 34 | VSSANA | in | Ground for the analogue part |
| 35 | POT1X | in and out | Analogue input 1X |
| 36 | POT1Y | in and out | Analogue input 1Y |
| 37 | DKRD* | in | Disk read data |
| 38 | DKWD* | out | Disk write data |
| 39 | DKWE | out | Disk write enable |
| 40 | TXD | out | Serial transmit data |
| 41 | RXD | in | Serial receive data |
| 42-48 | D15-D9 | in and out | Data bus lines 15 to 9 |

Notes:

- There is no chip select and no read/write pin. Paula, like Denise, sees only the register address on RGA8-RGA1 and acts when the address is one of its own. Agnus drives those lines (the Agnus pin lists show them as its outputs on Fat Agnus).
- The manual's list prints pin 15 as "IPL2" without the star; pins 13-15 are given as one group "IPL0*-IPL2".
- INT3* is an output of Agnus in both Agnus pin lists; the Fat Agnus list calls it "blitter ready interrupt".
- Channels 0 and 3 share one sound output, channels 1 and 2 the other. On the A500 channels 0 and 3 come out left, so they are on pin 31, and channels 1 and 2 on pin 30. The third edition of HRM (chapter 5) says the opposite, and so do reports from an A2000 and an A3000. See [Left and right](../../components/sound.md#left-and-right).
- The schematics of the A500, A2000 and A3000 call pin 31 LEFT and pin 30 RIGHT, and take them to the left and right side without crossing.

Sources: HRM appendix J, "Paula Pin Assignment" ([node023D](https://amigadev.grimore.org/Hardware_Manual_guide/node023d.html)), "Original Agnus Pin Assignment" ([node023B](https://amigadev.grimore.org/Hardware_Manual_guide/node023b.html)), "Fat Agnus Pin Assignment" ([node023E](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html)); chapter 5, "Deciding Which Channel to Use" ([node00D9](https://amigadev.grimore.org/Hardware_Manual_guide/node00d9.html)) for the sides.

### The request line, DMAL

Paula asks for all its memory slots over this one pin. The Commodore documents name the pin and say no more.

**Measured on a real machine.** A logic analyser on Paula and the chip bus of a PAL Amiga 500, over one whole track read ([techtravels.org, "From Flux to Filenames"](https://www.techtravels.org/?p=2618), step 11), shows that Paula sends 16 bits at the start of each line, one bit in each colour clock. The numbers are those of the manual's slot chart; add 4 for the count a program reads in VHPOSR (see [Memory access slots](../../components/memory-access-slots.md)).

| Bit in chart slot | Meaning | Memory slot it asks for |
|---|---|---|
| `$00`, `$01` | always 0 | |
| `$02` | direction of disk slot 1 | |
| `$03` | disk slot 1 is wanted | `$07` |
| `$04` | direction of disk slot 2 | |
| `$05` | disk slot 2 is wanted | `$09` |
| `$06` | direction of disk slot 3 | |
| `$07` | disk slot 3 is wanted | `$0B` |
| `$08` to `$0F` | two bits for each sound channel, channel 0 first | `$0D`, `$0F`, `$11`, `$13` |

- Direction 0 is a read from the disk (register address DSKDATR, `$008`).
- The memory slot came 4 colour clocks after its request bit. That held for all 7,752 requests of the measurement.
- Paula asks once in each line. A word that is ready after that waits for the next line.

!!! info "Not in the Commodore documents"
    - The direction bit is 1 for a write to the disk: Agnus reads RAM and puts DSKDAT `$026` on the register address bus. The direction bits follow the WRITE bit of DSKLEN at all times.
    - Of the two bits of a sound channel, the first says "load the pointer again from AUDxLC before this fetch" and the second "this slot is wanted". That puts the four "wanted" bits in `$09`, `$0B`, `$0D` and `$0F`, each 4 colour clocks before its memory slot, as measured for the disk.
    - Paula works out the requests in the colour clock after the line strobe (STRHOR, STRVBL or STREQU), which is count 4 in VHPOSR and chart slot `$00`.

    Source: [WinUAE, custom.cpp lines 9981 to 10011](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9981-L10011), [WinUAE, custom.cpp lines 10062 to 10095](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10062-L10095), [WinUAE, custom.cpp line 12228](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12228), [WinUAE, audio.cpp lines 1560 to 1574](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1560-L1574), [WinUAE, disk.cpp lines 5205 to 5235](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L5205-L5235).

## Clock

Paula's only clocks are CCK, the colour clock, and CCKQ, the same clock delayed. One colour clock is 279.36 ns on an NTSC machine (3,579,545 Hz) and 281.94 ns on a PAL machine (3,546,895 Hz). The serial port, the sound periods and the disk bit time are all counted in colour clocks. Where the colour clock comes from is on the page [PAL and NTSC](../../chipsets/pal-and-ntsc.md).

Source: HRM chapter 8, "Setting the Baud Rate" ([node01A1](https://amigadev.grimore.org/Hardware_Manual_guide/node01a1.html)); appendix J ([node023D](https://amigadev.grimore.org/Hardware_Manual_guide/node023d.html)).

## Registers

Addresses are offsets from `$DFF000`. "R" is read only, "W" is write only. "ER" is an early read: a DMA transfer from the chip to RAM that Agnus times; the processor cannot use the address. The full list of all chips is on the page [Register list](../../reference/register-list.md).

Registers inside Paula:

| Address | Name | R/W | Job | Meaning |
|---|---|---|---|---|
| `$002` | DMACONR | R | DMA | DMA control read. Agnus and Paula both hold a copy; see [Beam counters and DMA](../agnus/beam-and-dma.md). |
| `$008` | DSKDATR | ER | Disk | Disk data word on its way to RAM |
| `$010` | ADKCONR | R | Sound, disk, serial | Reads ADKCON, see below |
| `$012` | POT0DAT | R | Controller ports | Analogue counters of the left port, see below |
| `$014` | POT1DAT | R | Controller ports | Analogue counters of the right port, see below |
| `$016` | POTGOR | R | Controller ports | Reads the four POT pins, see below. Older name POTINP. |
| `$018` | SERDATR | R | Serial | Received data and status. Bit 15 OVRUN overrun, 14 RBF receive buffer full, 13 TBE transmit buffer empty, 12 TSRE transmit shift register empty, 11 RXD the level of the RXD pin, 10 not used, 9 STP stop bit, 8 stop bit or data bit 8, 7-0 data. |
| `$01A` | DSKBYTR | R | Disk | One disk byte and status. Bit 15 DSKBYT a new byte is there (cleared by reading), 14 DMAON (DMAEN of DSKLEN and DMAEN and DSKEN of DMACON all 1), 13 DISKWRITE (copy of DSKLEN bit 14), 12 WORDEQUAL (the disk data equals DSKSYNC right now), 11-8 not used, 7-0 the byte. |
| `$01C` | INTENAR | R | Interrupts | Reads the interrupt enable bits, see below |
| `$01E` | INTREQR | R | Interrupts | Reads the interrupt request bits, see below |
| `$024` | DSKLEN | W | Disk | Bit 15 DMAEN disk DMA enable, bit 14 WRITE (1 = RAM to disk), bits 13-0 number of words. Bit 15 must be written as 1 twice to start a transfer. |
| `$026` | DSKDAT | W | Disk | Disk data word from RAM, loaded by DMA |
| `$030` | SERDAT | W | Serial | Data to send. Bits 15-10 are 0; the stop bit is a 1 placed just above the highest data bit (bit 9 for 9 data bits, bit 8 for 8). |
| `$032` | SERPER | W | Serial | Bit 15 LONG: receive 9 data bits. Bits 14-0 RATE: one bit lasts (RATE + 1) colour clocks. |
| `$034` | POTGO | W | Controller ports | Starts the analogue counters and drives the POT pins, see below |
| `$07E` | DSKSYNC | W | Disk | The word that the incoming disk data is compared with |
| `$096` | DMACON | W | DMA | DMA control write. Agnus, Denise and Paula all take this write. |
| `$09A` | INTENA | W | Interrupts | Sets or clears interrupt enable bits, see below |
| `$09C` | INTREQ | W | Interrupts | Sets or clears interrupt request bits, see below |
| `$09E` | ADKCON | W | Sound, disk, serial | Sets or clears control bits, see below |
| `$0A4` + `$10` × n | AUDnLEN | W | Sound | Length of the sound data of channel n (0 to 3) in words |
| `$0A6` + `$10` × n | AUDnPER | W | Sound | Period of channel n in colour clocks per sample. The manual gives 124 as the smallest value to use with DMA. |
| `$0A8` + `$10` × n | AUDnVOL | W | Sound | Volume of channel n. Bit 6 = 1 gives full volume (64); otherwise bits 5-0 give 0 to 63. Bits 15-7 not used. |
| `$0AA` + `$10` × n | AUDnDAT | W | Sound | Two signed 8-bit samples of channel n, loaded by DMA or by the processor |

Registers of Paula's jobs that are in Agnus, because Agnus does the memory access:

| Address | Name | R/W | Meaning |
|---|---|---|---|
| `$020`, `$022` | DSKPTH, DSKPTL | W | Pointer to the disk data in chip RAM |
| `$0A0` + `$10` × n, `$0A2` + `$10` × n | AUDnLCH, AUDnLCL | W | Start address of the sound data of channel n |

The copper cannot write the registers below `$040` (and never the read addresses). It can write `$07E` DSKSYNC only when its danger bit is set, and it can write `$096` to `$0DA` freely. See [Copper](../agnus/copper.md).

Sources: HRM appendix B, register summary in address order ([node0060](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html)); appendix A entries [AUDxDAT](https://amigadev.grimore.org/Hardware_Manual_guide/node0013.html), [AUDxLCH](https://amigadev.grimore.org/Hardware_Manual_guide/node0014.html), [AUDxLEN](https://amigadev.grimore.org/Hardware_Manual_guide/node0015.html), [AUDxPER](https://amigadev.grimore.org/Hardware_Manual_guide/node0016.html), [AUDxVOL](https://amigadev.grimore.org/Hardware_Manual_guide/node0017.html), [DMACON](https://amigadev.grimore.org/Hardware_Manual_guide/node002f.html), [DSKBYTR](https://amigadev.grimore.org/Hardware_Manual_guide/node0030.html), [DSKDAT](https://amigadev.grimore.org/Hardware_Manual_guide/node0031.html), [DSKLEN](https://amigadev.grimore.org/Hardware_Manual_guide/node0032.html), [DSKPTH](https://amigadev.grimore.org/Hardware_Manual_guide/node0033.html), [DSKSYNC](https://amigadev.grimore.org/Hardware_Manual_guide/node0034.html), [SERDAT, SERDATR](https://amigadev.grimore.org/Hardware_Manual_guide/node003d.html), [SERPER](https://amigadev.grimore.org/Hardware_Manual_guide/node003e.html); chapter 8, "DSKLEN" ([node0192](https://amigadev.grimore.org/Hardware_Manual_guide/node0192.html)), "DSKBYTR" ([node0193](https://amigadev.grimore.org/Hardware_Manual_guide/node0193.html)), "Setting the Baud Rate" ([node01A1](https://amigadev.grimore.org/Hardware_Manual_guide/node01a1.html)).

## Set and clear writes

INTENA, INTREQ and ADKCON (and DMACON) are written in a special way. Bit 15 of the written word is not stored. It says what to do with the other bits:

- Bit 15 = 1: every bit from 14 to 0 that is 1 in the written word is set to 1 in the register.
- Bit 15 = 0: every bit from 14 to 0 that is 1 in the written word is cleared to 0 in the register.
- Bits that are 0 in the written word are left as they are.

So setting some bits and clearing others takes two writes. On the read addresses bit 15 has no meaning.

Source: HRM chapter 7, "Set and Clear" ([node0166](https://amigadev.grimore.org/Hardware_Manual_guide/node0166.html)), "Interrupt Control Registers" ([node0164](https://amigadev.grimore.org/Hardware_Manual_guide/node0164.html)).

## Interrupt registers

| Address | Name | R/W | Meaning |
|---|---|---|---|
| `$DFF09A` | INTENA | W | Interrupt enable (mask), set and clear write |
| `$DFF01C` | INTENAR | R | Interrupt enable, read |
| `$DFF09C` | INTREQ | W | Interrupt request (status), set and clear write |
| `$DFF01E` | INTREQR | R | Interrupt request, read |

Both registers have the same bits:

| Bit | Name | Level | Meaning | Set by |
|---|---|---|---|---|
| 15 | SET/CLR | | Set or clear control on a write. No meaning on a read. | |
| 14 | INTEN | | Master enable. In INTENA only: when 0, no interrupt reaches the processor. It is not a request; there is no such request. | |
| 13 | EXTER | 6 | External interrupt, and CIA-B | The INT6* pin going low |
| 12 | DSKSYN | 5 | The disk data matches the word in DSKSYNC | Paula, disk part |
| 11 | RBF | 5 | Serial receive buffer full | Paula, serial part |
| 10 | AUD3 | 4 | Sound channel 3 block finished | Paula, sound part |
| 9 | AUD2 | 4 | Sound channel 2 block finished | Paula, sound part |
| 8 | AUD1 | 4 | Sound channel 1 block finished | Paula, sound part |
| 7 | AUD0 | 4 | Sound channel 0 block finished | Paula, sound part |
| 6 | BLIT | 3 | Blitter finished | Agnus |
| 5 | VERTB | 3 | Start of vertical blank (line 0 of the picture) | Agnus |
| 4 | COPER | 3 | Copper. Set when the copper (or anyone) writes this bit with a set write to INTREQ. | A write to INTREQ |
| 3 | PORTS | 2 | I/O ports and timers: external interrupt, and CIA-A | The INT2* pin going low |
| 2 | SOFT | 1 | Kept for interrupts started by software | A write to INTREQ |
| 1 | DSKBLK | 1 | Disk block finished: the disk DMA transfer has ended | Paula, disk part |
| 0 | TBE | 1 | Serial transmit buffer empty | Paula, serial part |

How the registers work:

- A request bit in INTREQ is set by its source whether it is enabled or not. Software can poll INTREQR without using interrupts.
- A request gives a processor interrupt when its bit is 1 in INTREQ, its bit is 1 in INTENA, and INTEN (bit 14 of INTENA) is 1.
- The processor, or the copper, can set any request bit by a set write to INTREQ. This is how a software interrupt (SOFT) and the copper interrupt (COPER) are made.
- A request bit is not cleared when the processor takes the interrupt. The interrupt routine must clear it with a clear write to INTREQ.
- The level given to the processor on IPL0*-IPL2* is the level in the table. Level 7 is never made by Paula; the processor's three interrupt lines also go to the expansion connector, where a card can make level 7.

Inside one level the hardware makes no order. The order in which the operating system looks at the bits of one level is, from first to last: level 1 TBE, DSKBLK, SOFT; level 3 COPER, VERTB, BLIT; level 4 AUD2, AUD0, AUD3, AUD1; level 5 RBF, DSKSYN.

The two CIA chips have no bits of their own. The interrupt pin of CIA-A is tied to INT2* (PORTS) and that of CIA-B to INT6* (EXTER), together with the lines of the same names on the expansion connector.

Sound interrupt: with DMA running, the bit is set once at the start, when the first word arrives, and then each time the last word of the sound data starts to play; when the processor feeds the data register by hand, it is set each time the channel takes a word (see [Sound](../../components/sound.md#when-the-interrupt-fires)). Serial: RBF and OVRUN are also seen in SERDATR; OVRUN is cleared by clearing RBF in INTREQ. Disk: DSKSYN is set when the incoming data matches DSKSYNC; DSKBLK when the word count of DSKLEN has run down to 0. The detail of each is on the pages [Sound](../../components/sound.md), [Serial port](../../components/serial-port.md) and [Floppy drive](../../components/floppy-drive.md).

Sources: HRM appendix A, [INTENA, INTENAR](https://amigadev.grimore.org/Hardware_Manual_guide/node0036.html) and [INTREQ, INTREQR](https://amigadev.grimore.org/Hardware_Manual_guide/node0037.html); chapter 7, "Nonmaskable Interrupt" ([node0161](https://amigadev.grimore.org/Hardware_Manual_guide/node0161.html)), "User Interface to the Interrupt System" ([node0163](https://amigadev.grimore.org/Hardware_Manual_guide/node0163.html)), "Interrupt Control Registers" ([node0164](https://amigadev.grimore.org/Hardware_Manual_guide/node0164.html)), "Master Interrupt Enable" ([node0167](https://amigadev.grimore.org/Hardware_Manual_guide/node0167.html)), "External Interrupts" ([node0168](https://amigadev.grimore.org/Hardware_Manual_guide/node0168.html)), "Vertical Blanking Interrupt" ([node0169](https://amigadev.grimore.org/Hardware_Manual_guide/node0169.html)), "Copper Interrupt" ([node016A](https://amigadev.grimore.org/Hardware_Manual_guide/node016a.html)), "Audio Interrupts" ([node016B](https://amigadev.grimore.org/Hardware_Manual_guide/node016b.html)), "Blitter Interrupt" ([node016C](https://amigadev.grimore.org/Hardware_Manual_guide/node016c.html)), "Disk Interrupt" ([node016D](https://amigadev.grimore.org/Hardware_Manual_guide/node016d.html)), "Serial Port Interrupts" ([node016E](https://amigadev.grimore.org/Hardware_Manual_guide/node016e.html)), figure 7-4 "Interrupt Priorities" ([node016F](https://amigadev.grimore.org/Hardware_Manual_guide/node016f.html)); appendix A, [SERDATR](https://amigadev.grimore.org/Hardware_Manual_guide/node003d.html). The AA spec gives the same bit table.

!!! info "Not in the Commodore documents"
    - Reset: INTENA, INTREQ and ADKCON are all 0 after a reset (the RES* pin), and so is DMACON.
    - Reads: bit 15 of INTENAR, INTREQR and ADKCONR reads 0.
    - Level given to the processor: Paula takes the bits that are 1 in both INTREQ and INTENA. If INTEN is 0 or no such bit is left, the level is 0. Otherwise the level is that of the highest bit left: bit 13 gives 6; bits 12-11 give 5; bits 10-7 give 4; bits 6-4 give 3; bit 3 gives 2; bits 2-0 give 1.
    - Timing of a write: after a write to INTREQ or INTENA the level on the IPL pins changes half a colour clock later. A 68000 needs one more of its own clocks (half a colour clock) to see it.
    - Timing of a request from a chip: a request from the blitter, the vertical blank or a CIA shows in INTREQ one colour clock or more after the event (the blitter bit four colour clocks after the blitter asks).
    - VERTB: Paula makes the vertical blank request from the strobe addresses that Agnus puts on the register address bus once every line. The request is made on the first line whose strobe is no longer the plain line strobe STRHOR (`$03C`) but one of the vertical blank strobes (STREQU `$038` or STRVBL `$03A`), after a line that had STRHOR. That is the first line of vertical blank. The bit shows in INTREQ one colour clock after that strobe.
    - PORTS and EXTER follow the level of their pins. As long as the 8520 chip (or a card) holds INT2* or INT6* low, the bit is 1 again right after a clear write to INTREQ. The interrupt routine must first make the source let go of the line (for an 8520: read its interrupt control register) and then clear the bit.

    Source: [WinUAE, custom.cpp lines 7020 to 7022](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7020-L7022), [WinUAE, custom.cpp line 7095](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7095), [WinUAE, custom.cpp lines 2398 to 2409](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2398-L2409), [WinUAE, custom.cpp lines 3263 to 3291](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3263-L3291), [WinUAE, custom.cpp lines 3388 to 3433](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3388-L3433), [WinUAE, custom.cpp lines 3363 to 3373](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3363-L3373), [WinUAE, blitter.cpp line 435](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L435), [WinUAE, custom.cpp lines 12212 to 12222](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12212-L12222), [WinUAE, custom.cpp lines 3474 to 3482](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3474-L3482), [WinUAE, cia.cpp lines 321 to 333](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L321-L333).

Not known: how COPER and BLIT differ on the INT3* pin. Agnus has one INT3* output and Paula one INT3* input; the Fat Agnus pin list names it for the blitter. The copper needs no line because it writes INTREQ as the processor does. The Paula schematics would settle whether INT3* sets bit 6 only.

## ADKCON

| Address | Name | R/W |
|---|---|---|
| `$DFF09E` | ADKCON | W, set and clear write |
| `$DFF010` | ADKCONR | R |

| Bit | Name | Job | Meaning |
|---|---|---|---|
| 15 | SET/CLR | | Set or clear control on a write |
| 14-13 | PRECOMP1-0 | Disk | Write precompensation: 00 none, 01 140 ns, 10 280 ns, 11 560 ns |
| 12 | MFMPREC | Disk | 1 = precompensation for MFM, 0 = for GCR |
| 11 | UARTBRK | Serial | 1 = force a break: the TXD pin is held low |
| 10 | WORDSYNC | Disk | 1 = a disk read under DMA starts only when the incoming data equals the word in DSKSYNC (`$DFF07E`) |
| 9 | MSBSYNC | Disk | 1 = line up disk bytes on a top bit of 1 (for GCR disks of the Apple kind) |
| 8 | FAST | Disk | Bit time: 1 = 2 microseconds a bit (used for MFM), 0 = 4 microseconds a bit (used for GCR, can be used for MFM) |
| 7 | USE3PN | Sound | Channel 3 changes the period of nothing (channel 3 gives no sound of its own when set) |
| 6 | USE2P3 | Sound | Channel 2 changes the period of channel 3 |
| 5 | USE1P2 | Sound | Channel 1 changes the period of channel 2 |
| 4 | USE0P1 | Sound | Channel 0 changes the period of channel 1 |
| 3 | USE3VN | Sound | Channel 3 changes the volume of nothing (channel 3 gives no sound of its own when set) |
| 2 | USE2V3 | Sound | Channel 2 changes the volume of channel 3 |
| 1 | USE1V2 | Sound | Channel 1 changes the volume of channel 2 |
| 0 | USE0V1 | Sound | Channel 0 changes the volume of channel 1 |

When a channel is used to change another, its data words do not go to its own converter. Each word it fetches is written into the volume or the period register of the next channel instead. If both the volume bit and the period bit are set for the same channel, the words take turns: the first word gives bits 6-0 of the volume, the second gives all 16 bits of the period, and so on.

!!! info "Not in the Commodore documents"
    A channel whose volume bit or period bit is set gives no sound of its own. This holds for channel 3 as well: with bit 3 or bit 7 set, channel 3 is silent and changes nothing.

    Source: [WinUAE, audio.cpp lines 2778 to 2786](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L2778-L2786).

Sources: HRM appendix A, [ADKCON, ADKCONR](https://amigadev.grimore.org/Hardware_Manual_guide/node0012.html); chapter 8, "ADKCON and ADKCONR" ([node0194](https://amigadev.grimore.org/Hardware_Manual_guide/node0194.html)). The AA spec gives the same bit table and words the alternating case as above.

## POT registers

Each controller port has two analogue pins, pin 5 (X) and pin 9 (Y). Paula can measure a variable resistor on each (paddles, analogue joysticks), or use the four pins as plain inputs and outputs. The second and third mouse buttons are read this way.

"Left" in the manual's tables is controller port 1 (the mouse port, pins POT0X and POT0Y). "Right" is controller port 2 (POT1X and POT1Y).

### POT0DAT `$DFF012` and POT1DAT `$DFF014`, read only

| Bits | POT0DAT | POT1DAT |
|---|---|---|
| 15-8 | Counter of POT0Y: port 1, connector pin 9, Paula pin 33 | Counter of POT1Y: port 2, connector pin 9, Paula pin 36 |
| 7-0 | Counter of POT0X: port 1, connector pin 5, Paula pin 32 | Counter of POT1X: port 2, connector pin 5, Paula pin 35 |

How a measurement runs:

1. Software writes POTGO with bit 0 (START) = 1, normally during vertical blank. All four counters go to 0 and the capacitors on the pins are emptied.
2. For the first 7 lines (NTSC) or 8 lines (PAL) the capacitors are held empty and the counters are held at 0.
3. After that each capacitor charges through the resistor in the controller. On every line Paula compares the voltage on each pin with a fixed level inside the chip. While the voltage is below the level, the counter of that pin goes up by 1 for that line.
4. When the voltage is above the level, the counter stops and keeps its value until the next START.
5. Software reads the counters one picture later, in the next vertical blank, before it writes START again.

A higher resistance gives a higher count. The counters are 8 bits and can wrap past 255; the circuit on the board is sized so that this does not happen inside one picture: capacitor 0.047 microfarad ±10 percent, resistor at most 528 kilohm (470 kilohm ±10 percent advised), full charge in at most 16.6 milliseconds. The AA spec says about 500 kilohm gives the full reading `$FF` in one picture at the normal line rate.

On ECS and AGA machines with a changed line rate the counters count once per line as before, so a faster line rate gives higher counts for the same resistor (AA spec: "the counters will count proportionally faster"). HRM appendix C words the same change the other way round ("the faster the scan rate, the smaller these values become"). The two sources disagree; no test is on record here. This is the only change listed for these registers in ECS.

Sources: HRM appendix A, [POT0DAT, POT1DAT](https://amigadev.grimore.org/Hardware_Manual_guide/node003a.html); chapter 8, "Interpreting Controller Position" ([node0186](https://amigadev.grimore.org/Hardware_Manual_guide/node0186.html)), "Proportional Controller Registers" ([node0187](https://amigadev.grimore.org/Hardware_Manual_guide/node0187.html)), "Potentiometer Specifications" ([node0188](https://amigadev.grimore.org/Hardware_Manual_guide/node0188.html)); appendix E, "Proportional Controllers" ([node010D](https://amigadev.grimore.org/Hardware_Manual_guide/node010d.html)); appendix C, "Interpretational Differences" ([node00AC](https://amigadev.grimore.org/Hardware_Manual_guide/node00ac.html)); AA spec, entries POT0DAT and POT1DAT.

### POTGO `$DFF034` (write only) and POTGOR `$DFF016` (read only)

| Bit | Name | Meaning |
|---|---|---|
| 15 | OUTRY | 1 = Paula pin 36 (POT1Y: port 2, connector pin 9) is an output |
| 14 | DATRY | Data for that pin: the level driven when it is an output; on a read, the level on the pin |
| 13 | OUTRX | 1 = Paula pin 35 (POT1X: port 2, connector pin 5) is an output |
| 12 | DATRX | Data for that pin |
| 11 | OUTLY | 1 = Paula pin 33 (POT0Y: port 1, connector pin 9) is an output |
| 10 | DATLY | Data for that pin. With a mouse in port 1 this is the right mouse button. |
| 9 | OUTLX | 1 = Paula pin 32 (POT0X: port 1, connector pin 5) is an output |
| 8 | DATLX | Data for that pin. With a mouse in port 1 this is the middle mouse button. |
| 7-1 | | Kept for a chip identity number; reads 0. Write 0. |
| 0 | START | Written as 1: empty the capacitors and start the counters |

How it works:

- When an OUT bit is 1, the counter circuit is cut off from that pin and the pin is driven to the level of its DAT bit.
- When an OUT bit is 0, the pin is an input and is tied to its counter. Reading POTGOR gives the level now on the pin in the DAT bit.
- The lines have large capacitors. A change of level can take up to 300 microseconds.
- A button is a switch to ground. To read one, the pin is made an output and driven high (OUT = 1, DAT = 1). POTGOR then reads 0 in the DAT bit while the button is pressed and 1 while it is not.
- To use all four pins as inputs, write 0 to POTGO and read POTGOR.

The AA spec gives other Paula pin numbers for these bits (pins 33 and 32 for the right port, 36 and 35 for the left). HRM appendix A, the HRM pin list and the pin names (POT0 = left, POT1 = right) agree with each other, so the table above follows HRM. The AA spec copy is a retyped text with many typing errors.

!!! info "Not in the Commodore documents"
    - POTGOR gives only the four DAT bits (14, 12, 10 and 8). The four OUT bits and bits 7-0 read 0.
    - On a write to POTGO, a DAT bit is taken only when its OUT bit is 1 in the same word. With the OUT bit at 0 the stored DAT bit keeps its old value.
    - A pin that is an output and driven high stops its counter at once. A pin that is an output and driven low, with a pressed button on it, lets its counter go on counting one step every line.
    - After START the counters are held for 8 lines while the capacitors are emptied, then they start from 0. The manual says 7 lines on NTSC and 8 on PAL; 8 on both is the value to use.
    - A pin read as an input gives 1 when the voltage on its capacitor is above the level, 0 when below. With nothing but a pull-up on the pin it reads 1; a pressed button to ground reads 0.

    Source: [WinUAE, inputdevice.cpp lines 4527 to 4532](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L4527-L4532), [WinUAE, inputdevice.cpp lines 4496 to 4525](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L4496-L4525), [WinUAE, inputdevice.cpp lines 3936 to 3941](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L3936-L3941), [WinUAE, inputdevice.cpp line 487](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L487), [WinUAE, inputdevice.cpp lines 3901 to 3912](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L3901-L3912), [WinUAE, inputdevice.cpp lines 4102 to 4109](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L4102-L4109).

Sources: HRM appendix A, [POTGO, POTGOR](https://amigadev.grimore.org/Hardware_Manual_guide/node003b.html); chapter 8, "Digital I/O on the Controller Port", table 8-4 ([node018B](https://amigadev.grimore.org/Hardware_Manual_guide/node018b.html)), "Registers used with the Controller Port" ([node017E](https://amigadev.grimore.org/Hardware_Manual_guide/node017e.html)); AA spec, entries POTGO and POTINP.

## The sound part

How a program uses the four channels, and each step of the channel's state machine, is on the page [Sound](../../components/sound.md). This is what the chip holds for each channel:

| Part | Size | Loaded from | When |
|---|---|---|---|
| Length counter | 16 bits | AUDnLEN | When DMA starts the channel, and when a word arrives while the counter is at 1 |
| Period counter | 16 bits | AUDnPER | At the start of each sample |
| Data register | 16 bits | The chip bus, as AUDnDAT | When Agnus or the processor writes it |
| Data buffer | 16 bits | The data register | When the channel starts a new word. The high byte goes to the converter first, then the low byte |
| Volume | 7 bits | AUDnVOL | At once |
| State | 5 states | | See [the state machine](../../components/sound.md#the-state-machine-step-by-step) |

The data register and the buffer together let the next word arrive while the present one plays. That gives a word two periods to come, and it sets [the lowest period](../../components/sound.md#where-124-comes-from-and-what-period-100-does).

Paula has no pointers. For sound it tells Agnus only two things for each channel, on the [DMAL line](#the-request-line-dmal): "a word is wanted" and "go back to the start". Agnus fetches the word first and goes back to the start after it.

The two bits of a channel in ADKCON send its words to the volume or period register of the next channel instead of to its own buffer. The channel is then silent.

Source: HRM chapter 5, "The Audio State Machine" ([node00F2](https://amigadev.grimore.org/Hardware_Manual_guide/node00f2.html)).

!!! info "Not in the Commodore documents"
    - A word written by Agnus is seen by the channel 1 colour clock after the write; one from the processor is seen at once.
    - The channel's interrupt request reaches INTREQ 1 colour clock after the channel made it.
    - Whether Agnus fetches depends only on the "wanted" bit from Paula. The channel bits of DMACON do their work in Paula, which stops asking when they are 0.

    Source: [WinUAE, audio.cpp lines 1581 to 1590](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1581-L1590), [WinUAE, audio.cpp lines 2623 to 2636](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L2623-L2636), [WinUAE, custom.cpp lines 10062 to 10082](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10062-L10082).

Not known: whether every Paula has channels 0 and 3 on pin 31, as the A500 points to. Reports from an A2000 and an A3000 do not fit it. A tone on one channel at a time and a probe on pin 31 of each machine would settle it.

## The disk part

The registers and what a program does with them are on the page [Floppy drive](../../components/floppy-drive.md). This section tells what happens inside Paula between the drive's pins and memory. The coding of the bits is on [Floppy track](../../file-formats/floppy-track.md).

Besides the manual there are three good sources for this part:

- **Circuit study:** [Inside Paula's Floppy Controller, Part I](https://www.techtravels.org/wp-content/uploads/2026/08/Inside_Paulas_Floppy_Controller_Part_I.pdf) (Keith Monahan, revised edition, September 2026), worked out from the opened chip, an 8364 R7. It is called "the circuit study" below, with its section numbers.
- **Measurement:** [From Flux to Filenames](https://www.techtravels.org/?p=2618), the same author's logic analyser run on a PAL Amiga 500 with Kickstart 1.3. The disk came from a drive replacement that plays an image, not from a magnetic disk.
- **Emulator tests:** Kickstart 1.3 and 3.1.4 with their own Workbench disks, run in an emulator that works as this section says. The two Kickstarts also start when the bit counter keeps running at the start of a read without WORDSYNC, and when a write always uses 2 microsecond bits, so they prove nothing about those two points. The tests are marked as such.

### The way of a word

```mermaid
flowchart LR
    DR["Drive"]
    SEP["Bit clock from the pulses<br/>2 or 4 microseconds"]
    SH["16-bit shift register"]
    CMP["Compare with DSKSYNC<br/>at every bit"]
    BYT["DSKBYTR<br/>one byte"]
    BUF["Buffer<br/>3 words"]
    OUT["Send register<br/>16 bits"]
    AG["Agnus<br/>3 slots in a line"]
    RAM["Chip memory"]
    DR -- "DKRD*" --> SEP --> SH --> BUF
    SH --> CMP
    SH --> BYT
    BUF <--> AG <--> RAM
    BUF --> OUT -- "DKWD*, DKWE" --> DR
    style DR fill:#FFF3E0,stroke:#E65100,color:#E65100
    style SEP fill:#E0F7FA,stroke:#00838F,color:#00838F
    style SH fill:#E0F7FA,stroke:#00838F,color:#00838F
    style CMP fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style BYT fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style BUF fill:#E0F7FA,stroke:#00838F,color:#00838F
    style OUT fill:#E0F7FA,stroke:#00838F,color:#00838F
    style AG fill:#E0F2F1,stroke:#00695C,color:#00695C
    style RAM fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
```

- Paula makes its own bit clock from the times between the pulses and keeps it in step with the disk. A cell with no pulse in it is a 0. The first bit of a word is its bit 15.
- When writing there is nothing to follow. The same clock runs at its set speed (circuit study, 5.7).
- The three buffer places are used in both directions.

Source: circuit study, sections 4.2 to 4.11 and 5.2 to 5.7.

### The three-word buffer

- **Reading:** each full place asks for a memory slot. **Writing:** each empty place asks for one.
- The send register is a separate one, beside the three places. A word leaves the buffer when it goes into the send register, so all three places can be filled again while the word is sent.
- Paula has no "buffer full" flag. If the slots do not come, words are lost and the program is not told.

Source: circuit study, sections 4.11, 4.12, 5.5 and 5.6.

Why both the third place and the separate send register are needed: a line is 227 colour clocks and a 2 microsecond bit is 7, so 32.4 bits, or 2.03 words, go by in one line. Two words in a line are the normal case, and now and then a third is needed.

**Tested in an emulator:** with the word being sent still counted as one of the three, a write ran out of words after 4 to 6 words and one wrong bit cell stayed on the track each time. With the word taken out of the buffer when its first bit is sent, 200 words came out without a gap from every one of the 227 places on the line where the write could start.

### Which of the three slots are used

| Words waiting | Slots used for a read (chart numbers) |
|---|---|
| 1 | `$0B` |
| 2 | `$09`, `$0B` |
| 3 | `$07`, `$09`, `$0B` |

Source: the measurement, step 11. In VHPOSR counts the three slots are `$0B`, `$0D` and `$0F`.

!!! info "Not in the Commodore documents"
    - A write uses the slots from the front: one free place takes the first slot, two take the first and second.
    - Near the end of a write Paula asks for fewer words: at most two slots when two words are left to send, one when one is left.

    Source: [WinUAE, disk.cpp lines 5205 to 5235](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L5205-L5235).

Not known: whether Agnus can fetch a word or two more than DSKLEN asked for at the end of a write. A program would only see it in the memory pointer, which cannot be read back.

### Starting: DSKLEN must be written twice

The circuit gives the reason. A transfer starts when DSKLEN is written while the enable bit is *already* on inside Paula. The enable bit of a write gets there a moment later than the write itself. So the first write only turns it on, and the second one starts (circuit study, 6.1).

What the odd cases do:

!!! info "Not in the Commodore documents"
    "On" means bit 15 = 1 in the word written.

    | Write to DSKLEN | What happens |
    |---|---|
    | On, after a write that was off | Nothing starts. The length is kept. |
    | On, after a write that was on, bit 14 = 0 | A read starts. |
    | On with bit 14 = 1, twice in a row | A write starts. |
    | On with bit 14 = 1, but the write before had bit 14 = 0 | Taken as a read. The next write with bit 14 = 1 makes it a write. |
    | On with bit 14 = 0 while a read is running | Only the length that is left changes. |
    | Off, at any time | Stops at once. No interrupt, and the words in the buffer do not come. |
    | Starts with length 0 | DSKBLK is asked for at once. With WORDSYNC on it comes when the sync word is found. |
    | A write starts with length 1 | DSKBLK is asked for at once and nothing is written. |

    When a transfer ends by itself, Paula forgets DSKLEN: DSKBYTR bits 14 and 13 read 0.

    Source: [WinUAE, disk.cpp lines 4887 to 4952](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4887-L4952), [WinUAE, disk.cpp lines 3881 to 3887](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3881-L3887); the second implementation does the same: [FS-UAE, disk.cpp lines 4972 to 5037](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L4972-L5037).

A trap that follows from this: the enable bit stays on after the transfer has ended. A program that then writes a new length with bit 15 on starts a new transfer with that *one* write. This is why the manual says to write `$4000` when a transfer is done.

### Reading: where the words begin

**With WORDSYNC on.** Every 16 bits that have come, at every bit, are compared with DSKSYNC. The sync word can therefore lie at any bit position. When it is found:

1. The next bit is the first bit of a word.
2. The buffer opens. The sync word itself is not stored; the word after it is the first one in memory.
3. Each later match lines the words up again.

The Amiga sector has two `$4489` one after the other. The first opens the buffer and the second is stored, so the first word in memory is `$4489`. Tested with Kickstart 3.1.4 in an emulator: the buffer began `$4489 $552A $A924 $552A $A92A`.

If a later sync word is not a whole number of words after the last one, one word in memory is a mix: the bits left over from before and the first bits of the sync word. Only the words after it are right.

Source: manual, chapter 8, "DSKSYNC" ([node0195](https://amigadev.grimore.org/Hardware_Manual_guide/node0195.html)); circuit study, 4.9 and 4.10.

**With WORDSYNC off.** The words begin wherever the disk happens to be. Later sync words change nothing; they still set the DSKSYN interrupt bit.

Where the first word begins in that case, the sources do not agree:

| Source | First bit of the first word |
|---|---|
| Measurement on a real Amiga 500, step 5 | The bit that comes at the second write to DSKLEN. One read was followed. |
| Reference implementations | The bit counter runs all the time and the start of a read does not touch it, so the first word can come up to 15 bits earlier or later. [WinUAE, disk.cpp lines 4650 to 4662](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4650-L4662), [FS-UAE, disk.cpp lines 4724 to 4736](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L4724-L4736). |

This page takes the measurement. For a program it makes no difference, as it must look for the sync word at all bit positions in both cases. More reads measured on a real machine would settle it.

!!! info "Not in the Commodore documents"
    - The DSKSYN interrupt is asked for once for each match, and not while a write transfer is on.
    - A write to DSKSYNC asks for it at once when the last 16 bits are the same as the new value.
    - MSBSYNC turns the sync compare off for the DMA start and for the DSKSYN interrupt.
    - During a write with WORDSYNC on, Paula first *reads* until it finds the sync word, and writes from the next bit on.

    Source: [WinUAE, disk.cpp lines 4328 to 4368](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4328-L4368), [WinUAE, disk.cpp lines 4541 to 4549](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4541-L4549), [WinUAE, disk.cpp lines 5191 to 5203](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L5191-L5203), [WinUAE, disk.cpp lines 4854 to 4859](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4854-L4859).

### Reading: the last word can be lost

The manual warns that one word fewer than asked for may come ([node0192](https://amigadev.grimore.org/Hardware_Manual_guide/node0192.html)). The reason is now known: Paula ends the transfer when the count is 0 **and** the buffer is empty. The count reaches 0 when the last word is whole, and the buffer is looked at just before that word is in it.

- Buffer empty at that moment: the transfer ends and the last word stays in Paula.
- An older word still waiting: the last word follows it to memory, and then the transfer ends.

So it depends on where on the line the last word is whole. The DSKBLK interrupt comes in both cases, and nothing tells the program which one it was.

Source: circuit study, 6.3, which joins the circuit with measurements by Toni Wilen. On the real Amiga 500, 7,358 words were asked for and 7,357 came (measurement, step 15).

!!! info "Not in the Commodore documents"
    There is a second way to lose it. The last word can also be whole after Paula has asked for the slots of this line but before the last of them is over. The transfer then ends with that slot.

    Source: [WinUAE, disk.cpp lines 3965 to 3996](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3965-L3996), [WinUAE, disk.cpp lines 4296 to 4326](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4296-L4326).

**Tested in an emulator**, with a mark put in the last place of the buffer before each read:

| System started from its own Workbench disk | Reads | Last word came | Last word lost |
|---|---|---|---|
| Kickstart 1.3 | 129 | 71 | 58 |
| Kickstart 3.1.4, first 26 seconds | 48 | 27 | 21 |

Both systems ask for more than one turn of the disk, so the lost word does no harm. A program that needs N words must ask for N + 1.

### Writing: the last three bits are lost

The manual says that the last three bits sent to the disk are lost ([node0192](https://amigadev.grimore.org/Hardware_Manual_guide/node0192.html)). The likely reason: after the send register the bits still pass through the steps that move them earlier or later (PRECOMP), and Paula closes the write line DKWE when the send register is empty, not when those steps are (circuit study, 6.2, given there as a guess that is not yet proved).

A program must therefore send at least one word more than it needs.

Not known: what is on the disk in the place of those three bits, and why it is just three. Writing a known pattern on a real drive and reading it back would settle the first.

The two reference implementations do not have this fault: they put the whole last word on the track ([WinUAE, disk.cpp lines 4066 to 4104](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4066-L4104), [FS-UAE, disk.cpp lines 4140 to 4178](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L4140-L4178)). The manual's word is used here.

### Bit time: FAST

| FAST (ADKCON bit 8) | One bit | Use |
|---|---|---|
| 1 | 2 microseconds, 7 colour clocks | MFM, the normal Amiga disk |
| 0 | 4 microseconds, 14 colour clocks | GCR |

FAST works for both reading and writing, as both use the same clock (circuit study, 5.7). The number 7 is not in the manual; see [Floppy drive](../../components/floppy-drive.md#bit-rate-and-track-length).

!!! info "Not in the Commodore documents"
    What a program reads with FAST = 0 from a track with 2 microsecond cells: two cells make one bit, and the bit is 1 if either cell held a 1. If the 1 was in the *second* cell, the clock has been pulled later and the next bit begins one cell further on, so three cells are used.

    | Two cells | Bit | Cells used |
    |---|---|---|
    | 0 0 | 0 | 2 |
    | 1 0 | 1 | 2 |
    | 0 1 | 1 | 3 |
    | 1 1 | 1 | 3 |

    This is a simple picture of what the real bit clock does with pulses. Source: [WinUAE, disk.cpp lines 3807 to 3850](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3807-L3850).

### Lining up on the top bit: MSBSYNC

In the common GCR code every byte begins with a 1. With MSBSYNC on (ADKCON bit 9), Paula looks for that 1 at the start of each byte ([node0194](https://amigadev.grimore.org/Hardware_Manual_guide/node0194.html)).

!!! info "Not in the Commodore documents"
    When the first bit of a byte is 0, it is dropped and does not count. Paula waits like this until a 1 comes, and that 1 is bit 7 of the byte. It does so for both bytes of a word.

    Source: [WinUAE, disk.cpp lines 4524 to 4533](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4524-L4533).

What the circuit of this bit does exactly has not been worked out yet (circuit study, 7.4).

### DSKBYTR

!!! info "Not in the Commodore documents"
    - The byte is put there at the end of each 8 bits, counted from the start of the word. A sync match with WORDSYNC on starts that count again.
    - It works with no transfer on. It does not work after DSKLEN was written with bit 15 = 0 and bit 14 = 1: with the usual `$4000` in DSKLEN no new bytes come. A program that wants to read single bytes must write a value with bit 14 = 0.
    - During a write the "new byte" bit is still set every 8 bits, but the byte is 0.

    Source: [WinUAE, disk.cpp lines 4017 to 4038](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4017-L4038), [WinUAE, disk.cpp lines 4126 to 4128](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4126-L4128), [WinUAE, disk.cpp lines 4599 to 4619](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4599-L4619).

Bit 14, DMAON: chapter 8 of the manual says it needs DMAEN in DSKLEN and both DSKEN and DMAEN in DMACON ([node0193](https://amigadev.grimore.org/Hardware_Manual_guide/node0193.html)); appendix A leaves DSKEN out ([node0030](https://amigadev.grimore.org/Hardware_Manual_guide/node0030.html)). The reference code supports chapter 8 ([WinUAE, disk.cpp lines 4618 to 4619](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4618-L4619)).

### With no drive on the pins

!!! info "Not in the Commodore documents"
    Paula's bit clock does not stop when no pulses come.

    | State | What a running read gets |
    |---|---|
    | No drive selected | bits that are all 0 |
    | A drive selected, its motor off | bits with no meaning |
    | A drive selected and turning, no disk in it | bits that are all 0 |

    A read without WORDSYNC therefore ends in the normal time with useless data. A read with WORDSYNC waits for ever for a sync word, so a program must have a time limit of its own.

    Source: [WinUAE, disk.cpp lines 4370 to 4406](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4370-L4406), [WinUAE, disk.cpp lines 4408 to 4445](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4408-L4445), [WinUAE, disk.cpp lines 4476 to 4484](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4476-L4484), [WinUAE, disk.cpp lines 4863 to 4880](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4863-L4880).

### What the operating system uses

Seen in an emulator with the real ROMs, starting Workbench from a floppy disk:

| | Kickstart 1.3 | Kickstart 3.1.4 |
|---|---|---|
| ADKCON | `$0600` and `$9100`, once: WORDSYNC and MSBSYNC off, MFMPREC and FAST on | the same, and `$8400` once for each read: WORDSYNC on |
| DSKSYNC | never written | `$4489` before each read |
| DSKLEN for a read, two times | `$9CBE`, 7,358 words, 1.16 turns | `$9A9E`, 6,814 words, 1.08 turns |
| DSKLEN after a read | `$4000` | `$4000` |

- The `$9CBE` of Kickstart 1.3 is also what the logic analyser saw on the real Amiga 500 (measurement, step 5).
- Kickstart 1.3 does not use Paula's word sync at all. It finds the sync word in memory by program and moves the data into place with the blitter (measurement, step 16).
- Workbench 1.3 starts to its screen with the rules on this page. Of the 129 reads one was of the same track as the read before it.

### Still unknown

- What the disk holds in place of the last three bits of a write.
- Which bits PRECOMP moves earlier and which later. The sizes are known, the rule is not (circuit study, 5.8 and 7.4).
- What the MSBSYNC circuit does exactly.
- What happens to a word that comes when all three places are full. The disk slots have the highest rank, so it can only happen when a program turns DSKEN off during a read.

## What Paula does not hold

- The mouse and joystick counters JOY0DAT, JOY1DAT and JOYTEST are in [Denise](../denise/index.md).
- The fire buttons, the serial port's control lines and the drive control lines are on the two 8520 chips.
- The pointers for disk and sound data are in [Agnus](../agnus/index.md). Which memory cycles of a line they use is on the page [Memory access slots](../../components/memory-access-slots.md).

Source: HRM appendix A, [JOY0DAT, JOY1DAT](https://amigadev.grimore.org/Hardware_Manual_guide/node0038.html); chapter 8, "Registers used with the Controller Port" ([node017E](https://amigadev.grimore.org/Hardware_Manual_guide/node017e.html)); appendix B ([node0060](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html)).

## Sources

- Amiga Hardware Reference Manual, third edition, as web pages: chapter 7 "System Control Hardware" from [node0160](https://amigadev.grimore.org/Hardware_Manual_guide/node0160.html); chapter 8 "Interface Hardware"; appendix A "Register Summary Alphabetical Order"; appendix B "Register Summary Address Order" ([node0060](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html)); appendix C "Enhanced Chip Set" ([node00AC](https://amigadev.grimore.org/Hardware_Manual_guide/node00ac.html), [node00AD](https://amigadev.grimore.org/Hardware_Manual_guide/node00ad.html)); appendix E; appendix J "Custom Chip Pin Allocation List" ([node023A](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html)). The page for each fact is linked beside it above.
- "Specification for the Advanced Amiga Chip Set (AA)", a Commodore document as retyped and released on 24 August 1993: [c18_aam.doc](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc). Used to check that the Paula registers are unchanged in AGA, and for the two points where it is named above.
- Keith Monahan, [Inside Paula's Floppy Controller, Part I](https://www.techtravels.org/wp-content/uploads/2026/08/Inside_Paulas_Floppy_Controller_Part_I.pdf), revised edition, September 2026, and [From Flux to Filenames](https://www.techtravels.org/?p=2618), 17 August 2026. Used for the disk part and the request line. The first is built on the opened 8364 R7 of Frank Wolf and ttlworks, [6502.org thread](http://forum.6502.org/viewtopic.php?t=7681).
- Big Book of Amiga Hardware, "Paula - Commodore": [link](https://bigbookofamigahardware.com/bboah/product.aspx?id=1490). Used for the version table only.
