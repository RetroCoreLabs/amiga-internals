# Memory access slots

The chip memory has one data bus. The processor and the custom chips take turns on it. One turn is one colour clock, about 280 ns, and is called a slot here. This page says who may use each slot of a screen line and what the processor loses.

[Agnus](../chips/agnus/index.md) hands out the slots. The counters and registers named here are on [Beam counters and memory access](../chips/agnus/beam-and-dma.md).

Short names used for sources:

- **HRM** = Amiga Hardware Reference Manual, third edition, as web pages.
- **Chart** = HRM figure 6-9, "DMA Time Slot Allocation / Horizontal Line". The same chart is in the A500/A2000 Technical Reference Manual, section 6.
- **TRM** = Commodore Amiga A500/A2000 Technical Reference Manual, section 6 "Fat Agnus Chip".

Links are under [Sources](#sources).

**Two ways of counting.** The slots have two sets of numbers, 4 apart. Every number on this page says which one it is:

- **chart number**: as printed on the manual's slot chart, and as written to DDFSTRT and DDFSTOP.
- **real count**: what the low byte of VHPOSR shows while the slot goes by. Real count = chart number + 4.

## The line

A line has 227 slots in PAL. In NTSC lines of 227 and 228 slots take turns. The manual rounds this to 227.5 and says 226 of them can be given out ([HRM chapter 6, Blitter Operations and System DMA](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html)).

The same page gives the budget for one line:

| User | Slots a line | What moves |
|------|--------------|------------|
| Memory refresh | 4 | nothing; a row address is put out |
| Disk | 3 | 3 words |
| Sound | 4 | 1 word (2 samples) for each of the 4 channels |
| Sprites | 16 | 2 words for each of the 8 sprites |
| Bitplanes | 80 in a normal display | 20 words for each of up to 4 planes in low resolution |

## Who wins

From the highest rank to the lowest (HRM chapter 6, same page):

1. Memory refresh, disk, sound, sprites and bitplanes. Each has its own fixed slots, so they do not fight each other, with one exception: where a bitplane fetch and a sprite fetch want the same slot, the bitplane wins.
2. Copper.
3. Blitter.
4. Processor.

Paula asks for the disk and sound slots over the DMAL line (TRM section 6, table 6-1). A fixed slot that its owner does not need on this line is free for the ranks below. The disk slots are used only while a disk transfer has a word to move, a sound slot only when that channel asks for a word, a sprite slot only when that sprite has a line to fetch.

```mermaid
flowchart TD
    S[A slot begins] --> F{Refresh, disk, sound,<br>sprite or bitplane<br>wants it?}
    F -- yes --> FX[That fetch gets the slot]
    F -- no --> C{Copper wants it?}
    C -- yes --> CX[Copper gets the slot]
    C -- no --> B{Blitter wants it?}
    B -- yes --> N{Processor has waited<br>3 slots and BLTPRI = 0?}
    N -- no --> BX[Blitter gets the slot]
    N -- yes --> PX[Processor gets the slot]
    B -- no --> PX
    style S fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style F fill:#E0F7FA,stroke:#00838F,color:#00838F
    style C fill:#E0F7FA,stroke:#00838F,color:#00838F
    style B fill:#E0F7FA,stroke:#00838F,color:#00838F
    style N fill:#E0F7FA,stroke:#00838F,color:#00838F
    style FX fill:#FFF3E0,stroke:#E65100,color:#E65100
    style CX fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style BX fill:#E0F2F1,stroke:#00695C,color:#00695C
    style PX fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
```

## The fixed slots, as the manual's chart numbers them

The chart numbers the slots in hex along the top. A footnote on the chart says the numbering has been "adjusted" so that the numbers fit the values a program writes to the data fetch start register: slot 0 of the chart is not where the first refresh slot is. Read from the chart ([HRM figure 6-9](https://amigadev.grimore.org/Hardware_Manual_guide/node02d4.html)):

| Chart slot | User |
|------------|------|
| the slot before $00, then $01, $03, $05 | Memory refresh, 4 slots |
| $07, $09, $0B | Disk, 3 slots |
| $0D | Sound channel 0 |
| $0F | Sound channel 1 |
| $11 | Sound channel 2 |
| $13 | Sound channel 3 |
| $15, $17 | Sprite 0 |
| $19, $1B | Sprite 1 |
| $1D, $1F | Sprite 2 |
| $21, $23 | Sprite 3 |
| $25, $27 | Sprite 4 |
| $29, $2B | Sprite 5 |
| $2D, $2F | Sprite 6 |
| $31, $33 | Sprite 7 |
| from the value in DDFSTRT on | Bitplanes, see below |

Every fixed slot is on an odd chart number. The even ones in between are never taken by these users.

Notes printed on the chart:

- A fixed start limit sits at $18: the bitplane fetch cannot begin sooner. A very wide display can therefore take the slots of most sprites, but never those of sound and disk.
- A fixed stop limit sits at $D8, so that the bitplane fetch cannot run into the refresh and disk slots of the next line.
- The fetch start can be set only in steps of 8 for the normal display: $38 is the normal start, for 20 words at 320 dots or 40 words at 640 dots.
- Five clocks pass before fetched data can show: with a start of $38 the data is ready at $45.
- A copper MOVE needs 4 slots and a copper WAIT 6.

!!! info "Not in the Commodore documents"
    The chart numbers are 4 lower than the horizontal count that VHPOSR shows. In real counts:

    | Real count (VHPOSR low byte) | Chart number | User |
    |------------------------------|--------------|------|
    | $03, $05, $07, $09 | -1, $01, $03, $05 | Memory refresh |
    | $0B, $0D, $0F | $07, $09, $0B | Disk |
    | $11, $13, $15, $17 | $0D, $0F, $11, $13 | Sound channels 0, 1, 2, 3 |
    | $19 + 4n and $1B + 4n: $19, $1B for sprite 0 up to $35, $37 for sprite 7 | $15 + 4n and $17 + 4n | Sprite n |
    | DDFSTRT + 4 and on; $3C to $43 for the first unit of a normal display | DDFSTRT and on; $38 to $3F | Bitplanes |

    - In the first refresh slot ($03) Agnus sends the line strobe (STRHOR, STRVBL or STREQU), in the second ($05) STRLONG on long lines.
    - Sprite slots are not used during the vertical blank, except on its last line (25 in PAL, 20 in NTSC), where every sprite reads its first two control words. See [Sprites](../chips/denise/sprites.md#how-the-data-is-fetched).
    - The copper uses even counts only.

### Chart numbers and real counts: the "plus 4"

- **The manual.** The chart puts the four refresh slots at the slot before `$00` and at `$01`, `$03`, `$05`, and says in its footnote that the numbering was "adjusted" to fit the values written to the fetch start register, so its slot 0 is not the counter's 0. It does not say by how much.
- **WinUAE.** The first refresh slot is at horizontal count 3, and the four refresh slots are at counts 3, 5, 7 and 9 ([custom.cpp, line 71](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L71) and [lines 2849-2854](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2849-L2854), where a write one count before each of the four slots is treated apart). VHPOSR gives that same count ([custom.cpp, lines 2650-2656](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2650-L2656)). Chart slots -1, 1, 3, 5 against counts 3, 5, 7, 9: the difference is 4.
- **FS-UAE.** The same ([custom.cpp, line 80](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L80), [lines 2857-2862](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L2857-L2862), [lines 2658-2664](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L2658-L2664)).
- **What the search found.** A program written for real original-chip-set machines, which times every processor access against the slots of a line, says in its notes that the Agnus horizontal counter, as read from VHPOSR, "is four (9 / 2) slots further" than the documented chart ([amiga-ocs-cpubltro, README of version 0.3.2](https://github.com/nicodex/amiga-ocs-cpubltro/blob/v0.3.2/README.md)). "9 / 2" is 4.5, so the notes leave half a slot open; and the chart as redrawn in that project puts the refresh, disk, sound and sprite slots one slot later against the bitplane slots than the manual's chart does. No other page with the offset was found.
- **Measured on a real machine, disk.** A logic analyser on a PAL A500 found the three disk slots at $07, $09 and $0B, counted from the first request bit as $00 ([techtravels.org, step 11](https://www.techtravels.org/?p=2618)). Those are the chart numbers. The measurement does not say what VHPOSR shows there.
- **Seen on a real machine, sprites against bitplanes.** The photos described under [Sprites lost to the bitplanes](#sprites-lost-to-the-bitplanes) show which sprite is hit by which DDFSTRT. They fit the chart's distance between the sprite slots and the bitplane slots.
- **Result.** "Real count = chart number + 4" is confirmed for the refresh slots by both programs and fits the real-machine source. The disk, sound and sprite rows follow from it, because those slots keep their distance to the refresh slots.
- **The bitplane row.** Read step by step, the code gives 4 here too. With DDFSTRT = $38 the compare matches at count $39 ([WinUAE, custom.cpp line 3832](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3832-L3832), [WinUAE, custom.cpp lines 9827 to 9849](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9827-L9849)). In the next colour clock the first place of the unit is put into a queue, two clocks later it comes out as a memory access ([WinUAE, custom.cpp lines 12581 to 12635](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12581-L12635), [WinUAE, include/custom.h lines 322 to 324](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/include/custom.h#L322-L324)). That is count $3C, so plane 1 of the first unit is read at $43. Not measured on a real machine; what would settle it is a logic analyser trace that shows VHPOSR read by the processor on the same line as the bitplane fetches.

## Bitplane slots

The bitplane fetch runs in units of 8 slots, from the slot in DDFSTRT until the unit after the one in which DDFSTOP is reached. Inside each unit the planes are fetched in a fixed order (chart; [HRM chapter 6](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html), figures 6-11 and 6-12):

| Slot in the unit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|------------------|---|---|---|---|---|---|---|---|
| Low resolution | free | plane 4 | plane 6 | plane 2 | free | plane 3 | plane 5 | plane 1 |
| High resolution | plane 4 | plane 2 | plane 3 | plane 1 | plane 4 | plane 2 | plane 3 | plane 1 |

A plane that is not in use leaves its slot free. With the normal start $38, low resolution, the first unit looks like this in chart numbers: $38 free, $39 plane 4, $3A plane 6, $3B plane 2, $3C free, $3D plane 3, $3E plane 5, $3F plane 1. The last normal unit starts at $D0.

What this means for the slots left over, inside the fetch range:

| Display | Slots taken in each unit of 8 | Free in each unit of 8 |
|---------|-------------------------------|------------------------|
| Low resolution, 1 to 4 planes | 1 to 4, all on odd chart numbers | 4 to 7. Every even slot is free. |
| Low resolution, 5 planes | 5 | 3. One even slot in each unit is gone. |
| Low resolution, 6 planes | 6 | 2. Two of the four even slots are gone. |
| High resolution, 1 plane | 2 | 6 |
| High resolution, 2 planes | 4 | 4 |
| High resolution, 3 planes | 6 | 2 |
| High resolution, 4 planes | 8 | 0 |
| Super high resolution, 2 planes (enhanced chips) | 8 | 0 |

The last row is from [HRM appendix C, SuperHires Mode](https://amigadev.grimore.org/Hardware_Manual_guide/node00a3.html): two super high resolution planes use as much as four high resolution planes.

The advanced set's wider fetches and its planes 7 and 8 are on [Beam counters and memory access](../chips/agnus/beam-and-dma.md#order-of-the-planes-inside-a-unit).

### Sprites lost to the bitplanes

A fetch that starts before $38 runs into the sprite slots. The manual gives one case: a start of $30 (needed for a display scrolled sideways) takes away sprite 7 ([HRM chapter 3, Specifying Data Fetch in Horizontal Scrolling](https://amigadev.grimore.org/Hardware_Manual_guide/node0089.html)). On the original Agnus that is not the whole story: one more slot is lost, the one just before the fetch starts.

All numbers here are chart numbers:

| DDFSTRT | Sprites with both words | Sprite with its first word only, original Agnus | The same sprite on ECS and AGA | Sprites that get nothing |
|---------|-------------------------|-----------------------------------|-------------------|--------------------------|
| $38 or later | 0 to 7 | none | | none |
| $34 | 0 to 6 | 7 (loses $33) | works | none |
| $30 | 0 to 5 | 6 (loses $2F) | works | 7 |
| $28 | 0 to 3 | 4 (loses $27) | works | 5, 6, 7 |
| $20 | 0, 1 | 2 (loses $1F) | works | 3 to 7 |
| $18 | none | 0 (loses $17) | works | 1 to 7 |

**What it looks like**

- A sprite that gets nothing is still armed in Denise and repeats its last line as a bar.
- A sprite that gets only its first word shows rubbish. SPRxDATA gets a new word, SPRxDATB keeps the old one, and the pointer moves on by one word in each line instead of two. So on every second line word B of the picture lands in SPRxDATA, and the sprite is out of step with its data also after the bitplane fetch has gone back to $38.

**Where this comes from**

| Source | What it says or shows |
|--------|-----------------------|
| HRM chapter 3 | $30 takes away sprite 7. Sprite 6 is not mentioned |
| WinUAE | A running bitplane sequence keeps the sprites out ([WinUAE, custom.cpp lines 9934 to 9967](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9934-L9967)). On the original Agnus a sprite word already asked for is thrown away when the sequence starts in the next clock, and the pointer is not moved ([WinUAE, custom.cpp lines 9579 to 9587](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9579-L9587)) |
| FS-UAE | The same ([FS-UAE, custom.cpp lines 10068 to 10082](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L10068-L10082), [FS-UAE, custom.cpp lines 9714 to 9721](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L9714-L9721)) |
| Real machines | [vAmigaTS, Denise/Sprites/blocked/blocked4](https://github.com/dirkwhoffmann/vAmigaTS/tree/119af0adc097a93ce5b6d3bfd30f72efd44f0fa8/Denise/Sprites/blocked/blocked4) moves DDFSTRT to $18, $20, $28, $30 and $34 for 8 lines each, with 2 planes and all 8 sprites on. In the photo of the A500 with the original chips one sprite is spoiled in each of these blocks: 0, 2, 4, 6 and 7. In the photo of the A500 with ECS chips none is, and the higher-numbered sprites show bars in both. vAmigaTS is a set of test programs for the Amiga with photos of the screen of real machines beside them. |
| Search | [English Amiga Board, "7th sprite corrupt with DDFSTRT of 0x30"](https://eab.abime.net/showthread.php?t=89276): the fault is in all original Agnus versions and is gone in ECS and AGA. The board refuses automatic readers, so this was read only as quoted by a search engine |

**Used here:** the table above. The manual is right for ECS and AGA and incomplete for the original Agnus.

!!! info "Not in the Commodore documents"
    - A sprite slot is dropped whenever the bitplane sequence is running on that line, also when the slot falls on a place in the unit where no plane is fetched. In the photos above sprite 7 gets nothing with DDFSTRT $30 although only two planes are on, which leave slot $31 free.
    - The sequence runs also when BPLCON0 asks for 0 planes. No bitplane word is fetched then, but the sprites are kept out all the same. What starts it is bitplane fetching on in DMACON, a line inside the vertical window, and the match with DDFSTRT.
    - In the very last slot of the last unit the sprite is not kept out, so a sprite and plane 1 can both ask for the slot. The two register addresses are then combined bit by bit with AND, and the two memory pointers with OR; both pointers are changed by that. This needs a fetch that ends inside the sprite slots, which no normal display does.

    Source: [WinUAE, custom.cpp lines 9934 to 9967](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9934-L9967), [WinUAE, custom.cpp lines 9839 to 9849](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9839-L9849), [WinUAE, custom.cpp lines 9651 to 9684](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9651-L9684), [WinUAE, custom.cpp lines 9588 to 9594](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9588-L9594), [WinUAE, custom.cpp lines 720 to 755](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L720-L755).

Not known, and what would settle it:

- Whether 0 planes really keep the sprites out on a real machine: the `blocked4` program with BPLCON0 set to 0 planes in the blocks with the early start.
- What lands in the registers in the shared last slot on a real machine: a display with DDFSTRT $18 and DDFSTOP $20, one plane, and sprite 4 on. By the rules above its second and last unit ends at chart slot $27, which is plane 1's slot and also the second slot of sprite 4.

## Copper slots

The copper takes one slot in two, the ones the fixed users never take, and only when it has something to fetch. While it waits for a beam position it takes none. It needs 2 fetches for a MOVE. See [Copper](../chips/agnus/copper.md#timing).

Where bitplanes use the copper's slots (planes 5 and 6 in low resolution, any high resolution display with 3 or 4 planes) the copper has to wait for a free one, so its writes come later than the list says.

About "odd" and "even": the manual's text and its chart do not use the same numbering. [HRM chapter 2, About the Copper](https://amigadev.grimore.org/Hardware_Manual_guide/node0048.html) says the copper uses the odd-numbered cycles and the fixed users the even ones. HRM chapter 6 says the 68000 uses the even-numbered cycles and the other devices the odd ones. The chart puts the fixed users on odd numbers. All three agree on what matters: the fixed users are on one half of the slots, and the copper and the processor normally use the other half.

## Blitter slots

The blitter takes every slot that the users above it leave free, on both halves. How many slots it needs for one word depends on which of its channels are on ([HRM chapter 6, Blitter Speed](https://amigadev.grimore.org/Hardware_Manual_guide/node012a.html), which counts in processor clock ticks; 2 ticks are 1 slot):

| Channels in use | Slots for each word |
|-----------------|---------------------|
| Without B, and not both C and D | 2 |
| With B, or with both C and D | 3 |
| With B and both C and D | 4 |
| Line drawing, each dot | 4 |

The [Blitter](../chips/agnus/blitter.md) page has the full sequence.

## Processor slots

The 68000 works in a rhythm of two slots: one for work inside the processor, one for a memory access. In a display with up to four low resolution planes the access half falls on slots that nobody else uses, so the processor runs at full speed. Some instructions do not keep the rhythm and then lose a slot now and then ([HRM chapter 6](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html), figure 6-10 and the text around it).

The processor needs a slot only for an access to memory that Agnus controls. Accesses to ROM and to fast memory do not wait for anything ([HRM chapter 1, Amiga Memory System](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)). The slow memory at $C00000 in the A500 and A2000 is driven by Agnus too, so it waits like chip memory although the custom chips cannot fetch from it (same page).

What takes slots from the processor:

| Cause | What the processor loses | Source |
|-------|--------------------------|--------|
| Low resolution, 5 planes | One of its four slots in each unit of 8, inside the fetch range | chart |
| Low resolution, 6 planes | Two of its four slots in each unit of 8: half | HRM chapter 6, figure 6-11 |
| High resolution, 3 planes | Two of its four slots in each unit of 8 | chart |
| High resolution, 4 planes; super high resolution, 2 planes | Every slot from the fetch start to the fetch end. The processor, copper and blitter get chip memory only in the horizontal blank and on lines without bitplane fetch. | HRM chapter 6, figure 6-12; HRM appendix C |
| Copper | Each slot the copper fetches in | HRM chapter 2, About the Copper |
| Blitter with BLTPRI = 1 ("blitter nasty", DMACON bit 10) | Every free slot until the blitter job is done | HRM chapter 6 |
| Blitter with BLTPRI = 0 | When the processor has gone without for three slots in a row, the blitter gives up one slot | HRM chapter 6 |

The chips do not use normal bus sharing: Agnus simply takes the slot. For that reason the 68000 instruction TAS, which reads and writes in one unbroken cycle, does not fit into a slot and must not be used on chip memory ([HRM chapter 7, DMA Control](https://amigadev.grimore.org/Hardware_Manual_guide/node0170.html)).

How the signals work on Fat Agnus (TRM section 6, table 6-1): Agnus pulls DBR* low when it takes a slot, and the board logic holds the processor until the slot is over. The BLS* input tells Agnus that the processor has been waiting; with BLTPRI = 1 Agnus does not listen to it ([HRM appendix A, DMACON](https://amigadev.grimore.org/Hardware_Manual_guide/node002f.html)).

!!! info "Not in the Commodore documents"
    - A processor access to chip memory, to slow memory or to a custom chip register is lined up with the colour clock and needs one free slot. An access that finds its slot free takes 2 colour clocks, which is the 4 processor clocks of a normal 68000 bus cycle. Each slot that is taken makes the access one colour clock (2 processor clocks) longer.
    - For the "three slots" rule every slot the processor has to wait counts, whoever took it, not only slots taken by the blitter.
    - A byte access to a custom chip register works on the whole 16-bit register. A byte read reads the register once, with its side effects, and gives one half. A byte write puts the same byte in both halves on the original and enhanced sets. On the advanced set a byte write to the odd address writes the byte to the low half and zero to the high half.

    Source: [WinUAE, custom.cpp lines 12784 to 12806](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12784-L12806), [WinUAE, blitter.cpp line 76](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blitter.cpp#L76-L76), [WinUAE, custom.cpp lines 7498 to 7509](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7498-L7509), [WinUAE, custom.cpp lines 7893 to 7920](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7893-L7920).

Not known: how many slots a faster processor (68020 and up on the A1200, A3000 and A4000) takes for one chip memory access, and how the 32-bit chip memory bus of the advanced set changes the count. The board logic pages of those machines, or a test program that counts loop passes per picture, would settle it.

## Sources

- Amiga Hardware Reference Manual, third edition, as web pages:
    - [Chapter 1, Amiga Memory System](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)
    - [Chapter 2, About the Copper](https://amigadev.grimore.org/Hardware_Manual_guide/node0048.html)
    - [Chapter 3, Specifying Data Fetch in Horizontal Scrolling](https://amigadev.grimore.org/Hardware_Manual_guide/node0089.html) and [Maximum Display Window Size](https://amigadev.grimore.org/Hardware_Manual_guide/node0085.html)
    - [Chapter 4, Creating Additional Sprites](https://amigadev.grimore.org/Hardware_Manual_guide/node00c2.html): the warning that wide displays make sprites unusable
    - [Chapter 6, Blitter Speed](https://amigadev.grimore.org/Hardware_Manual_guide/node012a.html)
    - [Chapter 6, Blitter Operations and System DMA](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html): ranks, budget, figures 6-10 to 6-12, the blitter nasty rule
    - [Figure 6-9, DMA time slot allocation](https://amigadev.grimore.org/Hardware_Manual_guide/node02d4.html): a picture; the slot numbers on this page were read from it
    - [Chapter 7, DMA Control](https://amigadev.grimore.org/Hardware_Manual_guide/node0170.html)
    - [Appendix A, DMACON](https://amigadev.grimore.org/Hardware_Manual_guide/node002f.html)
    - [Appendix C, SuperHires Mode](https://amigadev.grimore.org/Hardware_Manual_guide/node00a3.html)
- [Commodore Amiga A500/A2000 Technical Reference Manual](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual), section 6 "Fat Agnus Chip": the pins DBR*, BLS* and DMAL, the same slot chart with its notes.
- Real machines: [vAmigaTS, Denise/Sprites/blocked/blocked4](https://github.com/dirkwhoffmann/vAmigaTS/tree/119af0adc097a93ce5b6d3bfd30f72efd44f0fa8/Denise/Sprites/blocked/blocked4), photos of an A500 with original chips and one with ECS chips; [techtravels.org, "From Flux to Filenames"](https://www.techtravels.org/?p=2618), logic analyser on a PAL A500.
- Slot numbers against the real count: reference code [WinUAE custom.cpp](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2849-L2854) and [FS-UAE custom.cpp](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L2857-L2862); [amiga-ocs-cpubltro, README of version 0.3.2](https://github.com/nicodex/amiga-ocs-cpubltro/blob/v0.3.2/README.md).
