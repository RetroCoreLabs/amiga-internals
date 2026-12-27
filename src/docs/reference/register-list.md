# Register list

All custom chip registers, in address order. The registers sit at the even addresses from `$DFF000` to `$DFF1FE`: 256 places, of which 237 have a name in at least one of the three chip sets.

This page is the list only. The bits of each register are on the chip pages named above each table.

## How to read the tables

**Address.** The full address as the processor sees it. The chips themselves see only address lines 1 to 8 (the register address lines RGA1 to RGA8), so the number that matters inside the chips is the low 9 bits.

**Access.**

| Mark | Meaning |
|---|---|
| R | Read only. |
| W | Write only. |
| S | Strobe. The address has no bits to store; using the address is what causes the effect. |
| ER | Early read. A word that goes from the disk or the blitter into memory. Agnus starts the transfer on its own timing; the address is a dummy and is not meant for the processor. |

**Chip.** A is Agnus (Alice in the AGA set), D is Denise (Lisa in the AGA set), P is Paula. A register with two letters is taken in by both chips at the same time; each keeps the bits it needs.

**Chip set.**

| Entry | Meaning |
|---|---|
| OCS | Present in the original set and unchanged later. |
| OCS, changed in ECS | Present in the original set; the enhanced set adds bits or changes what it does. |
| OCS, changed in AGA | The same, for the advanced graphics set. |
| ECS new | First present in the enhanced set. |
| ECS, named only in the AA specification | The AA specification marks it as new with the ECS chips. The Hardware Reference Manual leaves the address empty or calls it reserved. |
| AGA new | First present in the advanced graphics set. |

What changed is on [ECS](../chipsets/ecs.md) and [AGA](../chipsets/aga.md).

## Which addresses the copper may write

The copper can write a register only if its address is in the allowed range. The range depends on the CDANG bit (bit 1 of COPCON, `$DFF02E`) and on the chip set.

| Address range | OCS, CDANG = 0 | OCS, CDANG = 1 | ECS and AGA, CDANG = 0 | ECS and AGA, CDANG = 1 |
|---|---|---|---|---|
| `$DFF000` to `$DFF03E` | No | No | No | Yes |
| `$DFF040` to `$DFF07E` | No | Yes | No | Yes |
| `$DFF080` to `$DFF1FE` | Yes | Yes | Yes | Yes |

Source for the OCS columns: the `*` and `~` marks in the Hardware Reference Manual, appendix B. Source for the ECS columns: the AA specification, entry COPCON ("access to all RGA registers if true", otherwise only above `$07E`).

The Hardware Reference Manual, appendix C, section "Interpretational Differences", words the ECS case differently: it says that with CDANG clear the ECS copper reaches "$DFF03E through $DFF07E", and that on OCS this is the range reached with CDANG set. That sentence does not fit the manual's own appendix B, where `$040` to `$07E` need CDANG on OCS.

!!! info "Not in the Commodore documents"
    The table above is what the chips do. With CDANG = 0 the copper is refused every address below `$080`, on all three chip sets. With CDANG = 1 an OCS Agnus refuses every address below `$040`; an ECS Agnus or Alice refuses nothing. What the copper does when it is refused is on the [Copper](../chips/agnus/copper.md) page.
    Source: [WinUAE, custom.cpp lines 2953 to 2956](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2953-L2956).

## Note on pointer width

A pointer is two registers: the high word (name ending in H) and the low word (ending in L). The low word holds address bits 15 to 1; bit 0 is not used, so a pointer is always even.

- OCS: the high word holds 3 bits (address bits 18 to 16). That reaches 512 KB.
- ECS: the Hardware Reference Manual, appendix C, lists DSKPTH, BLTxPTH, COP1LCH, COP2LCH and AUDxLCH as widened to 5 bits (address bits 20 to 16). That reaches 2 MB.
- The same appendix does not list BPLxPTH and SPRxPTH as widened, and appendix B still says "high 3 bits" for them. The AA specification says "high 5 bits" for every pointer.

!!! info "Not in the Commodore documents"
    The bitplane and sprite pointers are as wide as all the other pointers on every Agnus. An ECS Agnus with more than 512 KB of chip memory fetches bitplane and sprite data from anywhere in that memory. The "high 3 bits" wording in appendix B is left over from the OCS list.
    Source: [WinUAE, custom.cpp lines 3665 to 3672](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3665-L3672), [WinUAE, custom.cpp lines 4152 to 4161](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4152-L4161).

How many of the 5 bits a given Agnus really uses (an 8372A reaches 1 MB, not 2 MB) is on the [Agnus](../chips/agnus/index.md) page.

## $DFF000 to $DFF01E: Read registers

Described on: Beam position: [Agnus beam counters and DMA](../chips/agnus/beam-and-dma.md). Mouse, joystick and collisions: [Denise](../chips/denise/index.md). Pots and interrupts: [Paula](../chips/paula/index.md).

