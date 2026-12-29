# Sprites

A sprite is a small picture, 16 dots wide and any number of lines high, that is laid over or under the bitplane picture without being part of it. There are eight sprite circuits, numbered 0 to 7. Each can be used again further down the screen, so more than eight sprite pictures can be shown.

The work is split between two chips:

- [Agnus](../agnus/index.md) holds the eight memory pointers, compares the line number with each sprite's first and last line, and fetches two words per sprite per line from chip memory.
- [Denise](index.md) holds the horizontal position and the two data words of each sprite, compares the horizontal position with its dot counter, shifts the data out, and gives the dots their colour and their place among the playfields.

Short names for the sources are explained at the end of the page.

## Registers

All addresses are `$DFF000` plus the offset. x is the sprite number 0 to 7.

| Offset | Name | Access | Chip | Meaning |
|--------|------|--------|------|---------|
| `$120` + 4x | SPRxPTH | write | Agnus | Pointer to the sprite data, upper bits |
| `$122` + 4x | SPRxPTL | write | Agnus | Pointer to the sprite data, lower 15 bits (bit 0 is ignored) |
| `$140` + 8x | SPRxPOS | write | Agnus and Denise | First line and horizontal start |
| `$142` + 8x | SPRxCTL | write | Agnus and Denise | Last line, attach bit, extra position bits |
| `$144` + 8x | SPRxDATA | write | Denise | Data word A: the low bit of each dot's colour number |
| `$146` + 8x | SPRxDATB | write | Denise | Data word B: the high bit of each dot's colour number |

So sprite 0 uses `$120`, `$122`, `$140`-`$146`; sprite 7 uses `$13C`, `$13E`, `$178`-`$17E`. Source: HRM appendix B.

The pointer is 18 bits on the first Agnus (3 bits in SPRxPTH), 20 bits with the larger chip memory of later Agnus versions (5 bits in SPRxPTH). The chip memory limit per Agnus version is on the [Agnus](../agnus/index.md) page. Sources: HRM appendix A, "SPRxPTH, SPRxPTL"; AA spec, SPRxPTH entry.

SPRxPOS, SPRxCTL, SPRxDATA and SPRxDATB are normally written by the sprite fetch itself, but the processor or the copper may write them at any time. All are write only.

### SPRxPOS

| Bits | OCS and ECS name | AGA name | Meaning |
|------|------------------|----------|---------|
| 15-8 | SV7-SV0 | SV7-SV0 | First line, lower 8 bits |
| 7-0 | SH8-SH1 | SH10-SH3 | Horizontal start, upper 8 bits. One step of this field is 2 low resolution dots (one colour clock) |

### SPRxCTL

| Bit | OCS | ECS | AGA | Meaning |
|-----|-----|-----|-----|---------|
| 15-8 | EV7-EV0 | same | same | Line after the last line, lower 8 bits |
| 7 | ATT | same | same | Attach bit. Has an effect only in the odd sprite of a pair |
| 6 | not used, write 0 | same | SV9 | First line, bit 9 |
| 5 | not used, write 0 | same | EV9 | Line after the last, bit 9 |
| 4 | not used, write 0 | SHSH1 | SH1 | Horizontal start, 70 ns step |
| 3 | not used, write 0 | SHSH0, not built | SH0 | Horizontal start, 35 ns step |
| 2 | SV8 | same | same | First line, bit 8 |
| 1 | EV8 | same | same | Line after the last, bit 8 |
| 0 | SH0 | same | SH2 | Horizontal start, 140 ns step (one low resolution dot) |

On AGA the horizontal bits are renamed so that bit 0 is one 35 ns step; the old SH0 is SH2 and the old SH8 is SH10. Their weight does not change.

Putting the fields together:

- First line VSTART = SV8-SV0 (9 bits; 10 bits with SV9 on AGA).
- Line after the last, VSTOP = EV8-EV0 (9 bits; 10 on AGA). The sprite is VSTOP - VSTART lines high.
- Horizontal start HSTART = SH8-SH0, 9 bits, in low resolution dots. ECS adds one half-dot step in SuperHires; AGA adds two finer bits.

A write to SPRxCTL switches the sprite's horizontal comparator off ("disarms" the sprite). A write to SPRxDATA switches it on ("arms" it). A write to SPRxPOS or SPRxDATB does neither.

