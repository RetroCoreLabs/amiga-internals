# Boot block

The first two 512-byte blocks of an Amiga floppy disk (blocks 0 and 1, 1,024 bytes). They say which file system is on the disk and can hold a small program that the ROM runs when the machine starts from that disk.

## What it holds and cannot hold

- A four-byte type that names the file system.
- A checksum.
- A block number (not used by the system).
- Up to 1,012 bytes of 68000 machine code.

It cannot hold more than 1,012 bytes of code on a floppy disk. A program that needs more loads the rest itself, through the disk driver.

On a hard disk partition the same layout is used. The number of boot blocks there is given by the field `de_BootBlocks` of the partition (see [Rigid Disk Block](rigid-disk-block.md)), so the code can be longer.

Source: ADF FAQ, section 4.1.

## How to recognise it

The first three bytes are `DOS` (44 4F 53) and the fourth is a number from 0 to 7. A disk is taken as bootable only if the checksum over the 1,024 bytes is also right.

## Layout

All numbers are big-endian.

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | DiskType (`bb_id`) | `DOS` and one byte of flags |
| 4 | 4 | Chksum (`bb_chksum`) | Checksum, see below |
| 8 | 4 | Rootblock (`bb_dosblock`) | 880 on most disks, both double and high density. The 1.2 boot code has 0 here and calls it unused. |
| 12 | 1,012 | | Boot code, or zeros |

Source: ADF FAQ, section 4.1; Amiga Mail, "Notes on 1.2 Amiga Trackdisk Format", section 3 (the structure `BootBlock` and its field names).

### The type byte

| Bytes 0-3 | Hex | File system |
|---|---|---|
| `DOS\0` | $444F5300 | Old file system ([OFS](ofs.md)) |
| `DOS\1` | $444F5301 | Fast file system ([FFS](ffs.md)) |
| `DOS\2` | $444F5302 | OFS, international names |
| `DOS\3` | $444F5303 | FFS, international names |
| `DOS\4` | $444F5304 | OFS, directory cache (international names too) |
| `DOS\5` | $444F5305 | FFS, directory cache (international names too) |
| `DOS\6` | $444F5306 | OFS, long file names (international names too) |
| `DOS\7` | $444F5307 | FFS, long file names (international names too) |

For values 0 to 5 the low three bits read as: bit 0 = FFS, bit 1 = international, bit 2 = directory cache. Directory cache always has international names, but bit 1 stays clear. Values 6 and 7 do not follow the bit rule; they are the long file name variants and have no directory cache.

Other first bytes seen:

| Bytes | Meaning |
|---|---|
| `KICK` | A Kickstart disk for the A1000. See [Kickstart ROM](kickstart-rom.md). |
| `PFS` + one byte | Professional File System, not an AmigaDOS disk |
| anything else | Not an AmigaDOS disk. Many games have their own boot block; if they are to boot they still start with `DOS` and a good checksum. |

Sources: ADF FAQ, section 4.1 (values 0 to 5, `PFS`); Linux affs documentation (values 0 to 5); AmigaOS wiki, "DCFS and LNFS Low Level Data Structures" (values 6 and 7); Amiga Mail, "Notes on 1.2 Amiga Trackdisk Format" (`KICK`).

## Checksum

The sum is over all 256 longs of the 1,024 bytes.

To make it:

```text
set the long at offset 4 to 0
sum = 0
for each of the 256 big-endian longs L, in order:
    sum = sum + L
    if the sum went past 32 bits:
        sum = (sum AND $FFFFFFFF) + 1
checksum = NOT sum            (all 32 bits turned over)
store checksum at offset 4
```

To check it: add all 256 longs the same way, with the stored checksum in place. The result must be $FFFFFFFF.

This is not the same sum as the other blocks of the file system use. Those add without the carry and store the negated sum.

For a hard disk partition the sum is over (number of boot blocks x block size) bytes.

Source: ADF FAQ, section 4.1, which gives the sum in 68000 assembler and in C.

## How the ROM uses it

When the machine starts from a floppy, the ROM reads blocks 0 and 1. If the type is `DOS` and the checksum is right, it calls the code at offset 12.

At entry:

| Register | Content |
|---|---|
| A1 | The open request block for the disk driver, ready for reading the same disk |
| A6 | The base of exec.library |

At return:

| Register | Content |
|---|---|
| D0 | 0 = success. Any other value is a failure code. |
| A0 | When D0 is 0: the address the ROM jumps to next |

The code must work at any address (only PC-relative addressing), because it runs from the buffer it was read into.

Source: Amiga Mail, "Notes on 1.2 Amiga Trackdisk Format", section 3, which prints the 1.2 boot code with these rules in its heading.