| Address | Name | Access | Chip | Chip set | Meaning |
|---|---|---|---|---|---|
| $DFF000 | BLTDDAT | ER | A | OCS | Blitter result word on its way to memory. A dummy address used only by the blitter itself. |
| $DFF002 | DMACONR | R | A, P | OCS | Reads the DMA enable bits and the two blitter status bits. |
| $DFF004 | VPOSR | R | A | OCS, changed in ECS and AGA | Long-picture bit, Agnus identity bits and the top bits of the line counter. ECS adds the long-line bit and two more line bits; the identity value differs per chip. |
| $DFF006 | VHPOSR | R | A | OCS | Low 8 bits of the line counter and the position along the line, or the light pen position. |
| $DFF008 | DSKDATR | ER | P | OCS | Disk word on its way to memory. A dummy address used only by disk DMA. |
| $DFF00A | JOY0DAT | R | D | OCS | Mouse counters or joystick lines of control port 0 (vertical, horizontal). |
| $DFF00C | JOY1DAT | R | D | OCS | Mouse counters or joystick lines of control port 1 (vertical, horizontal). |
| $DFF00E | CLXDAT | R | D | OCS | Collision bits. Reading clears them. |
| $DFF010 | ADKCONR | R | P | OCS | Reads the sound, disk and serial control bits. |
| $DFF012 | POT0DAT | R | P | OCS, changed in ECS | Pot counter pair of port 0 (vertical, horizontal). With an ECS line rate that is not standard the values change. |
| $DFF014 | POT1DAT | R | P | OCS, changed in ECS | Pot counter pair of port 1 (vertical, horizontal). With an ECS line rate that is not standard the values change. |
| $DFF016 | POTGOR | R | P | OCS | Reads the four pot pins. Older lists and the AA specification call it POTINP. |
| $DFF018 | SERDATR | R | P | OCS | Serial port received data and status bits. |
| $DFF01A | DSKBYTR | R | P | OCS | One disk byte and disk status bits. |
| $DFF01C | INTENAR | R | P | OCS | Reads the interrupt enable bits. |
| $DFF01E | INTREQR | R | P | OCS | Reads the interrupt request bits. |

## $DFF020 to $DFF03E: Disk, beam write, serial, pots, strobes

Described on: Pointers, beam counters and strobes: [Agnus beam counters and DMA](../chips/agnus/beam-and-dma.md). COPCON: [Copper](../chips/agnus/copper.md). POTGO: [Paula](../chips/paula/index.md).

| Address | Name | Access | Chip | Chip set | Meaning |
|---|---|---|---|---|---|
| $DFF020 | DSKPTH | W | A | OCS, changed in ECS | Disk pointer, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF022 | DSKPTL | W | A | OCS | Disk pointer, low 15 bits. |
| $DFF024 | DSKLEN | W | P | OCS | Disk transfer length in words, with the enable and write bits. |
| $DFF026 | DSKDAT | W | P | OCS | Disk word on its way from memory. Used only by disk DMA. |
| $DFF028 | REFPTR | W | A | OCS | Memory refresh address counter. Writable for chip testing only. |
| $DFF02A | VPOSW | W | A | OCS | Writes the long-picture bit and the top bits of the line counter. |
| $DFF02C | VHPOSW | W | A | OCS | Writes the low 8 bits of the line counter and the position along the line. The AA specification lists Lisa as a second owner. |
| $DFF02E | COPCON | W | A | OCS, changed in ECS | Copper control: one bit, CDANG (bit 1). ECS widens what the bit allows. |
| $DFF030 | SERDAT | W | P | OCS | Serial port data to send, with the stop bit. |
| $DFF032 | SERPER | W | P | OCS | Serial port bit time and the 9-bit receive switch. |
| $DFF034 | POTGO | W | P | OCS | Pot pin output enables and data, and the start bit for the pot counters. |
| $DFF036 | JOYTEST | W | D | OCS | Writes the upper 6 bits of all four mouse counters at once. |
| $DFF038 | STREQU | S | D | OCS | Strobe: line start inside vertical blank with equalising pulses. Sent by Agnus in a refresh slot. |
| $DFF03A | STRVBL | S | D | OCS | Strobe: line start inside vertical blank. Sent by Agnus in a refresh slot. |
| $DFF03C | STRHOR | S | D, P | OCS | Strobe: line start outside vertical blank. Sent by Agnus in a refresh slot. |
| $DFF03E | STRLONG | S | D | OCS, changed in ECS | Strobe that marks a long line (228 colour clocks). On ECS the BEAMCON0 bit LOLDIS can switch it off. |

## $DFF040 to $DFF07E: Blitter, and three single registers

Described on: [Blitter](../chips/agnus/blitter.md). DENISEID: [Denise](../chips/denise/index.md) and [Identifying the chip set](../chipsets/identifying.md).

