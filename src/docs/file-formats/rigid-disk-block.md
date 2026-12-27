# Rigid Disk Block

The partition table of an Amiga hard disk. It is a set of linked blocks at the start of the disk: one RDSK block that describes the drive, and lists of PART, FSHD, LSEG and BADB blocks that hang from it. The hard disk driver in the controller's ROM reads them at start-up and mounts the partitions.

Inside a disk image file the blocks are at the same places; see [HDF](hdf.md).

## What it holds and cannot hold

- The size and shape of the drive (cylinders, heads, sectors).
- Any number of partitions, each with a name, a place on the disk, a file system type and a boot priority.
- File system programs stored on the disk itself, so a disk can carry a newer file system than the ROM has.
- A list of bad blocks and their replacements.
- A drive start-up program.

It cannot hold partitions that do not start and end on a cylinder border: a partition is given in whole cylinders.

Source: include file `devices/hardblocks.h`, release 44.2.

## How to recognise it

One of the first blocks of the disk starts with the four bytes `RDSK` (52 44 53 4B) and its checksum is right.

## General rules

- All numbers are 32-bit big-endian unless said.
- Every block starts with the same four fields: a four-letter ID, the number of longs that the checksum covers, the checksum, and the SCSI address of the host.
- A pointer to another block is a block number counted from the start of the disk, in blocks of `rdb_BlockBytes` bytes. **"None" is $FFFFFFFF, not 0**, because 0 is a valid block number.
- Text fields are plain bytes, filled with spaces or zeros.
- The structures are given for 512-byte blocks. With larger blocks the BADB and LSEG blocks hold more.

## Checksum

The same rule for all five block types.

```text
n = the long at offset 4 (SummedLongs)
set the long at offset 8 to 0
sum = 0
for each of the first n big-endian longs L of the block:
    sum = (sum + L) AND $FFFFFFFF
checksum = (0 - sum) AND $FFFFFFFF
store it at offset 8
```

To check: the first n longs add up to 0.

Source: `devices/hardblocks.h` ("longword sum to zero"); ADF FAQ, section 6.

