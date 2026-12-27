# Kickstart ROM

A file that holds the content of the Amiga's system ROM (Kickstart): the first program the processor runs, and the core of the operating system. This page gives the file sizes, where the bytes sit in memory, the header and the trailer, the checksum, and the wrapped forms the file is found in.

No ROM file is kept on this site. The page describes the layout only.

## What the file holds and cannot hold

It holds the bytes of the ROM in the order the processor sees them: byte 0 of the file is the byte at the lowest address of the ROM.

It cannot hold, by itself, which machine it is for. Two files of the same size and version for different machines differ only in content. Programs that need to know keep a list of checksums of known ROMs.

## How to recognise it

| Size in bytes | First bytes | What |
|---|---|---|
| 262,144 (256 KB) | 11 11 4E F9 | Kickstart before 2.0 |
| 524,288 (512 KB) | 11 14 4E F9 | Kickstart 2.0 and later |
| 524,288 | 11 16 4E F9 | A 512 KB ROM image made to be loaded into RAM by the ReKick loader |
| 65,536 | | A1000 boot ROM image, see below |
| size of ROM + 11 | `AMIROMTYPE1` | Encrypted file, see below |
| 901,120 | `KICK` | A1000 Kickstart disk image, see below |

The last four bytes of a plain file are `00 1E 00 1F` (the end of the trailer, see below).

Sources: Cloanto ROM help pages "ROM length" and "FAQ" (sizes, the first two bytes); the header facts in the amiga-rom-rs research notes.

!!! info "Not in the Commodore documents"
    A file is taken as a good ROM when three things hold: the long at (size - 20) is equal to the size; the first two bytes are $11 $14 for 524,288 bytes or $11 $11 for 262,144 bytes; and the checksum below is right.

    Source: [WinUAE, rommgr.cpp lines 1358 to 1375](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L1358-L1375).

## Layout

All numbers are big-endian.

### Header

| Offset | Size | Content |
|---|---|---|
| $00 | 2 | ROM mark: $1111 for a 256 KB ROM, $1114 for a 512 KB ROM |
| $02 | 2 | $4EF9, the 68000 instruction JMP to an absolute address |
| $04 | 4 | The address jumped to: the cold start routine. $00FC00D2 in Kickstart 1.3, $00F800D2 in 2.04 and later. |
| $08 | 4 | $0000FFFF. Meaning not known. |
| $0C | 2 | Version of the ROM. $FFFF in ROMs before 1.2. |
| $0E | 2 | Revision of the ROM |
| $10 | 2 | Version of exec.library |
| $12 | 2 | Revision of exec.library |
| $14 | 4 | $FFFFFFFF |
| $18 | | Text: the name of the ROM and the copyright lines, each ended by a zero byte |
| $D0 | 2 | $4E70, the instruction RESET. The cold start routine at $D2 follows it. |

At power-on the ROM is also seen at address 0 (the memory overlay line OVL, bit 0 of CIA-A port A). The 68000 reads its first stack pointer from address 0 and its first program counter from address 4. So the long at file offset 0 ($11114EF9 or $11144EF9) becomes the stack pointer, and the long at offset 4 becomes the start address. That is why offset 4 holds the cold start address, and why the same eight bytes also read as a JMP instruction at offset 2.

Sources: Cloanto ROM FAQ (the mark and the JMP); amiga-rom-rs research notes "header-footer-facts" (offsets $08 to $18 and $D0). The 68000 reset vectors at addresses 0 and 4 are in the exception vector table of the Motorola M68000 Family Programmer's Reference Manual (1992). The OVL bit is in the Amiga Hardware Reference Manual, appendix F, "Port Signal Assignments".

What the long $0000FFFF at offset 8 is for: Not known. Reading the cold start code of a ROM for a reference to it would settle it.

### Trailer

The last 24 bytes of the file. `size` is the file size.

| Offset | Size | Content |
|---|---|---|
| size - 24 | 4 | Checksum. At $3FFE8 in a 256 KB file, $7FFE8 in a 512 KB file. |
| size - 20 | 4 | Size of the ROM in bytes: $00040000 or $00080000 |
| size - 16 | 16 | Eight words: $0018, $0019, $001A, $001B, $001C, $001D, $001E, $001F |