| Address | Name | Access | Chip | Chip set | Meaning |
|---|---|---|---|---|---|
| $DFF040 | BLTCON0 | W | A | OCS | Blitter control 0: shift for source A, channel enables, logic function. |
| $DFF042 | BLTCON1 | W | A | OCS, changed in ECS | Blitter control 1: shift for source B, fill, descending and line mode bits. ECS adds DOFF (bit 7). |
| $DFF044 | BLTAFWM | W | A | OCS | Mask for the first word of each line of source A. |
| $DFF046 | BLTALWM | W | A | OCS | Mask for the last word of each line of source A. |
| $DFF048 | BLTCPTH | W | A | OCS, changed in ECS | Blitter pointer to source C, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF04A | BLTCPTL | W | A | OCS | Blitter pointer to source C, low 15 bits. |
| $DFF04C | BLTBPTH | W | A | OCS, changed in ECS | Blitter pointer to source B, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF04E | BLTBPTL | W | A | OCS | Blitter pointer to source B, low 15 bits. |
| $DFF050 | BLTAPTH | W | A | OCS, changed in ECS | Blitter pointer to source A, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF052 | BLTAPTL | W | A | OCS | Blitter pointer to source A, low 15 bits. |
| $DFF054 | BLTDPTH | W | A | OCS, changed in ECS | Blitter pointer to destination D, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF056 | BLTDPTL | W | A | OCS | Blitter pointer to destination D, low 15 bits. |
| $DFF058 | BLTSIZE | W | A | OCS | Blitter width (6 bits, in words) and height (10 bits, in lines). Writing it starts the blitter. |
| $DFF05A | BLTCON0L | W | A | ECS new | Writes only the low 8 bits of BLTCON0 (the logic function). |
| $DFF05C | BLTSIZV | W | A | ECS new | Blitter height, 15 bits. |
| $DFF05E | BLTSIZH | W | A | ECS new | Blitter width, 11 bits. Writing it starts the blitter. |
| $DFF060 | BLTCMOD | W | A | OCS | Number added to the pointer of source C at the end of each blitter line. |
| $DFF062 | BLTBMOD | W | A | OCS | Number added to the pointer of source B at the end of each blitter line. |
| $DFF064 | BLTAMOD | W | A | OCS | Number added to the pointer of source A at the end of each blitter line. |
| $DFF066 | BLTDMOD | W | A | OCS | Number added to the pointer of destination D at the end of each blitter line. |
| $DFF068 to $DFF06E | (none) | - | - | - | No register in any of the three lists. |
| $DFF070 | BLTCDAT | W | A | OCS | Blitter source C data word. Loaded by DMA, or by the processor for a fixed value. |
| $DFF072 | BLTBDAT | W | A | OCS | Blitter source B data word. Loaded by DMA, or by the processor for a fixed value. |
| $DFF074 | BLTADAT | W | A | OCS | Blitter source A data word. Loaded by DMA, or by the processor for a fixed value. |
| $DFF076 | (none) | - | - | - | No register in any of the three lists. |
| $DFF078 | SPRHDAT | W | A | ECS new | Marks the memory access of the ultra-high-resolution sprite pointer for logic outside the chips. |
| $DFF07A | BPLHDAT | W | A | ECS, named only in the AA specification | Marks the memory access of the ultra-high-resolution bitplane pointer for logic outside the chips. Empty in the Hardware Reference Manual list. |
| $DFF07C | DENISEID | R | D | ECS, changed in AGA | Identity of the picture chip. No such register in the OCS Denise. Called LISAID on AGA. |
| $DFF07E | DSKSYNC | W | P | OCS | The word that disk reading lines up on. |

## $DFF080 to $DFF09E: Copper, display window, fetch, control

Described on: [Copper](../chips/agnus/copper.md), [Agnus beam counters and DMA](../chips/agnus/beam-and-dma.md), [Denise](../chips/denise/index.md), [Paula](../chips/paula/index.md).

| Address | Name | Access | Chip | Chip set | Meaning |
|---|---|---|---|---|---|
| $DFF080 | COP1LCH | W | A | OCS, changed in ECS | Copper first start address, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF082 | COP1LCL | W | A | OCS | Copper first start address, low 15 bits. |
| $DFF084 | COP2LCH | W | A | OCS, changed in ECS | Copper second start address, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF086 | COP2LCL | W | A | OCS | Copper second start address, low 15 bits. |
| $DFF088 | COPJMP1 | S | A | OCS | Strobe: the copper starts again at the first start address. |
| $DFF08A | COPJMP2 | S | A | OCS | Strobe: the copper starts again at the second start address. |
| $DFF08C | COPINS | W | A | OCS | Dummy address the copper uses when it loads an instruction word for itself. |
| $DFF08E | DIWSTRT | W | A | OCS | Display window start: upper left corner (line, horizontal position). The AA specification lists Agnus and Denise as owners. |
| $DFF090 | DIWSTOP | W | A | OCS | Display window stop: lower right corner (line, horizontal position). The AA specification lists Agnus and Denise as owners. |
| $DFF092 | DDFSTRT | W | A | OCS | Horizontal position where bitplane fetching starts. |
| $DFF094 | DDFSTOP | W | A | OCS | Horizontal position where bitplane fetching stops. |
| $DFF096 | DMACON | W | A, D, P | OCS | DMA enable bits, set or cleared by bit 15. |
| $DFF098 | CLXCON | W | D | OCS, changed in AGA | Collision control: which sprites and bitplanes take part. On AGA a write also clears CLXCON2. |
| $DFF09A | INTENA | W | P | OCS | Interrupt enable bits, set or cleared by bit 15. |
| $DFF09C | INTREQ | W | P | OCS | Interrupt request bits, set or cleared by bit 15. |
| $DFF09E | ADKCON | W | P | OCS | Sound, disk and serial control bits, set or cleared by bit 15. |

## $DFF0A0 to $DFF0DE: Sound

Described on: Pointers: [Agnus beam counters and DMA](../chips/agnus/beam-and-dma.md). The rest: [Sound](../components/sound.md) and [Paula](../chips/paula/index.md).

