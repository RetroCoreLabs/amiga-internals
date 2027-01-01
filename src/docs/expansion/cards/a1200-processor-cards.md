# 68030 processor cards for the Amiga 1200

The Amiga 1200 has a 68EC020 on its board, which reaches 16 MB of addresses. A processor card in the trapdoor slot replaces it with a faster processor that has all 32 address lines. That is the only way to give an Amiga 1200 much more than 8 MB of fast memory.

This page describes the 68030 cards of phase5, the Blizzard 1230 family. Other makers sold such cards too; they are not described here.

## The cards

| Card | Year | Processor | Memory modules | Most memory | Autoconfig maker / product |
|---|---|---|---|---|---|
| Blizzard 1230 II | 1994 | 68EC030 at 40 MHz or 68030 at 50 MHz | two sockets, 1 to 32 MB each | 64 MB | 8512 / 11 and 13 |
| Blizzard 1230 III | 1995 | 68EC030 at 40 MHz or 68030 at 50 MHz | one socket | 32 MB | 8512 / 11 and 13 |
| Blizzard 1230 IV | 1995 | 68030 at 50 MHz | one socket, 1 to 128 MB | 128 MB, or 256 MB with the SCSI kit, which has a second socket | 8512 / 17 |

A 68EC030 has no memory management unit (MMU), so a card with it cannot run Unix. 8512 is `$2140`.

The most memory of the 1230 IV is told differently in some places: old news group posts say 64 MB. The maker's own manual says 128 MB.

