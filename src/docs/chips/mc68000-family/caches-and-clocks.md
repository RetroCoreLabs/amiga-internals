# Caches and clocks of the 68030, 68040 and 68060

On an Amiga with a fast processor the memory sets the speed. At 25 MHz the plain memory cycle of an Amiga 3000 takes 5 clocks, while a 68040 can finish an instruction in every clock. The caches inside the processor make up for the difference. This page says what each processor has, how a program and the board control it, what Kickstart does with it, and how many clocks the instructions take once they are in the cache.

What the family members are, and how Kickstart tells them apart, is on the [68000 family page](index.md).

## What a cache does

![A read goes to the cache first. If the cache has the address, the processor goes on without the bus. If not, the 68040 reads a whole line of 16 bytes from memory and keeps it. Chip registers and I/O must not be kept: the board or the processor's own registers mark them, and such a read always goes out to the bus.](../../assets/figures/processor-caches.svg)

| | 68030 | 68040 | 68060 |
|---|---|---|---|
| Instruction cache | 256 bytes | 4 KB | 8 KB |
| Data cache | 256 bytes | 4 KB | 8 KB |
| Lines of 16 bytes | 16 | 64 sets of 4 | 128 sets of 4 |
| Places where a line can be | one | four | four |
| Read on a miss | one longword, or the line in a burst | always the whole line | always the whole line |
| Found by | the address the program uses | the address after the MMU | the address after the MMU |
| A write goes to memory | always | always, or later ("copyback"), set for each page | as the 68040 |

"After the MMU" matters to an operating system: the caches of a 68030 must be cleared when another program gets the same addresses. Those of a 68040 and 68060 need not be. The branch cache of the 68060 does have to be cleared: it works with the addresses the program uses.

A reset switches the caches off. On the 68040 and 68060 it does not empty them, so start code must clear them before it switches them on.

Sources: MC68030 User's Manual, section 6.1; M68040 User's Manual, sections 4.1 to 4.3; M68060 User's Manual, sections 5.1, 5.2, 5.4 and 5.11.

## The cache control register

CACR is read and written with MOVEC. Each processor has its own bits. On the 68030 and 68060, bits that are not listed read 0.

### 68030

| Bit | Name | Meaning when 1 |
|---|---|---|
| 13 | WA | A write that misses also takes its place in the data cache |
| 12 | DBE | Fill a data line in a burst |
| 11 | CD | Clear the data cache. Always reads 0 |
| 10 | CED | Clear one entry of the data cache, the one that CAAR names. Always reads 0 |
| 9 | FD | Freeze the data cache: a miss changes nothing in it |
| 8 | ED | Data cache on |
| 4 | IBE | Fill an instruction line in a burst |
| 3 | CI | Clear the instruction cache. Always reads 0 |
| 2 | CEI | Clear one entry of the instruction cache. Always reads 0 |
| 1 | FI | Freeze the instruction cache |
| 0 | EI | Instruction cache on |

Source: MC68030 User's Manual, section 6.3.1.

### 68040

| Bit | Name | Meaning when 1 |
|---|---|---|
| 31 | DE | Data cache on |
| 15 | IE | Instruction cache on |

Source: M68040 User's Manual, figure 4-4.

!!! info "Not in the Commodore documents"
    Motorola's manual calls the other bits undefined. Kickstart depends on bit 0 reading 0: it tells a 68040 from a 68030 by that bit, which a 68030 gives back. What the other bits read on a real chip is not known from these sources.
    Source: Kickstart 3.1 (40.68) for the Amiga 4000, from `$F80C48`.

The caches are cleared with their own instructions, for one line, one page or everything: CINV empties, CPUSH first writes to memory what is newer in the cache.

### 68060

| Bit | Name | Meaning when 1 |
|---|---|---|
| 31 | EDC | Data cache on |
| 30 | NAD | A miss brings nothing into the data cache |
| 29 | ESB | Store buffer on: up to four writes wait for the bus while the program goes on |
| 28 | DPI | CPUSH leaves the lines in the data cache |
| 27 | FOC | Use half of the data cache |
| 23 | EBC | [Branch cache](#68060-two-instructions-in-one-clock) on |
| 22 | CABC | Clear the branch cache. Always reads 0 |
| 21 | CUBC | Clear its entries of user programs. Always reads 0 |
| 15 | EIC | Instruction cache on |
| 14 | NAI | A miss brings nothing into the instruction cache |
| 13 | FIC | Use half of the instruction cache |

The 68060 has a second control register, PCR:

| Bits | Name | Meaning |
|---|---|---|
| 31-16 | | `$0430` on a full 68060 |
| 15-8 | | Revision of the chip |
| 7 | EDEBUG | Show what happens inside on idle bus cycles |
| 1 | DFP | 1 = floating point unit off; its instructions then take the line F exception |
| 0 | ESS | 1 = two instructions in one clock. **0 after a reset** |

Sources: M68060 User's Manual, figures 5-5 and 3-5 with their text.

## What must not be cached

A chip register can change by itself, and reading it can have an effect. So its value may not come from a cache. There are two ways to say that.

**The board says it, for each access.** The 68030 has the input CIIN. Whoever answers the address pulls it low, and the processor keeps nothing of that read. The processor slot of the Amiga 3000 has this line too: a card in the slot that holds something which must not be cached pulls it low. Buster uses it for Zorro II:

| Select | CIIN | Cached? |
|---|---|---|
| Zorro II memory | high | yes |
| Zorro II I/O | low | no |

Buster also passes on the line with which a Zorro III card forbids caching. The 68030 looks at CIIN on reads only: with WA set in CACR, a write can still put a longword of an I/O address in the data cache.

**The processor's own registers say it, for a part of the addresses.** The 68030 has two of them (TT0, TT1), the 68040 and 68060 have four: DTT0 and DTT1 for data, ITT0 and ITT1 for instructions. In the last four, bits 6 and 5 are the cache mode:

| Bits 6-5 | Cache mode |
|---|---|
| 00 | Cached, every write goes to memory |
| 01 | Cached, a write stays in the cache until its place is needed for another line (copyback) |
| 10 | Not cached, accesses in exactly the order of the program |
| 11 | Not cached |

On the 68040 and 68060 with the MMU in use, every page has the same two bits in its table entry. On the 68030 a page has one bit that forbids caching.

A device that writes to memory itself (a disk controller with DMA, the Blitter) is a third matter: the cache may hold the old contents. A driver must clear the lines before it reads what the device has written, and must push them out of a copyback cache before the device reads.

Not known: which addresses Fat Gary marks with CIIN. Its specification, or the signal on a running board, would settle it.

Not known: whether the processor slot of the Amiga 4000 has CIIN at the same pin. The same 68040 card, the A3640, is used in the Amiga 3000T and in the Amiga 4000, so the two slots agree in every line that card uses; whether CIIN is one of them was not read. The sheet of the Amiga 4000 schematic with the connector of the slot would settle it.

Sources: MC68030 User's Manual, sections 5.7.1 and 6.1; The A3000 Local Bus Expansion Slot Specification, "Cache Control"; Fat Buster II specification (see [Buster](../buster/index.md)); M68040 User's Manual, sections 3 and 4.3.

## What Kickstart sets

Kickstart 3.1 writes the same value to CACR on every processor, `$0000A009`. What it means depends on who reads it:

| Processor | Bits that count | Result |
|---|---|---|
| 68020, 68EC020 | 0 and 3 | Instruction cache on and cleared |
| 68030 | 0, 3 and 13 | Instruction cache on and cleared; WA set; data cache still off |
| 68040 | 15 | Instruction cache on; **data cache off** |
| 68060 | 15 and 13 | Instruction cache on, half of it at first; **data cache off** |

On a 68040 or 68060 it first clears both caches with CINV and sets the four translation registers:

| Register | Value | Meaning |
|---|---|---|
| DTT0 | `$0000C040` | Data at `$00000000`-`$00FFFFFF`: not cached, in order. That is all of chip memory, Zorro II, the CIAs and the custom chips |
| DTT1 | `$00FFC000` | Data at all other addresses: may be cached |
| ITT0, ITT1 | `$00FFC000` | Instructions at all addresses: may be cached |

So chip memory and the chip registers stay out of the data cache of a 68040 whatever the board says, and instructions may be cached from everywhere.

Kickstart leaves two things off that make a large difference: the data cache of the 68040 and 68060, and everything that is new in the 68060. As long as the data cache is off, a program that runs from fast memory reads its data at the speed of the memory.

!!! info "Not in the Commodore documents"
    All values on this page are from Kickstart 3.1 (40.68) for the Amiga 4000: the value for CACR at `$F80C8C`, CINV at `$F80C6E`, the translation registers from `$F80C70`. Version 3.1.4 (46.143) sets the same values, from `$F80CF6`, and looks at the length of the floating point state from `$F80D28`.
    Source: the two ROMs.

### What the Workbench disk switches on

The data cache is switched on by `SetPatch`, the first command in the start file of a Workbench disk, or it stays off. CACR after the Workbench has come up from the Install disk, on an Amiga 4000:

| Started | 68040 | 68060 |
|---|---|---|
| Kickstart 3.1, no disk | `$00008000` | `$00008000` |
| Workbench 3.1 | `$80008000` | does not start, see below |
| Workbench 3.1, `68040.library` taken away | `$80008000` | `$80008000` |
| Workbench 3.1, `SetPatch` taken out of the start file | `$00008000` | |
| Kickstart and Workbench 3.1.4 | `$00008000` | `$00008000` |

- **Workbench 3.1: `SetPatch` does it by itself.** The value is the same with `68040.library` on the disk and without it, and the data cache stays off when `SetPatch` does not run.
- **Workbench 3.1.4: the data cache stays off.** Its `SetPatch` names `68040.library` and `68060.library`, and the disks of 3.1.4 hold neither.
- **Nothing that is new in the 68060 is switched on by either.** Bit 0 of PCR stays 0, so the 68060 runs one instruction at a time, and the store buffer (bit 29 of CACR) and the branch cache (bit 23) stay off. Something else has to switch them on. `SetPatch` of 3.1.4 asks for a `68060.library`; none of the Workbench disks of 3.0, 3.1 and 3.1.4 holds one. Not known: what such a library writes. The disk of a card with a 68060 would show it.

Where the library for the 68040 is: `Libs/68040.library` on the Install disk of Workbench 3.0 (43,428 bytes) and of Workbench 3.1 (43,888 bytes). No Kickstart ROM from 1.0 to 3.1.4 holds it.

**Commodore's `68040.library` does not run on a 68060.** Kickstart 3.1 takes the 68060 for a 68040, so `SetPatch` loads the library. The library runs PTESTR (A0), the word `$F568`; the instruction behind it is MOVEC MMUSR,D1, `$4E7A $1805`. The 68060 has neither the instruction nor the register (M68060 User's Manual, section 11.1.2.2.4), and takes an exception at the first. The machine starts again, meets the same instruction, and so on without end; the screen stays black. With the file taken off the disk, the same disk starts the Workbench on a 68060.

!!! info "Not in the Commodore documents"
    The values in the table, and the two instructions, were seen by running the ROMs and the disks on a model of the Amiga 4000. The model sets DFP before Kickstart starts (see the next section).
    Motorola's manual names two different exceptions for PTEST on a 68060: the illegal instruction exception in section 11.1.2.2.4, and the one for an F-line instruction it does not know, vector 11, in section 8.2.4. The model takes vector 11. Not known: which of the two a real 68060 takes.

### Kickstart 3.1 and the floating point unit of the 68060

Kickstart 3.1 takes a 68060 for a 68040, and cannot run with its floating point unit switched on. When it makes a task, it puts a floating point state of 4 bytes on the stack, the empty state of a 68040 or 68882. FRESTORE on a 68060 always takes 12 bytes. The task then starts at a wrong address.

Version 3.1.4 looks how many bytes FSAVE has written, and uses the unit only when there are 4. So it leaves that of a 68060 alone by itself.

With DFP set in PCR, FSAVE takes an exception in Kickstart's own search, and Kickstart decides that there is no floating point unit and stays away from it. So Kickstart 3.1 runs on a 68060 when something sets that bit before it starts. Not known: whether the cards with a 68060 do it this way. The start code of such a card would show it.

!!! info "Not in the Commodore documents"
    Motorola's manual says that DFP is 0 after a reset (figure 3-5) and that each state is three longwords (section 6.7). That Kickstart 3.1 fails for this reason was seen by running it on a model of the 68060.

## How many clocks an instruction takes

The table is for instructions that are in the instruction cache.

- 68030: memory answers in two clocks and the data cache is off. A read that the data cache has takes one clock less.
- 68040 and 68060: memory operands are in the data cache. For the 68040 the number is that of the stage that takes longest (see below).
- The times for multiply and divide on the 68030, and for DIVU.W on the 68060, are the longest possible.

| Instruction | 68030 | 68040 | 68060 |
|---|---|---|---|
| MOVE.L D1,D2 | 2 | 1 | 1 |
| ADD.L D1,D2 | 2 | 1 | 1 |
| MOVE.L (A0),D2 | 5 | 1 | 1 |
| ADD.L D1,(A0) | 6 | 1 | 1 |
| LEA (8,A0),A1 | 4 | 2 | 1 |
| MULU.W D1,D0 | 28 | 14 | 2 |
| MULU.L D1,D0 | 46 | 20 | 2 |
| DIVU.W D1,D0 | 44 | 27 | 22 |
| DIVU.L D1,D0 | 80 | 44 | 38 |

Sources: MC68030 User's Manual, section 11.6; M68040 User's Manual, section 10; M68060 User's Manual, section 10.

The numbers must not simply be added up, because all three work on several instructions at once.

### 68030: head and tail

Each instruction has a "head", clocks at its start that need no bus, and a "tail", clocks at its end in which only the bus is still busy. The tail of one runs at the same time as the head of the next. The time of a row of instructions is the sum, less the smaller of each tail and the head behind it (section 11.3).

### 68040: three stages

The integer unit works like a belt with six places. Three of them decide the time: work out the address, fetch the operand, execute. An instruction that is slow in the first of these can hide behind one that is slow in the last. So an address that takes long to work out costs nothing extra just behind a multiplication. This does not hold for an address with an index: there the two places wait for each other.

A MOVE16 straight behind another MOVE16 takes 8 clocks more in two of the places (note to the table in section 10.5). A loop that copies with single MOVE16 instructions and other work between them does not pay this.

The floating point unit has three places of its own and goes on beside the integer unit. A program that puts other instructions between its floating point instructions gets those for nothing.

Source: M68040 User's Manual, sections 2.1, 10.1, 10.2 and 10.7. Figure 10-2 there adds up to 7 clocks, while the text beside it says eight; the rules give 7.

### 68060: two instructions in one clock

![The fetch unit of the 68060 reads instructions from the cache, asks the branch cache where to go on, and puts them in a buffer. From there pairs go into two pipelines. The first takes every instruction, the second only simple ones that do not need the result of the first. Both pipelines start at most one access to memory in a clock between them.](../../assets/figures/mc68060-pipelines.svg)

The 68060 has two pipelines. Two instructions that follow each other run together when all of this is true:

1. ESS in PCR is 1.
2. The first instruction allows a partner. Multiply, divide, SWAP, EXG, MOVEM and some others do not.
3. The second pipeline can run the second instruction. It takes the simple ones: moves, additions, logic, compares, shifts. Its address may not be relative to the program counter, and not in the full format with a base displacement.
4. At most one of the two has an operand in memory.
5. The second does not need a register that the first one changes. Two exceptions: `MOVE.L` into a register that the next instruction uses as data, not in an address; and a long result in a data register that is stored with `MOVE.L` at once.

| Two instructions | Together? |
|---|---|
| `ADD.L D0,D1` and `ADD.L D2,D3` | yes |
| `MOVE.L (A0),D0` and `ADD.L D0,D1` | yes |
| `ADD.L D1,D0` and `MOVE.L D0,(A0)` | yes |
| `ADD.W D1,D0` and `MOVE.L D0,(A0)` | no, only half of the register is new |
| `MOVE.L (A0),D0` and `MOVE.L (A1),D1` | no, both use memory |
| `ASL.L #1,D0` and `ADD.L D0,D1` | no, the second needs the result |
| `ADD.L D0,D1` and `SWAP D2` | no, SWAP runs in the first pipeline only |

An address register needs time to settle. An instruction that uses a register in an address, straight after another one has changed it, waits 2 clocks. As an index it waits 3 when the index is a word or is scaled by 2 or 8, and 2 otherwise. After a load from memory the wait is 1. There is no wait after LEA, MOVEQ, CLR.L, `MOVE.L` with a constant, and after the address modes (An)+ and -(An); an index that is a word or scaled by 2 or 8 still waits 3 after these.

An operand that is not **aligned** costs extra, also when it is in the cache: 1 clock to read it, 2 to write it or to read and write it in one instruction. A word is aligned at an even address, a longword at an address that divides by 4, a double precision number by 8, and an extended precision number by 4 (section 10.2).

The **branch cache** remembers for 256 branches whether they were taken and where to. For Bcc: a taken branch that it predicts right costs no clock. A branch that is not in it costs 3 clocks when it goes back, and 7 when it goes forward and is taken. A wrong guess costs 7. It works only while EBC in CACR is 1.

Neither is on after a reset. Kickstart 3.1 sets neither, and the kernel of [amigaux 1.1.6](../../software/amiga-unix-amigaux.md) switches both normal caches on but not these two.

Sources: M68060 User's Manual, sections 1.4, 5.11, 10.1, 10.2 and 10.11 (table 10-17). The setting of Unix was read from the registers of a running model of an Amiga 4000.

### What the board does to these numbers

A miss costs the memory time of the board. On an Amiga 3000 or 4000 with [RAMSEY](../ramsey/index.md) in its plain mode, one longword takes 5 clocks of the 25 MHz board:

| Read | Board clocks | 68040 at 25 MHz | 68060 at 50 MHz |
|---|---|---|---|
| In the cache | 0 | 1 clock | 1 clock |
| One longword, not cached | 5 | 5 clocks | 10 clocks |
| A line, no burst | 4 × 5 = 20 | 20 clocks | 40 clocks |
| A line, as a burst (RAMSEY's burst mode, static column memory) | 5 + 3 × 2 = 11 | 11 clocks | 22 clocks |

The table is worked out from RAMSEY's cycle times; that the first longword of a burst takes the full 5 clocks is part of that working out. Not in it: the time that the processor card adds, and the 2 clocks that a 68060 adds itself on a miss (M68060 User's Manual, section 10.3.4).

So with the data cache off, every read of data costs 5 board clocks or more, whatever the processor. That is the difference the library for the processor makes.

## What a model in software needs

- CACR must give back only the bits that the processor has. With bits 0 and 9 given back, Kickstart takes a 68040 for a 68030, leaves out the set-up above, and then meets instructions and exception frames that it does not expect.
- PCR must read `$0430` in its upper half and have ESS at 0 after a reset.
- A program that forgets to clear the instruction cache works on a model without caches and fails on the real machine. The other way round is rare.
- FSAVE must write the state of the right chip. When idle: 28 bytes on a 68881, 60 on a 68882, 4 on a 68040. A 68060 always writes 12.

## Sources

- MC68030 Enhanced 32-Bit Microprocessor User's Manual, third edition, Motorola, 1990: <https://bitsavers.trailing-edge.com/components/motorola/68000/>. Sections 5.7, 6 and 11 read.
- M68040 User's Manual, Motorola: <https://www.nxp.com/docs/en/reference-manual/MC68040UM.pdf>. Sections 3, 4, 9 and 10 read.
- M68060 User's Manual, Motorola: <https://www.nxp.com/docs/en/data-sheet/MC68060UM.pdf>. Sections 1, 3, 5, 6.7 and 10 read.
- M68000 Family Programmer's Reference Manual: FSAVE, and the state frames in appendix B. Link on the [family page](index.md#sources).
- The A3000 Local Bus Expansion Slot Specification, revision 2.0, Commodore-Amiga, 16 July 1991: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga3k/docs/a3kcpu.pdf>.
- Kickstart 3.1 (40.68) and 3.1.4 (46.143) for the Amiga 4000: the places are named in the text.