| Address | Name | Access | Chip | Chip set | Meaning |
|---|---|---|---|---|---|
| $DFF0A0 | AUD0LCH | W | A | OCS, changed in ECS | Sound channel 0 start address, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF0A2 | AUD0LCL | W | A | OCS | Sound channel 0 start address, low 15 bits. |
| $DFF0A4 | AUD0LEN | W | P | OCS | Sound channel 0 length in words. |
| $DFF0A6 | AUD0PER | W | P | OCS, changed in ECS | Sound channel 0 period. With an ECS line rate that is not standard the largest useful value changes. |
| $DFF0A8 | AUD0VOL | W | P | OCS | Sound channel 0 volume, 0 to 64. |
| $DFF0AA | AUD0DAT | W | P | OCS | Sound channel 0 data word (two samples). Loaded by DMA, or by the processor. |
| $DFF0AC to $DFF0AE | (none) | - | - | - | No register in any of the three lists. |
| $DFF0B0 | AUD1LCH | W | A | OCS, changed in ECS | Sound channel 1 start address, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF0B2 | AUD1LCL | W | A | OCS | Sound channel 1 start address, low 15 bits. |
| $DFF0B4 | AUD1LEN | W | P | OCS | Sound channel 1 length in words. |
| $DFF0B6 | AUD1PER | W | P | OCS, changed in ECS | Sound channel 1 period. With an ECS line rate that is not standard the largest useful value changes. |
| $DFF0B8 | AUD1VOL | W | P | OCS | Sound channel 1 volume, 0 to 64. |
| $DFF0BA | AUD1DAT | W | P | OCS | Sound channel 1 data word (two samples). Loaded by DMA, or by the processor. |
| $DFF0BC to $DFF0BE | (none) | - | - | - | No register in any of the three lists. |
| $DFF0C0 | AUD2LCH | W | A | OCS, changed in ECS | Sound channel 2 start address, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF0C2 | AUD2LCL | W | A | OCS | Sound channel 2 start address, low 15 bits. |
| $DFF0C4 | AUD2LEN | W | P | OCS | Sound channel 2 length in words. |
| $DFF0C6 | AUD2PER | W | P | OCS, changed in ECS | Sound channel 2 period. With an ECS line rate that is not standard the largest useful value changes. |
| $DFF0C8 | AUD2VOL | W | P | OCS | Sound channel 2 volume, 0 to 64. |
| $DFF0CA | AUD2DAT | W | P | OCS | Sound channel 2 data word (two samples). Loaded by DMA, or by the processor. |
| $DFF0CC to $DFF0CE | (none) | - | - | - | No register in any of the three lists. |
| $DFF0D0 | AUD3LCH | W | A | OCS, changed in ECS | Sound channel 3 start address, high bits: 3 bits on OCS, 5 bits from ECS on. |
| $DFF0D2 | AUD3LCL | W | A | OCS | Sound channel 3 start address, low 15 bits. |
| $DFF0D4 | AUD3LEN | W | P | OCS | Sound channel 3 length in words. |
| $DFF0D6 | AUD3PER | W | P | OCS, changed in ECS | Sound channel 3 period. With an ECS line rate that is not standard the largest useful value changes. |
| $DFF0D8 | AUD3VOL | W | P | OCS | Sound channel 3 volume, 0 to 64. |
| $DFF0DA | AUD3DAT | W | P | OCS | Sound channel 3 data word (two samples). Loaded by DMA, or by the processor. |
| $DFF0DC to $DFF0DE | (none) | - | - | - | No register in any of the three lists. |

## $DFF0E0 to $DFF11E: Bitplanes

Described on: Pointers and modulo: [Agnus beam counters and DMA](../chips/agnus/beam-and-dma.md). Control and data: [Denise](../chips/denise/index.md).

| Address | Name | Access | Chip | Chip set | Meaning |
|---|---|---|---|---|---|
| $DFF0E0 | BPL1PTH | W | A | OCS | Bitplane 1 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF0E2 | BPL1PTL | W | A | OCS | Bitplane 1 pointer, low 15 bits. |
| $DFF0E4 | BPL2PTH | W | A | OCS | Bitplane 2 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF0E6 | BPL2PTL | W | A | OCS | Bitplane 2 pointer, low 15 bits. |
| $DFF0E8 | BPL3PTH | W | A | OCS | Bitplane 3 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF0EA | BPL3PTL | W | A | OCS | Bitplane 3 pointer, low 15 bits. |
| $DFF0EC | BPL4PTH | W | A | OCS | Bitplane 4 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF0EE | BPL4PTL | W | A | OCS | Bitplane 4 pointer, low 15 bits. |
| $DFF0F0 | BPL5PTH | W | A | OCS | Bitplane 5 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF0F2 | BPL5PTL | W | A | OCS | Bitplane 5 pointer, low 15 bits. |
| $DFF0F4 | BPL6PTH | W | A | OCS | Bitplane 6 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF0F6 | BPL6PTL | W | A | OCS | Bitplane 6 pointer, low 15 bits. |
| $DFF0F8 | BPL7PTH | W | A | AGA new | Bitplane 7 pointer, high 5 bits. |
| $DFF0FA | BPL7PTL | W | A | AGA new | Bitplane 7 pointer, low 15 bits. |
| $DFF0FC | BPL8PTH | W | A | AGA new | Bitplane 8 pointer, high 5 bits. |
| $DFF0FE | BPL8PTL | W | A | AGA new | Bitplane 8 pointer, low 15 bits. |
| $DFF100 | BPLCON0 | W | A, D | OCS, changed in ECS and AGA | Bitplane control: resolution, number of planes, HAM, dual playfield, colour burst, genlock sound, light pen, interlace, outside sync. ECS adds SHRES and bit 0; AGA adds BPU3 and BYPASS. |
| $DFF102 | BPLCON1 | W | D | OCS, changed in AGA | Horizontal scroll (delay) of playfield 1 and playfield 2. 4 bits each; 8 bits each on AGA. |
| $DFF104 | BPLCON2 | W | D | OCS, changed in ECS and AGA | Priority between the playfields and the sprites. ECS adds genlock key bits and KILLEHB; AGA adds RDRAM and SOGEN. |
| $DFF106 | BPLCON3 | W | D | ECS new, changed in AGA | ECS: border blank and border not transparent. AGA adds colour bank, LOCT, playfield 2 colour offset, sprite resolution, sprites in the border. |
| $DFF108 | BPL1MOD | W | A | OCS, changed in AGA | Number added to the odd bitplane pointers at the end of each line. On AGA with scan doubling: used on the lines whose lowest line bit matches DIWSTRT. |
| $DFF10A | BPL2MOD | W | A | OCS, changed in AGA | Number added to the even bitplane pointers at the end of each line. On AGA with scan doubling: used on the other lines. |
| $DFF10C | BPLCON4 | W | D | AGA new | Mask that is XORed with the bitplane colour number, and the top 4 colour number bits for even and odd sprites. |
| $DFF10E | CLXCON2 | W | D | AGA new | Collision control for bitplanes 7 and 8. |
| $DFF110 | BPL1DAT | W | D | OCS | Bitplane 1 data word, shifted out to the picture. Loaded by DMA. Writing it starts the shift-out of all planes. |
| $DFF112 | BPL2DAT | W | D | OCS | Bitplane 2 data word, shifted out to the picture. Loaded by DMA. |
| $DFF114 | BPL3DAT | W | D | OCS | Bitplane 3 data word, shifted out to the picture. Loaded by DMA. |
| $DFF116 | BPL4DAT | W | D | OCS | Bitplane 4 data word, shifted out to the picture. Loaded by DMA. |
| $DFF118 | BPL5DAT | W | D | OCS | Bitplane 5 data word, shifted out to the picture. Loaded by DMA. |
| $DFF11A | BPL6DAT | W | D | OCS | Bitplane 6 data word, shifted out to the picture. Loaded by DMA. |
| $DFF11C | BPL7DAT | W | D | AGA new | Bitplane 7 data word, shifted out to the picture. Loaded by DMA. |
| $DFF11E | BPL8DAT | W | D | AGA new | Bitplane 8 data word, shifted out to the picture. Loaded by DMA. |

