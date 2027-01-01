# Motorola 68000 family

Every Amiga from the Amiga 1000 to the Amiga 4000 tower has a processor of the Motorola 68000 family. This page lists the family members that are found on Amiga boards and on Commodore's processor cards, what each one has and lacks, and what a program or a machine model must treat differently.

What the caches of the larger members do, what Kickstart sets in them, and how many clocks the instructions take is on [Caches and clocks](caches-and-clocks.md).

How each instruction works is not repeated here. Motorola's Programmer's Reference Manual (see Sources) is the place for that.

## Family members at a glance

| Part | Address lines | Data lines | Memory management unit | Floating point unit | Caches |
|---|---|---|---|---|---|
| 68000 | 24 (A1-A23) | 16 | none | none | none |
| 68010 | 24 (A1-A23) | 16 | none | none | none (a "loop mode" for two-instruction loops) |
| 68EC020 | 24 | 32 | none inside | separate 68881 or 68882 | 256-byte instruction cache |
| 68020 | 32 | 32 | separate 68851 chip | separate 68881 or 68882 | 256-byte instruction cache |
| 68030 | 32 | 32 | inside | separate 68881 or 68882 | 256-byte instruction cache and 256-byte data cache |
| 68EC030 | 32 | 32 | none; an "access control unit" with two registers in its place | separate 68881 or 68882 | as the 68030 |
| 68040 | 32 | 32 | inside | inside | 4 KB instruction cache and 4 KB data cache |
| 68LC040 | 32 | 32 | inside | none | as the 68040 |
| 68EC040 | 32 | 32 | none; access control registers in its place | none | as the 68040 |
| 68060 | 32 | 32 | inside | inside | 8 KB instruction cache and 8 KB data cache |
| 68LC060 | 32 | 32 | inside | none | as the 68060 |
| 68EC060 | 32 | 32 | none | none | as the 68060 |

Sources for the table, by row:

- 68010: MC68010/MC68012 data sheet, 1985, contents (address bus A1 through A23; loop mode; virtual memory support).
- 68030: MC68030 User's Manual, third edition, section 1 (256-byte instruction cache and 256-byte data cache).
- 68EC030: MC68EC030 User's Manual, 1990 (32-bit address bus A0-A31; access control unit; floating point through the coprocessor interface).
- 68040: M68040 User's Manual, 1993, section 1 (separate memory management units and 4 KB caches for instructions and data).
- 68LC040: MC68LC040 Technical Summary, 1991 (memory management unit kept; every floating-point instruction traps). 68EC040: MC68EC040 User's Manual, 1991 (access control unit; floating-point instructions trap).
- 68060: M68060 User's Manual, 1994, preface and section 1 (two 8 KB caches; "LC" lacks the floating point unit; "EC" lacks both).

!!! info "Not in the Commodore documents"
    The rows for the 68000, the 68EC020 and the 68020 were not checked against a Motorola manual, because those manuals could not be fetched. The 68000 and 68010 have 24 address lines; the 68EC020 is a 68020 with 24 address lines; the 68020 has 32. The 256-byte instruction cache of the 68020 is not from a source that was read. The M68020 User's Manual settles all three rows.

## Which Amiga or card carries which

| Part | Speed | Where | Source |
|---|---|---|---|
| 68000 | 7.16 MHz (NTSC) or 7.09 MHz (PAL) | A1000, A500, A500 Plus, A2000, [A600](../../machines/a600/index.md) | A600 System Schematics; Amiga Hardware Database |
| 68EC020 | 14 MHz (the Amiga Hardware Database prints 14.28 MHz) | [A1200](../../machines/a1200/index.md) | Amiga Hardware Database |
| 68030 with 68881 | 16 MHz | [A3000](../../machines/a3000/index.md) model 16 | A3000 System Schematics |
| 68030 with 68882 | 25 MHz | A3000 model 25, A3000 tower, A3000 Unix models | A3000 System Schematics |
| 68EC030, 68881 or 68882 as an option | 25 MHz | [A4000/030](../../machines/a4000/index.md): on the A3630 card, or soldered to the late boards | Amiga Hardware Database, A3630 and A4000 |
| 68040 or 68LC040 | 25 MHz | A3640 card: A4000/040, A4000 tower, A3000 tower model 040 | Amiga Hardware Database, A3640 |
| 68060 | 50 MHz | A4000 tower as sold by Escom, on a card made by Quikpak | Amiga Hardware Database, A4000T |

