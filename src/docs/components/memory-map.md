# Memory map

The 68000 in the Amiga 1000, 500 and 2000 has 24 address lines, so it sees 16 MB: `$000000` to `$FFFFFF`. This page says what answers at each address on each of the three models, and what is still not settled.

The machine pages give the board each column stands for: [Amiga 1000](../machines/a1000/index.md), [Amiga 500](../machines/a500/index.md), [Amiga 2000](../machines/a2000/index.md). What the overlay line does to the low addresses after a reset is on [Reset and overlay](reset-and-overlay.md).

## The map Commodore printed

Commodore gives one map for all three models. Source for the whole table: Amiga Hardware Reference Manual, Appendix D, "A1000, A500 and A2000 Memory Map" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html)).

| From | To | Size | What Commodore says is there |
|---|---|---|---|
| `$000000` | `$03FFFF` | 256 KB | Chip RAM. All of the chip RAM of an Amiga 1000 as sold; first quarter MB on the 500 and 2000 |
| `$040000` | `$07FFFF` | 256 KB | Chip RAM, second 256 KB on the 500 and 2000 |
| `$080000` | `$0FFFFF` | 512 KB | "Extended" chip RAM, up to 1 MB, on a 2000 with the newer Agnus |
| `$100000` | `$1FFFFF` | 1 MB | Reserved |
| `$200000` | `$9FFFFF` | 8 MB | Main Autoconfig space. Expansion memory cards are placed here |
| `$A00000` | `$BEFFFF` | | Reserved |
| `$BFD000` | `$BFDF00` | | 8520 CIA-B. Even byte addresses only. The third hex digit from the right picks one of 16 registers |
| `$BFE001` | `$BFEF01` | | 8520 CIA-A. Odd byte addresses only. Same register digit |
| `$C00000` | `$DFEFFF` | | Reserved, with the four parts below |
| `$C00000` | `$D7FFFF` | 1.5 MB | Slow memory inside the machine, "on some systems" |
| `$D80000` | `$DBFFFF` | 256 KB | Reserved |
| `$DC0000` | `$DCFFFF` | 64 KB | Battery clock chip, "not accessible on all systems" |
| `$DFF000` | `$DFFFFF` | 4 KB | Custom chip registers |
| `$E00000` | `$E7FFFF` | 512 KB | Reserved |
| `$E80000` | `$E8FFFF` | 64 KB | Autoconfig space. A card shows up here before the system gives it its final address |
| `$E90000` | `$EFFFFF` | 448 KB | Second Autoconfig space, mostly for cards of 64 KB with registers and no memory |
| `$F00000` | `$FBFFFF` | 768 KB | Reserved |
| `$FC0000` | `$FFFFFF` | 256 KB | System ROM (Kickstart), 256 KB |