## $DFF120 to $DFF17E: Sprites

Described on: [Sprites](../chips/denise/sprites.md); pointers also on [Agnus beam counters and DMA](../chips/agnus/beam-and-dma.md).

| Address | Name | Access | Chip | Chip set | Meaning |
|---|---|---|---|---|---|
| $DFF120 | SPR0PTH | W | A | OCS | Sprite 0 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF122 | SPR0PTL | W | A | OCS | Sprite 0 pointer, low 15 bits. |
| $DFF124 | SPR1PTH | W | A | OCS | Sprite 1 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF126 | SPR1PTL | W | A | OCS | Sprite 1 pointer, low 15 bits. |
| $DFF128 | SPR2PTH | W | A | OCS | Sprite 2 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF12A | SPR2PTL | W | A | OCS | Sprite 2 pointer, low 15 bits. |
| $DFF12C | SPR3PTH | W | A | OCS | Sprite 3 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF12E | SPR3PTL | W | A | OCS | Sprite 3 pointer, low 15 bits. |
| $DFF130 | SPR4PTH | W | A | OCS | Sprite 4 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF132 | SPR4PTL | W | A | OCS | Sprite 4 pointer, low 15 bits. |
| $DFF134 | SPR5PTH | W | A | OCS | Sprite 5 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF136 | SPR5PTL | W | A | OCS | Sprite 5 pointer, low 15 bits. |
| $DFF138 | SPR6PTH | W | A | OCS | Sprite 6 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF13A | SPR6PTL | W | A | OCS | Sprite 6 pointer, low 15 bits. |
| $DFF13C | SPR7PTH | W | A | OCS | Sprite 7 pointer, high bits: 3 bits in the Hardware Reference Manual list, 5 bits in the AA specification list (see the note on pointer width). |
| $DFF13E | SPR7PTL | W | A | OCS | Sprite 7 pointer, low 15 bits. |
| $DFF140 | SPR0POS | W | A, D | OCS, changed in AGA | Sprite 0 start line (low 8 bits) and horizontal start. On AGA with sprite scan doubling the top horizontal bit becomes a per-sprite switch. |
| $DFF142 | SPR0CTL | W | A, D | OCS, changed in ECS and AGA | Sprite 0 stop line, attach bit and the extra position bits. ECS and AGA add finer horizontal bits; AGA adds two more line bits. |
| $DFF144 | SPR0DATA | W | D | OCS | Sprite 0 picture data A (low colour bit). Writing it arms the sprite. |
| $DFF146 | SPR0DATB | W | D | OCS | Sprite 0 picture data B (high colour bit). |
| $DFF148 | SPR1POS | W | A, D | OCS, changed in AGA | Sprite 1 start line (low 8 bits) and horizontal start. On AGA with sprite scan doubling the top horizontal bit becomes a per-sprite switch. |
| $DFF14A | SPR1CTL | W | A, D | OCS, changed in ECS and AGA | Sprite 1 stop line, attach bit and the extra position bits. ECS and AGA add finer horizontal bits; AGA adds two more line bits. |
| $DFF14C | SPR1DATA | W | D | OCS | Sprite 1 picture data A (low colour bit). Writing it arms the sprite. |
| $DFF14E | SPR1DATB | W | D | OCS | Sprite 1 picture data B (high colour bit). |
| $DFF150 | SPR2POS | W | A, D | OCS, changed in AGA | Sprite 2 start line (low 8 bits) and horizontal start. On AGA with sprite scan doubling the top horizontal bit becomes a per-sprite switch. |
| $DFF152 | SPR2CTL | W | A, D | OCS, changed in ECS and AGA | Sprite 2 stop line, attach bit and the extra position bits. ECS and AGA add finer horizontal bits; AGA adds two more line bits. |
| $DFF154 | SPR2DATA | W | D | OCS | Sprite 2 picture data A (low colour bit). Writing it arms the sprite. |
| $DFF156 | SPR2DATB | W | D | OCS | Sprite 2 picture data B (high colour bit). |
| $DFF158 | SPR3POS | W | A, D | OCS, changed in AGA | Sprite 3 start line (low 8 bits) and horizontal start. On AGA with sprite scan doubling the top horizontal bit becomes a per-sprite switch. |
| $DFF15A | SPR3CTL | W | A, D | OCS, changed in ECS and AGA | Sprite 3 stop line, attach bit and the extra position bits. ECS and AGA add finer horizontal bits; AGA adds two more line bits. |
| $DFF15C | SPR3DATA | W | D | OCS | Sprite 3 picture data A (low colour bit). Writing it arms the sprite. |
| $DFF15E | SPR3DATB | W | D | OCS | Sprite 3 picture data B (high colour bit). |
| $DFF160 | SPR4POS | W | A, D | OCS, changed in AGA | Sprite 4 start line (low 8 bits) and horizontal start. On AGA with sprite scan doubling the top horizontal bit becomes a per-sprite switch. |
| $DFF162 | SPR4CTL | W | A, D | OCS, changed in ECS and AGA | Sprite 4 stop line, attach bit and the extra position bits. ECS and AGA add finer horizontal bits; AGA adds two more line bits. |
| $DFF164 | SPR4DATA | W | D | OCS | Sprite 4 picture data A (low colour bit). Writing it arms the sprite. |
| $DFF166 | SPR4DATB | W | D | OCS | Sprite 4 picture data B (high colour bit). |
| $DFF168 | SPR5POS | W | A, D | OCS, changed in AGA | Sprite 5 start line (low 8 bits) and horizontal start. On AGA with sprite scan doubling the top horizontal bit becomes a per-sprite switch. |
| $DFF16A | SPR5CTL | W | A, D | OCS, changed in ECS and AGA | Sprite 5 stop line, attach bit and the extra position bits. ECS and AGA add finer horizontal bits; AGA adds two more line bits. |
| $DFF16C | SPR5DATA | W | D | OCS | Sprite 5 picture data A (low colour bit). Writing it arms the sprite. |
| $DFF16E | SPR5DATB | W | D | OCS | Sprite 5 picture data B (high colour bit). |
| $DFF170 | SPR6POS | W | A, D | OCS, changed in AGA | Sprite 6 start line (low 8 bits) and horizontal start. On AGA with sprite scan doubling the top horizontal bit becomes a per-sprite switch. |
| $DFF172 | SPR6CTL | W | A, D | OCS, changed in ECS and AGA | Sprite 6 stop line, attach bit and the extra position bits. ECS and AGA add finer horizontal bits; AGA adds two more line bits. |
| $DFF174 | SPR6DATA | W | D | OCS | Sprite 6 picture data A (low colour bit). Writing it arms the sprite. |
| $DFF176 | SPR6DATB | W | D | OCS | Sprite 6 picture data B (high colour bit). |
| $DFF178 | SPR7POS | W | A, D | OCS, changed in AGA | Sprite 7 start line (low 8 bits) and horizontal start. On AGA with sprite scan doubling the top horizontal bit becomes a per-sprite switch. |
| $DFF17A | SPR7CTL | W | A, D | OCS, changed in ECS and AGA | Sprite 7 stop line, attach bit and the extra position bits. ECS and AGA add finer horizontal bits; AGA adds two more line bits. |
| $DFF17C | SPR7DATA | W | D | OCS | Sprite 7 picture data A (low colour bit). Writing it arms the sprite. |
| $DFF17E | SPR7DATB | W | D | OCS | Sprite 7 picture data B (high colour bit). |

