# HDF

Hard disk file. A plain copy of the blocks of an Amiga hard disk, or of one partition of it, with nothing added. The name ending is `.hdf`. A gzip-packed one is `.hdz` (see [ADZ](adz.md) for the gzip layout).

There are two kinds, and nothing in the name tells them apart:

- **A whole disk**, starting with the partition table ([Rigid Disk Block](rigid-disk-block.md)).
- **One partition**, starting with the [boot block](boot-block.md) of its file system.

Commodore did not define this file. It is what copying a disk block by block gives, and the name and the rules for it come from Amiga emulators. The ADF FAQ describes the partition kind.

## What the file holds and cannot hold

It holds the data blocks in order: block 0 first, 512 bytes each (or the block size of the disk).

It cannot hold:

- For the partition kind: the shape of the disk (heads, sectors on a track), the device name, the boot priority, the file system type as a mount entry. These must come from outside, or be guessed as below.
- For both kinds: bad block marks of the real drive, the drive's name and model (the whole-disk kind keeps the names its RDSK block has).

## How to recognise it

| First bytes | Kind |
|---|---|
| `RDSK` at the start of one of the first blocks | Whole disk with a Rigid Disk Block |
| `DOS` + a byte 0 to 7 at offset 0 | One partition with an AmigaDOS file system |
| anything else | Not known from the file: a partition with another file system, or one not yet formatted |

Source for `DOS` at the start of the partition kind: ADF FAQ, section 7.