!!! info "Not in the Commodore documents"
    A reader refuses a block whose SummedLongs is 0 or larger than the block. The ID is compared before the sum is made.

    Source: [WinUAE, filesys.cpp lines 8358 to 8378](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/filesys.cpp#L8358-L8378).

## Where the RDSK block is: the documents and the reference code disagree

**What the Commodore document says.** `devices/hardblocks.h`: the RDSK block must be within the first `RDB_LOCATION_LIMIT` blocks, and that limit is 16. So it is in one of blocks 0 to 15. The ADF FAQ (section 6) says the same.

**One reference implementation** has two search routines. The one that mounts the partitions reads blocks 0 to 62 and takes the first block with a good `RDSK` checksum: [WinUAE, filesys.cpp lines 8903 to 8960](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/filesys.cpp#L8903-L8960). The one that only looks at an image to find out what kind it is reads blocks 0 to 15: [WinUAE, hardfile.cpp lines 1270 to 1283](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/hardfile.cpp#L1270-L1283).

**A second reference implementation** does the same in both places: [FS-UAE, filesys.cpp lines 8947 to 9004](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/filesys.cpp#L8947-L9004) (blocks 0 to 62) and [FS-UAE, hardfile.cpp lines 1305 to 1318](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/hardfile.cpp#L1305-L1318) (blocks 0 to 15).

**What the search found.** Every other description found gives 16: the Linux kernel header [affs_hardblocks.h](https://github.com/torvalds/linux/blob/master/include/uapi/linux/affs_hardblocks.h) defines the limit as 16; the partition library of [GNU parted](https://www.gnu.org/software/parted/api/rdb_8c.html) searches blocks 0 to 15; the [Wikipedia article on the rigid disk block](https://en.wikipedia.org/wiki/Amiga_rigid_disk_block) says "anywhere within its first 16 blocks". Nothing was found on how far the scsi.device of a real controller ROM searches.

**What this page uses.**

- A writer puts the RDSK block in blocks 0 to 15. Block 0 is the normal place. That is right by every source.
- A reader searches blocks 0 to 15 and may go on to block 62. Searching further cannot go wrong on a disk made to the rule, and it reads disks that only the reference implementations accept.

How far the ROMs search. Each one was run with Kickstart in an emulator, on a disk with no rigid disk block, and the block numbers it asked for were written down:

| ROM | Blocks asked for |
|---|---|
| A590 / A2091 boot ROM 6.0 | 0 to 9 |
| A590 / A2091 boot ROM 6.6 and 7.0 | 0 to 15 |
| Kickstart 3.1.4 for the A500 and A600, its IDE driver | 0 to 15 |

ROM 6.0 compares its counter with 10, at card offset `$29EA`. So a disk that must work with every A590 has its RDSK block in blocks 0 to 9. The ROM of the Amiga 3000: Not known; the same test would settle it.

Kickstart 3.1.4 is not strict about de_DosType: a partition with a DOS\3 file system and `DOS\0` in de_DosType started.

## RDSK: the rigid disk block

256 bytes are defined. SummedLongs is 64.

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | rdb_ID | `RDSK` ($5244534B) |
| 4 | 4 | rdb_SummedLongs | Number of longs in the checksum: 64 |
| 8 | 4 | rdb_ChkSum | Checksum |
| 12 | 4 | rdb_HostID | SCSI address of the controller, normally 7 |
| 16 | 4 | rdb_BlockBytes | Size of a disk block in bytes, normally 512 |
| 20 | 4 | rdb_Flags | Flag bits, see below |
| 24 | 4 | rdb_BadBlockList | First BADB block, or $FFFFFFFF |
| 28 | 4 | rdb_PartitionList | First PART block, or $FFFFFFFF |
| 32 | 4 | rdb_FileSysHeaderList | First FSHD block, or $FFFFFFFF |
| 36 | 4 | rdb_DriveInit | First LSEG block of the drive start-up program, or $FFFFFFFF |
| 40 | 24 | rdb_Reserved1 | Six longs of $FFFFFFFF |
| 64 | 4 | rdb_Cylinders | Number of cylinders of the drive |
| 68 | 4 | rdb_Sectors | Sectors on a track |
| 72 | 4 | rdb_Heads | Number of heads |
| 76 | 4 | rdb_Interleave | Interleave |
| 80 | 4 | rdb_Park | Cylinder where the heads are parked |
| 84 | 12 | rdb_Reserved2 | 0 |
| 96 | 4 | rdb_WritePreComp | First cylinder with write precompensation |
| 100 | 4 | rdb_ReducedWrite | First cylinder with reduced write current |
| 104 | 4 | rdb_StepRate | Step rate of the drive |
| 108 | 20 | rdb_Reserved3 | 0 |
| 128 | 4 | rdb_RDBBlocksLo | First block of the area kept for these blocks |
| 132 | 4 | rdb_RDBBlocksHi | Last block of that area |
| 136 | 4 | rdb_LoCylinder | First cylinder that partitions may use |
| 140 | 4 | rdb_HiCylinder | Last cylinder that partitions may use |
| 144 | 4 | rdb_CylBlocks | Blocks in one cylinder = heads x sectors |
| 148 | 4 | rdb_AutoParkSeconds | Seconds without use before the heads are parked; 0 = never |
| 152 | 4 | rdb_HighRDSKBlock | Highest block used by RDSK, PART, FSHD, LSEG and BADB blocks (replacement blocks not counted) |
| 156 | 4 | rdb_Reserved4 | 0 |
| 160 | 8 | rdb_DiskVendor | Maker of the drive, text |
| 168 | 16 | rdb_DiskProduct | Model of the drive, text |
| 184 | 4 | rdb_DiskRevision | Revision of the drive, text |
| 188 | 8 | rdb_ControllerVendor | Maker of the controller, text |
| 196 | 16 | rdb_ControllerProduct | Model of the controller, text |
| 212 | 4 | rdb_ControllerRevision | Revision of the controller, text |
| 216 | 40 | rdb_DriveInitName | File name the drive start-up program came from, text ended by a zero byte. Added in release 44; reserved (0) before. |

rdb_Flags:

| Bit | Value | Name | Meaning when set |
|---|---|---|---|
| 0 | $01 | RDBFF_LAST | No more disks to set up after this one on this controller |
| 1 | $02 | RDBFF_LASTLUN | No higher unit number to set up at this SCSI address |
| 2 | $04 | RDBFF_LASTTID | No higher SCSI address to set up on this bus |
| 3 | $08 | RDBFF_NORESELECT | Do not use reselection with this drive |
| 4 | $10 | RDBFF_DISKID | The drive name fields are valid |
| 5 | $20 | RDBFF_CTRLRID | The controller name fields are valid |
| 6 | $40 | RDBFF_SYNCH | The drive can use synchronous SCSI transfer |

The ADF FAQ gives $17 as a typical value.

The size of the drive in bytes is cylinders x heads x sectors x BlockBytes. The blocks from RDBBlocksLo to RDBBlocksHi, normally the first cylinders, are kept for the blocks on this page. Partitions lie between LoCylinder and HiCylinder.

Source: `devices/hardblocks.h`; ADF FAQ, section 6.1 (typical values).

## BADB: bad block list

One 512-byte block. More blocks can follow through `bbb_Next`.

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | bbb_ID | `BADB` ($42414442) |
| 4 | 4 | bbb_SummedLongs | Number of longs in the checksum (128 for a full 512-byte block) |
| 8 | 4 | bbb_ChkSum | Checksum |
| 12 | 4 | bbb_HostID | SCSI address of the controller |
| 16 | 4 | bbb_Next | Next BADB block, or $FFFFFFFF |
| 20 | 4 | bbb_Reserved | |
| 24 | 8 x 61 | bbb_BlockPairs | 61 pairs: bad block number (4), replacement block number (4) |

How unused pairs are marked: Not known from the include file. Looking at a BADB block written by Commodore's HDToolBox would settle it.

## PART: partition block

256 bytes are defined. SummedLongs is 64. One block for each partition, linked through `pb_Next`.

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | pb_ID | `PART` ($50415254) |
| 4 | 4 | pb_SummedLongs | 64 |
| 8 | 4 | pb_ChkSum | Checksum |
| 12 | 4 | pb_HostID | SCSI address of the controller |
| 16 | 4 | pb_Next | Next PART block, or $FFFFFFFF |
| 20 | 4 | pb_Flags | Bit 0 ($01, PBFF_BOOTABLE): the machine may start from this partition. Bit 1 ($02, PBFF_NOMOUNT): do not mount at start-up. |
| 24 | 8 | pb_Reserved1 | |
| 32 | 4 | pb_DevFlags | Flags to use when the device driver is opened |
| 36 | 32 | pb_DriveName | Device name without the colon, as a length byte followed by the characters (for example `03 44 48 30` for "DH0") |
| 68 | 60 | pb_Reserved2 | |
| 128 | 80 | pb_Environment | The DOS environment vector, 20 longs, see below |
| 208 | 48 | pb_EReserved | Room for a longer environment vector |

### The DOS environment vector

The same 20 longs that a mount list gives. Offsets are in the PART block; the index is the place in the vector.

| Offset | Index | Name | Content |
|---|---|---|---|
| 128 | 0 | de_TableSize | Number of longs that follow this one. At least 11; 16 when it goes up to de_DosType; 19 for the full vector. |
| 132 | 1 | de_SizeBlock | Size of a disk block in longs: 128 for 512 bytes |
| 136 | 2 | de_SecOrg | 0 |
| 140 | 3 | de_Surfaces | Number of heads |
| 144 | 4 | de_SectorPerBlock | Disk blocks in one file system block. 1 normally. |
| 148 | 5 | de_BlocksPerTrack | Blocks on a track |
| 152 | 6 | de_Reserved | Blocks kept free at the start of the partition (boot blocks). Usually 2. |
| 156 | 7 | de_PreAlloc | Blocks kept free at the end of the partition. Usually 0. |
| 160 | 8 | de_Interleave | Usually 0 |
| 164 | 9 | de_LowCyl | First cylinder of the partition |
| 168 | 10 | de_HighCyl | Last cylinder of the partition |
| 172 | 11 | de_NumBuffers | Number of cache buffers the file system starts with |
| 176 | 12 | de_BufMemType | Kind of memory for the buffers: 1 = any (public), 3 = chip, 5 = fast |
| 180 | 13 | de_MaxTransfer | Most bytes the driver may move in one request |
| 184 | 14 | de_Mask | Address mask: a buffer whose address has bits outside this mask cannot be used by the driver directly |
| 188 | 15 | de_BootPri | Boot priority, signed. The bootable partition with the highest value is tried first. |
| 192 | 16 | de_DosType | File system type, the same four bytes as at the start of the partition: $444F5300 = old file system, $444F5301 = fast file system, and so on (see [FFS](ffs.md)) |
| 196 | 17 | de_Baud | Baud rate, for serial handlers; not used for disks |
| 200 | 18 | de_Control | Control word for the handler or file system |
| 204 | 19 | de_BootBlocks | Number of blocks of boot code at the start of the partition (see [Boot block](boot-block.md)) |

The include file describes index 4 and index 7 in two ways: the structure calls them sectors per block and blocks reserved at the end, while the older index names beside it say "not used; must be 1" and "not used; must be 0". Later file systems use index 4 for larger blocks.

The ADF FAQ adds these other values seen in de_DosType: `UNI\0`, `UNI\1`, `UNI\2` for Unix partitions and `resv` for a reserved one.

Where the partition is on the disk:

```text
blocks per cylinder = de_Surfaces x de_BlocksPerTrack
first block         = de_LowCyl x blocks per cylinder
number of blocks    = (de_HighCyl - de_LowCyl + 1) x blocks per cylinder
byte offset         = first block x de_SizeBlock x 4
```

The file system inside counts its blocks from 0 at the first block of the partition. Its root block is at (de_Reserved + number of blocks - 1) / 2 when de_SectorPerBlock is 1 (see [OFS](ofs.md)).

Sources: `devices/hardblocks.h`; `dos/filehandler.h` (the environment vector); ADF FAQ, section 6.

## FSHD: file system header block

256 bytes are defined. SummedLongs is 64. One block for each file system stored on the disk.

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | fhb_ID | `FSHD` ($46534844) |
| 4 | 4 | fhb_SummedLongs | 64 |
| 8 | 4 | fhb_ChkSum | Checksum |
| 12 | 4 | fhb_HostID | SCSI address of the controller |
| 16 | 4 | fhb_Next | Next FSHD block, or $FFFFFFFF |
| 20 | 4 | fhb_Flags | |
| 24 | 8 | fhb_Reserved1 | |
| 32 | 4 | fhb_DosType | The type this file system serves. A partition whose de_DosType is equal uses it. |
| 36 | 4 | fhb_Version | Version of the file system (see the box below the table) |
| 40 | 4 | fhb_PatchFlags | Which of the longs that follow are to be put into the device node of the partition (see the box below the table) |
| 44 | 4 | fhb_Type | Device node type: 0 |
| 48 | 4 | fhb_Task | 0 |
| 52 | 4 | fhb_Lock | 0 |
| 56 | 4 | fhb_Handler | 0 |
| 60 | 4 | fhb_StackSize | Stack size for the file system task |
| 64 | 4 | fhb_Priority | Priority of the file system task |
| 68 | 4 | fhb_Startup | 0 |
| 72 | 4 | fhb_SegListBlocks | First LSEG block of the file system program |
| 76 | 4 | fhb_GlobalVec | BCPL global vector to start with (see the box below the table) |
| 80 | 92 | fhb_Reserved2 | |
| 172 | 84 | fhb_FileSysName | File name the file system came from, text ended by a zero byte. Added in release 44; reserved before. |

The include file does not spell out the split of fhb_Version, the bit order of fhb_PatchFlags or the -1 in fhb_GlobalVec. It gives only the example "$180 to substitute SegList and GlobalVec".

!!! info "Not in the Commodore documents"
    - fhb_Version: the word at offset 36 is the version, the word at offset 38 the revision.
    - A file system on the disk is used only when its version and revision, taken together as one number, are higher than those of a file system for the same type that the machine already has (in its ROM or loaded before).
    - fhb_PatchFlags: bit i set means the long at offset 44 + 4 x i (i from 0) is copied into the device node. Bit 7 is fhb_SegListBlocks and bit 8 fhb_GlobalVec, which fits the include file's $180.
    - fhb_GlobalVec is -1 for a file system that is not a BCPL program and 0 for the old BCPL file system.

    Source: [WinUAE, filesys.cpp lines 8851 to 8858](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/filesys.cpp#L8851-L8858) (version), [WinUAE, filesys.cpp lines 8178 to 8182](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/filesys.cpp#L8178-L8182) (patch flags), [WinUAE, filesys.cpp lines 8988 to 8988](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/filesys.cpp#L8988-L8988) (global vector).

## LSEG: load segment block

Holds a piece of a program file (a file system or the drive start-up program). The blocks are linked through `lsb_Next`. The pieces put end to end are the program as a normal Amiga load file (hunk format).

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | lsb_ID | `LSEG` ($4C534547) |
| 4 | 4 | lsb_SummedLongs | Number of longs in the checksum. 128 for a full 512-byte block. Also says how much of the block is used: data is longs 5 to SummedLongs - 1. |
| 8 | 4 | lsb_ChkSum | Checksum |
| 12 | 4 | lsb_HostID | SCSI address of the controller |
| 16 | 4 | lsb_Next | Next LSEG block, or $FFFFFFFF |
| 20 | 4 x 123 | lsb_LoadData | Program data |

Source: `devices/hardblocks.h`; ADF FAQ, section 6.4.

## How it maps to the real disk

```mermaid
flowchart TD
    RDSK["RDSK<br/>block 0 to 15"]
    BADB["BADB list"]
    PART1["PART 1"]
    PART2["PART 2"]
    FSHD["FSHD"]
    LSEG1["LSEG"]
    LSEG2["LSEG"]
    DINIT["LSEG<br/>drive start-up"]
    P1["Partition 1<br/>cylinders LowCyl to HighCyl"]
    P2["Partition 2"]
    RDSK -- rdb_BadBlockList --> BADB
    RDSK -- rdb_PartitionList --> PART1
    PART1 -- pb_Next --> PART2
    RDSK -- rdb_FileSysHeaderList --> FSHD
    FSHD -- fhb_SegListBlocks --> LSEG1
    LSEG1 -- lsb_Next --> LSEG2
    RDSK -- rdb_DriveInit --> DINIT
    PART1 -.-> P1
    PART2 -.-> P2
    style RDSK fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style BADB fill:#FFF3E0,stroke:#E65100,color:#E65100
    style PART1 fill:#E0F7FA,stroke:#00838F,color:#00838F
    style PART2 fill:#E0F7FA,stroke:#00838F,color:#00838F
    style FSHD fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style LSEG1 fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style LSEG2 fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style DINIT fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style P1 fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style P2 fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
```

The include file advises keeping all these blocks in the first cylinders, outside every partition, because formatting a partition overwrites its reserved blocks.

## Variants and faulty files

No list of faulty files seen was found in the sources. Advice of this page for a reader:

- Stop a list at $FFFFFFFF, and also when a block does not have the wanted ID or a good checksum.
- Count the blocks followed in a list and stop at a sane limit, so that a list that points back at itself does not hang the reader.
- Use the PART blocks, not the RDSK drive size, to decide where data is.

## A worked example

A disk of 1,024 cylinders, 16 heads and 63 sectors of 512 bytes (528,482,304 bytes), with the first two cylinders (blocks 0 to 2,015) kept for these blocks and one PART block at block 1:

| Offset | Bytes | Meaning |
|---|---|---|
| 0 | 52 44 53 4B | `RDSK` |
| 4 | 00 00 00 40 | 64 longs |
| 8 | AD BB 8A 3B | checksum |
| 12 | 00 00 00 07 | host 7 |
| 16 | 00 00 02 00 | 512 bytes |
| 20 | 00 00 00 17 | flags |
| 24 | FF FF FF FF | no bad block list |
| 28 | 00 00 00 01 | first PART at block 1 |
| 32 | FF FF FF FF | no file systems |
| 36 | FF FF FF FF | no start-up program |
| 40 to 63 | FF x 24 | reserved |
| 64 | 00 00 04 00 | 1,024 cylinders |
| 68 | 00 00 00 3F | 63 sectors |
| 72 | 00 00 00 10 | 16 heads |
| 76 | 00 00 00 01 | interleave 1 |
| 80 | 00 00 04 00 | park at 1,024 |
| 96 | 00 00 04 00 | precompensation from 1,024 |
| 100 | 00 00 04 00 | reduced write from 1,024 |
| 104 | 00 00 00 03 | step rate 3 |
| 128 | 00 00 00 00 | reserved area from block 0 |
| 132 | 00 00 07 DF | to block 2,015 |
| 136 | 00 00 00 02 | partitions from cylinder 2 |
| 140 | 00 00 03 FF | to cylinder 1,023 |
| 144 | 00 00 03 F0 | 1,008 blocks in a cylinder |
| 148 | 00 00 00 00 | no auto park |
| 152 | 00 00 00 01 | highest block used: 1 |

All other bytes of the 256 are 0. The first 64 longs without the checksum add up to $524475C5, and 0 - $524475C5 = $ADBB8A3B.

A partition over cylinders 2 to 1,023 starts at block 2 x 1,008 = 2,016, which is byte 1,032,192, and is 1,022 x 1,008 = 1,030,176 blocks (527,450,112 bytes) long.

## Sources

- Include file [devices/hardblocks.h](http://amigadev.elowar.com/read/ADCD_2.1/Includes_and_Autodocs_3._guide/node05DB.html), release 44.2, Amiga, Inc.: all five structures, the flag bits, the location limit, the $FFFFFFFF rule.
- Include file [dos/filehandler.h](http://amigadev.elowar.com/read/ADCD_2.1/Includes_and_Autodocs_3._guide/node05FD.html), Amiga, Inc.: the environment vector.
- [The .ADF format FAQ by Laurent Clevy](https://github.com/adflib/ADFlib/blob/master/doc/FAQ/adf_info.txt), version 1.14, section 6: byte offsets, typical values, other type values.
- The reference code and search results named in the section on where the RDSK block is.
- The checksum in the worked example was computed for this page.