## $DFF180 to $DFF1BE: Colours

Described on: [Denise](../chips/denise/index.md).

| Address | Name | Access | Chip | Chip set | Meaning |
|---|---|---|---|---|---|
| $DFF180 | COLOR00 | W | D | OCS, changed in AGA | Colour register 0: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF182 | COLOR01 | W | D | OCS, changed in AGA | Colour register 1: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF184 | COLOR02 | W | D | OCS, changed in AGA | Colour register 2: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF186 | COLOR03 | W | D | OCS, changed in AGA | Colour register 3: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF188 | COLOR04 | W | D | OCS, changed in AGA | Colour register 4: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF18A | COLOR05 | W | D | OCS, changed in AGA | Colour register 5: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF18C | COLOR06 | W | D | OCS, changed in AGA | Colour register 6: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF18E | COLOR07 | W | D | OCS, changed in AGA | Colour register 7: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF190 | COLOR08 | W | D | OCS, changed in AGA | Colour register 8: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF192 | COLOR09 | W | D | OCS, changed in AGA | Colour register 9: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF194 | COLOR10 | W | D | OCS, changed in AGA | Colour register 10: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF196 | COLOR11 | W | D | OCS, changed in AGA | Colour register 11: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF198 | COLOR12 | W | D | OCS, changed in AGA | Colour register 12: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF19A | COLOR13 | W | D | OCS, changed in AGA | Colour register 13: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF19C | COLOR14 | W | D | OCS, changed in AGA | Colour register 14: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF19E | COLOR15 | W | D | OCS, changed in AGA | Colour register 15: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1A0 | COLOR16 | W | D | OCS, changed in AGA | Colour register 16: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1A2 | COLOR17 | W | D | OCS, changed in AGA | Colour register 17: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1A4 | COLOR18 | W | D | OCS, changed in AGA | Colour register 18: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1A6 | COLOR19 | W | D | OCS, changed in AGA | Colour register 19: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1A8 | COLOR20 | W | D | OCS, changed in AGA | Colour register 20: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1AA | COLOR21 | W | D | OCS, changed in AGA | Colour register 21: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1AC | COLOR22 | W | D | OCS, changed in AGA | Colour register 22: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1AE | COLOR23 | W | D | OCS, changed in AGA | Colour register 23: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1B0 | COLOR24 | W | D | OCS, changed in AGA | Colour register 24: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1B2 | COLOR25 | W | D | OCS, changed in AGA | Colour register 25: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1B4 | COLOR26 | W | D | OCS, changed in AGA | Colour register 26: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1B6 | COLOR27 | W | D | OCS, changed in AGA | Colour register 27: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1B8 | COLOR28 | W | D | OCS, changed in AGA | Colour register 28: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1BA | COLOR29 | W | D | OCS, changed in AGA | Colour register 29: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1BC | COLOR30 | W | D | OCS, changed in AGA | Colour register 30: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |
| $DFF1BE | COLOR31 | W | D | OCS, changed in AGA | Colour register 31: 4 bits each of red, green, blue. On AGA it reaches one of 256 colours of 24 bits through BPLCON3. |