In Kickstart 1.3 the first of the eight words is $FFC0, not $0018.

Sources: Cloanto ROM help "Checksum" (place of the checksum); amiga-rom-rs research notes "header-footer-facts" (size long, the eight words, the 1.3 value).

What the eight words are for: Not known from the sources opened. The numbers 24 to 31 are the same as the 68000's vector numbers for the spurious interrupt and the seven interrupt levels (Motorola exception vector table), and the words sit at the very top of memory. Whether the processor reads them during an interrupt, and how the board wires that, would be settled by the A500 schematic.

## Checksum

The sum covers the whole file, as 32-bit big-endian longs. A carry out of bit 31 is added back in at the bottom.

To check:

```text
sum = 0
for each long L of the file, in order:
    sum = sum + L
    if sum went past 32 bits:
        sum = (sum AND $FFFFFFFF) + 1
the file is good when sum = $FFFFFFFF
```

To make:

```text
set the long at (size - 24) to 0
sum = the same sum over the whole file
checksum = sum XOR $FFFFFFFF
store it at (size - 24)
```

This is the same sum as the [boot block](boot-block.md) uses.

Kickstart version 37 and later check their own sum at start-up. Earlier versions do not check (Cloanto).

Sources: Cloanto ROM help "Checksum" (which versions check, where it is stored); amiga-rom-rs research notes (the sum).

!!! info "Not in the Commodore documents"
    The sum, the carry rule and the place of the checksum ($7FFE8 for 524,288 bytes, $3FFE8 for 262,144 bytes) as above.

    Source: [WinUAE, rommgr.cpp lines 1344 to 1356](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L1344-L1356) (check) and [WinUAE, rommgr.cpp lines 2464 to 2485](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L2464-L2485) (make).

## Where each part sits in memory

| Machine | ROM | Address range |
|---|---|---|
| A1000, A500, A2000 with a 256 KB ROM | 256 KB | $FC0000 to $FFFFFF |
| A500, A2000, A600, A1200, A3000, A4000 with a 512 KB ROM | 512 KB | $F80000 to $FFFFFF |

File offset n is at address (start + n). The last byte of the file is always at $FFFFFF.

The Hardware Reference Manual's memory map for the A1000, A500 and A2000 gives $FC0000 to $FFFFFF as the 256 KB system ROM and $F00000 to $FBFFFF as reserved. Its A3000 map gives $F80000 to $FFFFFF as the 512 KB "High ROM" and $F00000 to $F7FFFF as the diagnostic ROM area.

Source: Amiga Hardware Reference Manual, appendix D, "A1000, A500 and A2000 Memory Map" and "A3000 Memory Map".

!!! info "Not in the Commodore documents"
    - A 256 KB ROM in a machine with a 512 KB ROM socket is seen twice: at $F80000 and again at $FC0000.
    - Files of 1 MB hold two ROMs of 512 KB one after the other: the extended ROM first, the Kickstart second. The Kickstart half goes to $F80000. The extended half goes to $E00000 on a CD32 and to $F00000 on a CDTV. Some CD32 files have the two halves the other way round.
    - Files of 2 MB hold four parts of 512 KB; the Kickstart is the last one (file offset $180000).
    - A file of 524,296 bytes is a 512 KB ROM with 8 extra bytes in front, made for a board that maps its ROM at $F00000. The ROM starts at file offset 8.

    Source: [WinUAE, memory.cpp lines 1787 to 1788](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1787-L1788) (seen twice), [WinUAE, memory.cpp lines 2149 to 2171](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L2149-L2171) (large files), [WinUAE, memory.cpp lines 1884 to 1899](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1884-L1899) (extended ROM addresses).

## The A1000: boot ROM and Kickstart disk

The A1000 has no Kickstart in ROM. It has a small boot ROM and 256 KB of RAM that can be write-protected. At power-on the boot ROM asks for the Kickstart disk, copies the Kickstart from it into that RAM, protects the RAM and starts it. From then on the RAM is the ROM of the machine, at $FC0000.