The only address a program may count on is `$000004`, which holds the address of the Exec library base (same source, [introduction to Appendix D](https://amigadev.grimore.org/Hardware_Manual_guide/node00d2.html)).

The printed map is what programs were told to expect. It leaves out what the address decoder on each board really does with the "reserved" areas. The sections below add what other Commodore documents say about that.

## Model by model, side by side

"-" means nothing on the board answers there as sold. A source code after each cell points at the list under the table.

| Area | Amiga 1000 | Amiga 500, Agnus 8370 or 8371 (board rev 3 and 5) | Amiga 500 rev 6 and later, Amiga 500 Plus (Agnus 8372A or 8375) | Amiga 2000 model A | Amiga 2000 model B |
|---|---|---|---|---|---|
| Chip RAM as sold | 256 KB at `$000000` [H1] | 512 KB at `$000000` [T1] | 500: 512 KB. 500 Plus: 1 MB at `$000000` [R1] | 512 KB at `$000000` [R2] | 512 KB at `$000000`; 1 MB when the board is set up for the newer Agnus [H3][R2] |
| Most chip RAM | 512 KB, with the 256 KB cartridge in the front [H2][W1] | 512 KB [H2] | 1 MB on the 500 [H2]; 2 MB on the 500 Plus [R1] | 512 KB [R2] | 1 MB with Agnus 8372A [H2][H3] |
| Slow RAM at `$C00000` | - | 512 KB when the A501 cartridge is in the trapdoor [T1][T2] | 500: as on the left, or moved into chip RAM [W2]. 500 Plus: trapdoor memory becomes chip RAM [R1] | - on the board itself. The 512 KB of this model sits on a card in the processor slot [R2]; its address is not known | 512 KB on the board, switched on by a jumper [T3] |
| Fast RAM `$200000`-`$9FFFFF` | Cards on the 86-pin edge [H1] | Cards on the 86-pin edge [H1] | Same | Cards in the 100-pin slots [H1] | Cards in the 100-pin slots [H1] |
| CIA chips | `$BFD000`, `$BFE001` [H1] | Same | Same | Same. The decoder gives the 6800-type cycle to all of `$A00000`-`$BFFFFF` [T4] | Same |
| Battery clock | - [T1] | `$DC0000`, only with the A501 in place [T5] | 500: as on the left. 500 Plus: on the board [R1] | On the board [T5]. The decoder listing puts it at `$D80000`-`$DBFFFF` [T4]; see below | On the board, `$DC0000` [T5] |
| Custom chip registers | `$DFF000` [H1] | `$DFF000` [H1] | Same | `$DFF000` [H1] | `$DFF000` [H1] |
| Autoconfig | `$E80000` [H1] | Same | Same | Same | Same |
| ROM | 256 KB of write-protected RAM at `$FC0000` holding Kickstart, and a small start ROM [W1] | 256 KB ROM at `$FC0000` [H1] | 500: 256 KB ROM. 500 Plus: Kickstart 2.04, a 512 KB ROM [R1][H4] | ROM, selected for `$F80000`-`$FFFFFF` [T4] | ROM at `$FC0000` [H1] |

Sources for the table:

- [H1] Amiga Hardware Reference Manual, Appendix D ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html)) and chapter 1, "System Expandability and Adaptability" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0007.html)).
- [H2] Amiga Hardware Reference Manual, chapter 1, "Amiga Memory System", Table 1-1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)).
- [H3] Amiga Hardware Reference Manual, Appendix C, "New Memory Limits" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node009b.html)).
- [H4] Amiga Hardware Reference Manual, chapter 1, "Components of the Amiga" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0003.html)): 512 KB of system ROM, 256 KB up to Kickstart 1.3.
- [T1] A500/A2000 Technical Reference Manual, section 1, "A500 RAM Expansion" ([scan](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual)).
- [T2] Same manual, section 1, "Internal RAM Expansion on the A500".
- [T3] Same manual, section 7.4, "List of B2000 Motherboard Jumpers".
- [T4] Same manual, section 7.3, "A2000 PAL Equations". The listing is marked preliminary and is for the model A board.
- [T5] Same manual, section 7.1, "Clock/Calendar Information".
- [R1] Amiga Hardware Database, [A500](https://amiga.resource.cx/mod/a500.html).
- [R2] Amiga Hardware Database, [A2000](https://amiga.resource.cx/mod/a2000.html).
- [W1] Wikipedia, [Amiga 1000](https://en.wikipedia.org/wiki/Amiga_1000).
- [W2] Wikipedia, [Amiga 500](https://en.wikipedia.org/wiki/Amiga_500), section "Memory".

## Chip RAM

Chip RAM starts at `$000000`. It is the only memory the custom chips can reach by themselves.

- Agnus 8361 and 8367 (Amiga 1000, Amiga 2000 model A) and Fat Agnus 8370 and 8371 reach 512 KB. Source: Amiga Hardware Reference Manual, chapter 1, "Amiga Memory System" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)).
- Fat Agnus 8372A reaches 1 MB. Same source.
- The pointer registers of the chips show the same limit. With the original chips the high word of each pointer has 3 used bits (19 address bits, 512 KB); with the enhanced chips it has 5 used bits. Source: Amiga Hardware Reference Manual, Appendix C, "Other ECS Modifications" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00ab.html)).
- On the Fat Agnus 8370 the memory address bus has 9 lines, used twice per access (row, then column), which gives 18 bits of word address: 256 K words, 512 KB. Line `RAS0*` picks the lower 512 KB and `RAS1*` the upper 512 KB. `RAS1*` is used only for a processor access with address line A19 high, never for an access by the chip itself. Source: A500/A2000 Technical Reference Manual, section 6, Table 6-1 and "DMA Channel Functions".

