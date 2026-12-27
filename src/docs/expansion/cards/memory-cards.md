# Memory cards (A2058, A2052 and similar)

A Zorro II memory card is the simplest kind of expansion card. It shows its identity through [Autoconfig](../autoconfig.md), gets an address in the 8 MB memory area `$200000` to `$9FFFFF`, and from then on is plain memory there. Kickstart adds it to the free memory list. This memory is "fast" memory: the custom chips cannot reach it and never slow the processor down in it (Amiga Hardware Reference Manual, chapter 1, [Amiga Memory System](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html)).

This page lists Commodore's memory cards and what a model of one must do.

## Commodore's Zorro II memory cards

| Card | For | Memory | Maker / product | Notes |
|---|---|---|---|---|
| A2052 | Amiga 2000 | 0.5, 1 or 2 MB; 64 sockets for 256 K × 1 chips | 514 / 10 | 1986 |
| A2058 | Amiga 2000 | 2, 4 or 8 MB (not 6 MB); 64 sockets for 1 M × 1 chips, 120 ns or faster; sold with 2 MB | 514 / 10 | 1986. No waiting cycles. |
| Memory on the A2091 | Amiga 2000 | 0.5, 1 or 2 MB; 16 sockets for 256 K × 4 chips | 514 / 10 | Shows up as its own card after the SCSI controller. |
| Memory in the A590 | Amiga 500 | 0.5, 1 or 2 MB; 16 sockets for 256 K × 4 chips | 514 / 10 | The same. |
| A560 memory | | | 514 / 32 (`$20`) | Listed in the Linux number list only. |

Maker 514 (`$0202`) is Commodore, West Chester. Product 10 is `$0A`.

A2058 jumpers:

| J1 | J2 | Setting |
|---|---|---|
| on | on | 2 MB |
| on | off | 4 MB |
| off | on | test mode |
| off | off | 8 MB |

Sources: Amiga Hardware Database, [A2058](https://amiga.resource.cx/exp/a2058), [A2052](https://amiga.resource.cx/exp/a2052), [A2091](https://amiga.resource.cx/exp/a2091), [A590](https://amiga.resource.cx/exp/a590); Linux kernel source, `include/linux/zorro_ids.h` (maker `$0202`: product `$0A` "A590/A2052/A2058/A2091" memory, product `$20` "A560" memory).

The memory on the 68020 and 68030 processor cards (A2620, A2630) is described on the [processor slot](../cpu-slot.md) page. The memory of the [A501](a501.md) is not a Zorro card at all.

## Identity bytes of a memory card

| Register | Value | Meaning |
|---|---|---|
| `00` type | `$E0` + size code | `$C0` Zorro II, `$20` "add to the free memory list", no ROM. Size codes: 64 KB 1, 128 KB 2, 256 KB 3, 512 KB 4, 1 MB 5, 2 MB 6, 4 MB 7, 8 MB 0. |
| `04` product | `$0A` | for the Commodore cards above |
| `08` flags | see below | |
| `10`, `14` maker | `$02`, `$02` | 514 |
| `18` to `24` serial number | 0 | |
| `28`, `2C` ROM vector | 0 | |

So a 2 MB A2058 has type `$E6`, a 4 MB one `$E7` and an 8 MB one `$E0`. A 512 KB card has `$E4` and a 1 MB card `$E5`.

Source for the bit meanings and size codes: Amiga Hardware Reference Manual, appendix K, [Register Bit Assignments](https://amigadev.grimore.org/Hardware_Manual_guide/node02c8.html).

!!! info "Not in the Commodore documents"
    The memory that goes with an A2091 or A590 has maker 514, product 10 and serial number 0. A plain Zorro II memory card has type bits `$C0` + `$20` and the size code for its size, as in the table.

    Source: [WinUAE, expansion.cpp lines 4346 to 4356](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L4346-L4356), [lines 1783 to 1810](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L1783-L1810) and [lines 89 to 114](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L89-L114); FS-UAE has the same file: [expansion.cpp lines 1783 to 1810](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/expansion.cpp#L1783-L1810).

**Not known:** the value of the flags register (`08`) on a real A2058 or A2052 (bit 7 "wants the 8 MB area" and bit 6 "cannot be shut up"). Reading the identity bytes of a real card, for example with the `ShowConfig` program, would settle it.

## Where the memory ends up

- Cards of 512 KB or more go to the lowest free place in `$200000` to `$9FFFFF` that is a multiple of the card's size (see [Autoconfig](../autoconfig.md)).
- The whole area is 8 MB. One 8 MB card fills it. Two 4 MB cards fill it. A card for which there is no room can be told to shut up through register `4C`; it then answers nowhere until the next reset.
- On the Amiga 600 and Amiga 1200, memory in `$600000` to `$9FFFFF` hides the common memory of the [card slot](../pcmcia.md).
- A card that takes over the bus (such as the A2091) can copy straight to and from this memory, because it is on the 24-bit bus.

Source: Amiga Hardware Reference Manual, appendix K, [The Zorro III Rationale](https://amigadev.grimore.org/Hardware_Manual_guide/node028f.html) (figure K-1) and [The Autoconfig Mechanism](https://amigadev.grimore.org/Hardware_Manual_guide/node02c7.html).

## What a card does on the bus

1. After reset it is "not configured". When its `/CFGIN` goes low it answers at `$E80000` with its identity bytes.
2. Kickstart writes the high byte of the base address to register `48` (after the low half-byte to `4A`).
3. The card stores the address, pulls `/CFGOUT` low, and from then on answers to every address inside its range with its memory.
4. It pulls `/SLAVEn` low in each cycle it answers.
5. On reset its Autoconfig logic goes back to "not configured" and the memory is gone from the address map until Kickstart places it again.

Source: Amiga Hardware Reference Manual, appendix K, [The Autoconfig Mechanism](https://amigadev.grimore.org/Hardware_Manual_guide/node02c7.html) and [Slot Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02a0.html).

## What a model in software needs

- The 16 identity bytes for the chosen size.
- The address write at `48` (with `4A` before it).
- A block of memory mapped at the given address after that write, unmapped again at reset.

## Sources

- Amiga Hardware Reference Manual, 3rd edition, appendix K, pages linked above.
- Amiga Hardware Database, pages for the A2058, A2052, A2091 and A590.
- Linux kernel source, `include/linux/zorro_ids.h`.
- WinUAE and FS-UAE source code, file `expansion.cpp`, linked in the box above.
