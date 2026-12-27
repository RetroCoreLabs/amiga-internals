# Agnus

Agnus is the chip that decides who uses the chip memory at every moment. It holds the address of every block of data the custom chips read or write by themselves, and it counts where the video beam is. Its replacement in the advanced graphics set is called Alice.

Short names used for sources on this page:

- **HRM** = Amiga Hardware Reference Manual, read as web pages. Each mention links to the page used.
- **TRM** = Commodore Amiga A500/A2000 Technical Reference Manual, section 6 "Fat Agnus Chip", read as the text of the scan on archive.org.
- **AA spec** = the Commodore specification for the Advanced Amiga (AA) chip set, as a retyped text file. One page of it is missing in the retyped copy.

All three are listed with links under [Sources](#sources).

## What it does

Agnus holds these parts (TRM section 6, "Description" and "DMA Channel Functions"):

| Part | What it does | Page |
|------|--------------|------|
| Beam counters | Count colour clocks along the line and lines down the picture. Make the sync pulses. | [Beam counters and memory access](beam-and-dma.md) |
| Memory address maker | One address pointer for each of 25 channels that fetch or store data without the processor. One adder steps the pointers. | [Beam counters and memory access](beam-and-dma.md) |
| Register address encoder | While a channel moves a word, Agnus puts the address of the register that must take the word (or give it) on the 8-line register address bus, RGA8-RGA1. Denise and Paula listen to that bus. | this page |
| Priority logic | Picks which channel gets each memory slot and tells the processor to stay off the bus (DBR*). | [Memory access slots](../../components/memory-access-slots.md) |
| Copper | A small processor that writes registers at chosen beam positions. | [Copper](copper.md) |
| Blitter | Copies and combines blocks of bits, draws lines, fills areas. | [Blitter](blitter.md) |
| Sprite vertical compare | Compares the line counter with each sprite's start and stop line and runs the sprite data fetch. | [Sprites](../denise/sprites.md) |
| Memory refresh | Puts a row address on the memory address lines four times a line. | [Memory access slots](../../components/memory-access-slots.md) |
| Clock maker (Fat Agnus and later only) | Divides the 28 MHz crystal clock into the 7 MHz and 3.5 MHz clocks. | [PAL and NTSC](../../chipsets/pal-and-ntsc.md) |

The 25 channels are: blitter 4 (sources A, B, C and destination D), bitplanes 6, copper 1, sound 4, sprites 8, disk 1, memory refresh 1 (TRM section 6). The sound and disk parts sit in [Paula](../paula/index.md); Paula asks Agnus for their slots on the DMAL line. Alice has 8 bitplane channels (AA spec, register list: BPL7PTH to BPL8PTL).

## How a channel moves a word

Almost every channel reads a word from memory and gives it to a register (TRM section 6, figure 6.4 and the text around it):

1. Agnus pulls DBR* low so the processor stays off the data bus.
2. Agnus puts the channel's pointer on the memory address lines.
3. At the same time Agnus puts the address of the register that must take the word on RGA8-RGA1. Example: bitplane 1 data goes to register address $110 (BPL1DAT), so Denise takes the word.
4. The pointer is stepped by one word (2 bytes).

Two channels go the other way, from a chip to memory: disk read and the blitter destination. For those Agnus runs the transfer by its own timing and uses the "early read" addresses $008 (DSKDATR) and $000 (BLTDDAT) ([HRM appendix B](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html), code "ER").

During the four memory refresh slots no data moves. Agnus uses the register address bus in those slots to send the sync strobes to Denise and Paula ($038, $03A, $03C, $03E). A refresh slot with no strobe carries the "no register" address: all eight RGA lines high, which is register address $1FE ([HRM appendix A, STREQU](https://amigadev.grimore.org/Hardware_Manual_guide/node0042.html) says "null (FF)" counting the 8 lines; AA spec says "null (1FE)" counting the address). See [Beam counters and memory access](beam-and-dma.md#strobes).

When the processor reads or writes a custom chip register, Agnus copies processor address lines A8-A1 to RGA8-RGA1 (TRM section 6, "RAM and Register Addressing"). So Denise and Paula see processor accesses and channel accesses in the same way.

A rule from the TRM (section 6, note 1 after the register list): the pointer registers are updated through a pipeline, and one pointer register must not be accessed in two memory cycles in a row.

## Versions

### Chip numbers and what the Commodore manuals say

| Name used here | Chip number | Package | Video | Chip memory it can reach | Chip set | Source |
|----------------|-------------|---------|-------|--------------------------|----------|--------|
| Agnus ("thin" Agnus) | 8361 | 48-pin DIP | NTSC | 512 KB | Original | [HRM chapter 1, Amiga Memory System](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html); [HRM appendix C, Determining Chip Revisions](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html) |
| Agnus ("thin" Agnus) | 8367 | 48-pin DIP | PAL | 512 KB | Original | same |
| Fat Agnus | 8370 | 84-pin plastic chip carrier | NTSC | 512 KB for the custom chips. A second 512 KB (the "slow" memory at $C00000) is driven by the chip but only the processor can use it. | Original | HRM chapter 1; TRM section 6 |
| Fat Agnus | 8371 | 84-pin | PAL | same as 8370 | Original | HRM chapter 1 |
| "8368 (hr)" | 8368 | not stated | both | not stated | Enhanced | HRM appendix C lists it beside the 8372 as a "regular" (not fat) high resolution Agnus. See "Not known" below. |
| ECS Fat Agnus | 8372A (HRM chapter 1), 8372-R3 (HRM appendix C) | 84-pin, same pins as 8370/8371 except pin 41 | NTSC and PAL in one chip | 1 MB | Enhanced | HRM chapter 1; [HRM appendix C](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html) |
| ECS Fat Agnus of the A3000 | not named in the HRM | 84-pin | both | 2 MB | Enhanced | HRM chapter 1 ("In the A3000, the Enhanced Chip Set can access up to two megabytes") |
| Alice | 8374 | not stated in the AA spec | both | 2 MB (see below) | Advanced | AA spec, VPOSR entry |

How the limits come from the pointer width:

- Original chips: each pointer is 18 bits and counts words. The high register takes 3 bits, the low register 15 bits (bit 0 of the low register is not used). 2^18 words = 512 KB ([HRM appendix A, BPLxPTH](https://amigadev.grimore.org/Hardware_Manual_guide/node0024.html); TRM: "anywhere in 256K words (512K bytes)").
- Enhanced chips: the high register takes 5 bits ([HRM appendix C, Other ECS Modifications](https://amigadev.grimore.org/Hardware_Manual_guide/node00ab.html)).
- Alice: the AA spec calls the pointers "20 bit", with the high word on data lines 0 to 4 and the low word on data lines 1 to 15. 2^20 words = 2 MB.

Not known: whether the 1 MB chips (8372A) keep the fifth high bit or drop it. A test settles it: on an 8372A machine, write a pointer with bit 4 of the high word set, run the channel and see which address is used.

Not known: any machine that carries an "8368". The HRM names the number once and no catalogue page opened for this site lists it.

### Part numbers and machines

Commodore's manuals do not give part numbers. These come from two catalogue sites, which do not fully agree. Both rows are given where they differ.

| Chip number | Part number | Chip memory | Machines | Source |
|-------------|-------------|-------------|----------|--------|
| 8361 | 252125-01 | 512 KB | A1000 (NTSC), A2000 model A (NTSC) | BBoAH, Retroisle |
| 8367 | 252362-01 | 512 KB | A1000 (PAL), A2000 model A (PAL) | BBoAH, Retroisle |
| 8370 | 318070-01 | 512 KB | A500 and A2000 (NTSC) | BBoAH, Retroisle |
| 8371 | 318071-01 | 512 KB | A500 and A2000 (PAL) | BBoAH, Retroisle |
| 8372 (BBoAH) or 8372A (Retroisle) | 318069-02 | 1 MB | A500 and A2000, PAL and NTSC | BBoAH, Retroisle |
| 8372A | 318069-029 | 1 MB | A500 and A2000, PAL and NTSC | BBoAH, Retroisle |
| 8372AB | 318069-03 (table of both sites); a photo caption on BBoAH and a row on Retroisle give 318069-039 | 2 MB | A3000 and A3000T | BBoAH, Retroisle |
| 8372B | 318069-03 | 2 MB | A3000 and A3000T (BBoAH) | BBoAH |
| 8375 | 318069-10, also marked 390544-01 | 2 MB | A500 Plus and A600 (PAL) | BBoAH, Retroisle |
| 8375 | 318069-11, also marked 390544-02 | 2 MB | A500 Plus and A600 (NTSC) | BBoAH, Retroisle |
| 8375 | 318069-16 (PAL), 318069-17 (NTSC) | 1 MB (BBoAH); Retroisle lists -17 as 2 MB | Spare parts with the pins of the 8372A, for the A500 and A2000 (BBoAH) | BBoAH, Retroisle |
| 8375 | 318069-18 (PAL), 318069-19 (NTSC) | 2 MB | Spare parts with the pins of the 8372B, for the A3000 (BBoAH). Retroisle lists -18 under A500 Plus and A600. | BBoAH, Retroisle |
| 8374 Alice | 391010-01 | 2 MB | A1200, A4000, A4000T, CD32 | Retroisle |

BBoAH adds two notes worth keeping:

- 390544-01 and -02 are the same chips as 318069-10 and -11; only the number printed on them changed.
- On the 8375 the choice between PAL and NTSC is made inside the chip. On the 8372A it comes from the board through a pin. A board made for one needs a small change to take the other.

Which board carries which chip, from the Amiga Hardware Database machine pages:

| Machine and board | Agnus |
|-------------------|-------|
| A1000 NTSC | 8361 |
| A1000 PAL | 8367 |
| A2000 model A | thin Agnus, 512 KB |
| A500 revision 5 | 8370 (NTSC) or 8371 (PAL) |
| A500 revision 6 | 8372A, 1 MB |
| A500 revision 8 (sold as A500 and as A500 Plus) | 8375 |
| A2000 model B revision 6.1 and 6.2 | 8372 |
| A600 | Fat Agnus of the enhanced set; the page does not give the number |
| CDTV | Fat Agnus; the page does not give the number |
| A3000, A3000T | Fat Agnus of the enhanced set, up to 2 MB |
| A1200, A4000, A4000T, CD32 | Alice |

See [Machines](../../machines/index.md).

### What differs between the versions

| Feature | 8361, 8367 | 8370, 8371 | Enhanced (8372A and later, 8375) | Alice 8374 |
|---------|------------|------------|----------------------------------|------------|
| Makes the system clocks | no, it is given CCK and CCKQ | yes, from 28 MHz | yes | yes; kept in step by Lisa's 14 MHz and SCLK outputs (AA spec, summary) |
| Drives the memory chips (row and column address, RAS, CAS) | no, only the 9 address lines DRA0-DRA8 | yes | yes | not known, see below |
| PAL and NTSC | one chip for each | one chip for each | one chip, picked by pin 41 or by the BEAMCON0 register | one chip |
| Pointer high bits | 3 | 3 | 5 | 5 |
| Chip identity in VPOSR | no (reads $00 or $10) | no (reads $00 or $10) | yes | yes |
| Line counter bits | 9 (V8-V0) | 9 | 11 (V10-V0) | 11 |
| Programmable line length, picture height, sync and blanking (registers $1C0-$1E4) | no | no | yes | yes |
| Blitter size registers BLTSIZV, BLTSIZH, and BLTCON0L | no | no | yes | yes |
| Copper may write every register when CDANG is set | no | no | yes | yes |
| Bitplane pointers | 6 | 6 | 6 | 8 |
| FMODE register (wide fetch for bitplanes and sprites, line doubling) | no | no | no | yes |
| XCLK and XCLKEN* pins (outside clock) | no | yes | yes | removed (AA spec, summary) |

Sources for the table: HRM chapter 1; [HRM appendix C register list](https://amigadev.grimore.org/Hardware_Manual_guide/node00ad.html); [HRM appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html); TRM section 6; AA spec.

The chip set pages say what each whole set adds: [Original](../../chipsets/ocs.md), [Enhanced](../../chipsets/ecs.md), [Advanced](../../chipsets/aga.md). [Mixed sets](../../chipsets/mixed-sets.md) covers a newer Agnus with an older Denise.

## Identity bits

Register VPOSR ($DFF004, read only) carries the identity in bits 14 to 8. Bit 15 (long picture) and bits 7 to 0 are not part of it. The values below are bits 14-8 read as a number, hex.

| Bits 14-8 | Chip | Source |
|-----------|------|--------|
| $00 | 8367 or 8371, PAL | HRM appendix C; AA spec |
| $10 | 8361 or 8370, NTSC | HRM appendix C; AA spec |
| $20 | 8372 in PAL mode, up to revision 4 (HRM also says 8368) | HRM appendix C; AA spec |
| $30 | 8372 in NTSC mode, up to revision 4 | HRM appendix C; AA spec |
| $22 | 8372 revision 5 in PAL mode; also Alice 8374 up to revision 2 in PAL mode | AA spec |
| $31 | 8372 revision 5 in NTSC mode | AA spec |
| $32 | Alice 8374 up to revision 2, NTSC mode | AA spec |
| $23 | Alice 8374 revision 3 and 4, PAL mode | AA spec |
| $33 | Alice 8374 revision 3 and 4, NTSC mode | AA spec |

So bit 12 (value $10) is set for NTSC and clear for PAL, and bit 13 (value $20) is set for every chip that has the enhanced registers. The HRM light pen page warns programs not to depend on the value ([HRM chapter 8, Reading the Light Pen Registers](https://amigadev.grimore.org/Hardware_Manual_guide/node018a.html)).

!!! info "Not in the Commodore documents"
    Software can count on three values in each video standard: $00 (PAL) and $10 (NTSC) for the original chips, $20 and $30 for the enhanced chips, $23 and $33 for Alice. The "revision 5" 8372 with $22 and $31 that the AA spec lists apparently does not exist.
    Source: [WinUAE, custom.cpp lines 2542 to 2556](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2542-L2556).

Not known: the value given by the 8375. The AA spec list stops at the 8372 and the 8374. Reading VPOSR on an A600 or A500 Plus settles it.

[Identifying the chip set](../../chipsets/identifying.md) shows how software uses these bits together with Denise's identity register.

## Pins

A star after a name means the line is active when low.

### 8361 and 8367, 48 pins

From [HRM appendix J, Original Agnus Pin Assignment](https://amigadev.grimore.org/Hardware_Manual_guide/node023b.html).

| Pin | Name | In or out | Meaning |
|-----|------|-----------|---------|
| 1-9 | D8-D0 | both | Data bus lines 8 down to 0 |
| 10 | VCC | in | +5 volt |
| 11 | RES* | in | System reset |
| 12 | INT3* | out | Asks Paula for a level 3 interrupt (blitter done, and by way of Paula's register the copper and vertical blank) |
| 13 | DMAL | in | Paula asks for sound or disk slots |
| 14 | BLS* | in | Blitter slow-down: the processor has waited, the blitter must give up a slot |
| 15 | DBR* | out | Data bus request: Agnus takes the next memory cycle |
| 16 | ARW* | out | Agnus writes to memory |
| 17-24 | RGA8-RGA1 | both | Register address bus |
| 25 | CCK | in | Colour clock |
| 26 | CCKQ | in | Colour clock a quarter period later |
| 27 | VSS | in | Ground |
| 28-36 | DRA0-DRA8 | out | Memory address lines 0 to 8 (row, then column) |
| 37 | LP* | in | Light pen |
| 38 | VSY* | both | Vertical sync. An input when outside sync is switched on. |
| 39 | CSY* | out | Composite sync |
| 40 | HSY* | both | Horizontal sync. An input when outside sync is switched on. |
| 41 | VSS | in | Ground |
| 42-48 | D15-D9 | both | Data bus lines 15 down to 9 |

### Fat Agnus 8370, 8371 and the enhanced versions, 84 pins

Pin numbers from [HRM appendix J, Fat Agnus Pin Assignment](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html); meanings from TRM section 6, table 6-1.

| Pin | Name | In or out | Meaning |
|-----|------|-----------|---------|
| 1-14 | RD15-RD2 | both | Data bus to the registers and the memory, lines 15 down to 2 |
| 83, 84 | RD1, RD0 | both | Data bus lines 1 and 0 (TRM: "1 thru 14 and 83 & 84"). The HRM list prints 18 for RD1 and 84 for RD0. |
| 17 | INT3* | out | The blitter has finished |
| 18 | RST* | in | Reset |
| 18 (as printed) | DMAL | in | Paula asks for sound or disk slots. Both manuals print pin 18 for RST* and for DMAL; see "Not known" below. |
| 19 | BLS* | in | The blitter must pause and let the processor have the cycle |
| 20 | DBR* | out | A cycle by Agnus is under way; the processor must stay off |
| 21 | RRW | out | Read or write to memory, for Agnus cycles and processor cycles. Low = write. |
| 22 | PRW | in | Processor read or write. Low = write. |
| 23 | RGEN* | in | With AS*: the processor accesses a custom chip register. Agnus copies A8-A1 to RGA8-RGA1. |
| 24 | AS* | in | Processor address strobe |
| 25 | RAMEN* | in | With AS*: the processor accesses the memory that Agnus drives |
| 26-33 | RGA8-RGA1 | out | Register address bus |
| 34 | 28MHZ | in | Master clock: 28.63636 MHz NTSC, 28.37516 MHz PAL. Used while XCLKEN* is high. |
| 35 | XCLK | in | Other master clock, for locking to outside video. Used while XCLKEN* is low. |
| 36 | XCLKEN* | in | Picks XCLK when low |
| 37 | CDAC* | out | The 7 MHz clock inverted and moved a quarter period |
| 38 | 7MHZ | out | Master clock divided by 4. The 68000 clock. |
| 39 | CCKQ | out | CCK moved a quarter period |
| 40 | CCK | out | Master clock divided by 8. The colour clock. |
| 41 | TEST (8370, 8371) | in | High: the processor cycle is switched off and the registers can be accessed on every CCK cycle. For chip testing. |
| 41 | NTSC/PAL (enhanced) | in | Picks the video standard |
| 43-51 | MA0-MA8 | out | Memory address lines, row then column |
| 52 | LDS* | in | Processor lower data strobe; makes Agnus pull CASL* |
| 53 | UDS* | in | Processor upper data strobe; makes Agnus pull CASU* |
| 54 | CASL* | out | Column strobe for the low byte |
| 55 | CASU* | out | Column strobe for the high byte |
| 56 | RAS1* | out | Row strobe for the upper 512 KB. Only for processor cycles with A19 high, and for refresh. |
| 57 | RAS0* | out | Row strobe for the lower 512 KB. For processor cycles with A19 low and for every Agnus cycle. |
| 59-77 | A19-A1 | in | Processor address |
| 78 | LP* | in | Light pen (both lists print "out" or "O", while the text of the TRM calls it an input) |
| 79 | VSY* | both | Vertical sync |
| 80 | CSY* | out | Composite sync |
| 81 | HSY* | both | Horizontal sync |

Pins 15, 16, 42, 58 and 82 are not in either list (power and ground, by their place in the TRM figure 6.1, which shows VCC next to RST; inferred, not stated).

How the 8370 puts a processor address on the nine memory address lines (TRM section 6, "RAM and Register Addressing"): A1-A8 and A17 on MA0-MA8 at row time, A9-A16 and A18 on MA0-MA8 at column time. A19 picks RAS0* (low) or RAS1* (high). In its own cycles the 8370 uses only RAS0*, so it reaches only the lower 512 KB. In a refresh cycle both RAS lines go low and both CAS lines stay high.

Not known:

- The right pin for DMAL on Fat Agnus. HRM appendix J and TRM table 6-1 both print 18, the same as RST*. The A500 board schematic settles it.
- The pin list of Alice. No Commodore pin list for the 8374 was found. The A1200 or A4000 schematic settles it.
- How the 2 MB chips (8372B, 8375) use their pins for the second megabyte. The A3000 or A500 Plus schematic settles it.

## Registers

Agnus owns the registers below. Each is described on the page named. The [register list](../../reference/register-list.md) has every custom chip register in address order.

| Addresses | Registers | Page |
|-----------|-----------|------|
| $000 | BLTDDAT | [Blitter](blitter.md) |
| $002, $096 | DMACONR, DMACON | [Beam counters and memory access](beam-and-dma.md) |
| $004, $006, $02A, $02C | VPOSR, VHPOSR, VPOSW, VHPOSW | [Beam counters and memory access](beam-and-dma.md) |
| $020, $022 | DSKPTH, DSKPTL | [Beam counters and memory access](beam-and-dma.md) |
| $028 | REFPTR | [Beam counters and memory access](beam-and-dma.md) |
| $02E | COPCON | [Copper](copper.md) |
| $040-$074 | Blitter registers | [Blitter](blitter.md) |
| $080-$08C | COP1LC, COP2LC, COPJMP1, COPJMP2, COPINS | [Copper](copper.md) |
| $08E, $090, $1E4 | DIWSTRT, DIWSTOP, DIWHIGH (shared with Denise) | [Beam counters and memory access](beam-and-dma.md), [Denise](../denise/index.md) |
| $092, $094 | DDFSTRT, DDFSTOP | [Beam counters and memory access](beam-and-dma.md) |
| $0A0, $0A2 and the same in each sound channel | AUDxLCH, AUDxLCL | [Beam counters and memory access](beam-and-dma.md) |
| $0E0-$0FE | BPLxPTH, BPLxPTL | [Beam counters and memory access](beam-and-dma.md) |
| $100 | BPLCON0 (shared with Denise) | [Beam counters and memory access](beam-and-dma.md), [Denise](../denise/index.md) |
| $108, $10A | BPL1MOD, BPL2MOD | [Beam counters and memory access](beam-and-dma.md) |
| $120-$13E | SPRxPTH, SPRxPTL | [Beam counters and memory access](beam-and-dma.md) |
| $140-$17A | SPRxPOS, SPRxCTL (shared with Denise) | [Sprites](../denise/sprites.md) |
| $1C0-$1E2 | Programmable beam registers (enhanced and later) | [Beam counters and memory access](beam-and-dma.md) |
| $1FC | FMODE (Alice, shared with Lisa) | [Beam counters and memory access](beam-and-dma.md) |

The TRM says the 8370 holds 97 registers.

## Reset

What the manuals say about the state after reset:

- COPCON is cleared, so the copper cannot write the blitter registers ([HRM appendix A, COPCON](https://amigadev.grimore.org/Hardware_Manual_guide/node0029.html)).
- Light pen enable, interlace and outside sync (BPLCON0 bits 3, 2, 1) are cleared at power-up ([HRM appendix A, BPLCON0](https://amigadev.grimore.org/Hardware_Manual_guide/node0022.html)).
- The copper has no known start address. A program must load a location register and hit its strobe before it switches copper fetching on ([HRM appendix A, COPINS](https://amigadev.grimore.org/Hardware_Manual_guide/node002a.html)).
- In the advanced set a reset pin clears every bit of BPLCON3, BPLCON4, CLXCON2, DIWHIGH and FMODE (AA spec, "Compatibility").

!!! info "Not in the Commodore documents"
    A reset clears DMACON to 0, so all fetching by the chips is off. It also clears COPCON and BPLCON0 to 0. In the advanced set BPLCON3 is $0C00 and BPLCON4 is $0011 after reset, which makes the set behave as the enhanced set.
    Source: [WinUAE, custom.cpp lines 7020 to 7029](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7020-L7029).

Not known: the values of the beam counters, the pointers and the blitter registers after reset. The manuals do not give them. Reading them on a real machine right after power-on settles it.

## Sources

- Amiga Hardware Reference Manual, third edition, as web pages:
    - [Chapter 1, The MC68000 and the Amiga Custom Chips](https://amigadev.grimore.org/Hardware_Manual_guide/node0004.html)
    - [Chapter 1, Amiga Memory System](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html): chip numbers 8361, 8370/8371, 8372A and the chip memory each reaches
    - [Appendix A, register summary](https://amigadev.grimore.org/Hardware_Manual_guide/node0011.html): the single register pages linked in the text
    - [Appendix B, register summary in address order](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html): which chip owns each register
    - [Appendix C, Enhanced Chip Set](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html), with [Determining Chip Revisions](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html) (identity values) and [ECS Registers](https://amigadev.grimore.org/Hardware_Manual_guide/node00ad.html)
    - [Appendix J, Custom Chip Pin Allocation List](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html): both pin tables
- [Commodore Amiga A500/A2000 Technical Reference Manual](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual), section 6 "Fat Agnus Chip": the 25 channels, pin meanings, clock dividers, how the memory address is made, the pipeline note.
- [Specification for the Advanced Amiga (AA) chip set, retyped text](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc): Alice 8374, identity values for the later chips, 20-bit pointers, removed clock pins, reset pin. A retyped copy, not a scan; page 19 is missing in it.
- [Big Book of Amiga Hardware, Agnus](https://bigbookofamigahardware.com/bboah/product.aspx?id=1478) (BBoAH): part numbers, machines, the notes on the 8375.
- [Retro Isle, Amiga Custom Chips](https://www.retroisle.com/commodore/amiga/Technical/Firmware/customchips.php) (Retroisle): part numbers, Alice part number.
- Amiga Hardware Database machine pages, board revision lists: [A500](https://amiga.resource.cx/mod/a500.html), [A1000](https://amiga.resource.cx/mod/a1000.html), [A2000](https://amiga.resource.cx/mod/a2000.html), [A3000](https://amiga.resource.cx/mod/a3000.html), [A600](https://amiga.resource.cx/mod/a600.html), [A1200](https://amiga.resource.cx/mod/a1200.html), [A4000](https://amiga.resource.cx/mod/a4000.html), [CDTV](https://amiga.resource.cx/mod/cdtv.html), [CD32](https://amiga.resource.cx/mod/cd32.html).