So on a board with the 8370 or 8371 the "upper 512 KB" bank is memory the processor can use and the chips cannot. That bank is the slow RAM of the next section.

!!! info "Not in the Commodore documents"
    Chip RAM repeats through all of `$000000`-`$1FFFFF`: 512 KB is seen four times, 1 MB twice. One exception: a board with the 1 MB Agnus, 512 KB of chip RAM and no slow RAM, with its jumper set for 1 MB of chip RAM, has nothing at `$080000`-`$0FFFFF` and `$180000`-`$1FFFFF`.

    Source: [WinUAE, memory.cpp lines 2907 to 2931](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L2907-L2931).

!!! info "Not in the Commodore documents"
    With a 1 MB Agnus (8372A), 512 KB of chip RAM and 512 KB of slow RAM, the chips reach the slow RAM as the second half megabyte: a chip pointer of `$080000`-`$0FFFFF` reads and writes the same memory the processor sees at `$C00000`-`$C7FFFF`. The processor still sees only the first 512 KB as chip RAM.

    Source: [WinUAE, memory.cpp lines 2538 to 2568](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L2538-L2568).

No real Amiga has more than 2 MB of chip RAM. How emulators offer 4 and 8 MB: [Chip memory above 2 MB](chip-memory-above-2mb.md).

## Slow RAM

Slow RAM is memory at `$C00000` that only the processor uses, but that is wired to the same memory control as chip RAM. When the custom chips hold the chip memory bus, the processor has to wait for slow RAM as well. That is why it is called slow. Source: Amiga Hardware Reference Manual, chapter 1, "Amiga Memory System" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)); A500/A2000 Technical Reference Manual, section 1, "Internal RAM Expansion on the A500".