!!! info "Not in the Commodore documents"
    To tell the kinds apart, the first 16 blocks of 512 bytes are read. A block that starts with `RDSK` followed by three zero bytes marks a whole disk. The long at offset 16 of that block is the block size; 0 there is taken as 512. A few other signatures mark partition tables of single non-Commodore controllers and are not covered here.

    Source: [WinUAE, hardfile.cpp lines 1270 to 1292](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/hardfile.cpp#L1270-L1292).

## Layout

### Whole disk

| Offset | Content |
|---|---|
| block 0 to 15 | The RDSK block is in one of these |
| the first cylinders | PART, FSHD, LSEG and BADB blocks |
| de_LowCyl x heads x sectors x block size | Start of each partition, as its PART block says |

Everything is on the page [Rigid Disk Block](rigid-disk-block.md). The shape of the disk is in the RDSK block (rdb_Cylinders, rdb_Heads, rdb_Sectors) and the shape each partition is mounted with is in its PART block.

### One partition

| Offset | Content |
|---|---|
| 0 | Block 0: boot block, starts with the file system type |
| 512 | Block 1: second boot block |
| root x 512 | Root block of the file system |
| ... | All other blocks, see [OFS](ofs.md) and [FFS](ffs.md) |

The file is the partition from its first to its last block. The number of blocks is the file size divided by 512.

## Checksums

None in the file. The blocks inside have their own.

## How geometry is chosen

The Amiga file system needs the number of heads (surfaces), the blocks on a track, the reserved blocks and the first and last cylinder. Two of these matter for finding data:

```text
blocks  = cylinders x heads x blocks_per_track
root    = (reserved + blocks - 1) / 2            (whole number division)
```

If the heads and sectors used now are not the ones the file system was made with, and the product changes, the root block is looked for in the wrong place and the disk seems empty. So the choice below must match what made the file.

### Whole disk

The values are read from the RDSK block and each PART block. Nothing is guessed.

!!! info "Not in the Commodore documents"
    Values from the RDSK block are used first. If there are none, values the user gave are used. If there are none of those either, a shape is guessed for a disk on an IDE port: 63 sectors on a track, and heads by size: 16 up to 504 MB, 32 up to 1,008 MB, 64 up to 2,016 MB, 128 up to 4,032 MB, 255 above; cylinders = blocks / (63 x heads). (MB here is 1,024 x 1,024 bytes.)

    Source: [WinUAE, hardfile.cpp lines 119 to 167](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/hardfile.cpp#L119-L167).

### One partition

The ADF FAQ gives the usual shape: 1 head, 32 blocks on a track, and as many cylinders as the size gives. Its example mount list has 1 reserved block.

!!! info "Not in the Commodore documents"
    The default for a partition file:

    | Value | Default |
    |---|---|
    | Block size | 512 |
    | Heads (surfaces) | 1 |
    | Blocks on a track | 32 |
    | Reserved blocks | 2 |
    | Cylinders | file size / 512 / (heads x blocks on a track) |

    For a file of 1,048,576,000 bytes or more: 16 heads, and the blocks on a track start at 32 and are doubled until the number of cylinders is below 32,768.

    Source: [WinUAE, hardfile.cpp lines 272 to 287](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/hardfile.cpp#L272-L287). A second reference implementation has the same rule: [FS-UAE, hardfile.cpp lines 286 to 300](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/hardfile.cpp#L286-L300).

The FAQ's 1 reserved block and the default of 2 above differ. The FAQ's value is from an example mount list for one 8 MB file. With 512 cylinders x 1 x 32 = 16,384 blocks, the root block is (1 + 16,383) / 2 = 8,192 with 1 reserved block and (2 + 16,383) / 2 = 8,192 with 2: the same. For an even number of blocks the two always give the same root block, and with 32 blocks on a track the number is always even. This page uses 2, the value the boot block layout needs (two boot blocks).

**Checking a guess.** A guessed shape can be tested when the file starts with `DOS`:

!!! info "Not in the Commodore documents"
    Compute root = (2 + cylinders x heads x blocks_on_a_track - 1) / 2, read that block, and test: the long at offset 0 is 2, the longs at 4 and 8 are 0, the last long is 1, and all longs of the block add up to 0. If the test fails, try the next shape.

    Source: [WinUAE, hardfile.cpp lines 235 to 270](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/hardfile.cpp#L235-L270).

The test follows from the root block layout on the page [OFS](ofs.md).

## How it maps to the real disk

Block n of the file is block n of the disk or partition, at byte n x block size. A whole-disk file written block by block to a real disk of at least the same size gives a working Amiga disk, and the other way round.

To mount a partition file on a real Amiga or under Linux, the same heads, blocks on a track, reserved blocks and cylinder range must be given by hand.

**Byte order on an IDE disk.** The file holds the bytes in the order the Amiga has them in memory, and that is also the order on the drive: the first byte of a block in the file is the first byte the drive sends. The IDE ports of the Amiga 600, 1200 and 4000 swap the two halves of the data word so that this comes out right (see [the IDE page](../components/hard-disk-ide.md#byte-order-of-the-data-register)). So the same whole-disk file works on a SCSI and on an IDE disk, and no bytes are swapped when it is copied.

**From a floppy image to a hard disk.** The simplest whole-disk file that starts an Amiga: a rigid disk block in block 0, a PART block in block 1, the rest of the first two cylinders empty, and after them a copy of an [ADF](adf.md) file. The shape is that of the floppy (2 heads, 11 sectors), so every block number inside the file system stays right. In the PART block: LowCyl 2, HighCyl 81, 2 reserved blocks, the bootable flag, and as file system type the first four bytes of the floppy. They are not the same on every floppy (Workbench 3.1.4 has `DOS` and 3, older ones `DOS` and 0), so copy them and do not assume them. Kickstart 3.1.4 is not strict about it: with `DOS` and 0 in the PART block and a Workbench 3.1.4 floppy behind it, it started all the same. Tested with the Workbench 3.1.4 floppy in an emulator: Kickstart 3.1.4 starts from it as an IDE disk and Workbench opens. icon.library must come from the Install disk, as with the floppy.

The Kickstart 3.1.4 IDE driver looks for the RDSK block in blocks 0 to 15, one at a time, and no further.

## Variants and faulty files

- **A one-partition file given to a machine as a whole disk.** The ROM finds no RDSK block in the first 16 blocks. With an empty disk, Kickstart 3.1.4 reads those 16 blocks, stops, and shows its usual picture that asks for a floppy; nothing tells the user why.
- **A fixed VHD file** (a format of Microsoft, not of the Amiga). It is a plain image with a 512-byte block at the end that starts with `conectix`. Without that last block it is a whole-disk file.

- A whole-disk file whose RDSK block gives more cylinders than the file has. The partitions that lie inside the file still work.
- A partition file whose size is not a whole number of cylinders. The blocks after the last full cylinder are not used.
- A partition file made with another shape than the default (for example 16 heads and 63 sectors from a real drive). Use the root block test above with the likely shapes.

## A worked example

A partition file of 8,388,608 bytes (8 MB) that starts with `44 4F 53 00`:

```text
blocks             = 8,388,608 / 512 = 16,384
heads              = 1
blocks on a track  = 32
cylinders          = 16,384 / 32 = 512     (LowCyl 0, HighCyl 511)
reserved           = 2
root block         = (2 + 16,384 - 1) / 2 = 8,192
root block offset  = 8,192 x 512 = 4,194,304 = $400000
bitmap blocks      = (16,384 - 2) / 4,064 = 4.03, so 5
```

At $400000 the file must have `00 00 00 02`, and `00 00 00 01` at $4001FC.

The mount entry to go with it, as the FAQ shows it: Surfaces 1, BlocksPerTrack 32, LowCyl 0, HighCyl 511, DosType $444F5300.

## Sources

- Kickstart 3.1.4 for the Amiga 500 and 600 (46.143), run in an emulator with whole-disk files made for the purpose: the search for the RDSK block and the start from a copied floppy.
- [The .ADF format FAQ by Laurent Clevy](https://github.com/adflib/ADFlib/blob/master/doc/FAQ/adf_info.txt), version 1.14, section 7: the partition kind, `DOS` at the start, 1 head and 32 sectors, the example mount list.
- The reference code linked in each box.
- The worked example was computed for this page.