Sources: HRM appendix A, "SPRxCTL, SPRxPOS" and "SPRxDATA, SPRxDATB"; HRM chapter 4, "SPR0POS", "SPR0CTL"; HRM appendix C, "SuperHires 70ns Sprite Positioning"; AA spec, SPRxPOS and SPRxCTL entries.

On the ECS Denise the 70 ns position bit is meant for SuperHires only; the manual warns that using it in high resolution "may lead to unpredictable results" under the system software of the time.

!!! info "Not in the Commodore documents"
    - On the ECS Denise only sprites 0 to 3 have the 70 ns bit (bit 4). In sprites 4 to 7 the bit does nothing.
    - On the ECS Denise, with bit 4 set while the bitplanes are not SuperHires, the sprite starts at the same low resolution dot as without the bit, but its leftmost dot is not drawn and does not count for collisions.
    - The line bits SV9 (bit 6) and EV9 (bit 5) are used by the ECS Agnus as well as by Alice. The AA specification lists them as new; the working reference code gives them to every Agnus from ECS on, and this page follows the code. The first Agnus has 9-bit line values.
    - The horizontal comparison in Denise uses all 9 bits of HSTART on OCS and ECS. A write to SPRxPOS or SPRxCTL takes effect at once, also in the middle of a line.
    Source: [WinUAE, drawing.cpp lines 2972 to 2997](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L2972-L2997), [WinUAE, drawing.cpp lines 5698 to 5722](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5698-L5722), [WinUAE, custom.cpp lines 4111 to 4129](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4111-L4129), [WinUAE, drawing.cpp lines 3558 to 3564](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3558-L3564).

## Position on the screen

Position (0,0) is the top left of the whole scanned area, the same counting as the display window registers DIWSTRT and DIWSTOP on the [Denise](index.md) page. A sprite position always counts low resolution dots and single lines, whatever resolution or interlace the bitplanes use.

