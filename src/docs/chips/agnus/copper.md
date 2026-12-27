# Copper

The copper is a small processor inside [Agnus](index.md). It reads a list of two-word instructions from chip memory and can do three things: write a value to a custom chip register, wait until the video beam has reached a position, and skip one instruction if the beam has reached a position. Programs use it to change registers at exact places on the screen.

Short names used for sources:

- **HRM** = Amiga Hardware Reference Manual, third edition, as web pages. Each mention links to the page used.
- **AA spec** = Commodore's specification for the Advanced Amiga (AA) chip set, retyped text.

Links are under [Sources](#sources). Register addresses are given as the low 9 bits; add $DFF000.

## Registers

| Register | Address | Access | Chip sets | Meaning |
|----------|---------|--------|-----------|---------|
| COPCON | $02E | write | all | Control: one bit, CDANG |
| COP1LCH | $080 | write | all | Start address of list 1, high bits (3 on original chips, 5 on enhanced chips and Alice) |
| COP1LCL | $082 | write | all | Start address of list 1, low bits 15-1 |
| COP2LCH | $084 | write | all | Start address of list 2, high bits |
| COP2LCL | $086 | write | all | Start address of list 2, low bits 15-1 |
| COPJMP1 | $088 | strobe | all | Any access makes the copper go on from the address in COP1LC |
| COPJMP2 | $08A | strobe | all | Any access makes the copper go on from the address in COP2LC |
| COPINS | $08C | write | all | Not a register a program uses. Agnus puts this address on the register address bus each time the copper fetches an instruction word for itself. |

Sources: [HRM appendix A, COP1LCH](https://amigadev.grimore.org/Hardware_Manual_guide/node0028.html), [COPCON](https://amigadev.grimore.org/Hardware_Manual_guide/node0029.html), [COPINS](https://amigadev.grimore.org/Hardware_Manual_guide/node002a.html), [COPJMP1](https://amigadev.grimore.org/Hardware_Manual_guide/node002b.html).

The copper is switched on and off by DMACON bit 7 (COPEN) together with bit 9 (DMAEN); see [Beam counters and memory access](beam-and-dma.md#dmacon-which-channels-may-fetch).

### COPCON, $02E

| Bit | Name | Meaning |
|-----|------|---------|
| 15-2 | | not used |
| 1 | CDANG | "Copper danger". Widens the set of registers the copper may write, see [Which registers a MOVE may write](#which-registers-a-move-may-write). Cleared by reset. |
| 0 | | not used |

### The location registers and the program counter

COP1LC and COP2LC are start addresses. They do not change while the copper runs. The copper has its own program counter with no address of its own. It is loaded from a location register in two cases ([HRM chapter 2, Location Registers](https://amigadev.grimore.org/Hardware_Manual_guide/node0050.html), [Jump Strobe Address](https://amigadev.grimore.org/Hardware_Manual_guide/node0051.html)):

- when COPJMP1 or COPJMP2 is hit, by the processor or by a copper MOVE to that address;
- once every picture, from COP1LC, in the vertical blank, whatever the copper is doing at that time.

After each word fetched, the program counter goes up by 2.

The manual's own start-up example hits the strobe with a read (`MOVE.W COPJMP1(a1),d0`), so a read works as well as a write ([HRM chapter 2, Starting the Copper After Reset](https://amigadev.grimore.org/Hardware_Manual_guide/node0056.html)).

About the moment of the restart in the vertical blank, the manual words it two ways on one page: "at the start of each vertical blanking interval" and "when the end of vertical blanking occurs" (HRM chapter 2, Location Registers). Appendix A says "at the beginning of each vertical blank time".

!!! info "Not in the Commodore documents"
    The restart happens when the line counter goes back to line 0, which is the start of the vertical blank. It works like a hit on COPJMP1 made by the chip itself. The exact slots are under [Timing](#timing).
    Source: [WinUAE, custom.cpp line 11444](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L11444-L11444), [WinUAE, custom.cpp lines 3110 to 3126](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3110-L3126).

After power-on the location registers and the program counter hold no known value. A program must load COP1LC or COP2LC and hit its strobe before it sets COPEN (HRM appendix A, COPINS).

## The three instructions

Every instruction is two 16-bit words, stored one after the other, high byte first as always on the 68000. The copper always fetches both. The first word is called IR1, the second IR2.

How the kind is told:

| IR1 bit 0 | IR2 bit 0 | Instruction |
|-----------|-----------|-------------|
| 0 | any | MOVE |
| 1 | 0 | WAIT |
| 1 | 1 | SKIP |

Bit by bit ([HRM chapter 2, Summary of Copper Instructions](https://amigadev.grimore.org/Hardware_Manual_guide/node005f.html), table 2-2; the same table is in HRM appendix A, COPINS):

| Bit | MOVE IR1 | MOVE IR2 | WAIT IR1 | WAIT IR2 | SKIP IR1 | SKIP IR2 |
|-----|----------|----------|----------|----------|----------|----------|
| 15 | not used, 0 | RD15 | VP7 | BFD | VP7 | BFD |
| 14 | not used, 0 | RD14 | VP6 | VE6 | VP6 | VE6 |
| 13 | not used, 0 | RD13 | VP5 | VE5 | VP5 | VE5 |
| 12 | not used, 0 | RD12 | VP4 | VE4 | VP4 | VE4 |
| 11 | not used, 0 | RD11 | VP3 | VE3 | VP3 | VE3 |
| 10 | not used, 0 | RD10 | VP2 | VE2 | VP2 | VE2 |
| 9 | not used, 0 | RD9 | VP1 | VE1 | VP1 | VE1 |
| 8 | DA8 | RD8 | VP0 | VE0 | VP0 | VE0 |
| 7 | DA7 | RD7 | HP8 | HE8 | HP8 | HE8 |
| 6 | DA6 | RD6 | HP7 | HE7 | HP7 | HE7 |
| 5 | DA5 | RD5 | HP6 | HE6 | HP6 | HE6 |
| 4 | DA4 | RD4 | HP5 | HE5 | HP5 | HE5 |
| 3 | DA3 | RD3 | HP4 | HE4 | HP4 | HE4 |
| 2 | DA2 | RD2 | HP3 | HE3 | HP3 | HE3 |
| 1 | DA1 | RD1 | HP2 | HE2 | HP2 | HE2 |
| 0 | 0 | RD0 | 1 | 0 | 1 | 1 |

- DA8-DA1: the register address, bits 8 to 1. IR1 of a MOVE is simply the register's low 9 address bits, for example $0180 for COLOR00.
- RD15-RD0: the 16-bit value to write.
- VP7-VP0: line number to compare with, low 8 bits.
- HP8-HP2: horizontal count to compare with. It is on the same scale as the low byte of VHPOSR (colour clocks), but the lowest bit (HP1) is missing, so the copper sees the line in steps of 2 colour clocks = 4 low resolution dots = 8 high resolution dots.
- VE6-VE0, HE8-HE2: compare enable bits. A 1 means "this bit takes part in the compare".
- BFD: "blitter finished disable". 1 = the blitter does not matter. 0 = also wait until the blitter has finished.

### MOVE

Writes the value in IR2 to the register named in IR1. The value goes straight from memory to the register in the slot in which IR2 is fetched; Agnus puts the register address on the register address bus in that slot instead of COPINS (HRM appendix A, COPINS).

Example from the manual: `$00E0,$0002` writes $0002 to BPL1PTH ([HRM chapter 2, The MOVE Instruction](https://amigadev.grimore.org/Hardware_Manual_guide/node004a.html)).

#### Which registers a MOVE may write

| Register address | Original chips, CDANG = 0 | Original chips, CDANG = 1 | Enhanced chips and Alice, CDANG = 0 | Enhanced chips and Alice, CDANG = 1 |
|------------------|---------------------------|---------------------------|-------------------------------------|-------------------------------------|
| $000-$03E | no | no | no | yes |
| $040-$07E (the blitter registers, DSKSYNC) | no | yes | no | yes |
| $080-$1FE | yes | yes | yes | yes |

Sources and where they disagree:

- [HRM chapter 2, Control Register](https://amigadev.grimore.org/Hardware_Manual_guide/node0052.html): always $80 and up; $40-$7E only with CDANG; $00-$3E never. [HRM appendix B](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html) marks the registers the same way.
- HRM chapter 2, The MOVE Instruction gives other limits on the same subject: "$20 or above" always, "$10 to $20" with CDANG, below $10 never. This does not fit the other two places.
- [HRM appendix C, Interpretational Differences](https://amigadev.grimore.org/Hardware_Manual_guide/node00ac.html): on enhanced chips with CDANG set the copper can reach every register. Its sentence about CDANG clear ("can access the address range from $DFF03E through $DFF07E") does not fit either.
- AA spec, COPCON entry: with CDANG = 1 all registers; with CDANG = 0 only addresses above $7E; "on old chips access to only RGA>3E if CDANG=1".

!!! info "Not in the Commodore documents"
    The table above is the rule that holds: the limit is $80 with CDANG clear; with CDANG set it is $40 on original chips and there is no limit on enhanced chips and Alice. A MOVE to a register that is not allowed is not carried out, and the copper then stops fetching. It stays stopped until the next jump strobe or the next vertical blank restart.
    Source: [WinUAE, custom.cpp lines 2953 to 2965](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2953-L2965), [WinUAE, custom.cpp lines 9434 to 9451](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9434-L9451).

### WAIT

The copper stops fetching until the beam position is equal to or past the position in IR1. While it waits it uses no memory slots ([HRM chapter 2, The WAIT Instruction](https://amigadev.grimore.org/Hardware_Manual_guide/node004b.html)).

The compare, as the manual describes it ([HRM chapter 2, Copper Loops and Branches and Comparison Enable](https://amigadev.grimore.org/Hardware_Manual_guide/node005a.html)): the position bits in IR1 and the beam counter bits are compared only where the enable bit in IR2 is 1. The line bit 7 is always compared, because its enable bit place is taken by BFD. The wait ends when the masked beam value is greater than or equal to the masked value in IR1, with the line as the high part and the horizontal count as the low part.

!!! info "Not in the Commodore documents"
    The exact compare, with V = low 8 bits of the line counter and H = horizontal count in colour clocks (bit 0 dropped):

    1. VM = VE6-VE0 with bit 7 added as 1. HM = HE8-HE2 (the low byte of IR2 with bit 0 cleared).
    2. If (V and VM) is less than (VP and VM): not reached.
    3. If (V and VM) is greater than (VP and VM): reached.
    4. If they are equal: reached when (H and HM) is greater than or equal to (HP and HM).
    5. If BFD = 0 and the blitter is busy, the result is "not reached" in cases 3 and 4.

    Only the low 8 bits of the line counter are used. Lines 256 and up look like lines 0 and up again.

    Source: [WinUAE, custom.cpp lines 4435 to 4463](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L4435-L4463), [WinUAE, custom.cpp lines 9306 to 9310](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9306-L9310).

Things that follow from this (HRM chapter 2, The WAIT Instruction and [Vertical Beam Position](https://amigadev.grimore.org/Hardware_Manual_guide/node004d.html)):

- A WAIT for a position that has already passed ends at once.
- `$FFFF,$FFFE` waits for line 255, horizontal count $FE. The horizontal counter never gets past $E2 (or $E3), so on line 255 it is not reached; and on lines 256 and up the low 8 bits of the line are smaller than 255. The copper stays there until the restart in the vertical blank. This is the usual end of a list.
- To do something on a line past 255: first wait for the end of line 255, then wait for the line number minus 256. An NTSC picture has lines 256 to 261 (262 in a long picture) there, a PAL picture lines 256 to 311 (312).
- `$9601,$FF00`: wait for line 150, any horizontal position.
- The horizontal counter runs from $00 to $E2. The manual counts "113 positions" for the copper.

### SKIP

If the beam position is equal to or past the position in IR1, the next instruction is skipped. The compare is the same as for WAIT, with the same mask bits and the same BFD bit ([HRM chapter 2, The SKIP Instruction](https://amigadev.grimore.org/Hardware_Manual_guide/node0059.html)).

Example from the manual: `$6401,$FF01` skips the next instruction if the line is 100 or more.

!!! info "Not in the Commodore documents"
    - The compare for a SKIP is made at the moment the first word of the next instruction is fetched.
    - The skipped instruction is still fetched, both words, and takes its normal time. What is dropped is the register write of a MOVE. If the instruction after a SKIP is a WAIT or another SKIP, it is carried out as usual.

    Source: [WinUAE, custom.cpp lines 9453 to 9463](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9453-L9463), [WinUAE, custom.cpp lines 9312 to 9316](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9312-L9316).

SKIP and the two jump strobes together make loops: the copper writes COPJMP1 or COPJMP2 with a MOVE to jump back, and a SKIP in front of that MOVE ends the loop. The manual's example makes an interrupt every 16 lines this way and needs two loops, one for lines below 128 and one for lines from 128, because line bit 7 cannot be masked ([HRM chapter 2, A Copper Loop Example](https://amigadev.grimore.org/Hardware_Manual_guide/node005b.html)).

### BFD and the blitter

With BFD = 0 in a WAIT, the copper goes on only when the position is reached and the blitter has finished (the BBUSY bit in DMACONR is 0). This lets a copper list start one blitter job after the other. It needs CDANG = 1 so that the copper may write the blitter registers ([HRM chapter 2, Using the Copper with the Blitter](https://amigadev.grimore.org/Hardware_Manual_guide/node005d.html)).

## Timing

The copper fetches one word per turn and gets a turn every second colour clock. It ranks above the blitter and the processor and below everything else: memory refresh, disk, sound, sprites and bitplanes ([HRM chapter 2, About the Copper](https://amigadev.grimore.org/Hardware_Manual_guide/node0048.html); [HRM chapter 6, Blitter Operations and System DMA](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html)).

What the manual says about the time each instruction takes:

| Instruction | Fetches | Colour clocks | Source |
|-------------|---------|---------------|--------|
| MOVE | 2 | 4 | [HRM chapter 2, What is a Copper Instruction?](https://amigadev.grimore.org/Hardware_Manual_guide/node0049.html); note under HRM figure 6-9 |
| SKIP | 2 | 4 | HRM chapter 2, What is a Copper Instruction? |
| WAIT | 3 (two fetches and one more to wake up) | 6 | same; note under HRM figure 6-9 |

One colour clock is about 280 ns, so a MOVE takes about 1.1 microseconds and 8 low resolution dots pass on the screen for each MOVE.

The manual says the copper asks for the bus "only during odd-numbered memory cycles" and that refresh, disk, sound, sprites and most low resolution bitplane fetches use the even ones. The slot chart in the same manual numbers the slots the other way round: there the fixed fetches sit on odd numbers. Only the fact that they never share a slot matters; see [Memory access slots](../../components/memory-access-slots.md).

!!! info "Not in the Commodore documents"
    Slot numbers here are the horizontal count as VHPOSR shows it.

    - The copper uses even slots only. It makes up its mind in the odd slot before.
    - It gets its slot only when no bitplane or other fetch has taken it. With four high resolution planes, or with planes 5 and 6 in low resolution on the slots it wants, it has to wait for a free even slot. A WAIT is also tested only on such free turns.
    - MOVE: IR1 in one even slot, IR2 in the next even slot, and the register is written in that second slot. The next instruction starts in the even slot after that. 4 colour clocks in all, as the manual says.
    - WAIT that is already true: IR1, IR2, then two more turns with no fetch, then the first word of the next instruction. That is 8 colour clocks from first word to first word, where the manual says 6. The position is tested in the second turn after IR2, 6 colour clocks after IR1 was fetched.
    - WAIT that has to wait: the position is tested on every turn. The first word of the next instruction is fetched in the turn after the one in which the test came true.
    - SKIP: the same as a WAIT that is already true: 8 colour clocks from its first word to the first word of the next instruction, where the manual says 4.
    - The sources for the 8 colour clocks are in "How long WAIT and SKIP take" below.
    - A hit on COPJMP1 or COPJMP2, and the restart in the vertical blank, work the same way: whatever the copper was doing is dropped, one slot is taken without use, and the first word at the new address is fetched in the turn after.
    - When COPEN is cleared the copper stops where it is and goes on from there when COPEN is set again. It does not start from COP1LC by itself until the next vertical blank.

### How long WAIT and SKIP take

The manual and the reference code differ.

- **The manual.** Chapter 2 says MOVE and SKIP need two memory cycles each, and because the copper asks only for every second cycle that is four cycle times; WAIT needs three memory cycles and six cycle times, one of them "to wake up" ([What is a Copper Instruction?](https://amigadev.grimore.org/Hardware_Manual_guide/node0049.html)). The note under figure 6-9 says the same for MOVE (4 slots) and WAIT (6 slots). So: MOVE 4, SKIP 4, WAIT 6 colour clocks.
- **WinUAE.** MOVE: first word, second word, and the first word of the next instruction in the turn after, 4 colour clocks. WAIT and SKIP: first word, second word, one turn in which nothing is fetched, one turn in which the position is tested (WAIT) or the copper is simply started again (SKIP), and then the first word of the next instruction. That is 8 colour clocks from first word to first word for a SKIP and for a WAIT whose position has already passed. The SKIP makes its compare in that last turn, as the next first word is fetched ([custom.cpp, lines 9382-9475](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9382-L9475)).
- **FS-UAE.** The same routine, the same timing ([custom.cpp, lines 9516-9609](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L9516-L9609)).
- **What the search found.** The copper of the Minimig, a rebuild of the chips in programmable logic whose author timed it against a real Amiga, has the same four steps: fetch 1, fetch 2, then two more copper turns for WAIT and for SKIP, the first of them unused. Its notes say that SKIP and a WAIT that is already true have the same timing and take 4 copper turns, which is 8 colour clocks, and that the timing was changed in 2008 to "real Amiga timing behaviour" ([agnus_copper.v, notes at the top and at the WAITSKIP1 state](https://github.com/rkrajnc/minimig-mist/blob/master/rtl/minimig/agnus_copper.v)). No page with a logic analyser trace of a real Agnus was found.
- **Value used here.** MOVE 4 colour clocks, SKIP 8, WAIT at least 8. Both programs and the hardware rebuild agree, and all three were set against real machines. The manual's "6" for WAIT counts the three turns up to the test and leaves out the turn after it; its "4" for SKIP fits no source found.

## Interlace

In an interlaced display the two pictures need different bitplane start addresses, so they need two lists. The copper always restarts from COP1LC. The usual way is an interrupt handler that writes the address of the other list into COP1LC once per picture, after the copper has started and before the next vertical blank ([HRM chapter 2, Using the Copper In Interlaced Mode](https://amigadev.grimore.org/Hardware_Manual_guide/node005c.html)). The LOF bit in VPOSR tells which picture is being drawn.

## The copper and interrupts

The copper has no interrupt of its own that fires by itself. A list asks for one by a MOVE of $8010 to INTREQ ($09C): bit 15 = set, bit 4 = COPER ([HRM chapter 2, The Copper and the 680x0](https://amigadev.grimore.org/Hardware_Manual_guide/node005e.html)). The interrupt registers are on the [Paula](../paula/index.md) page.

## Limits

- The list must lie in chip memory, at an even address (HRM chapter 2, About the Copper).
- The copper can write registers but cannot read anything and cannot write memory. It can change memory only by starting the blitter.
- Positions have 8 line bits and a horizontal step of 2 colour clocks.
- There is no stop instruction. A list ends with a WAIT that never comes true ([HRM chapter 2, Stopping the Copper](https://amigadev.grimore.org/Hardware_Manual_guide/node0057.html)).
- Between two writes by MOVE at least 4 colour clocks pass, so at most 56 MOVEs fit on one line of 227 colour clocks, fewer when bitplane fetches take the copper's slots (worked out from the timing above).
- Alice changes nothing in the instructions. Its location registers have 5 high bits, and CDANG works as on the enhanced chips (AA spec, COPCON and COP1LCH entries).

Not known:

- What the copper does when a WAIT uses BFD = 0 and the blitter finishes in the same slot in which the position is tested. A test program on a real machine settles it.
- Whether the copper's register write and a processor write to the same register in neighbouring slots can disturb each other. The manuals do not say.

## Sources

- Amiga Hardware Reference Manual, third edition, as web pages:
    - [Chapter 2, Coprocessor Hardware](https://amigadev.grimore.org/Hardware_Manual_guide/node0047.html), all its pages as linked in the text
    - [Chapter 6, Blitter Operations and System DMA](https://amigadev.grimore.org/Hardware_Manual_guide/node012b.html) and [figure 6-9](https://amigadev.grimore.org/Hardware_Manual_guide/node02d4.html) (the note "Copper Data Move instruction require 4 slots. Copper Data Wait instruction require 6 slots.")
    - [Appendix A, COPCON](https://amigadev.grimore.org/Hardware_Manual_guide/node0029.html), [COPINS](https://amigadev.grimore.org/Hardware_Manual_guide/node002a.html), [COPJMP1](https://amigadev.grimore.org/Hardware_Manual_guide/node002b.html), [COP1LCH](https://amigadev.grimore.org/Hardware_Manual_guide/node0028.html)
    - [Appendix B](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html): the marks for registers the copper cannot write
    - [Appendix C, Interpretational Differences](https://amigadev.grimore.org/Hardware_Manual_guide/node00ac.html): CDANG on enhanced chips
- [Specification for the Advanced Amiga (AA) chip set, retyped text](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc): COPCON, COPINS and COP1LCH entries.
- Copper timing: reference code [WinUAE custom.cpp, lines 9382-9475](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9382-L9475) and [FS-UAE custom.cpp, lines 9516-9609](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L9516-L9609); [Minimig, agnus_copper.v](https://github.com/rkrajnc/minimig-mist/blob/master/rtl/minimig/agnus_copper.v), a rebuild of the copper in programmable logic.