- Commodore's map gives slow RAM the range `$C00000`-`$D7FFFF`, which is 1.5 MB.
- As sold, an Amiga 500 with the A501 cartridge and an Amiga 2000 model B have 512 KB of it: `$C00000`-`$C7FFFF`.
- On the model B a jumper (J101 in the manual's list) picks which processor address line Fat Agnus gets as its highest one: A23, the normal setting, or A19. The manual says the 8370 needs A23 to handle the memory at `$C00000`. Source: A500/A2000 Technical Reference Manual, section 7.4.

Put together with the chip RAM section: with the jumper on A23, a processor access to `$C00000` reaches the upper bank (`RAS1*`); with the jumper on A19, the same bank is reached at `$080000` and a chip that can address 1 MB can use it as chip RAM. The second half of that sentence is worked out from the two manual statements, not printed in either.

### The largest size: 1.5 MB or 1.75 MB

The manual and the reference code differ on where slow RAM may end.

- **The manual.** Appendix D gives slow RAM `$C00000`-`$D7FFFF`, 1.5 MB, and marks `$D80000`-`$DBFFFF` "Reserved. Do not use." ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html)).
- **WinUAE.** It takes five sizes: none, 512 KB, 1 MB, 1.5 MB and 1.75 MB ([main.cpp, lines 546-554](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/main.cpp#L546-L554)). The memory is placed from `$C00000` upward and is cut off after 28 blocks of 64 KB, which is `$DBFFFF`. With the advanced chip set, or with a processor that has 32 address lines, it is cut off at 1.5 MB ([memory.cpp, lines 3247-3258](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3247-L3258)). A board with a Fat Gary, a Ramsey or a hard disk port on it is also held to 1.5 MB (main.cpp, same lines).
- **FS-UAE.** The same sizes and the same limits ([main.cpp, lines 562-570](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/main.cpp#L562-L570); [memory.cpp, lines 3242-3253](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3242-L3253)).
- **What the search found.** Cards with 1.75 MB of slow RAM were sold, under the rounded name "1.8 MB". The RocTec RM2MC for the Amiga 500 can be set to 0.5, 1.0, 1.5, 1.8 or 2.0 MB, and its jumper note says that without the chip RAM jumper it gives at most 1.8 MB of slow memory; it needs an adapter in the Gary socket for anything above 512 KB ([Big Book of Amiga Hardware, RM2MC](https://www.bigbookofamigahardware.com/bboah/product.aspx?id=1992)). The reason for the adapter is in Commodore's own Gary specification: Gary by itself selects expansion RAM only for `$C00000`-`$C7FFFF` ([A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt), "Address Decoding"). No page was found that measures the top address on a real card; 1.75 MB from `$C00000` ends at `$DBFFFF`, just below the clock chip at `$DC0000`.
- **Value used here.** 1.75 MB, `$C00000`-`$DBFFFF`, on a machine with the original or enhanced chip set and a 68000. Both programs allow it and real cards reached it. 1.5 MB (`$D7FFFF`) is the most that Commodore's map allows for, and no Commodore board carries more than 512 KB.

!!! info "Not in the Commodore documents"
    Slow RAM can be up to 1.75 MB: `$C00000`-`$DBFFFF`. It starts at `$C00000` and is not repeated. Sources: the two program links and the card page in the list above.

## CIA area

The two 8520 chips are selected when the top three address lines read binary 101, that is `$A00000`-`$BFFFFF`. Inside that area:

- CIA-A is selected when A12 is low and A13 is high. It sits on data lines D7-D0, so it is read and written on odd byte addresses.
- CIA-B is selected when A13 is low and A12 is high. It sits on data lines D15-D8, so it is on even byte addresses.
- Address lines A11, A10, A9, A8 pick the register (0 to 15).
- All other address lines are not looked at.

As bit patterns: CIA-A is `101x xxxx xx01 rrrr xxxx xxx1` and CIA-B is `101x xxxx xx10 rrrr xxxx xxx0`. (The manual prints the last bit of the two patterns the other way round, which does not fit its own addresses `$BFE001` and `$BFD000` or its data line statement; the patterns here follow the addresses.) Programs are told to use only `$BFEr01` for CIA-A and `$BFDr00` for CIA-B, with byte accesses.

Source: Amiga Hardware Reference Manual, Appendix F, "Hardware Connection Details" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node014b.html)). The model A decoder listing agrees on the area: it answers with `VPA` for `$A00000`-`$BFFFFF` (A500/A2000 Technical Reference Manual, section 7.3).

Because so few lines are decoded, each CIA repeats through the whole 2 MB area wherever its select line is low.

| Address | Register | CIA-A (`$BFEr01`) | CIA-B (`$BFDr00`) |
|---|---|---|---|
| r = 0 | PRA | `$BFE001` | `$BFD000` |
| r = 1 | PRB | `$BFE101` | `$BFD100` |
| r = 2 | DDRA | `$BFE201` | `$BFD200` |
| r = 3 | DDRB | `$BFE301` | `$BFD300` |
| r = 4 | Timer A low | `$BFE401` | `$BFD400` |
| r = 5 | Timer A high | `$BFE501` | `$BFD500` |
| r = 6 | Timer B low | `$BFE601` | `$BFD600` |
| r = 7 | Timer B high | `$BFE701` | `$BFD700` |
| r = 8 | Event counter, bits 7-0 | `$BFE801` | `$BFD800` |
| r = 9 | Event counter, bits 15-8 | `$BFE901` | `$BFD900` |
| r = A | Event counter, bits 23-16 | `$BFEA01` | `$BFDA00` |
| r = B | Not used | `$BFEB01` | `$BFDB00` |
| r = C | Serial data | `$BFEC01` | `$BFDC00` |
| r = D | Interrupt control | `$BFED01` | `$BFDD00` |
| r = E | Control A | `$BFEE01` | `$BFDE00` |
| r = F | Control B | `$BFEF01` | `$BFDF00` |

Source: Amiga Hardware Reference Manual, Appendix F ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html)).

!!! info "Not in the Commodore documents"
    The decoder looks only at A13 and A12 inside `$A00000`-`$BFFFFF`, on all three models:

    | A13 | A12 | Selected |
    |---|---|---|
    | 0 | 0 | Both chips at once |
    | 0 | 1 | CIA-B |
    | 1 | 0 | CIA-A |
    | 1 | 1 | Neither |

    A byte write reaches every selected chip whether the address is odd or even, because the 68000 puts the byte on both halves of the data bus. A byte read gives CIA-A on an odd address and CIA-B on an even address. A read of the byte that the selected chip does not drive, or of an address that selects neither chip, gives the matching half of the instruction word the 68000 fetched last. A word read with both selected gives CIA-B in the high byte and CIA-A in the low byte.

    Source: [WinUAE, cia.cpp lines 2651 to 2738](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2651-L2738), [WinUAE, cia.cpp lines 2876 to 2885](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L2876-L2885).

## Custom chip registers and their repeats

The registers are at `$DFF000`-`$DFF1FE`, one 16-bit register every 2 bytes. The chips are told which register is meant by the 8-line register address bus RGA8-RGA1, so only address lines A8-A1 pick the register. Source: Amiga Hardware Reference Manual, Appendix J, pin lists ([Fat Agnus](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html), [Paula](https://amigadev.grimore.org/Hardware_Manual_guide/node023d.html)); Appendix B gives the register list.

Two Commodore statements show that the registers answer at more places than `$DFF000`:

- On an Amiga 500 without the A501 cartridge, the addresses of the clock chip (`$DC0000`) "access the custom chip registers", and a program that looks for the clock must take care not to change a chip register by accident. Source: A500/A2000 Technical Reference Manual, section 7.1, "Clock Warning".
- The model A decoder listing turns on the register bus (`RGAE`) for processor accesses in `$C00000`-`$CFFFFF`, `$D00000`-`$D7FFFF` and `$DC0000`-`$DFFFFF`. Source: same manual, section 7.3. The scan text of this listing is poor; the three ranges are read from the comments beside the equations.

!!! info "Not in the Commodore documents"
    Only address lines A8-A1 pick the register, so the registers repeat every `$200` bytes: address `a` in the area reaches the same register as `$DFF000 + (a AND $1FE)`. Where they answer:

    - Amiga 1000: all of `$C00000`-`$DFFFFF`.
    - Amiga 2000 model A: the same, except `$D80000`-`$DBFFFF`, which is the clock chip.
    - Amiga 500, Amiga 500 Plus, Amiga 2000 model B: `$C00000`-`$D7FFFF` where no slow RAM is fitted, and `$DE0000`-`$DFFFFF`. Nothing answers in `$D80000`-`$DDFFFF`, apart from slow RAM reaching up to `$DBFFFF` and the clock chip at `$DC0000`.

    Sources: [WinUAE memory.cpp, lines 3222-3226](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3226) and [lines 3271-3283](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3271-L3283); [FS-UAE memory.cpp, lines 3217-3221](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3217-L3221) and [lines 3266-3278](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3266-L3278).

### `$DC0000` on an Amiga 500 without the clock card

The manual and the reference code differ.

- **The manual.** The A500/A2000 Technical Reference Manual, section 7.1, "Clock Warning", says that on an Amiga 500 without the A501 the clock addresses reach the custom chip registers. The Hardware Reference Manual, Appendix D, says only that the clock at `$DC0000`-`$DCFFFF` is "not accessable on all systems" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html)).
- **WinUAE.** It first lets the chip registers answer in all of `$C00000`-`$DFFFFF`. Then, for every board that is not an Amiga 1000 and does not have the Amiga 2000 model A clock, it takes `$D80000`-`$DDFFFF` away again, so that nothing answers there. The clock chip is put at `$DC0000`-`$DCFFFF` only when the machine has one ([memory.cpp, lines 3222-3226](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3222-L3226) and [lines 3271-3283](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3271-L3283)). So on an Amiga 500 without the card, a read of `$DC0000` gives what an empty address gives and a write does nothing.
- **FS-UAE.** The same ([memory.cpp, lines 3217-3221](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3217-L3221) and [lines 3266-3278](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3266-L3278)).
- **What the search found.** Three things, and they do not all point the same way.
    - Commodore's Gary specification gives Gary two outputs for the clock (read enable and write enable) that are separate from its output for the chip registers, and it lists a decode named "non auto config for RTC" beside the chip register bank. Gary gets only address lines A23-A17, so it cannot tell `$DC0000` from `$DD0000`; its clock area has to be at least 128 KB wide ([A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt), pin list and "Address Decoding"). This fits the programs: Gary sends the clock addresses to the clock lines, and with no clock chip on them nothing answers. The specification prints the range of that decode as "D80000-DB0000", which does not include `$DC0000`, so it does not settle the point by itself.
    - The maker of the ACA500plus accelerator writes in its register list that `$DC0000`-`$DCFFFF` is the clock window, passed on to the host computer, and that `$DB0000` and `$DD0000` are passed on to the host and "will most likely contain chip register mirror" ([ACA500plus registers](https://wiki.icomp.de/wiki/ACA500plus_registers)). That is a guess by the maker ("most likely"), and it points the other way for `$DD0000`.
    - No page was found with a test on a real Amiga 500 that reads or writes `$DC0000` with no clock card fitted.
- **Value used here.** Nothing answers at `$D80000`-`$DDFFFF` on an Amiga 500 without the card (the programs' value), because both programs agree and the Gary pin list fits it. A program must still follow the manual's warning and not write there blindly. What would settle it: on a real Amiga 500 with an empty trapdoor, write a colour to `$DC0180` and to `$DD0180` and see whether the background changes.

!!! info "Not in the Commodore documents"
    A byte read of a register reads the whole 16-bit register once, with any side effect, and returns the high half for an even address and the low half for an odd address. A byte write is carried out as a word write with the byte in both halves (original and enhanced chip sets).

    Source: [WinUAE, custom.cpp lines 7498 to 7509](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7498-L7509), [WinUAE, custom.cpp lines 7893 to 7912](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7893-L7912).

## Clock chip

The battery clock is an OKI MSM6242. When present it is at `$DC0000`. It is on the board of every Amiga 2000, in the A501 cartridge of the Amiga 500, and on the board of the Amiga 500 Plus. The Amiga 1000 has none. Source: A500/A2000 Technical Reference Manual, section 7.1; [Amiga Hardware Database, A500](https://amiga.resource.cx/mod/a500.html).

The chip has 4 data lines and 4 register select lines, so it has 16 registers of 4 bits each. The register list is on the [Amiga 2000 page](../machines/a2000/index.md).

Two sources disagree for the Amiga 2000 model A. Section 7.1 of the Technical Reference Manual says `$DC0000`. The model A decoder listing in section 7.3 selects the clock for `$D80000`-`$DBFFFF` and says the clock repeats ("is tiled") through that whole range. The value used here is `$D80000`-`$DBFFFF` for the model A and `$DC0000` for every other board, as in the box below.

!!! info "Not in the Commodore documents"
    The chip is selected through its whole area and only address lines A5-A2 pick the register, so the 16 registers repeat every 64 bytes. Register n is at `$DC0001 + 4 x n` and again at `$DC0003 + 4 x n`. The value is in data bits 3-0; writes use only those four bits. Even byte addresses do not reach the chip and read as an empty address. On the Amiga 2000 model A the same layout starts at `$D80001` and fills `$D80000`-`$DBFFFF`; on the other boards it fills `$DC0000`-`$DCFFFF`.

    Source: [WinUAE, cia.cpp lines 3105 to 3112](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L3105-L3112), [WinUAE, cia.cpp lines 3163 to 3166](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L3163-L3166), [WinUAE, memory.cpp lines 3271 to 3278](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3271-L3278).

## Autoconfig space

- `$E80000`-`$E8FFFF`: the place where one unplaced expansion card at a time shows its description and takes its address.
- `$200000`-`$9FFFFF`: 8 MB where memory cards are placed.
- `$E90000`-`$EFFFFF`: where small cards without memory (64 KB each) are placed.

Source: Amiga Hardware Reference Manual, Appendix D ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html)) and Appendix K, "Zorro II" address spaces ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0293.html)). The description bytes and the placing steps are on the [Autoconfig](../expansion/autoconfig.md) page.

On the Amiga 500 and 1000 these cards hang on the 86-pin edge connector; on the Amiga 2000 they sit in the 100-pin slots. With no card, nothing answers in these areas.

## ROM areas

- Amiga 500, Amiga 2000: a 256 KB Kickstart ROM is seen at `$FC0000`-`$FFFFFF`. Kickstart 1.3 and older are 256 KB; later ones are 512 KB. Source: Amiga Hardware Reference Manual, Appendix D and chapter 1 ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0003.html)).
- The model A decoder listing selects the ROM for all of `$F80000`-`$FFFFFF` (512 KB), and also for `$E00000`-`$E7FFFF`. With the overlay line high it selects the ROM for `$000000`-`$07FFFF` and `$180000`-`$1FFFFF` as well. Source: A500/A2000 Technical Reference Manual, section 7.3 (preliminary listing, poor scan text; read from the comments beside the `ROME` equation).
- The first word of the ROM is an identity code, the second word is `$4EF9` (a jump instruction), and the next two words are the address the 68000 starts at. Source: Amiga Hardware Reference Manual, chapter 7, "Reset and Early Startup Operation" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node0171.html)).
- A 512 KB ROM fills `$F80000`-`$FFFFFF`. This is what the Amiga 3000 map in Appendix D shows ("High ROM (512K)", [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d4.html)); for the Amiga 500 Plus with Kickstart 2.04 the same range follows from the ROM size.