- Horizontal: 0 to 447 according to the manual. The first dot of a sprite is shown one low resolution dot after HSTART, counted as the display window counts. The normal window starts at `$81`, so a sprite at the left edge of a normal picture has **HSTART = `$80`**. See [One dot after HSTART](#one-dot-after-hstart). (The manual's chapter 4 examples use a window starting at dot 64 and line 44; chapter 3 gives `$81` and `$2C` as the normal window start. Both countings are the manual's own.)
- Vertical: 0 to 262 on NTSC according to the manual; the fields are 9 bits wide.
- HSTART places the leftmost of the 16 dots, also when that dot is transparent.

A sprite is shown only inside the display window. Parts outside are cut off. On AGA, BRDRSPRT in BPLCON3 (with ECSENA in BPLCON0 set) shows sprites in the border as well.

Sources: HRM chapter 4, "Screen Position", "Horizontal Position", "Vertical Position", "Clipped Sprites"; HRM chapter 3, "Defining the Size of the Display Window"; AA spec, BPLCON3.

### One dot after HSTART

The manual says that sprites and the display window count from the same corner, and names no difference. By that rule HSTART `$81` would be the left edge of a normal picture. It is not: the sprite comes one low resolution dot later than its HSTART says.

| Source | What it says or shows |
|--------|-----------------------|
| HRM chapter 4, "Screen Position" | One counting for both, no difference named |
| WinUAE | Every sprite start has a delay of one low resolution dot: [WinUAE, drawing.cpp lines 2848 to 2849](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L2848-L2849). The window opens at the dot of its own number: [WinUAE, drawing.cpp lines 5582 to 5584](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5582-L5584) |
| FS-UAE | The same: [FS-UAE, drawing.cpp lines 2756 to 2757](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/drawing.cpp#L2756-L2757) |
| Real machine | [vAmigaTS, Denise/Sprites/align/spralign](https://github.com/dirkwhoffmann/vAmigaTS/tree/119af0adc097a93ce5b6d3bfd30f72efd44f0fa8/Denise/Sprites/align/spralign): one bitplane and eight sprites draw the same stripes, with DDFSTRT `$38`. With the first sprite at HSTART `$80` the stripes lie exactly on each other in the photo of an A500 Plus (top block, low resolution). vAmigaTS is a set of test programs for the Amiga with photos of the screen of real machines beside them. |
| Search | Nothing found that says otherwise |

**Used here:** the first dot of a sprite with HSTART n is window dot n + 1. The standard fetch start `$38` puts the first bitplane dot at `$81` (HRM chapter 3), so a sprite at `$80` starts on that same dot.

**The pointer of Workbench 1.3.** Tested with Kickstart 1.3 and Workbench 1.3 in an emulator that follows this rule. The pointer shape stored on the Workbench disk has two bytes after its 36 words, -2 and -1. Read as the offsets across and down, they are followed by the three pointer colours `$D22`, `$000`, `$ABC`. With the pointer in the top left corner, the first column and the first line of the shape are cut off, and all 51 coloured dots that are left agree with the shape on the disk.

What this does not prove: the HSTART that Kickstart wrote was not read, and the picture was made with the rule itself. It shows only that the cut is one dot both ways, as one would expect from a rule that treats both directions alike. A photo of a real A500 with this pointer in the top left corner, together with the SPR0POS value read at that moment, would make it evidence. The real evidence is the vAmigaTS photo in the table.

!!! info "Not in the Commodore documents"
    Denise's dot counter is set to 2 by the line strobe, not to 0. A PAL line of 227 colour clocks counts 2 to 455, so a sprite with HSTART 0 or 1 is not met on an ordinary line, nor is one above 455. On the first Denise only STRHOR and STRVBL set the counter; on STREQU lines it runs on freely through all 9 bits.
    Source: [WinUAE, drawing.cpp line 4172](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4172-L4172), [WinUAE, drawing.cpp lines 4200 to 4204](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4200-L4204), [FS-UAE, drawing.cpp lines 4110 to 4114](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/drawing.cpp#L4110-L4114).

Not known: whether the first Denise (8362) has the same one dot. The code makes no difference between the versions, but the photo is of an A500 Plus, which has the ECS Denise. The same test program on an A500 with an 8362 would settle it.

## The data in memory

Each sprite pointer points at a list of 16-bit words in chip memory, at an even address.

| Word | Offset in bytes | Goes to | Meaning |
|------|-----------------|---------|---------|
| 0 | 0 | SPRxPOS | First control word |
| 1 | 2 | SPRxCTL | Second control word |
| 2 | 4 | SPRxDATA | Line 1, low bits |
| 3 | 6 | SPRxDATB | Line 1, high bits |
| 4 | 8 | SPRxDATA | Line 2, low bits |
| 5 | 10 | SPRxDATB | Line 2, high bits |
| ... | | | two words per line, VSTOP - VSTART lines |
| last two | | SPRxPOS, SPRxCTL | Control words of the next use of this sprite, or 0, 0 to end |

Words are stored highest byte first, as everything on the 68000. In each data word bit 15 is the leftmost dot.

For each dot, the colour number is 2 x (bit from word B) + (bit from word A).

Source: HRM chapter 4, "Building the Data Structure", table 4-1, "Sprite Color Descriptor Words", "End-of-data Words".

## How the data is fetched

Sprite fetching is switched on for all eight sprites together by the sprite bit of DMACON; see [Beam counters and DMA](../agnus/beam-and-dma.md). Each sprite has two memory slots on every line, at the left, before the picture starts:

| | First word (SPRxPOS or SPRxDATA) | Second word (SPRxCTL or SPRxDATB) |
|--|--|--|
| Sprite n, count as VHPOSR shows it | `$19` + 4n | `$1B` + 4n |
| Sprite n, number on the manual's slot chart | `$15` + 4n | `$17` + 4n |

So the sixteen slots are the odd counts `$19` to `$37`. The two ways of counting are explained on [Memory access slots](../../components/memory-access-slots.md).

The sequence for one sprite, as the manual describes it:

1. The pointer SPRxPTH/SPRxPTL has been loaded during vertical blanking, by the processor or the copper. It must be loaded again for every picture, because fetching moves it.
2. The first two words are fetched and written to SPRxPOS and SPRxCTL. The write to SPRxCTL disarms the sprite. The pointer now points at the first data word.
3. Agnus waits until the line counter equals VSTART.
4. From that line on, two words are fetched on every line. The first goes to SPRxDATA, the second to SPRxDATB. The write to SPRxDATA arms the sprite, so Denise shows these 16 dots on this line at HSTART.
5. When the line counter equals VSTOP, the two words fetched on that line go to SPRxPOS and SPRxCTL instead. The sprite is disarmed again, and Agnus waits for the new VSTART. Step 3 follows.
6. If the new VSTART is a line that has already passed, the sprite is not used again in this picture. Two zero words are the usual end.

Rules that follow:

- If VSTOP equals VSTART, nothing is shown, and the next two words are taken as control words again.
- Between two uses of one sprite there must be at least one line: the last line of one use and the first line of the next cannot be neighbours, because the line in between is needed to fetch the control words.
- Once sprite fetching is on, all eight pointers must point at real data or at a pair of zero words. A pointer left at an unknown address shows rubbish.
- If sprite fetching is switched off in the middle of a sprite, the data registers keep the last line and the sprite stays armed, so that line is repeated down the screen as a vertical bar. More under [Holding a sprite by switching the fetch off](#holding-a-sprite-by-switching-the-fetch-off).
- Bitplane fetches win over sprite fetches. A data fetch start (DDFSTRT) earlier than `$38`, as needed for a wider picture or for scrolling, takes the slots of the highest-numbered sprites, and those sprites cannot be fetched. A sprite that loses its slots is not hidden: it shows its last line again and again. Which sprites are lost, and the extra slot that the original Agnus loses, is under [Sprites lost to the bitplanes](../../components/memory-access-slots.md#sprites-lost-to-the-bitplanes).

Sources: HRM chapter 4, "Sprite Hardware Details", "End-of-data Words", "Displaying a Sprite", "Reusing Sprite DMA Channels", "Creating Additional Sprites"; HRM chapter 3, "Maximum Display Window Size"; HRM chapter 6, "Blitter Operations and System DMA" (16 slots a line for sprites, 2 words per sprite).

```mermaid
flowchart TD
    A[Pointer loaded in vertical blank] --> B[Fetch 2 words into SPRxPOS and SPRxCTL: sprite disarmed]
    B --> C{Line = VSTART?}
    C -- no --> C
    C -- yes --> D[Each line: fetch 2 words into SPRxDATA and SPRxDATB: sprite armed]
    D --> E{Line = VSTOP?}
    E -- no --> D
    E -- yes --> B

    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    classDef mem fill:#2E7D32,stroke:#A5D6A7,stroke-width:2px,color:#fff
    classDef act fill:#FFB300,stroke:#E65100,stroke-width:2px,color:#000
    class A,B chip
    class D mem
    class C,E act
```

The manual leaves out exactly when each step happens. The rule below fills that in.

!!! info "Not in the Commodore documents"
    Agnus keeps one flag per sprite: "fetching data" or "not fetching data". On every line outside vertical blanking, just before the sprite's first slot, Agnus does these two checks in this order:

    1. If the line number equals VSTART, the flag is set to "fetching data".
    2. If the line number equals VSTOP, or the line is the last line of vertical blanking, the flag is set to "not fetching data" and this line's two words are fetched as control words.

    Then, if sprite fetching is on in DMACON:

    - Flag set: the two slots fetch SPRxDATA and SPRxDATB.
    - Flag clear on a line where check 2 was true: the two slots fetch SPRxPOS and SPRxCTL.
    - Flag clear on any other line: nothing is fetched and the slots are free.

    What follows from the rule:

    - The first control words of every sprite are fetched on the last line of vertical blanking. The pointers must be loaded before that line.
    - No sprite word is fetched on the other lines of vertical blanking.
    - When VSTOP equals VSTART, check 2 wins: the line fetches control words.
    - When VSTOP is a line that has already passed, or is never reached, data is fetched on every line down to the next vertical blanking.
    - The two checks are made whether or not the sprite can fetch: also with sprite fetching off in DMACON, and also when a bitplane fetch keeps the sprite out of its slots.
    - A fetch in a slot where bitplane fetching is running is dropped. The pointer then does not move, so the word is not skipped: it is fetched at the next chance. One exception: when the very last bitplane slot of the line is also a sprite slot, both are fetched in the same slot and spoil each other, see [Memory access slots](../../components/memory-access-slots.md#sprites-lost-to-the-bitplanes).
    - When a sprite loses its slots on the line VSTOP, its control words are not read there. The flag is off, so it fetches nothing more in this picture, and because SPRxCTL was not written it stays armed: its last line goes on down the screen.
    - When the processor or the copper writes SPRxPOS or SPRxCTL outside vertical blanking, the same two checks are made at once, before and after the new value is taken, for a fetched word as well as for a written one: the flag is set if the current line equals VSTART and cleared if it equals VSTOP.
    - The two checks, and the look at DMACON, come two counts before the slot itself: at count `$17` + 4n for the first word of sprite n (as VHPOSR counts; worked out from the code, not measured). A value of SPRxPOS or SPRxCTL written later on the line still counts for this line only through the checks made at the write.
    Source: [WinUAE, custom.cpp lines 9905 to 9985](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9905-L9985), [WinUAE, custom.cpp lines 4097 to 4109](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4097-L4109), [WinUAE, custom.cpp lines 4132 to 4150](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4132-L4150), [WinUAE, custom.cpp lines 10034 to 10056](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10034-L10056).

## How Denise shows a sprite

For each sprite Denise has the two 16-bit data registers, two 16-bit shift registers, the horizontal start value and the armed flag.

On every line, when the sprite is armed and Denise's horizontal dot counter equals HSTART, both data registers are copied into the shift registers. The shift registers then send out one bit each per low resolution dot, bit 15 first, until all 16 are out. They do not start again until the next load.

The data registers are not changed by this. As long as the sprite stays armed and nobody writes new data, the same 16 dots are shown at HSTART on every following line.

The sprite dot size does not follow the bitplane resolution on OCS: a sprite dot is always one low resolution dot (140 ns) wide and one line high.

Sources: HRM chapter 4, "Sprite Hardware Details", "Size of Sprites"; HRM appendix A, "SPRxDATA, SPRxDATB".

### Holding a sprite by switching the fetch off

Clearing SPREN in DMACON stops the fetching, not the showing. What a program sees:

| Moment | What happens |
|--------|--------------|
| SPREN cleared while a sprite is being shown | The sprite stays armed with its last two words. That line is repeated on every following line. |
| SPREN cleared before the sprite has started | Nothing is shown; the sprite was never armed. |
| The line reaches VSTART or VSTOP with SPREN off | Agnus still notes it, but reads no word. After VSTOP the sprite fetches nothing more in this picture, and Denise still shows the held line. |
| SPREN set again between VSTART and VSTOP | Fetching goes on with the next line of data; the pointer did not move in the meantime. The rest of the sprite so comes lower on the screen than it was drawn, and what does not fit before VSTOP is lost: the words read at VSTOP as control words are then picture data. |
| To end the bar | Write SPRxCTL. |

Sources: HRM chapter 4, "Displaying a Sprite", for the repeated line. The rest follows from the checks above, where the DMACON bit is asked for only after the lines have been compared: [WinUAE, custom.cpp lines 9905 to 9976](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9905-L9976). Tested in an emulator only.

### Using a sprite by hand

With sprite fetching off, or for a sprite that the fetch is not using at that moment, the processor or copper can drive a sprite directly:

1. Write the horizontal position to SPRxPOS (and bit 0 of SPRxCTL, which disarms).
2. Write SPRxDATB, then SPRxDATA. The write to SPRxDATA arms the sprite.
3. The 16 dots now appear on every line at that position. Writing new data each line gives a picture; leaving it gives a vertical bar.
4. Write SPRxCTL to switch the sprite off.

A write to SPRxPOS moves the sprite sideways at any time, also while the fetch is using it. Source: HRM chapter 4, "Manual Mode".

!!! info "Not in the Commodore documents"
    - Every time the dot counter equals HSTART while the sprite is armed, the shift registers are loaded again from the data registers, also when they are still sending the dots of an earlier load. Moving HSTART to the right during a line with a write to SPRxPOS therefore shows the sprite a second time on that line.
    - If SPRxDATA or SPRxDATB is written at the very dot where an armed sprite's HSTART matches, the old value is the one loaded and shown.
    - On each line a sprite is shown only after the first write to BPL1DAT on that line, and only inside the horizontal display window. A line on which no bitplane word arrives shows no sprite. On AGA with BRDRSPRT set neither condition applies.
    Source: [WinUAE, drawing.cpp lines 5698 to 5722](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5698-L5722), [WinUAE, drawing.cpp lines 2945 to 2954](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L2945-L2954), [WinUAE, drawing.cpp lines 3927 to 3936](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3927-L3936), [WinUAE, drawing.cpp lines 3278 to 3294](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3278-L3294).

!!! info "Not in the Commodore documents"
    - A sprite is neither drawn nor tested for collisions where Denise blanks the picture, in the horizontal and in the vertical blank. A sprite armed by hand before the first visible line simply appears on that line.
    - On OCS and ECS, for a word that Denise receives in slot H (count as in VHPOSR), HSTART compared with the dot counter:

        | Written | Takes effect |
        |---------|--------------|
        | SPRxPOS, SPRxCTL | At dot 2H - 7 the old position is compared first and then the new one. After that only the new one counts. |
        | SPRxDATA, SPRxDATB, the 16 dots | A sprite that starts at dot 2H - 8 still shows the old word, from 2H - 7 on the new one. |
        | SPRxDATA, the arming | A sprite that was not armed can start from dot 2H - 6 on, but one with HSTART = 2H - 5 is missed on this line. |

    Source: [WinUAE, drawing.cpp lines 7427 to 7446](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L7427-L7446), [WinUAE, drawing.cpp lines 5574 to 5578](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5574-L5578), [WinUAE, drawing.cpp lines 4047 to 4085](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4047-L4085), [WinUAE, drawing.cpp lines 4326 to 4340](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4326-L4340), [WinUAE, drawing.cpp lines 2923 to 2954](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L2923-L2954), [WinUAE, drawing.cpp lines 5479 to 5489](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L5479-L5489). The dot numbers were worked out from the order of the steps in that code; they are not measured.

Not known: whether a real machine shows a sprite armed by hand inside the vertical blank. A test on a machine whose output is recorded from line 0 on would settle it.

## Colours

The sprites use the upper half of the colour table, COLOR16-COLOR31, in pairs.

| Sprites | Number 0 | Number 1 | Number 2 | Number 3 |
|---------|----------|----------|----------|----------|
| 0 and 1 | transparent | COLOR17 | COLOR18 | COLOR19 |
| 2 and 3 | transparent | COLOR21 | COLOR22 | COLOR23 |
| 4 and 5 | transparent | COLOR25 | COLOR26 | COLOR27 |
| 6 and 7 | transparent | COLOR29 | COLOR30 | COLOR31 |

COLOR16, 20, 24 and 28 are never shown by a single sprite. A transparent dot shows whatever is behind: a sprite with a higher number, a playfield, or the background.

Source: HRM chapter 4, "Sprite Color", figure 4-6, table 4-6.

On AGA the colour number of a sprite dot is 8 bits: the upper 4 bits come from BPLCON4 (ESPRM for even sprites, OSPRM for odd sprites and for attached pairs) and the lower 4 bits are as on the older chips. The reset value 1 in both fields gives colours 16-31 as before. Source: AA spec, BPLCON4.

## Attached sprites

Two sprites of one pair (1 with 0, 3 with 2, 5 with 4, 7 with 6) can be joined to give 15 colours. The ATT bit, bit 7 of SPRxCTL, is set in the odd sprite. Both sprites are given the same position and height.

The four bits of a dot form one number:

| Bit of the number | Comes from |
|-------------------|------------|
| 3 | odd sprite, word B |
| 2 | odd sprite, word A |
| 1 | even sprite, word B |
| 0 | even sprite, word A |

Number 0 is transparent. Numbers 1 to 15 show COLOR17 to COLOR31 (colour 16 + number).

The two sprites still move on their own. Where they do not cover each other, the missing two bits count as 0: the even sprite alone shows COLOR17-COLOR19, and the odd sprite alone shows COLOR20, COLOR24 or COLOR28 (numbers 4, 8, 12).

Sources: HRM chapter 4, "Attached Sprites", tables 4-4, 4-5, 4-7; "SPR0CTL".

On the older chips the manual says the ATT bit is valid only in odd sprites. On AGA attached sprites work at every sprite resolution (AA spec section 1).

!!! info "Not in the Commodore documents"
    - Only bit 7 of the odd sprite's SPRxCTL is looked at. The same bit in an even sprite's SPRxCTL does nothing.
    - The bit is looked at when it is written, so a program can make or end an attached pair in the middle of the screen by writing the odd sprite's SPRxCTL. That write also disarms the odd sprite until its SPRxDATA is written again.
    - When a pair is not attached and both sprites have a dot at the same place, the even sprite's colour is shown. When the even sprite's dot is transparent, the odd sprite's colour is shown.
    - On AGA an unattached even sprite takes its upper colour bits from ESPRM and an unattached odd sprite from OSPRM; an attached pair uses OSPRM.
    Source: [WinUAE, drawing.cpp lines 2995 to 2995](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L2995-L2995), [WinUAE, drawing.cpp lines 4729 to 4790](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L4729-L4790).

## Priority

Among sprites the order is fixed: sprite 0 is in front of all others, sprite 7 is behind all others. Where two sprites both have a dot that is not transparent, the lower number is seen.

Against the playfields the sprites count as four pairs (0-1, 2-3, 4-5, 6-7). BPLCON2 puts each playfield in front of, between or behind the pairs. The table and the bits are on the [Denise](index.md#priority) page, with the case of two playfields.

A sprite dot is always one low resolution dot, also over a high resolution picture. There it covers two bitplane dots, and the question "who is in front" is answered for each of the two on its own: one half of a sprite dot can be hidden and the other half shown.

In hold-and-modify a sprite covers the dot, but the colour that the next dot starts from is that of the bitplanes under it. So a sprite can move over such a picture without leaving false colours to its right.

Sources: HRM chapter 4, "Sprite Priority", "Overlapped Sprites"; HRM chapter 7, "Fixed Sprite Priorities", "How Sprites are Grouped".

## Collisions

Denise reports sprite pair against sprite pair, and sprite pair against the odd or even bitplanes, in CLXDAT. The even sprite of each pair always takes part; the odd sprite takes part when its ENSP bit in CLXCON is set. The registers and the odd cases are on the [Denise](index.md#collisions) page.

## What ECS adds

- SPRxCTL bit 4 (SHSH1): in SuperHires, HSTART can be set in 70 ns steps, half a low resolution dot. Bit 3 (35 ns) is named but not built.
- In SuperHires the sprite colours 16-19 must be written to COLOR16-COLOR31 in the mixed form described on the [Denise](index.md) page under "SuperHires colours on the ECS Denise".

Source: HRM appendix C, "SuperHires 70ns Sprite Positioning", "SuperHires Mode and the Denise Color Registers".

## What AGA adds

### Sprite dot width

SPRES1 and SPRES0, bits 7 and 6 of BPLCON3, set the dot width of all eight sprites together.

| SPRES1 | SPRES0 | Sprite dot width |
|--------|--------|------------------|
| 0 | 0 | As ECS: 140 ns when the bitplanes are low or high resolution, 70 ns when they are SuperHires |
| 0 | 1 | 140 ns (low resolution) |
| 1 | 0 | 70 ns (high resolution) |
| 1 | 1 | 35 ns (SuperHires) |

Source: AA spec, BPLCON3, SPRES table. The table's first row is printed as "ECS defaults (LORES,HIRES=140ns,SHRES=70ns)".

### Sprite width in dots

SPAGEM (bit 3) and SPR32 (bit 2) of FMODE set how many bits each fetch loads into SPRxDATA and SPRxDATB.

| SPAGEM | SPR32 | Dots per sprite line | Bytes the pointer moves per fetch |
|--------|-------|----------------------|------------------------------------|
| 0 | 0 | 16 | 2 |
| 0 | 1 | 32 | 4 |
| 1 | 0 | 32 | 4 |
| 1 | 1 | 64 | 8 |

Source: AA spec, FMODE entry.

!!! info "Not in the Commodore documents"
    With 32-bit or 64-bit sprite fetches every fetch moves the pointer by 4 or 8 bytes, control words included. Of a control fetch only the first 16 bits (the word at the lowest address) are used: the first fetch gives SPRxPOS, the second SPRxCTL, and the rest of each fetch is thrown away. So in memory the list is: SPRxPOS at offset 0, SPRxCTL at offset 4 (32-bit) or 8 (64-bit), then for each line word A and word B, each 4 or 8 bytes long, highest byte first.

    With 16-bit fetches on AGA the 16 dots of a sprite line are shown as on the older chips.
    Source: [WinUAE, custom.cpp lines 12245 to 12305](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L12245-L12305).

### Finer position and taller range

- SPRxCTL bit 4 (SH1) is the 70 ns step and bit 3 (SH0) the 35 ns step of HSTART. Both work at every resolution.
- SPRxCTL bit 6 (SV9) and bit 5 (EV9) give a tenth bit to the first and last line.

Source: AA spec, SPRxCTL entry and "Horizontal Comparators".

### Scan doubling

SSCAN2, bit 15 of FMODE, switches sprite scan doubling on, for showing a 15 kHz picture on a 31 kHz monitor. Then:

- Lisa ignores the top horizontal bit SH10 (bit 7 of SPRxPOS) when comparing positions.
- Alice uses that bit as a per-sprite switch: 1 = this sprite is scan doubled.
- For a doubled sprite, on lines where bit 0 of the sprite's first line equals bit 0 of the line counter, the fetch goes on as usual. On the other lines nothing is fetched and Lisa shows the data of the line before again.
- The first and last line of a sprite must then both be odd or both even.

Source: AA spec section 2, "Sprites", and SPRxPOS entry.

### Sprites in the border

BRDRSPRT, bit 1 of BPLCON3, shows sprites outside the display window. It acts only while ECSENA (bit 0 of BPLCON0) is 1. Source: AA spec, BPLCON3 and section 2 "Compatibility".

## Sources

- **HRM**: Amiga Hardware Reference Manual, third edition, as web pages.
    - Chapter 4, Sprite Hardware, start: <https://amigadev.grimore.org/Hardware_Manual_guide/node00ae.html>. Pages used: "What are Sprites?" (node00af), "Screen Position" and its three parts (node00b1 to node00b4), "Size of Sprites" (node00b5), "Shape of Sprites" (node00b6), "Sprite Color" (node00b7), "Building the Data Structure" and the control and data word pages (node00b9 to node00bd), "Displaying a Sprite" (node00be to node00c0), "Moving a Sprite" (node00c1), "Creating Additional Sprites" and "Sprite Priority" (node00c2, node00c3), "Reusing Sprite DMA Channels" (node00c4), "Overlapped Sprites" (node00c5), "Attached Sprites" (node00c6), "Manual Mode" (node00c7), "Sprite Hardware Details" (node00c8), the register summaries (node00cb to node00d1).
    - Chapter 3, "Defining the Size of the Display Window" (node006f) and "Maximum Display Window Size" (node0085).
    - Chapter 6, "Blitter Operations and System DMA": <https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html>
    - Chapter 7, "Fixed Sprite Priorities" (node0156) and "How Sprites are Grouped" (node0157).
    - Appendix A: "SPRxCTL, SPRxPOS" <https://amigadev.grimore.org/Hardware_Manual_guide/node003f.html>, "SPRxDATA, SPRxDATB" (node0040), "SPRxPTH, SPRxPTL" (node0041).
    - Appendix B, register summary in address order: <https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html>
    - Appendix C, "SuperHires 70ns Sprite Positioning": <https://amigadev.grimore.org/Hardware_Manual_guide/node00a5.html>, and "SuperHires Mode and the Denise Color Registers" (node00a4).
- **AA spec**: "Specification for the Advanced Amiga Chip Set (AA)", a Commodore document as retyped and passed around in 1993; it has typing errors and one missing page. <https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc>
- **vAmigaTS**: test programs for the Amiga with photos of real machines, by Dirk Hoffmann. Read at the commit of the links: [vAmigaTS, Denise/Sprites/align/spralign](https://github.com/dirkwhoffmann/vAmigaTS/tree/119af0adc097a93ce5b6d3bfd30f72efd44f0fa8/Denise/Sprites/align/spralign).
- The boxes headed "Not in the Commodore documents" hold details taken from working technical reference code, as described on [How facts are sourced](../../about/sourcing.md).