## $DFF1C0 to $DFF1FE: Programmable beam, ultra-high-resolution, fetch mode

Described on: [Agnus beam counters and DMA](../chips/agnus/beam-and-dma.md), [ECS](../chipsets/ecs.md), [AGA](../chipsets/aga.md).

| Address | Name | Access | Chip | Chip set | Meaning |
|---|---|---|---|---|---|
| $DFF1C0 | HTOTAL | W | A | ECS new | Highest colour clock count of a line, used when BEAMCON0 bit VARBEAMEN is 1. |
| $DFF1C2 | HSSTOP | W | A | ECS new | Horizontal position where horizontal sync stops. |
| $DFF1C4 | HBSTRT | W | A | ECS new, changed in AGA | Horizontal position where horizontal blank starts. On AGA also read by Lisa, with three finer bits. |
| $DFF1C6 | HBSTOP | W | A | ECS new, changed in AGA | Horizontal position where horizontal blank stops. On AGA also read by Lisa, with three finer bits. |
| $DFF1C8 | VTOTAL | W | A | ECS new | Highest line number of a picture, used when VARBEAMEN is 1. |
| $DFF1CA | VSSTOP | W | A | ECS new | Line where vertical sync stops. |
| $DFF1CC | VBSTRT | W | A | ECS new | Line where vertical blank starts. |
| $DFF1CE | VBSTOP | W | A | ECS new | Line where vertical blank stops. |
| $DFF1D0 | SPRHSTRT | W | A | ECS, named only in the AA specification | Ultra-high-resolution sprite, first line. Marked reserved in the Hardware Reference Manual. |
| $DFF1D2 | SPRHSTOP | W | A | ECS, named only in the AA specification | Ultra-high-resolution sprite, last line, and the SPRHWRM bit. Marked reserved in the Hardware Reference Manual. |
| $DFF1D4 | BPLHSTRT | W | A | ECS, named only in the AA specification | Ultra-high-resolution bitplane, first line. Marked reserved in the Hardware Reference Manual. |
| $DFF1D6 | BPLHSTOP | W | A | ECS, named only in the AA specification | Ultra-high-resolution bitplane, last line, and the BPLHWRM bit. Marked reserved in the Hardware Reference Manual. |
| $DFF1D8 | HHPOSW | W | A | ECS, named only in the AA specification | Writes the second horizontal counter used in DUAL mode. Marked reserved in the Hardware Reference Manual. |
| $DFF1DA | HHPOSR | R | A | ECS, named only in the AA specification | Reads the second horizontal counter used in DUAL mode. Marked reserved in the Hardware Reference Manual. |
| $DFF1DC | BEAMCON0 | W | A | ECS new, changed in AGA | Beam counter control: PAL or NTSC, programmable sync, blank and line length. AGA drops bit 3. |
| $DFF1DE | HSSTRT | W | A | ECS new | Horizontal position where horizontal sync starts. |
| $DFF1E0 | VSSTRT | W | A | ECS new | Line where vertical sync starts. |
| $DFF1E2 | HCENTER | W | A | ECS new | Horizontal position of vertical sync on the long picture of an interlaced pair. |
| $DFF1E4 | DIWHIGH | W | A, D | ECS new, changed in AGA | Top bits of the display window start and stop. AGA adds finer horizontal bits. |
| $DFF1E6 | BPLHMOD | W | A | ECS, named only in the AA specification | Number added to the ultra-high-resolution bitplane pointer each line. Marked reserved in the Hardware Reference Manual. |
| $DFF1E8 | SPRHPTH | W | A | ECS, named only in the AA specification | Ultra-high-resolution sprite pointer, high 5 bits. Marked reserved in the Hardware Reference Manual. |
| $DFF1EA | SPRHPTL | W | A | ECS, named only in the AA specification | Ultra-high-resolution sprite pointer, low 15 bits. Marked reserved in the Hardware Reference Manual. |
| $DFF1EC | BPLHPTH | W | A | ECS, named only in the AA specification | Ultra-high-resolution bitplane pointer, high 5 bits. Marked reserved in the Hardware Reference Manual. |
| $DFF1EE | BPLHPTL | W | A | ECS, named only in the AA specification | Ultra-high-resolution bitplane pointer, low 15 bits. Marked reserved in the Hardware Reference Manual. |
| $DFF1F0 to $DFF1FA | (none) | - | - | - | No register in any of the three lists. |
| $DFF1FC | FMODE | W | A, D | AGA new | Fetch width for bitplanes and sprites (16, 32 or 64 bits) and the two scan doubling switches. |
| $DFF1FE | NO-OP | - | - | OCS | No register. Agnus puts this address on the register address lines when a slot carries no register access. |