**The boot ROM** is two 32 KB chips, or one image file of 65,536 bytes. Only the first 7,816 bytes are used (Cloanto, "ROM length").

**The Kickstart disk** is a normal 880 KB floppy disk whose blocks are used directly, with no file system:

| Block | File offset in an ADF | Content |
|---|---|---|
| 0 | 0 | The four bytes `KICK` (4B 49 43 4B), then zeros |
| 1 to 512 | 512 to 262,655 | The Kickstart, 262,144 bytes, the same bytes as a 256 KB ROM file |
| 513 to 1,759 | 262,656 on | Not used |

Source: Amiga Mail, "Notes on 1.2 Amiga Trackdisk Format", section 3: "Block 0 of a Kickstart disk contains a BootBlock structure with a bb_id of KICK. Blocks 1 through 512 contain the binary image of KickStart."

!!! info "Not in the Commodore documents"
    How the A1000 switches between the boot ROM and the Kickstart RAM:

    - After a reset the boot ROM is seen in the ROM area. It is short, so it repeats all through the 256 KB.
    - While the boot ROM is seen, writes to $FC0000-$FFFFFF go into the Kickstart RAM.
    - The first write to an address in the ROM area below $FC0000 ends this: the boot ROM is switched out, the Kickstart RAM is seen at $FC0000-$FFFFFF and can no longer be written.
    - A reset switches the boot ROM in again. The RAM keeps its content, so the boot ROM can find a Kickstart that is already loaded.
    - A disk file that starts with `KICK` is read from byte 512, and at most 262,144 bytes are taken.

    Source: [WinUAE, memory.cpp lines 1057 to 1084](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1057-L1084) (the switch), [WinUAE, memory.cpp lines 1180 to 1198](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1180-L1198) (writes), [WinUAE, memory.cpp lines 1798 to 1816](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1798-L1816) (boot ROM repeats), [WinUAE, memory.cpp lines 1743 to 1746](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1743-L1746) and [lines 1772 to 1773](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1772-L1773) (`KICK` file).

The A3000 could also load its Kickstart from disk ("SuperKickstart"). Cloanto's pages give the sizes of those images with their extra part as 279,552 or 526,572 bytes. Their layout: Not known from the sources opened. A SuperKickstart disk image and the A3000 boot ROM code would settle it.

## Variants

### Byte order

A ROM read from chips with a programmer can have its bytes in another order. The order is found from the first four bytes.

| First four bytes | Order | To repair |
|---|---|---|
| 11 14 4E F9 (or 11 11 4E F9) | Normal | Nothing |
| 14 11 F9 4E (or 11 11 F9 4E) | The two bytes of every word swapped | Swap each pair of bytes |
| 4E F9 11 14 (or 4E F9 11 11) | The two words of every long swapped | Swap each pair of words |
| F9 4E 14 11 (or F9 4E 11 11) | Every long reversed | Reverse the four bytes of each long |

Source: amiga-rom-rs research notes "byte-order-facts".

!!! info "Not in the Commodore documents"
    The two repairs in use: swap byte 0 with 1, 2 with 3, and so on; or swap bytes 0,1 with 2,3 in every group of four.

    Source: [WinUAE, rommgr.cpp lines 2004 to 2034](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L2004-L2034).

### Encrypted files (`AMIROMTYPE1`)

Encrypted ROM files distributed by Cloanto are wrapped:

| Offset | Size | Content |
|---|---|---|
| 0 | 11 | `AMIROMTYPE1` |
| 11 | size of ROM | The ROM, each byte XORed with a byte of the key |

The key is a separate file (`rom.key`). Byte n of the ROM (n from 0) is XORed with key byte (n MOD key length). There is no trailer after the data. Without the key file the ROM cannot be read.

Sources: amiga-rom-rs research notes "cloanto-hilo-facts"; Cloanto ROM help "Type".