Not known: the exact A1200 processor clock for PAL and for NTSC boards. Half of the 28 MHz crystal would give 14.32 MHz (NTSC) and 14.19 MHz (PAL). The A1200 schematic sheet with the clock circuit would settle it.

## The 68881 and 68882

Both are separate floating point chips for the 68020 and 68030. The processor talks to them through its coprocessor interface: an instruction word that starts with the bits 1111 is handed to the chip. Both have eight 80-bit data registers FP0-FP7, a 16-bit control register FPCR, a 32-bit status register FPSR and a 32-bit instruction address register FPIAR; the 68040's unit has the same set. Source: M68000 Family Programmer's Reference Manual, section 1.2. The manual lists one instruction set for both chips (appendix A.5).

A program tells the two apart by the state that FSAVE stores when the chip is idle: 28 bytes on a 68881, 60 bytes on a 68882. A 68040 stores 4 bytes. Kickstart does it that way: a length byte of `$18` means a 68881, any other a 68882. Sources: M68000 Family Programmer's Reference Manual, instruction FSAVE and appendix B; Kickstart 3.1 (40.68) for the Amiga 4000, at `$F80CB8`.

On the Amiga 3000 the floating point chip is selected by [Fat Gary](../fat-gary/index.md). When no coprocessor answers, the 68030 takes the "line 1111 emulator" exception, vector 11 (MC68030 User's Manual, exception vector table and section 10.5.2.2). That is how a program finds out that there is no floating point unit.

The 68040 and 68060 have the unit inside, with only the basic operations built in. On the 68040 the instructions marked "software supported" (sine, cosine, tangent, logarithms and so on) trap, and a library in the operating system works them out. Source: Programmer's Reference Manual, table A-1, note 3.

## Registers the supervisor sees

From the M68000 Family Programmer's Reference Manual, tables 1-1 and 1-2.

| Register | 68000 | 68010 | 68020, 68EC020 | 68030 | 68EC030 | 68040, 68LC040 | 68EC040 |
|---|---|---|---|---|---|---|---|
| SR, status register | yes | yes | yes | yes | yes | yes | yes |
| SSP or ISP, supervisor (interrupt) stack pointer | yes | yes | yes | yes | yes | yes | yes |
| VBR, vector base register | | yes | yes | yes | yes | yes | yes |
| SFC and DFC, function code registers | | yes | yes | yes | yes | yes | yes |
| MSP, master stack pointer | | | yes | yes | yes | yes | yes |
| CACR, cache control register | | | yes | yes | yes | yes | yes |
| CAAR, cache address register | | | yes | yes | yes | | |
| TT0 and TT1, transparent translation | | | | yes | | | |
| AC0 and AC1, access control; ACUSR | | | | | yes | | |
| ITT0, ITT1, DTT0, DTT1 | | | | | | yes | |
| IACR0, IACR1, DACR0, DACR1 | | | | | | | yes |
| CRP, SRP, TC, MMUSR (paged memory management) | | | | yes | | | |
| URP, SRP, TC, MMUSR (paged memory management) | | | | | | yes | |

The 68060 adds PCR, the processor configuration register. Its bits, and those of CACR on each processor, are on [Caches and clocks](caches-and-clocks.md#the-cache-control-register).

Status register bits, 15 to 8: T1, T0, S, M, 0, I2, I1, I0. The 68000 and 68010 have only one trace bit (bit 15) and no M bit. Source: Programmer's Reference Manual, section 1.3.2.

## What differs for software

From the M68000 Family Programmer's Reference Manual, table A-1, unless another source is named.

| Item | 68000 | 68010 | 68020, 68EC020 | 68030, 68EC030 | 68040 and its variants |
|---|---|---|---|---|---|
| MOVE from SR | any program may use it | supervisor only | supervisor only | supervisor only | supervisor only |
| MOVE from CCR | no | yes | yes | yes | yes |
| MOVEC, MOVES, RTD, BKPT | no | yes | yes | yes | yes |
| Bit field instructions (BFxxx), CAS, CAS2, CHK2, CMP2, EXTB, PACK, UNPK, TRAPcc, 32-bit multiply and divide | no | no | yes | yes | yes |
| CALLM, RTM | no | no | yes | no | no |
| Coprocessor instructions (cpGEN and the rest) | no | no | yes | yes | no |
| PMOVE | no | no | with a 68851 | yes | no |
| PLOAD | no | no | no | yes | no |
| PFLUSH | no | no | with a 68851 | yes, but not on the 68EC030 | yes |
| PTEST | no | no | with a 68851 | yes | yes |
| CINV, CPUSH, MOVE16 | no | no | no | no | yes |
| Floating point instructions | no | no | with 68881 or 68882 | with 68881 or 68882 | inside the 68040; not on the 68LC040 and 68EC040 |

More differences that matter to an Amiga program or to a machine model:

- **The upper address byte.** A processor with 24 address lines does not put the top eight bits of an address on the bus, so address $01F80000 reaches the same place as $00F80000. A program that keeps other data in the top byte of a pointer works there and fails on a processor with 32 address lines.
- **Exception stack frame.** The 68000 does not write the word with the frame format and vector offset onto the stack; the 68010 and later do. (Programmer's Reference Manual, notes to ILLEGAL and TRAP.) A handler written for the 68000 that takes a fixed number of bytes off the stack fails on the later parts.
- **Vector base.** From the 68010 on, the exception vector table starts at the address in VBR. (Programmer's Reference Manual, section 1.3.3.)
- **Caches.** A program that writes instructions into memory and then runs them must clear the instruction cache on parts that have one. Chip registers must not be held in the data cache; on the Amiga 3000 the board tells the 68030 not to cache Zorro II I/O addresses (see [Buster](../buster/index.md), line CIIN*).
- **68060.** These are not built in and trap through vector 61 (unimplemented integer instruction) to a software package from Motorola: multiply with a 64-bit result, divide with a 64-bit dividend, CAS2, CHK2, CMP2, CAS on a misaligned operand, and MOVEP. Source: M68060 User's Manual, section 8 and appendix C.

### How Kickstart tells them apart

Kickstart keeps the answer in the byte AttnFlags, at offset `$129` of the exec library base. From version 2.0 on it finds out like this:

1. Write 0 to VBR. On a 68000 that is an illegal instruction, and the search ends there. Otherwise bit 0 is set: at least a 68010.
2. Write `$0A09` to CACR and read it back. On a 68010 that ends the search. Otherwise bit 1 is set: at least a 68020.
3. Bit 9 is still 1: bit 2 is set as well, a 68030. This is FD, "freeze data cache", which a 68020 does not have.
4. Bit 0 is 0 again: bits 2 and 3 are set, a 68040 or 68060. This is the enable bit of the instruction cache, which these keep in another place. Kickstart then [sets the caches and the translation registers up](caches-and-clocks.md#what-kickstart-sets).
5. On a 68040 it tries FSAVE and FRESTORE. If they work, bit 6 is set: the floating point unit inside. On a 68LC040 they take an exception, and the bit stays 0.
6. On the others it writes 0 to the control register FPCR and reads it back. If that works, bit 4 is set: a 68881 or 68882. The length of the state that FSAVE then stores decides bit 5, the 68882.

Steps 5 and 6 are those of Kickstart 3.1. Version 2.04 does not look for floating point on a 68040.

| AttnFlags | Processor |
|---|---|
| `$03` | 68020 or 68EC020 |
| `$07` | 68030 or 68EC030 |
| `$37` | The same with a 68882 |
| `$0F` | 68LC040, or a 68060 with its floating point unit off |
| `$4F` | 68040. Also a 68060 with its floating point unit on under Kickstart 3.1; version 3.1.4 gives `$0F` for it |

So a model of the 68030 must give back the freeze bits of CACR, also when it has no caches. A model of the 68040 must give back 0 in bit 0. If a 68030 does not give the freeze bits back, Kickstart takes it for a 68020, and programs that ask AttnFlags leave parts of the processor alone. The boot program of [Amiga Unix](../../software/amiga-unix.md) then does not clear the two transparent translation registers that Kickstart has set, and its kernel stops with `PANIC: page_sub`.

Of the bits written to CACR, a 68030 gives back `$3313`; the bits that clear a cache always read 0.

Sources: Kickstart 2.04 (37.175) for the Amiga 3000, from `$F80BC8`, 3.1 (40.68) for the Amiga 1200, from `$F80C38`, and for the Amiga 4000, from `$F80C40`; MC68030 User's Manual, section 6.3.1; the boot floppy of Amiga Unix 2.1.

!!! info "Not in the Commodore documents"
    For a machine model the 68EC020 is a 68020 limited to 24 address bits, and a 68040 or 68060 always has 32 address bits.

## The order in which the 68000 touches memory

On most memory this order does not matter. On chip registers it does, because a read or a write has an effect of its own there. These cases differ from what the name of the instruction suggests:

| Instruction | What it does on the bus |
|---|---|
| CLR to memory | Reads the place first, then writes 0 |
| Scc to memory | Reads the byte first, then writes it |
| MOVE from SR to memory | Reads the word first, then writes it |
| ADD, SUB, OR, NEG, CLR with a long word in memory | Reads the high word, then the low word; writes the low word first, then the high word |
| MOVE of a long word to memory | Writes the high word first; with the address mode -(An) the low word first |
| MOVEM from memory to registers | Reads one word more than it was asked for, just after the last one |

For an Amiga this means: a `CLR` on a register with a write-only address also makes a read cycle there, and a long word operation that changes a pair of registers writes the second register first.

Source: counted in the [SingleStepTests 680x0 test files](https://github.com/SingleStepTests/680x0/tree/main/68000/v1), which list every bus cycle of each test: the first 3,000 tests each of CLR, Scc, MOVE from SR, ADD.l, SUB.l, NEG.l and OR.l, and all MOVE.l and MOVEM tests. The files are not a Commodore or Motorola document. How they were made was not checked for this page.

## Sources

- M68000 Family Programmer's Reference Manual, M68000PM/AD Rev. 1, Motorola, 1992: <https://bitsavers.trailing-edge.com/components/motorola/68000/68000/M68000PM_AD_Rev_1_Programmers_Reference_Manual_1992.pdf>. Section 1 and appendix A read. Backs the register table and the instruction table.
- MC68010/MC68012 data sheet, Motorola, May 1985; MC68030 User's Manual, third edition, 1990; MC68EC030 User's Manual, 1990; M68040 User's Manual, 1993; MC68EC040 User's Manual, 1991; MC68LC040 Preliminary Technical Summary, August 1991; M68060 User's Manual, 1994. All from <https://bitsavers.trailing-edge.com/components/motorola/68000/>. Only the contents, the preface and the first section of each were read, to back the rows of the first table.
- A600 System Schematics, Commodore, April 1992: <https://archive.org/details/A600_System_Schematics_1992-04_Commodore>, and A3000 System Schematics, Commodore, April 1990: <https://archive.org/details/a-3000-system-schematics-pn-314677-02-1990-apr>. Text pages read. Back the processors and speeds of those two models.
- Amiga Hardware Database, pages A1200, A4000, A4000T, A3630 and A3640: <https://amiga.resource.cx/mod/a1200.html>, <https://amiga.resource.cx/mod/a4000.html>, <https://amiga.resource.cx/mod/a4000t.html>, <https://amiga.resource.cx/exp/a3630>, <https://amiga.resource.cx/exp/a3640>. Read.