Sources: phase5, "Blizzard 1230-IV Turbo Board User's Manual", 1995, pages I and V of the English part, [scan](https://amiga.resource.cx/manual/Blizzard1230IV.pdf); Amiga Hardware Database, [1230 II](https://amiga.resource.cx/exp/blizzard1230mk2), [1230 III](https://amiga.resource.cx/exp/blizzard1230mk3), [1230 IV](https://amiga.resource.cx/exp/blizzard1230mk4); Linux kernel source, `include/uapi/linux/zorro_ids.h` (maker `$2140`, products `$0B`, `$0D` and `$11`).

## The Blizzard 1230 IV

![The card joins the trapdoor slot of the Amiga 1200, a 68030 at 50 MHz with a socket for a 68882, one memory module of up to 128 MB, two jumpers, a battery clock and the connector for the SCSI kit.](../../assets/figures/blizzard-1230-iv.svg)

| Part | What |
|---|---|
| Processor | 68030 with MMU, 50 MHz |
| Floating point | Socket for a 68882 in a pin grid package. It runs on the processor's clock, so it must be a 50 MHz part |
| Memory | One 72-pin module (SIMM) of 1, 2, 4, 8, 16, 32, 64 or 128 MB, 32 or 36 bits wide. The 4 extra bits of a 36-bit module are not used. 70 ns or faster |
| Size | Found by the card itself. There is no jumper for it |
| Clock | A battery clock with a battery that charges itself |
| Extension connector | For the SCSI kit |

Two jumpers:

| Jumper | Off | On |
|---|---|---|
| MAPROM | Kickstart is copied into the card's memory and runs from there. This takes 512 KB | Kickstart runs from the ROM |
| RAMSPEED | For 70 ns memory, or two modules | Memory up to 10 % faster. Only with one module of 60 ns or faster |

**Switching the card off.** Hold the key `2` (not the one on the number pad) while the machine starts. The Amiga 1200 then runs on its own 68EC020, and the memory and the SCSI kit of the card are gone too. To switch the card on again, hold Ctrl and both Amiga keys for more than 10 seconds.

Source: the User's Manual, pages I to VI.

## Where the memory is

| Card | What is known |
|---|---|
| 1230 III | Below 1 GB (`$40000000`): the kernel of [amigaux](../../software/amiga-unix-amigaux.md) runs in it, and that kernel needs memory below 1 GB |
| 1230 IV | The same source lists the 1230 IV, 1240 and 1260 as not working yet. For the 1260 it gives the reason: its memory is above 1 GB |

Source: amigaux.org, [Supported hardware](https://amigaux.org/hardware/).

!!! info "Not in a document of the maker"
    The memory grows from a middle address in both directions, half of it below and half above. The middle is `$0E000000` for the 1230 II, `$1E000000` for the 1230 III, and `$48000000` for the 1230 IV. So 128 MB on a 1230 IV covers `$44000000` to `$4BFFFFFF`, all of it above 1 GB.

![The 68EC020 on the board reaches the first 16 MB: chip memory, a memory card, chips and Kickstart. The 68030 on the card reaches those and 4 GB in all. The 128 MB of the card lie from $44000000 to $4BFFFFFF, above 1 GB.](../../assets/figures/a1200-card-memory.svg)

!!! info "Not in a document of the maker"
    On the 1230 III each half has room for 16 MB: `$1D000000` to `$1DFFFFFF` below the middle and `$1E000000` to `$1EFFFFFF` above it. The last 512 KB, from `$1EF80000`, are the place for Kickstart in memory, and the byte `$42` written to `$80FFFF00` switches it on, as on the 1230 IV.

    The rest of the 1230 III is not known: what is in its ROM (32 KB), and whether a key switches the card off.

**Tried in an emulator:** with 32 MB at `$1D000000` to `$1EFFFFFF`, given to Kickstart as public, fast memory with priority 10, amigaux 1.1.6 runs on an Amiga 1200 with a 68882 from the IDE disk: first set-up, login and shutdown.

**Not known:** proof of these addresses from a real card. The list of memory that the AmigaOS program `ShowConfig` prints would settle it. The card's own ROM agrees with them, see below.

## What the ROM of the 1230 IV does

Read as a program from a copy of the ROM (32,768 bytes, SHA-1 `4d3e7fd0a1a4c3aee17c5de3cbe1af03447aff92`). The ROM holds two halves:

| Bytes | Where the processor sees them | What |
|---|---|---|
| Even (0, 2, 4 ...) | `$F00000` | A program that Kickstart starts, because it begins with `$1111` |
| Odd (1, 3, 5 ...) | The card's Autoconfig space of 128 KB | Identity, and the driver that finds the memory |

**Identity:** maker 8512, product 17, Zorro II, 128 KB, with a start program.

**The program at `$F00000`** looks at the keyboard. When the key `2` is down it writes two start addresses to `$000000` and `$000004`, switches the Kickstart ROM away from address 0, and writes the word `$CAFE` to `$80F00000` with `MOVES` and function code 6. That switches the card off, and the 68EC020 starts from the two addresses.

**The driver**, step by step:

1. It stops when Kickstart already knows of memory at `$48000000`, `$58000000`, `$68000000` or `$78000000`.
2. It measures memory in steps of 256 KB, up and down from `$48000000` and from `$78000000`. It stops where nothing answers, or where the same memory shows again.
3. MAPROM: it looks whether a write to `$4FFFFFFC` shows at `$FFFFFC`. If not, it copies Kickstart to `$4FF80000`, writes the byte `$42` to `$80FFFF00` with `MOVES` and function code 6, and copies again. When it works, the memory it reports is 512 KB smaller.
4. It gives Kickstart one piece of memory: public and fast, priority 10.
5. It looks for the ROM of the SCSI kit 64 KB further on, by the word `XROM`.

!!! info "Worked out from the program, not seen on a real card"
    The memory must show at more than one place. The lower half shows again at `$50000000` to `$57FFFFFF`: with a module of 1 MB the driver reports `$57F80000` to `$57FFFFFF`. The upper half shows again at `$68000000` to `$6FFFFFFF`. `$78000000` is then the second memory module, on the SCSI kit.

## What a model in software needs

- A 68030 with its MMU in place of the 68EC020, at 50 MHz while the rest of the board keeps its own clock.
- Memory outside the first 16 MB, which the custom chips cannot reach.
- A way for Kickstart to learn about that memory. On the real card this is a program in the card's own ROM.
- The switch back to the 68EC020, for old programs.

**Not known** on this page: how many clocks an access to the card's memory or to the main board takes. Measurements on a real card would settle it.

## Sources

- phase5 digital products, "Blizzard 1230-IV Turbo Board", user's manual, 1995. Read as pictures of the scan.
- The ROM of a Blizzard 1230 IV, read as a program.
- Amiga Hardware Database, the three card pages.
- Linux kernel source, `include/uapi/linux/zorro_ids.h`.
- [amigaux.org](https://amigaux.org/hardware/), hardware list.