### `$FC0000` only, or `$F80000` as well

The manual and the reference code differ on how much of the top of memory the ROM takes.

- **The manual.** Appendix D gives the ROM `$FC0000`-`$FFFFFF`, 256 KB, and marks `$F00000`-`$FBFFFF` "Reserved. Do not use." ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html)).
- **WinUAE.** The ROM answers in all of `$F80000`-`$FFFFFF` ([memory.cpp, line 3307](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3307)). A ROM file of 256 KB is put into the 512 KB area twice, so the same bytes are read at `$F80000` and at `$FC0000` ([memory.cpp, lines 1783-1788](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1783-L1788)). On the Amiga 500, 500 Plus and 2000 it is shown once more at `$E00000`-`$E7FFFF` ([memory.cpp, lines 3366-3368](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3366-L3368)).
- **FS-UAE.** The same ([memory.cpp, line 3302](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3302), [lines 1780-1785](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L1780-L1785), [lines 3361-3363](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L3361-L3363)).
- **What the search found.**
    - Commodore's Gary specification lists the ROM select for `$E00000`-`$E7FFFF`, for the top of memory (printed as "FB0000-FFFFFF", which looks like a typing error for `$F80000`, because Gary's lowest address line is A17 and cannot mark `$FB0000`), and for `$000000`-`$1FFFFF` while the overlay is on. It calls the ROM a "2Mb ROM", 2 megabits, which is 256 KB ([A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt), "Address Decoding" and the NROME pin). A select that is 512 KB wide on a chip that holds 256 KB shows the chip twice.
    - The model A decoder listing in the Technical Reference Manual says the same: ROM for `$F80000`-`$FFFFFF` and for `$E00000`-`$E7FFFF` (see the list above).
    - For the Amiga 1000 a memory board write-up gives the same picture: Kickstart at `$FC0000`-`$FFFFFF`, and at `$F80000`-`$FBFFFF` a second copy of it once the start ROM is switched out ([Kickstart Eliminator, README](https://github.com/schlae/kickstart-eliminator/blob/master/README.md)).
    - No page was found with a memory dump of `$F80000` from a real Amiga 500 with a 256 KB ROM.
- **Value used here.** `$F80000`-`$FFFFFF`, with a 256 KB ROM seen twice. Both programs do it, and two Commodore documents (the Gary specification and the model A decoder listing) give the ROM select that width. The manual's map names only the copy programs were told to use.

!!! info "Not in the Commodore documents"
    The ROM is selected for all of `$F80000`-`$FFFFFF`. A 256 KB ROM is therefore seen twice: at `$F80000` and again at `$FC0000`. On the Amiga 500, 500 Plus and 2000 the same ROM is seen once more at `$E00000`-`$E7FFFF`. The Amiga 1000 has no copy at `$E00000`. Sources: the program links in the list above.

!!! info "Not in the Commodore documents"
    Amiga 1000. After a reset the start ROM is switched in:

    - Reads of `$F80000`-`$FBFFFF` give the start ROM. It is smaller than the area and repeats to fill it.
    - `$FC0000`-`$FFFFFF` is the 256 KB of Kickstart memory. It can be read and written.
    - The first write to any address in `$F80000`-`$FBFFFF` switches the start ROM out and write-protects the Kickstart memory. From then on `$FC0000`-`$FFFFFF` reads as the loaded Kickstart, `$F80000`-`$FBFFFF` reads as a second copy of it, and writes to either are ignored.
    - Any reset, the 68000 RESET instruction included, switches the start ROM back in and removes the write protection. The contents of the Kickstart memory stay.

    The 8 KB size of the start ROM is from [Wikipedia, Amiga 1000](https://en.wikipedia.org/wiki/Amiga_1000).

    Source: [WinUAE, memory.cpp lines 1060 to 1084](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1060-L1084), [WinUAE, memory.cpp lines 1105 to 1117](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1105-L1117), [WinUAE, memory.cpp lines 1186 to 1198](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1186-L1198).

## What an address with nothing behind it reads

Commodore's documents opened so far do not say what the processor reads from an address where nothing answers.

One printed hint: an original Denise has no identity register, and a read of that register address gives "whatever value is left over on the bus from the last cycle". Source: Amiga Hardware Reference Manual, Appendix C, "Determining Chip Revisions" ([page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html)). That is about the chip data bus, but it shows that a read nobody answers returns old bus contents and not a fixed value.

!!! info "Not in the Commodore documents"
    Amiga 500, 500 Plus and 1000: a read from an address nothing answers returns the instruction word the 68000 fetched last (its prefetch word). A word read returns that word; a byte read returns its high half for an even address and its low half for an odd address; a long read returns the word twice. While the program itself runs from ROM the read returns 0. Amiga 2000: such a read returns 0. Writes to such an address do nothing.

    Source: [WinUAE, memory.cpp lines 338 to 372](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L338-L372), [WinUAE, cfgfile.cpp lines 10038 to 10043](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L10038-L10043).

!!! info "Not in the Commodore documents"
    Reading a write-only register, or a register address with no register, on the original and enhanced chip sets: the read also acts as a write to that register, with the value that was last on the chip data bus. The value the processor gets back is that last bus value when a chip used the bus in the colour clock just before, and `$FFFF` otherwise. The exact values in the cases between are Not known; a test program on a real machine that reads `$DFF180` after known bus activity would settle them.

    Source: [WinUAE, custom.cpp lines 7395 to 7420](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7395-L7420).

## Sources

- Amiga Hardware Reference Manual, third edition, as web pages: [Appendix D](https://amigadev.grimore.org/Hardware_Manual_guide/node00d2.html), [Appendix F](https://amigadev.grimore.org/Hardware_Manual_guide/node012e.html), [Appendix J](https://amigadev.grimore.org/Hardware_Manual_guide/node023a.html), [Appendix C](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html), [chapter 1](https://amigadev.grimore.org/Hardware_Manual_guide/node0002.html), [chapter 7, reset](https://amigadev.grimore.org/Hardware_Manual_guide/node0171.html).
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, [scan with text](https://archive.org/details/CommodoreAmigaA500A2000TechnicalReferenceManual): sections 1, 6, 7.1, 7.3 and 7.4.
- Amiga Hardware Database: [A500](https://amiga.resource.cx/mod/a500.html), [A1000](https://amiga.resource.cx/mod/a1000.html), [A2000](https://amiga.resource.cx/mod/a2000.html).
- Wikipedia: [Amiga 1000](https://en.wikipedia.org/wiki/Amiga_1000), [Amiga 500](https://en.wikipedia.org/wiki/Amiga_500).
- Commodore, [A500/A2000 Gary Specification](https://haynie.amigaworld.de/systems/amiga2k/docs/gary.txt), text file from Dave Haynie's archive: pin list and address decoding of the Gary chip.
- [Big Book of Amiga Hardware, RocTec RM2MC](https://www.bigbookofamigahardware.com/bboah/product.aspx?id=1992): a trapdoor card with 1.8 MB of slow RAM.
- [ACA500plus registers](https://wiki.icomp.de/wiki/ACA500plus_registers), individual Computers: what an accelerator maker expects at `$DB0000`-`$DD0000` on the host machine.
- [Kickstart Eliminator, README](https://github.com/schlae/kickstart-eliminator/blob/master/README.md): the ROM addresses of the Amiga 1000.
- Reference code, read at one fixed version each: [WinUAE](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp) and [FS-UAE](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp), files `memory.cpp` and `main.cpp`; the exact lines are linked where each detail is given.