## Things the lists leave open

- **Reading a write-only register, or an address with no register.** The Hardware Reference Manual says only, for DENISEID on an OCS Denise, that the read gives whatever was left on the data lines by the access before. The box below gives the rest.
- **Addresses `$DFF1F0` to `$DFF1FA`.** Reserved in the AA specification. Not known whether any chip reacts to them.
- **The ultra-high-resolution registers** (`$DFF078`, `$DFF07A`, `$DFF1D0` to `$DFF1DA`, `$DFF1E6` to `$DFF1EE`). They drive logic outside the chips that no Amiga model named in the sources carries. The AA specification describes them; the Hardware Reference Manual names only SPRHDAT.
- **CLXCON2 address.** The AA specification's address-order list puts CLXCON2 at `$10E` and BPLCON4 at `$10C`. Its alphabetical list gives `10C` for both, which cannot be right for two registers. The table follows the address-order list.

!!! info "Not in the Commodore documents"
    A read of a write-only register is not harmless. No chip puts data on the lines, and the chips still take the access as a write to that register.

    - OCS and ECS: the register is written with the word that was last on the chip data lines (from the last read or write of a custom register, chip memory or slow memory). The processor gets `$FFFF`, unless a chip used the memory in the slot just before; then it gets the word of that access.
    - AGA: the register is written with 0. The processor gets the word that was last on the chip data lines.
    - A byte read does the same; the whole 16-bit register is affected.
    - The strobes COPJMP1 and COPJMP2 act on a read as well as on a write.
    - On AGA the colour registers `$DFF180` to `$DFF1BE` can be read back when RDRAM (BPLCON2 bit 8) is 1; see [AGA](../chipsets/aga.md).

    The exact word the processor gets back in every slot of a line is not fully worked out. What would settle it: on a real machine of each chip set, read each write-only address in each slot of a line, with and without bitplane DMA in the slot before.

    Sources: [WinUAE custom.cpp, lines 7371-7411](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7371-L7411) and [FS-UAE custom.cpp, lines 7508-7548](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L7508-L7548).

Reading a write-only register, source by source:

- **The manual.** It gives the rule and not the result: every register is read-only or write-only, and a program must not read a write-only one ([chapter 1, "Hardware Programming Guidelines"](https://amigadev.grimore.org/Hardware_Manual_guide/node000d.html)). The one place where it says what comes back is DENISEID on an original Denise: the value left on the bus by the cycle before ([appendix C, "Determining Chip Revisions"](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html)). It does not say that anything is written.
- **WinUAE.** A read of a write-only address, of an address with no register, of DENISEID on an original Denise, of `$DFF1DA` on an original Agnus, or of a colour register on the original and enhanced sets, is carried out as a write to that address. Original and enhanced sets: the word written is the last word that was on the chip data lines; for a byte read by a 68000 it is the low byte of that word in both halves. Advanced set: the word written is 0. What the processor gets: the last word on the chip data lines if a chip fetch used the slot just before; if not, `$FFFF` on the original and enhanced sets and one half of the last 32-bit value on the advanced set. COPJMP1 and COPJMP2 are started by a read and are not written ([custom.cpp, lines 7342-7411](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7342-L7411)).
- **FS-UAE.** The same routine ([custom.cpp, lines 7479-7548](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L7479-L7548)).
- **What the search found.** No page that gives the value read on a real machine. The WHDLoad documents list a read of a write-only register among the accesses its checking mode stops a program for, but give no value ([WHDLoad, "Snoop"](https://discmaster.textfiles.com/file/1063/Amiga%20Format%20AFCD52%20(Issue%20136,%20May%202000).iso/-serious-/programming/other/whdload/docs/snoop.html)).
- **Value used here.** The programs' behaviour, as in the box above. It agrees with the manual's one statement (old bus contents come back) and adds the write. The `$FFFF` case and the values in between rest on the programs alone.

## Sources

- Amiga Hardware Reference Manual, appendix B, "Register Summary Address Order": names, addresses, access, owning chip, the ECS marks and the copper marks for `$DFF000` to `$DFF1E4`. [Page](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html).
- Amiga Hardware Reference Manual, appendix C, "ECS Registers": which registers are new and which are changed in ECS. [Page](https://amigadev.grimore.org/Hardware_Manual_guide/node00ad.html). Section "Other ECS Modifications" for the pointer widths: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00ab.html). Section "Interpretational Differences" for COPCON, POTxDAT and AUDxPER: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00ac.html). Section "Determining Chip Revisions" for DENISEID on an OCS Denise: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html).
- Amiga Hardware Reference Manual, appendix A, entry "STREQU, STRHOR, STRLONG, STRVBL": the strobes are sent in the refresh slots. [Page](https://amigadev.grimore.org/Hardware_Manual_guide/node0042.html).
- "Specification for the Advanced Amiga (AA) Chip Set", a Commodore document as retyped and passed around in 1993, sections 3 and 4: every AGA register, the ultra-high-resolution registers, the marks for "new for the hires chip set" and "new for AA", POTINP as the older name, the owners of VHPOSW, DIWSTRT, DIWSTOP, HBSTRT and HBSTOP. [File](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc). The retyped text has typing errors (for example it prints BPLCON0 at `$040`, where BLTCON0 is meant); where it disagrees with the Hardware Reference Manual on a name, the manual's name is used.
- Reading a write-only register: reference code [WinUAE custom.cpp, lines 7342-7411](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7342-L7411) and [FS-UAE custom.cpp, lines 7479-7548](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L7479-L7548).
- The one-line meanings are short forms of the "function" column of those two lists and of the entries in the AA specification, section 4.
