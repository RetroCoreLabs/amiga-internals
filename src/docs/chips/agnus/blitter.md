# Blitter

The blitter is the part of [Agnus](index.md) that copies and combines blocks of memory words and draws lines. It works on its own while the processor goes on running. It reads up to three sources (A, B and C), combines them bit by bit with a logic function chosen from 256, and writes the result to one destination (D). It can shift two of the sources, mask the edges of one, fill outlined shapes, and draw lines with a pattern.

It reaches chip RAM only. Every fetch and store is one 16-bit word.

Source for this paragraph: Amiga Hardware Reference Manual, chapter 6, "What is the Blitter?" and "Memory Layout" ([node0119](https://amigadev.grimore.org/Hardware_Manual_guide/node0119.html), [node011A](https://amigadev.grimore.org/Hardware_Manual_guide/node011a.html)).

In the text below "HRM" means the Amiga Hardware Reference Manual, third edition, as web pages. "AA spec" means the Commodore specification for the Advanced Amiga chip set as retyped in 1993 (see Sources). Each section names the pages that back it.

## Registers

All addresses are offsets from `$DFF000`. All blitter registers are write only. All sit in Agnus.

| Address | Name | Chip set | Meaning |
|---|---|---|---|
| `$000` | BLTDDAT | all | Destination data. No real address: the word made by the blitter waits here until it is stored in RAM. The processor cannot read it. |
| `$040` | BLTCON0 | all | Control register 0: shift of A, which channels are on, logic function |
| `$042` | BLTCON1 | all, one bit added in ECS | Control register 1: shift of B, fill, descending, line mode |
| `$044` | BLTAFWM | all | Mask for the first word of each row of A |
| `$046` | BLTALWM | all | Mask for the last word of each row of A |
| `$048` | BLTCPTH | all, wider in ECS | Pointer to source C, high bits |
| `$04A` | BLTCPTL | all | Pointer to source C, low 15 bits (bits 15-1; bit 0 is ignored) |
| `$04C` | BLTBPTH | all, wider in ECS | Pointer to source B, high bits |
| `$04E` | BLTBPTL | all | Pointer to source B, low bits |
| `$050` | BLTAPTH | all, wider in ECS | Pointer to source A, high bits |
| `$052` | BLTAPTL | all | Pointer to source A, low bits |
| `$054` | BLTDPTH | all, wider in ECS | Pointer to destination D, high bits |
| `$056` | BLTDPTL | all | Pointer to destination D, low bits |
| `$058` | BLTSIZE | all | Width and height. Writing it starts the blitter. |
| `$05A` | BLTCON0L | ECS and AGA | Writes only the low 8 bits of BLTCON0 (the logic function) |
| `$05C` | BLTSIZV | ECS and AGA | Height, 15 bits |
| `$05E` | BLTSIZH | ECS and AGA | Width, 11 bits. Writing it starts the blitter. |
| `$060` | BLTCMOD | all | Modulo for source C |
| `$062` | BLTBMOD | all | Modulo for source B |
| `$064` | BLTAMOD | all | Modulo for source A |
| `$066` | BLTDMOD | all | Modulo for destination D |
| `$070` | BLTCDAT | all | Source C data register |
| `$072` | BLTBDAT | all | Source B data register |
| `$074` | BLTADAT | all | Source A data register |

Status and control bits that live in other registers:

| Register | Bit | Name | Meaning |
|---|---|---|---|
| DMACON `$096` (write), DMACONR `$002` (read) | 14 | BBUSY | Blitter busy. Read only. |
| same | 13 | BZERO | Blitter zero flag. Read only. |
| same | 10 | BLTPRI | "Blitter nasty": the blitter never gives a memory cycle to the processor |
| same | 9 | DMAEN | Master enable for all DMA |
| same | 6 | BLTEN | Blitter DMA enable |
| INTREQ `$09C`, INTENA `$09A` | 6 | BLIT | Blitter finished, interrupt level 3 |
| COPCON `$02E` | 1 | CDANG | Lets the copper write the blitter registers |

The copper cannot write the registers `$040` to `$07E` unless CDANG in COPCON is set. See [Copper](copper.md). DMACON is described in [Beam counters and DMA](beam-and-dma.md), the interrupt registers in [Paula](../paula/index.md).

Sources: HRM appendix B, register summary in address order ([node0060](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html)); appendix A entries for [BLTAFWM, BLTALWM](https://amigadev.grimore.org/Hardware_Manual_guide/node0019.html), [BLTCON0, BLTCON1](https://amigadev.grimore.org/Hardware_Manual_guide/node001a.html), [BLTCON0L](https://amigadev.grimore.org/Hardware_Manual_guide/node001b.html), [BLTDDAT](https://amigadev.grimore.org/Hardware_Manual_guide/node001c.html), [BLTSIZE, BLTSIZV, BLTSIZH](https://amigadev.grimore.org/Hardware_Manual_guide/node001d.html), [BLTxDAT](https://amigadev.grimore.org/Hardware_Manual_guide/node001e.html), [BLTxMOD](https://amigadev.grimore.org/Hardware_Manual_guide/node001f.html), [BLTxPTH, BLTxPTL](https://amigadev.grimore.org/Hardware_Manual_guide/node0020.html), [COPCON](https://amigadev.grimore.org/Hardware_Manual_guide/node0029.html), [DMACON](https://amigadev.grimore.org/Hardware_Manual_guide/node002f.html), [INTENA](https://amigadev.grimore.org/Hardware_Manual_guide/node0036.html). The "chip set" column for the ECS registers is from HRM appendix C, "ECS Registers" ([node00AD](https://amigadev.grimore.org/Hardware_Manual_guide/node00ad.html)). The AA spec lists the same blitter registers at the same addresses with no change against ECS.

### BLTCON0, `$DFF040`

| Bits | Name | Area mode | Line mode |
|---|---|---|---|
| 15-12 | ASH3-0 | Shift of source A, 0 to 15 bits | START3-0: bit position of the first dot inside its word, 0 to 15 |
| 11 | USEA | 1 = fetch source A from memory | must be 1 |
| 10 | USEB | 1 = fetch source B from memory | must be 0 |
| 9 | USEC | 1 = fetch source C from memory | must be 1 |
| 8 | USED | 1 = store the result to D | must be 1 |
| 7-0 | LF7-0 | Logic function, see below | Logic function |

### BLTCON1, `$DFF042`

Bit 0 picks the mode: 0 = area mode, 1 = line mode.

| Bit | Area mode | Line mode |
|---|---|---|
| 15-12 | BSH3-0: shift of source B, 0 to 15 bits | TEXTURE3-0: the bit of BLTBDAT at which the line pattern starts |
| 11-8 | not used, write 0 | write 0 |
| 7 | DOFF (ECS and AGA only): 1 = the D cycle runs but nothing is put on the data bus. On OCS: not used, write 0. | same |
| 6 | not used, write 0 | SIGN: sign flag |
| 5 | not used, write 0 | HRM: reserved, write 0. AA spec: OVF, "line/draw r/l word overflow flag". |
| 4 | EFE: exclusive fill enable | SUD: sometimes up or down |
| 3 | IFE: inclusive fill enable | SUL: sometimes up or left |
| 2 | FCI: fill carry input | AUL: always up or left |
| 1 | DESC: descending mode | SING: one dot per horizontal row |
| 0 | LINE = 0 | LINE = 1 |

Sources: HRM appendix A, [BLTCON0, BLTCON1](https://amigadev.grimore.org/Hardware_Manual_guide/node001a.html). DOFF: HRM appendix C, "Other ECS Modifications" ([node00AB](https://amigadev.grimore.org/Hardware_Manual_guide/node00ab.html)) and the AA spec, which says the D cycle takes place as usual with the data bus left undriven, on the "hires chips only" (that is ECS and later). The name OVF for bit 5 is only in the AA spec; HRM chapter 6 "Line Mode" speaks of an "OVFLAG" that must be cleared without giving its bit number.

The HRM chapter text on fill mode ([node0122](https://amigadev.grimore.org/Hardware_Manual_guide/node0122.html)) says FCI is "bit 3". That is a slip in the chapter: the same sentence block gives bit 3 to the inclusive fill bit, and the register table in appendix A puts FCI at bit 2.

### BLTSIZE, `$DFF058`

| Bits | Meaning |
|---|---|
| 15-6 | Height in rows, 1 to 1023. 0 means 1024. |
| 5-0 | Width in words, 1 to 63. 0 means 64. |

Writing BLTSIZE starts the blit, so it is written last. The width is the only blitter value counted in words; pointers and modulos are in bytes.

Source: HRM chapter 6, "DMA Channels" ([node011B](https://amigadev.grimore.org/Hardware_Manual_guide/node011b.html)); appendix A, [BLTSIZE](https://amigadev.grimore.org/Hardware_Manual_guide/node001d.html).

### BLTSIZV `$DFF05C` and BLTSIZH `$DFF05E` (ECS and AGA)

| Register | Bits | Meaning |
|---|---|---|
| BLTSIZV | 15 | not used, write 0 |
| BLTSIZV | 14-0 | Height in rows |
| BLTSIZH | 15-11 | not used, write 0 |
| BLTSIZH | 10-0 | Width in words |

BLTSIZV is written first. Writing BLTSIZH starts the blit. The largest blit is 32768 rows by 32768 dots (2048 words). BLTSIZE still works as before. The AA spec adds that BLTSIZV need not be written again for the next blit when the height is the same.

Sources: HRM appendix C, "Big Blits" ([node00AA](https://amigadev.grimore.org/Hardware_Manual_guide/node00aa.html)); AA spec, entries BLTSIZH and BLTSIZV.

!!! info "Not in the Commodore documents"
    A value of 0 in bits 14-0 of BLTSIZV means 32768 rows. A value of 0 in bits 10-0 of BLTSIZH means 2048 words. An OCS Agnus ignores writes to BLTSIZV, BLTSIZH and BLTCON0L. A write to BLTSIZE on any Agnus loads both counters (height from bits 15-6, width from bits 5-0), so the height left by an earlier BLTSIZV is replaced.

    Source: [WinUAE, custom.cpp lines 4042 to 4075](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4042-L4075), [WinUAE, custom.cpp lines 4077 to 4095](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4077-L4095), [WinUAE, custom.cpp lines 3943 to 3950](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3943-L3950).

### BLTCON0L, `$DFF05A` (ECS and AGA)

A write here changes bits 7-0 of BLTCON0 (the logic function) and leaves bits 15-8 as they were.

Source: HRM appendix C, "Other ECS Modifications" ([node00AB](https://amigadev.grimore.org/Hardware_Manual_guide/node00ab.html)).

### Pointers BLTxPTH and BLTxPTL

Each channel has a pointer made of two words, the high word at the lower address, so the processor can write both with one 32-bit write. The value is an address in bytes. Bit 0 is ignored because the blitter works in words.

| Chip set | Bits kept in BLTxPTH | Address bits in all | Reach |
|---|---|---|---|
| OCS | 3 (bits 2-0) | 18 word-address bits (bits 18-1 of the byte address) | 512 KB |
| ECS and AGA | 5 (bits 4-0) | 20 word-address bits (bits 20-1 of the byte address) | 2 MB |

The bits above these are ignored. HRM states that with 512 KB of chip RAM the top 13 bits of the 32-bit value are ignored, which gives the same count. How many bits each Agnus version keeps is on the [Agnus](index.md) page.

After each word fetched or stored on an enabled channel, that channel's pointer goes up by 2 (down by 2 in descending mode). After a blit the pointers hold the last address used plus the last step and the last modulo. They must be written again before the next blit.

Sources: HRM chapter 6, "DMA Channels" ([node011B](https://amigadev.grimore.org/Hardware_Manual_guide/node011b.html)); appendix A, [BLTxPTH, BLTxPTL](https://amigadev.grimore.org/Hardware_Manual_guide/node0020.html); appendix C ([node00AB](https://amigadev.grimore.org/Hardware_Manual_guide/node00ab.html)); AA spec, register list notes ("20 bit pointer", "old chips - 18 bits", low word on data lines 15-1, high word on data lines 4-0).

### Modulos BLTxMOD

Each channel has a 16-bit signed modulo in bytes. Bit 0 is ignored. At the end of each row (a row is the width given in BLTSIZE or BLTSIZH) the modulo is sign-extended to the width of the pointer and added to the pointer of that channel. In descending mode it is subtracted.

For a block inside a wider bitplane: width in words times 2, plus the modulo, equals the width of the whole bitplane in bytes.

A negative modulo is allowed. A modulo equal to minus the row width in bytes makes the channel read the same row again for every row.

Source: HRM chapter 6, "DMA Channels" ([node011B](https://amigadev.grimore.org/Hardware_Manual_guide/node011b.html)); appendix A, [BLTxMOD](https://amigadev.grimore.org/Hardware_Manual_guide/node001f.html); appendix B, note "MOD".

### Data registers BLTADAT, BLTBDAT, BLTCDAT

Each source has a data register. When the channel is on (its USE bit is 1) the blitter loads the register from memory for every word. When the channel is off, no memory cycle is made for it and the value that the processor wrote into the data register is used for every word of the blit. Everything else still happens to that value: masks and shift on A, shift on B, and the logic function.

A write to BLTADAT or BLTBDAT passes the value through the shifter at once, with the shift count that is in BLTCON0 or BLTCON1 at that moment. So the shift count must be written before the data register. HRM gives this case: with a B shift of 4 left from before, writing 1 to BLTBDAT and then changing the B shift to 2 gives a B value shifted by 4, not by 2.

Sources: HRM chapter 6, "DMA Channels" ([node011B](https://amigadev.grimore.org/Hardware_Manual_guide/node011b.html)) and "Shifts and Masks" ([node011F](https://amigadev.grimore.org/Hardware_Manual_guide/node011f.html)).

## Order of the work on one word

HRM gives the order: masking, shifting, logic function, fill, zero flag.

```mermaid
flowchart LR
    A[Source A word] --> M[First and last word masks]
    M --> SA[Shift by ASH]
    B[Source B word] --> SB[Shift by BSH]
    C[Source C word] --> LF[Logic function LF7-0]
    SA --> LF
    SB --> LF
    LF --> F[Fill]
    F --> Z[Zero flag]
    F --> D[Destination D word]
    style A fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style B fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style C fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style M fill:#E0F7FA,stroke:#00838F,color:#00838F
    style SA fill:#E0F7FA,stroke:#00838F,color:#00838F
    style SB fill:#E0F7FA,stroke:#00838F,color:#00838F
    style LF fill:#E0F7FA,stroke:#00838F,color:#00838F
    style F fill:#E0F7FA,stroke:#00838F,color:#00838F
    style Z fill:#FFF3E0,stroke:#E65100,color:#E65100
    style D fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
```

Source: HRM chapter 6, "Blitter Key Points" ([node012D](https://amigadev.grimore.org/Hardware_Manual_guide/node012d.html)) and "Blitter Block Diagram" ([node012C](https://amigadev.grimore.org/Hardware_Manual_guide/node012c.html)).

## Logic function

For each of the 16 bit positions the blitter takes one bit from A, one from B and one from C. These three bits form a number from 0 to 7, with A as the highest bit and C as the lowest. The destination bit is the bit of LF7-0 with that number.

| A | B | C | LF bit used |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 2 |
| 0 | 1 | 1 | 3 |
| 1 | 0 | 0 | 4 |
| 1 | 0 | 1 | 5 |
| 1 | 1 | 0 | 6 |
| 1 | 1 | 1 | 7 |

As a formula: `D bit = (LF >> (A*4 + B*2 + C)) & 1`.

Common values given by the manual:

| LF | Result |
|---|---|
| `$F0` | D = A |
| `$0F` | D = not A |
| `$CC` | D = B |
| `$AA` | D = C |
| `$C0` | D = A and B |
| `$FC` | D = A or B |
| `$CA` | D = (A and B) or (not A and C): where A is 1 take B, elsewhere keep C |
| `$80` | D = A and B and C |

Sources: HRM chapter 6, "Function Generator" ([node011C](https://amigadev.grimore.org/Hardware_Manual_guide/node011c.html)) and "Designing the LF Control Byte with Minterms", table 6-1 ([node011D](https://amigadev.grimore.org/Hardware_Manual_guide/node011d.html)).

## First and last word masks

BLTAFWM and BLTALWM act on source A only. They are ANDed with the A word before the shift.

- The first word of each row of A is ANDed with BLTAFWM.
- The last word of each row of A is ANDed with BLTALWM.
- When a row is one word wide, both masks are applied to that word.
- The masks also act when channel A is off and the value comes from BLTADAT.
- In descending mode BLTAFWM still acts on the word that is fetched first, which is now the right-hand end of the row, and BLTALWM on the word fetched last.

When not wanted, both are set to `$FFFF`.

Source: HRM chapter 6, "Shifts and Masks" ([node011F](https://amigadev.grimore.org/Hardware_Manual_guide/node011f.html)), "Descending Mode" ([node0120](https://amigadev.grimore.org/Hardware_Manual_guide/node0120.html)); appendix A, [BLTAFWM, BLTALWM](https://amigadev.grimore.org/Hardware_Manual_guide/node0019.html).

## Shift

A and B each have a shifter of 0 to 15 bits. ASH is in BLTCON0 bits 15-12, BSH in BLTCON1 bits 15-12. C is never shifted. A shift costs no time.

In ascending mode the shift is to the right. The bits pushed out at the right of one word come in at the left of the next word. HRM describes the shifter as taking 16 bits out of a 32-bit register at the place given by the shift count. So, for a shift count `s`:

`word used = low 16 bits of (((previous word << 16) | this word) >> s)`

- For the first word of a blit the "previous word" is zero.
- The carry does not stop at the end of a row. The first word of the second row gets the bits pushed out of the last word of the first row. Programs use BLTAFWM and BLTALWM, and one extra word of width, to keep this from showing.
- For A, "this word" and "previous word" are the words after masking.

In descending mode the shift is to the left.

!!! info "Not in the Commodore documents"
    In descending mode, for a shift count `s`: `word used = low 16 bits of (((this word << 16) | previous word) >> (16 - s))`. So the bits pushed out at the left of one word come in at the right of the next word fetched. The "previous word" of A and of B is set to zero when a blit starts, in both modes. For A the previous word is the masked word. For B the shifted value is made when BLTBDAT is loaded, by DMA or by the processor, and it is kept until the next load.

    Source: [WinUAE, blitter.cpp lines 878 to 899](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L878-L899), [WinUAE, blitter.cpp lines 1426 to 1435](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1426-L1435), [WinUAE, blitter.cpp lines 2018 to 2019](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L2018-L2019).

Sources: HRM chapter 6, "Shifts and Masks" ([node011F](https://amigadev.grimore.org/Hardware_Manual_guide/node011f.html)), "Descending Mode" ([node0120](https://amigadev.grimore.org/Hardware_Manual_guide/node0120.html)), "Blitter Block Diagram" ([node012C](https://amigadev.grimore.org/Hardware_Manual_guide/node012c.html)).

## Descending mode

Set by DESC, bit 1 of BLTCON1. Against the normal (ascending) mode:

| | Ascending | Descending |
|---|---|---|
| Pointer after each word | plus 2 | minus 2 |
| Modulo at the end of a row | added | subtracted |
| Shift direction | right | left |
| BLTAFWM acts on | first word fetched = left end of the row | first word fetched = right end of the row |
| BLTALWM acts on | last word fetched = right end | last word fetched = left end |

The pointers are set to the last word of the block, not to the word after it. Modulos and size are the same as for ascending.

Descending mode is used when source and destination overlap and the destination is at the higher address, and it is needed for fill.

Source: HRM chapter 6, "Descending Mode" ([node0120](https://amigadev.grimore.org/Hardware_Manual_guide/node0120.html)), "Copying Arbitrary Regions" ([node0121](https://amigadev.grimore.org/Hardware_Manual_guide/node0121.html)), "Blitter Key Points" ([node012D](https://amigadev.grimore.org/Hardware_Manual_guide/node012d.html)).

## Fill modes

Fill works on the word that comes out of the logic function, before it is stored. It is turned on by IFE (bit 3, inclusive fill) or EFE (bit 4, exclusive fill) in BLTCON1. FCI (bit 2) gives the starting state. The manual says fill gives right results only in descending mode.

The rule from the manual: at the right-hand edge of each row the fill state is set to FCI. The blitter then goes through the bits of the row from right to left. Every 1 bit in the data flips the fill state. While the state is 1 the bits are filled with 1. At the left edge of the row the filling stops.

The outline to be filled must have exactly one 1 bit per row for each edge. Line mode with SING set draws such outlines.

What each mode does to the bit that flips the state, worked out here from the four examples in the manual and checked against all four:

| Mode | Output bit |
|---|---|
| Inclusive (IFE) | data bit OR fill state before this bit |
| Exclusive (EFE) | data bit XOR fill state before this bit |

After the output bit is made, a data bit of 1 flips the state. The state carries from one word to the next inside a row.

The examples from the manual (left word, right word of one row):

| Data | FCI | Inclusive | Exclusive |
|---|---|---|---|
| `00100100 00011000` | 0 | `00111100 00011000` | `00011100 00001000` |
| `00100100 00011000` | 1 | `11100111 11111111` | `11100011 11110111` |

Exclusive fill keeps the edge on the right of a filled run and removes the edge on the left, so shapes come out one dot narrower. It is the mode that gives a sharp single-dot corner.

!!! info "Not in the Commodore documents"
    - Fill is on when IFE or EFE is 1 and LINE is 0. With both IFE and EFE at 1 the blitter fills as in exclusive mode.
    - Inside each word the fill always goes from bit 0 up to bit 15, in ascending mode too. The state is carried from one word to the next word fetched, and is set back to FCI at the start of each row. In ascending mode the words of a row are fetched from left to right, so the state travels the wrong way from word to word; only a row of one word comes out right.
    - The zero flag looks at the word after fill.

    Source: [WinUAE, blitter.cpp lines 264 to 290](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L264-L290), [WinUAE, blitter.cpp lines 1138 to 1146](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1138-L1146), [WinUAE, blitter.cpp lines 907 to 927](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L907-L927), [WinUAE, blitter.cpp lines 1703 to 1705](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1703-L1705).

Source: HRM chapter 6, "Area Fill Mode" ([node0122](https://amigadev.grimore.org/Hardware_Manual_guide/node0122.html)); appendix A, [BLTCON0, BLTCON1](https://amigadev.grimore.org/Hardware_Manual_guide/node001a.html).

## Line mode

Set by LINE, bit 0 of BLTCON1. The blitter then draws one line into one bitplane. Many registers have another job in this mode.

### Set-up given by the manual

The line goes from (x1, y1) to (x2, y2), x to the right and y down.

`dx = max(abs(x2 - x1), abs(y2 - y1))`, `dy = min(abs(x2 - x1), abs(y2 - y1))`

| Register | Value |
|---|---|
| BLTADAT | `$8000` (the one dot, which the hardware moves through the word) |
| BLTBDAT | Line pattern; `$FFFF` for a solid line |
| BLTAFWM, BLTALWM | `$FFFF` |
| BLTAMOD | `4 * (dy - dx)` |
| BLTBMOD | `4 * dy` |
| BLTCMOD, BLTDMOD | Width of the bitplane in bytes |
| BLTAPT | `(4 * dy) - (2 * dx)` |
| BLTBPT | not used |
| BLTCPT, BLTDPT | Address of the word that holds the first dot |
| BLTCON0 bits 15-12 | Position of the first dot inside its word (see the note below) |
| BLTCON0 bits 11-8 | USEA = 1, USEB = 0, USEC = 1, USED = 1 |
| BLTCON0 bits 7-0 | Logic function, see below |
| BLTCON1 bits 15-12 | Bit of the pattern at which the line starts |
| BLTCON1 bit 6 SIGN | 1 if `(4 * dy) - (2 * dx)` is negative, else 0 |
| BLTCON1 bit 5 | 0 |
| BLTCON1 bits 4-2 | Octant code, see below |
| BLTCON1 bit 1 SING | 1 = only one dot on each horizontal row |
| BLTCON1 bit 0 LINE | 1 |
| BLTSIZE bits 15-6 | `dx + 1` (the number of dots) |
| BLTSIZE bits 5-0 | 2 |

BLTSIZE is written last. The longest line with BLTSIZE is 1024 dots.

The roles in line mode, as named in appendix A of the manual: BLTAPTL is an accumulator, BLTAMOD and BLTBMOD hold the slope, BLTADAT is an index register holding the single dot, BLTBDAT holds the pattern.

### Octant code

| Octant | Direction of the line | SUD (bit 4) | SUL (bit 3) | AUL (bit 2) | Bits 4-2 as a number |
|---|---|---|---|---|---|
| 0 | right, a little up | 1 | 1 | 0 | 6 |
| 1 | up, a little right | 0 | 0 | 1 | 1 |
| 2 | up, a little left | 0 | 1 | 1 | 3 |
| 3 | left, a little up | 1 | 1 | 1 | 7 |
| 4 | left, a little down | 1 | 0 | 1 | 5 |
| 5 | down, a little left | 0 | 1 | 0 | 2 |
| 6 | down, a little right | 0 | 0 | 0 | 0 |
| 7 | right, a little down | 1 | 0 | 0 | 4 |

"Up" is toward smaller y. The directions are read from figure 6-8 of the manual, where octant 0 is the one just above the x axis on the right and the numbers go round against the clock.

### Logic function in line mode

A is the dot being set, B the pattern, C the bitplane as it is.

| LF | Formula | Use |
|---|---|---|
| `$CA` | (A and B) or (not A and C) | Draw the line with the pattern |
| `$4A` | (A and B and not C) or (not A and C) | Draw with exclusive-or, so that drawing the same line again removes it |

Appendix A of the manual names `$4A` as the value to load. Chapter 6 names both.

### Where the two parts of the manual differ

- First dot position: chapter 6 says BLTCON0 bits 15-12 are "x1 modulo 15". Appendix A says the field is the starting point of the line, "0 thru 15 hex". A 4-bit field for a position inside a 16-bit word fits x1 AND 15 (x1 modulo 16), and the manual's own example program "simpleline" ([node02DF](https://amigadev.grimore.org/Hardware_Manual_guide/node02df.html)) puts the low four bits of x1 there. The chapter wording is a slip.
- BLTAPT: chapter 6 says `(4 * dy) - (2 * dx)`. Appendix A says BLTAPTL starts at `2Y - X`. Appendix A gives the modulos as `4Y - 4X` and `4Y`, the same as chapter 6. The chapter 6 value is twice the appendix value. The example program "simpleline" writes `4 * Y - 2 * X`, the chapter 6 value. No test on a real machine is on record here.
- Pattern start: chapter 6 says of BLTCON1 bits 15-12 that zero means "the last significant bit". Which end of BLTBDAT that is, is not clear from the wording.

!!! info "Not in the Commodore documents"
    What the blitter does for each dot of a line. The height counter counts the dots. Each dot takes four memory cycles in this order:

    1. A cycle with no memory access. The blitter decides if this dot is drawn: always when SING is 0; when SING is 1 only if no dot has been drawn yet on the present horizontal row. Then the accumulator is stepped: if SIGN is 1, BLTBMOD is added to BLTAPT; if SIGN is 0, BLTAMOD is added. This is done only when USEA is 1; with USEA at 0 the accumulator stands still.
    2. The C word is read from the address in BLTCPT. The result word is made with the logic function from A = (BLTADAT AND BLTAFWM) shifted right by ASH, B = all ones if the present pattern bit is 1 and all zeros if it is 0, and C. Then the steps for this dot are worked out, with the SIGN value from before step 1:
        - SUD = 1 (x is the long axis): x always steps, left if AUL is 1, right if AUL is 0. If SIGN is 0, y steps too, up if SUL is 1, down if SUL is 0.
        - SUD = 0 (y is the long axis): y always steps, up if AUL is 1, down if AUL is 0. If SIGN is 0, x steps too, left if SUL is 1, right if SUL is 0.
        - A step right adds 1 to ASH; when ASH was 15 it becomes 0 and BLTCPT goes up by 2. A step left takes 1 from ASH; when ASH was 0 it becomes 15 and BLTCPT goes down by 2.
        - A step down adds BLTCMOD to BLTCPT, a step up subtracts it. A y step also clears the "dot drawn on this row" mark used by SING.
    3. A cycle with no memory access. SIGN is set to bit 15 of BLTAPT (1 when the low word of the accumulator is negative). The pattern moves on: BSH goes down by 1, from 0 to 15, and the pattern bit for the next dot is bit BSH of BLTBDAT. The address for the write of this dot is taken from BLTDPT, and BLTDPT is then loaded with BLTCPT.
    4. The result word is written. If SING held the dot back, no write is made and the cycle is free. If USEC is 0 nothing is ever written.

    Things that follow from this:

    - The first dot is written to the address in BLTDPT. Every later dot is written to the address that BLTCPT had after the steps of the dot before. BLTDMOD is not used. USED makes no difference.
    - The pattern starts with bit BSH of BLTBDAT and goes down through the bits, from bit 0 on to bit 15. So a start value of 0 means the lowest bit of BLTBDAT, which is what the manual's "last significant bit" stands for.
    - ASH in BLTCON0, BSH and SIGN in BLTCON1, BLTAPT, BLTCPT and BLTDPT are changed by the line. After the line they hold the end values.
    - Bit 5 of BLTCON1 (OVF) set before the start makes the dot position move one place to the right after the first dot, unless the first dot makes an x step of its own. It is written as 0.
    - With USEB at 1 the B channel fetches a word from BLTBPT for each dot and adds BLTBMOD to BLTBPT. Programs do not use this.
    - On ECS and AGA a line can also be started with BLTSIZV and BLTSIZH. The height counter is the same 15-bit counter, so the line can be up to 32768 dots long. The width is still written as 2.

    Source: [WinUAE, blitter.cpp lines 682 to 875](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L682-L875), [WinUAE, blitter.cpp lines 1569 to 1651](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1569-L1651), [WinUAE, blitter.cpp lines 2021 to 2022](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L2021-L2022), [WinUAE, blitter.cpp lines 1127 to 1129](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1127-L1129), [WinUAE, custom.cpp lines 4055 to 4075](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4055-L4075).

Not known: what a line does with a width other than 2 in every case. The manual only says the width must be 2.

Sources: HRM chapter 6, "Line Mode" ([node0128](https://amigadev.grimore.org/Hardware_Manual_guide/node0128.html)) and "Register Summary for Line Mode" ([node0129](https://amigadev.grimore.org/Hardware_Manual_guide/node0129.html)); appendix A entries for [BLTCON0, BLTCON1](https://amigadev.grimore.org/Hardware_Manual_guide/node001a.html), [BLTxDAT](https://amigadev.grimore.org/Hardware_Manual_guide/node001e.html), [BLTxMOD](https://amigadev.grimore.org/Hardware_Manual_guide/node001f.html), [BLTxPTH](https://amigadev.grimore.org/Hardware_Manual_guide/node0020.html), [BLTSIZE](https://amigadev.grimore.org/Hardware_Manual_guide/node001d.html).

## Flags

### Busy flag

BBUSY is bit 14 of DMACONR (`$DFF002`). It reads 1 while a blit is under way.

- Original Agnus (Amiga 1000): the flag goes to 1 only when the blitter gets its first memory cycle. If the display holds the memory just after BLTSIZE is written, a processor running from fast RAM can read the flag as 0 although a blit has been started.
- From Fat Agnus on: the flag goes to 1 at the write to BLTSIZE.

No blitter register may be written while a blit is under way.

The copper can wait for the blitter: a WAIT instruction with its BFD bit at 0 waits until the beam position is reached and the blitter has finished. See [Copper](copper.md).

Source: HRM chapter 6, "Blitter Done Flag" ([node0123](https://amigadev.grimore.org/Hardware_Manual_guide/node0123.html)), "Multitasking and the Blitter" ([node0124](https://amigadev.grimore.org/Hardware_Manual_guide/node0124.html)); chapter 2, "Using the Copper with the Blitter" ([node005D](https://amigadev.grimore.org/Hardware_Manual_guide/node005d.html)).

### Zero flag

BZERO is bit 13 of DMACONR. It stays 1 if every bit made for the destination during the whole blit was 0. Any 1 bit clears it. The bits are counted even when channel D is off and nothing is stored. The flag is good only after the blit has ended.

Source: HRM chapter 6, "Zero Flag" ([node0126](https://amigadev.grimore.org/Hardware_Manual_guide/node0126.html)); chapter 7, "DMA Control" ([node0170](https://amigadev.grimore.org/Hardware_Manual_guide/node0170.html)).

The zero flag looks at the word after fill (see the box under "Fill modes"); the order list in "Blitter Key Points" of the manual says the same.

!!! info "Not in the Commodore documents"
    BZERO is set to 1 in the first cycle that the blitter gets after the start, not at the write to BLTSIZE. It then stays as it is until the next blit.

    Source: [WinUAE, blitter.cpp lines 1780 to 1787](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1780-L1787).

### Interrupt

When a blit ends, bit 6 (BLIT) of INTREQ is set. If enabled in INTENA it gives a level 3 interrupt. See [Paula](../paula/index.md).

Source: HRM chapter 6, "Interrupt Flag" ([node0125](https://amigadev.grimore.org/Hardware_Manual_guide/node0125.html)); chapter 7, "Blitter Interrupt" ([node016C](https://amigadev.grimore.org/Hardware_Manual_guide/node016c.html)).

## Timing

### Time per word

The manual counts in "ticks" of the system clock (7.16 MHz NTSC, 7.09 MHz PAL). One memory cycle, which is one colour clock of about 280 ns, is two such ticks.

| Channels turned on | Ticks per word | Memory cycles (colour clocks) per word |
|---|---|---|
| Base | 4 | 2 |
| A on | adds 0 | adds 0 |
| B on | adds 2 | adds 1 |
| C on or D on, not both | adds 0 | adds 0 |
| C on and D on | adds 2 | adds 1 |
| Line mode, each dot | 8 | 4 |

So the shortest cycle is 4 ticks and the longest 8. A channel that is used as a constant but not turned on costs nothing.

Time of a whole blit in microseconds, without set-up and without waiting for the memory: `ticks per word * height * width in words / 7.16` (NTSC) or `/ 7.09` (PAL).

Source: HRM chapter 6, "Blitter Speed" ([node012A](https://amigadev.grimore.org/Hardware_Manual_guide/node012a.html)); "Blitter Operations and System DMA" ([node012B](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html)) for the 280 ns memory cycle.

### Order of memory cycles

The blitter works in two stages, one after the other. The sources for the first two words are fetched before the first destination word is stored. This is why a bitmap can be shifted up to one word to the right in ascending mode on top of itself.

The manual's table for a blit of three words with no fill and nothing else using the memory. A0 is the fetch of the first A word, D0 the store of the first result, "-" a cycle in which the blitter does not use the memory:

| USE bits (BLTCON0 bits 11-8) | Channels on | Order of cycles |
|---|---|---|
| `$F` | A B C D | A0 B0 C0 - A1 B1 C1 D0 A2 B2 C2 D1 D2 |
| `$E` | A B C | A0 B0 C0 A1 B1 C1 A2 B2 C2 |
| `$D` | A B D | A0 B0 - A1 B1 D0 A2 B2 D1 - D2 |
| `$C` | A B | A0 B0 - A1 B1 - A2 B2 |
| `$B` | A C D | A0 C0 - A1 C1 D0 A2 C2 D1 - D2 |
| `$A` | A C | A0 C0 A1 C1 A2 C2 |
| `$9` | A D | A0 - A1 D0 A2 D1 - D2 |
| `$8` | A | A0 - A1 - A2 |
| `$7` | B C D | B0 C0 - - B1 C1 D0 - B2 C2 D1 - D2 |
| `$6` | B C | B0 C0 - B1 C1 - B2 C2 |
| `$5` | B D | B0 - - B1 D0 - B2 D1 - D2 |
| `$4` | B | B0 - - B1 - - B2 |
| `$3` | C D | C0 - - C1 D0 - C2 D1 - D2 |
| `$2` | C | C0 - C1 - C2 |
| `$1` | D | D0 - D1 - D2 |
| `$0` | none | - - - - |

The manual warns that this table is an example of the usual order and not a promise.

!!! info "Not in the Commodore documents"
    The order of cycles for one word is fixed: first the A cycle, then the B cycle, then the C cycle, then a fourth cycle. The B cycle is left out when USEB is 0. The fourth cycle is left out unless USEC and USED are both 1. That gives 2, 3 or 4 cycles per word, the same count as the speed rule. A cycle whose channel is off stays in the order but makes no memory access.

    The D word of one data word is written during the next data word, in the first cycle of that word that is not its A cycle and has no fetch of its own. For the last word there is no next word: after the last cycle of the last word comes one cycle with no access and then the last D write.

    The manual's table fits this order in every row once the empty cycles before the first fetch are left out, as the manual does. The one difference is the end of the row for `$F`: the manual prints "D1 D2", the order here gives "D1 - D2", as in all the other rows with D. The order here is the one to use.

    Source: [WinUAE, blitter.cpp lines 1191 to 1274](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1191-L1274), [WinUAE, blitter.cpp lines 1277 to 1396](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1277-L1396), [WinUAE, blitter.cpp lines 1156 to 1165](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1156-L1165), [WinUAE, blitter.cpp lines 411 to 421](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L411-L421).

Source: HRM chapter 6, "Pipeline Register", table 6-2 ([node0127](https://amigadev.grimore.org/Hardware_Manual_guide/node0127.html)).

### Sharing the memory

The blitter takes memory cycles only when disk, sound, sprites, bitplanes and the copper do not need them. It comes before the processor. Which cycle of a line belongs to whom is on the page [Memory access slots](../../components/memory-access-slots.md).

BLTPRI (DMACON bit 10):

- BLTPRI = 1: the blitter takes every free chip memory cycle until the blit ends. The processor gets no access to chip memory or the chip registers in that time.
- BLTPRI = 0: Agnus watches the processor's requests. When the processor has been kept waiting for three memory cycles in a row, the blitter lets one cycle go to the processor.

Source: HRM chapter 6, "Blitter Operations and System DMA" ([node012B](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html)); appendix A, [DMACON](https://amigadev.grimore.org/Hardware_Manual_guide/node002f.html).

!!! info "Not in the Commodore documents"
    Start of a blit:

    - A write to BLTSIZE (or BLTSIZH) takes effect one colour clock after the write.
    - The blitter then passes two cycles with no memory access. The first fetch of the first word is in the cycle after them.
    - The blitter moves on by one step of its order only in a colour clock that no other DMA user has taken (see [Memory access slots](../../components/memory-access-slots.md)) and while BLTEN and DMAEN are both 1. This holds for its cycles with no memory access too: the two start cycles, the cycles of channels that are off and the cycle before the last D write. In such a cycle the blitter does not use the memory, and the processor can use it.
    - If BLTEN or DMAEN is 0 when BLTSIZE is written, the blit is started and BBUSY reads 1 (not on the original Agnus of the Amiga 1000, see "Busy flag"), but it does not move until both bits are 1. Turning BLTEN off in the middle of a blit holds the blit where it is.

    Fill: with fill on, USED = 1 and USEC = 0, the fourth cycle is not left out. So fill blits with the channels D, AD, BD or ABD take one more cycle per word than the same blit without fill.

    Line mode: each dot takes four cycles: no access, read C, no access, write. See the box under "Line mode".

    End of a blit:

    - Area mode, OCS and ECS: BBUSY goes to 0 and the BLIT interrupt is asked for at the last cycle of the last word. When D is on, this is two cycles before the last D word is written (one cycle with no access, then the write). A program that sees BBUSY at 0 can already write blitter registers; a write to BLTSIZE just before that last D write does not harm it, the last D word is still written before the new blit starts.
    - Area mode, AGA: when D is on, BBUSY and the interrupt come two colour clocks later than on OCS and ECS, so at the last D write.
    - Line mode: BBUSY goes to 0 and the interrupt is asked for when the last dot is written (or in the cycle where it would have been written, when SING held it back).
    - The processor sees the new BBUSY value in DMACONR one colour clock after the copper's WAIT sees it.
    - The BLIT bit shows in INTREQ four colour clocks after the request.

    Sharing with the processor when BLTPRI is 0: Agnus counts the colour clocks that a waiting processor access has lost, to any DMA user and to blitter cycles with no memory access alike. When the count has reached 3, the blitter gives up its next cycle and the processor takes it.

    Source: [WinUAE, custom.cpp lines 4077 to 4095](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4077-L4095), [WinUAE, custom.cpp lines 148 to 163](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L148-L163), [WinUAE, blitter.cpp lines 141 to 142](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L141-L142), [WinUAE, blitter.cpp line 2132](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L2132), [WinUAE, blitter.cpp lines 1750 to 1775](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1750-L1775), [WinUAE, custom.cpp lines 4302 to 4308](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4302-L4308), [WinUAE, custom.cpp lines 2362 to 2390](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2362-L2390), [WinUAE, custom.cpp lines 3225 to 3227](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3225-L3227), [WinUAE, blitter.cpp lines 1156 to 1165](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1156-L1165), [WinUAE, blitter.cpp lines 411 to 421](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L411-L421), [WinUAE, blitter.cpp lines 1883 to 1894](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L1883-L1894), [WinUAE, blitter.cpp lines 459 to 460](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L459-L460), [WinUAE, blitter.cpp line 435](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L435), [WinUAE, custom.cpp lines 3363 to 3373](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3363-L3373), [WinUAE, blitter.cpp line 76](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L76), [WinUAE, custom.cpp lines 12785 to 12806](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12785-L12806).

## What each chip set changes

| Chip set | Change |
|---|---|
| OCS, original Agnus (Amiga 1000) | Busy flag set at the first memory cycle of the blit. Pointers reach 512 KB. Largest blit 1024 rows by 64 words. |
| OCS, Fat Agnus | Busy flag set at the write to BLTSIZE. |
| ECS Agnus | BLTSIZV, BLTSIZH and BLTCON0L added. DOFF added as bit 7 of BLTCON1. Pointer high words keep 5 bits (2 MB). With CDANG set the copper can write every chip register; see [Copper](copper.md). |
| AGA (Alice) | No blitter register is added or changed against ECS in the AA spec. The blitter still works on 16-bit words. |

Which Agnus version is in which machine: [Agnus](index.md). The chip sets as a whole: [OCS](../../chipsets/ocs.md), [ECS](../../chipsets/ecs.md), [AGA](../../chipsets/aga.md). Machines: [Machines](../../machines/index.md).

Sources: HRM chapter 6, "Blitter Done Flag" ([node0123](https://amigadev.grimore.org/Hardware_Manual_guide/node0123.html)); appendix C ([node00AA](https://amigadev.grimore.org/Hardware_Manual_guide/node00aa.html), [node00AB](https://amigadev.grimore.org/Hardware_Manual_guide/node00ab.html), [node00AC](https://amigadev.grimore.org/Hardware_Manual_guide/node00ac.html), [node00AD](https://amigadev.grimore.org/Hardware_Manual_guide/node00ad.html)); AA spec, register lists.

## Sources

- Amiga Hardware Reference Manual, third edition, as web pages: chapter 6 "Blitter Hardware", starting at [node0118](https://amigadev.grimore.org/Hardware_Manual_guide/node0118.html); appendix A "Register Summary Alphabetical Order"; appendix B "Register Summary Address Order" ([node0060](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html)); appendix C "Enhanced Chip Set" ([node0099](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html)); chapter 2 "Using the Copper with the Blitter"; chapter 7 "DMA Control". The page for each fact is linked beside it above.
- "Specification for the Advanced Amiga Chip Set (AA)", a Commodore document as retyped and released on 24 August 1993: [c18_aam.doc](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc). It is a retyped copy with typing errors and one page missing, so it is used here only for the points named above: DOFF, the OVF name, the pointer width, and that the blitter registers are the same as in ECS.