!!! info "Not in the Commodore documents"
    The XOR rule as above, with the key used from its first byte again each time it runs out. After decoding, the result is accepted when bytes 2 and 3 are $4E $F9 or bytes 0 and 1 are $11 $11 or $11 $14.

    Source: [WinUAE, rommgr.cpp lines 1665 to 1680](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L1665-L1680) and [WinUAE, rommgr.cpp lines 2078 to 2081](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L2078-L2081).

### Loader images

- **ReKick.** Cloanto's FAQ describes a ReKick image as a text header of 108 bytes, then 512 KB of ROM XORed with $DEADFEED, then text. The ROM inside has the mark $1116.
- **KickIt.** The amiga-rom-rs notes describe a wrapper of 4 zero bytes and a 4-byte size in front of the ROM.

Both are given here as those sources state them and were not checked against a file.

### Split marks and overdumps

- Some 512 KB ROMs have a second 8-byte header in the middle: `11 11 4E F9 00 F8 00 02`, a 256 KB ROM mark and a JMP to $F80002, which is the JMP of the real header. Cloanto calls this "Kickety-Split" and gives as a possible reason old programs that reset the machine by jumping to where a 256 KB ROM starts ($FC0000).
- An "overdump" is a file larger than the ROM because the reading tool read the chip more than once. The content repeats; cut the file to the right size.

Source: Cloanto ROM FAQ and "ROM length".

## A worked example

**Reading a header.** A file of 524,288 bytes that starts

```text
11 14 4E F9 00 F8 00 D2 00 00 FF FF 00 28 00 44 00 28 00 0A FF FF FF FF
```

reads as: a 512 KB ROM (mark $1114), start address $00F800D2, ROM version $0028 = 40, revision $0044 = 68, exec.library version 40, revision 10. (The bytes are an example made for this page.) It belongs at $F80000, so the cold start address $F800D2 is file offset $D2, right after the RESET instruction at $D0.

Its trailer must be

```text
offset $7FFE8   xx xx xx xx                checksum
offset $7FFEC   00 08 00 00                size 524,288
offset $7FFF0   00 18 00 19 00 1A 00 1B 00 1C 00 1D 00 1E 00 1F
```

**The sum on a small made-up block of six longs**, with the checksum in the fourth place:

```text
$11144EF9 + $00F800D2 + $0000FFFF + $00000000 + $00080000 + $00180019 = $122D4FE3
checksum = $122D4FE3 XOR $FFFFFFFF = $EDD2B01C
check:     $122D4FE3 + $EDD2B01C = $FFFFFFFF
```

No carry happened here. With a carry, for example $FFFFFFF0 + $00000020 = $1 00000010, the sum becomes $00000010 + 1 = $00000011.

## Sources

- Cloanto ROM help pages: [Checksum](https://cloanto.com/amiga/roms/help/checksum.html), [ROM length](https://cloanto.com/amiga/roms/help/length.html), [Type](https://cloanto.com/amiga/roms/help/type.html), [FAQ](https://cloanto.com/amiga/roms/help/faq.html).
- [amiga-rom-rs research notes](https://github.com/sidick/amiga-rom-rs/tree/main/docs/research) (third party): header and trailer fields, byte orders, the encrypted wrapper, loader wrappers.
- Motorola M68000 Family Programmer's Reference Manual, 1992 (M68000PM/AD), exception vector assignments: vectors 0 and 1 are the reset stack pointer and program counter.
- Amiga Hardware Reference Manual, appendix F: [port signal assignments](https://amigadev.grimore.org/Hardware_Manual_guide/node014a.html) (OVL).
- [Amiga Mail, "Notes on 1.2 Amiga Trackdisk Format"](https://discmaster.textfiles.com/file/18/Amiga%20Developer%20CD%20v2.1.iso/Reference/Amiga_Mail_Vol1/Trackdisk/Notes1.2Track), Amiga, Inc.: the `KICK` disk.
- Amiga Hardware Reference Manual, appendix D: [A1000, A500 and A2000 memory map](https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html), [A3000 memory map](https://amigadev.grimore.org/Hardware_Manual_guide/node00d4.html).
- The reference code linked in each box.