The standard boot code finds the resident module `dos.library` with the exec function FindResident (offset -96 from A6), puts the module's start address (the long at offset 22 of the module record) in A0, and returns 0. The ROM then starts AmigaDOS, which mounts the disk and runs its startup script. If the module is not found the code returns -1.

The boot code is optional (ADF FAQ, section 4.1). A disk with a good type and no boot code is a data disk.

### The standard boot code, AmigaDOS 2.0 and later

81 bytes at offset 12. The rest of the 1,024 bytes is zero.

```text
offset 12   43FA 003E            LEA     expname(PC),A1
            7025                 MOVEQ   #37,D0
            4EAE FDD8            JSR     -552(A6)       OpenLibrary
            4A80                 TST.L   D0
            670C                 BEQ.S   nolib
            2240                 MOVE.L  D0,A1
            08E9 0006 0022       BSET    #6,34(A1)
            4EAE FE62            JSR     -414(A6)       CloseLibrary
nolib:      43FA 0018            LEA     dosname(PC),A1
            4EAE FFA0            JSR     -96(A6)        FindResident
            4A80                 TST.L   D0
            670A                 BEQ.S   nodos
            2040                 MOVE.L  D0,A0
            2068 0016            MOVE.L  22(A0),A0
            7000                 MOVEQ   #0,D0
            4E75                 RTS
nodos:      70FF                 MOVEQ   #-1,D0
            4E75                 RTS
dosname:    "dos.library", 00
expname:    "expansion.library"
```

The part with expansion.library (version 37 or later) sets a bit that tells the start-up shell not to open its window until something is printed. If the library cannot be opened in that version, the code skips this part and goes on.

Source: ADF FAQ, section 5.2.

The 1.2 boot code is shorter: only the FindResident part, followed by the name and a version text (Amiga Mail, "Notes on 1.2 Amiga Trackdisk Format").

## How it maps to the real disk

Blocks 0 and 1 are sectors 0 and 1 of cylinder 0, side 0: bytes 0 to 1,023 of an [ADF](adf.md). The two blocks are never marked in the bitmap of the file system; the bitmap starts at block 2.

## Variants and faulty files

- Any program can be in the code area. Games often put their own loader there (Amiga Mail: "alternate boot code in the case of some games"). The type and checksum must still be valid for it to run.
- The block number at offset 8 is 0 in the 1.2 boot block and 880 in later ones. Do not rely on it.
- A boot block with a wrong checksum is not run. The disk may still be a good data disk.

## A worked example

**An empty, not bootable OFS disk.** The 1,024 bytes are `44 4F 53 00` and 1,020 zero bytes. The boot code is run only when type and checksum are both right, so with a zero checksum field the disk is simply not started from. If a checksum is wanted: the sum of the longs is $444F5300, so the checksum is NOT $444F5300 = $BBB0ACFF. For `DOS\1` it is $BBB0ACFE.

**A bootable OFS disk** with the standard boot code above and 880 at offset 8:

```text
offset 0    44 4F 53 00
offset 4    E3 3D 0E 73     checksum
offset 8    00 00 03 70     880
offset 12   43 FA 00 3E 70 25 4E AE FD D8 4A 80 67 0C 22 40
offset 28   08 E9 00 06 00 22 4E AE FE 62 43 FA 00 18 4E AE
offset 44   FF A0 4A 80 67 0A 20 40 20 68 00 16 70 00 4E 75
offset 60   70 FF 4E 75 64 6F 73 2E 6C 69 62 72 61 72 79 00
offset 76   65 78 70 61 6E 73 69 6F 6E 2E 6C 69 62 72 61 72
offset 92   79
offset 93   zeros up to offset 1,023
```

Adding all 256 longs with the carry rule, with $E33D0E73 in place, gives $FFFFFFFF.

## Sources

- [The .ADF format FAQ by Laurent Clevy](https://github.com/adflib/ADFlib/blob/master/doc/FAQ/adf_info.txt), version 1.14: section 4.1 (layout, type values, checksum) and section 5.2 (standard boot code).
- [Amiga Mail, "Notes on 1.2 Amiga Trackdisk Format"](https://discmaster.textfiles.com/file/18/Amiga%20Developer%20CD%20v2.1.iso/Reference/Amiga_Mail_Vol1/Trackdisk/Notes1.2Track), Amiga, Inc.: the `BootBlock` structure, the `KICK` type, the registers at entry and return, the 1.2 boot code.
- [AmigaOS wiki, "DCFS and LNFS Low Level Data Structures"](https://wiki.amigaos.net/wiki/DCFS_and_LNFS_Low_Level_Data_Structures): types `DOS\6` and `DOS\7`.
- [Linux kernel documentation, Amiga file system](https://github.com/torvalds/linux/blob/master/Documentation/filesystems/affs.rst): the meaning of `DOS\0` to `DOS\5`.
- The checksums in the worked example were computed for this page.
