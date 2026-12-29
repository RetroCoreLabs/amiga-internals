# Chip memory above 2 MB

No real Amiga has more than 2 MB of chip memory. Two emulators, WinUAE and FS-UAE, also offer 4 and 8 MB. This page says why 2 MB is the limit, and exactly what those emulators do to get past it, for anybody who builds an emulator.

In short:

| | Real Amiga | Emulators |
|---|---|---|
| Most chip memory | 2 MB | 8 MB |
| How far the graphics chips reach | 2 MB (Alice, and the later Agnus chips) | The size that is chosen |
| How Kickstart finds it | It counts, and stops at 2 MB | It counts to 2 MB, and the emulator then changes Kickstart's memory list |
| Fast memory on a Zorro II card at the same time | Up to 8 MB | Not allowed above 2 MB of chip memory |

## Why 2 MB is the limit

Three things set it, and each alone would be enough.

1. **The graphics chips.** The pointers of Alice, the Agnus of the Amiga 1200 and 4000, have 20 bits and count words of 2 bytes: 2^20 words are 2 MB. Sources and the older chips: [Agnus](../chips/agnus/index.md).
2. **The memory map.** Commodore's map gives the addresses from `$200000` to `$9FFFFF` to expansion cards. See [Memory map](memory-map.md).
3. **Kickstart.** It stops counting at `$200000`, as the next section shows.

## How Kickstart counts chip memory

**Measured** on 30 December 2026 by reading the ROM files. This is the code of Kickstart 3.1 (40.68) for the Amiga 1200, from `$F8023A`:

```text
F8023A  suba.l  a0,a0
F8023C  movea.l (a0),a1            ; keep what is at address 0
F8023E  clr.l   (a0)
F80240  suba.l  a3,a3
F80242  move.l  #$F2D4B689,d1      ; the test value
F80248  bra.s   F8024C
F8024A  move.l  d0,(a3)            ; put the old value back
F8024C  lea     $4000(a3),a3       ; the next 16 KB
F80250  cmpa.l  #$200000,a3
F80256  beq.s   F80266             ; stop at 2 MB
F80258  move.l  (a3),d0
F8025A  move.l  d1,(a3)            ; write the test value
F8025C  nop
F8025E  cmp.l   (a0),d1            ; is it seen at address 0 too?
F80260  beq.s   F80266             ; then the memory repeats: stop
F80262  cmp.l   (a3),d1            ; is it there?
F80264  beq.s   F8024A             ; then go on
F80266  move.l  d0,(a3)
F80268  move.l  a1,(a0)            ; address 0 as it was
```

So Kickstart steps through memory 16 KB at a time. It stops where memory is missing, where it repeats from the start, or at `$200000`.

The same comparison with `$200000` stands in each of these ROMs:

| Kickstart | Models | Address of the `cmpa.l #$200000,a3` |
|---|---|---|
| 2.04 (37.175) | A500 Plus, A3000 | `$F801E4`, `$F80230` |
| 2.05 (37.299, 37.300, 37.350) | A600 | `$F80222` |
| 3.0 (39.106) | A1200, A4000 | `$F80234`, `$F8022C` |
| 3.1 (40.63) | A500, A600, A2000 | `$F80250` |
| 3.1 (40.68) | A1200, A3000, A4000 | `$F80250`, `$F80240`, `$F8022A` |
| 3.1.4 (46.143) | A1200, A3000, A4000 | `$F80252`, `$F80242`, `$F8022C` |

Older ones: Kickstart 1.0 and 1.1 hold `$80000` (512 KB) at this place, and so do 1.2 and 1.3 for the A500, which also hold `$200000` in a second check.

Memory above 2 MB is therefore not found, even when it is there and works.

## What the emulators do

!!! info "Not in the Commodore documents"
    Everything in this section is an invention of the emulators, read in their source code. WinUAE itself calls the change of the memory list an "ugly hack". Both programs do the same.

### 1. One block of memory

The chosen size, 4 or 8 MB, is one block from address 0. The processor sees all of it: up to `$3FFFFF` or `$7FFFFF`.

The addresses the graphics chips use are cut to the size of the memory: with 4 MB to 22 bits, with 8 MB to 23. The high word of each pointer is kept whole when it is written, so the chips reach all of the memory. The sizes must be powers of two for this.

Sources: WinUAE, [memory.cpp lines 2601 to 2626](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L2601-L2626) (size and masks), [lines 813 to 823](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L813-L823) (a read by the chips) and [custom.cpp lines 3665 to 3668](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3665-L3668) (the high word of a bitplane pointer).

### 2. Kickstart is told about the rest

Kickstart counts to 2 MB and makes one entry for that memory in the list of exec.library. The emulator then makes this entry larger.

**When.** Once after a reset, at the first byte the processor reads in the area where expansion cards show themselves (`$E80000`). By then exec's memory list exists. It cannot be done later: Kickstart keeps things for the next start at the end of chip memory, and the start menu would stop working. (That reason is a remark in the source code.)

**Where the list is.** The long word at address 4 points to ExecBase. The memory list starts 322 bytes after it. Each entry has these fields:

| Offset | Size | Field |
|---|---|---|
| 0 | 4 | Next entry |
| 14 | 2 | Kind of memory; bit 1 means chip memory |
| 16 | 4 | First free piece |
| 20 | 4 | Lowest address |
| 24 | 4 | Highest address + 1 |
| 28 | 4 | Free bytes in all |

A free piece starts with the address of the next free piece (4 bytes, 0 for the last) and its own size (4 bytes).

**The steps:**

1. Do nothing if the memory is 2 MB or less, or if ExecBase is odd or not a good address.
2. Find the entry that starts below `$10000`, has bit 1 set in its kind, and has bit 15 clear. (What bit 15 is there for is unknown.)
3. Do nothing if its highest address already covers all the memory.
4. Added bytes = size of the memory - highest address of the entry.
5. Put the size of the memory in the highest address, and add the added bytes to the free bytes.
6. Walk to the last free piece.
    - If it ends exactly at `$200000`, make it longer, up to the end of the memory.
    - If not, make a new free piece at `$200000`: next = 0, size = the added bytes. Let the last piece point to it.

After this AmigaOS hands out the memory like any other chip memory.

Source: WinUAE, [expansion.cpp lines 303 to 361](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L303-L361) (the change) and [lines 734 to 740](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L734-L740) (when). FS-UAE has [the same function](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/expansion.cpp#L303-L361).

### 3. No Zorro II memory card beside it

Kickstart gives a memory card the lowest free place from `$200000` ([Autoconfig](../expansion/autoconfig.md)). It does not know that chip memory lies there now, so the two would end at the same addresses.

Both emulators refuse the mix. With more than 2 MB of chip memory and a memory card of more than 256 KB, they show a message and go back to 2 MB of chip memory. A Zorro II graphics card is refused in the same way.

Memory that lies outside `$200000` to `$9FFFFF`, such as Zorro III memory, is not refused.

Source: WinUAE, [main.cpp lines 556 to 586](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/main.cpp#L556-L586).

## Is it of any use?

- **Games and demos:** hardly. They were written for real machines, so none can need more than 2 MB of chip memory. WHDLoad gives a title at most 2 MB of it (see [WHDLoad](../software/whdload.md)).
- **Workbench:** more room for large pictures and many screens with 256 colours.

A program that takes over the machine and counts memory by itself may be surprised by memory above 2 MB. No list of such programs was found.

## Not known

- Whether a program that checks its pointers against 2 MB fails with it. Running a set of titles with 2 and with 8 MB would show it.
- What bit 15 in the kind of memory stands for in step 2.
