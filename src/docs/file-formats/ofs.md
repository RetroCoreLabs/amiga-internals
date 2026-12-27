# OFS

The Old File System, the first AmigaDOS disk layout (Kickstart 1.x), type `DOS\0`. This page gives every block of it. The Fast File System and the later variants use the same blocks with a few changes; those changes are on the page [FFS](ffs.md).

The blocks sit inside a floppy image ([ADF](adf.md)) or a hard disk partition ([HDF](hdf.md)).

## What it holds and cannot hold

- A tree of directories with files, each with a name of up to 30 characters, a comment of up to 79 characters, protection bits and a date.
- File data with a 24-byte header in every data block, so a block holds 488 bytes of the file.

It cannot hold file names longer than 30 characters, files of 4 GB or more (the size is a 32-bit number), or names that differ only in upper and lower case.

## How to recognise it

The first four bytes of the disk or partition are `DOS` and a zero byte (see [Boot block](boot-block.md)). The root block in the middle of the disk has type 2, secondary type 1 and a good checksum.

## General rules

- All numbers are big-endian. A "long" is 32 bits.
- A block is 512 bytes on floppy disks. The tables below write BSIZE for the block size; offsets counted from the end are given as BSIZE-n and, in a second column, for 512 bytes.
- Blocks are numbered from 0 at the start of the disk or partition. A block number stored in a block is called a pointer. 0 means "none".
- Names and comments are stored as a length byte followed by the characters, with no ending zero. The character set is ISO 8859-1.
- `/` and `:` cannot be used in names.

Source for this page, unless another is named: ADF FAQ, sections 4 and 5.

## Where the blocks are

| Block | Content |
|---|---|
| 0, 1 | [Boot block](boot-block.md) (the reserved blocks) |
| root | Root block |
| root + 1 | Normally the first bitmap block |
| all others | Directory, file header, extension, data and bitmap blocks |

The root block number:

```text
highKey = cylinders x surfaces x blocks_per_track - 1      (the last block)
rootKey = (reserved + highKey) / 2                         (whole number division)
```

For a double density floppy: (2 + 1759) / 2 = 880. For a high density floppy: (2 + 3519) / 2 = 1760.

New blocks are taken from the root block upward to the end, then from the start of the disk; so a fresh disk fills from the middle (ADF FAQ, section 4.4; the allocation order is the file system's own habit and a reader must not rely on it).

## The block header and the two type numbers

Every block except the bitmap block and the FFS data block starts with a type long, and directory-like blocks end with a secondary type long.

| Type (offset 0) | Name | Used by |
|---|---|---|
| 2 | T_HEADER | Root, directory, file header, links |
| 8 | T_DATA | OFS data block |
| 16 | T_LIST | File extension block |
| 33 | DIRCACHE | Directory cache block ([FFS](ffs.md) page) |

| Secondary type (offset BSIZE-4) | Name | Block |
|---|---|---|
| 1 | ST_ROOT | Root block |
| 2 | ST_USERDIR | Directory |
| 3 | ST_SOFTLINK | Soft link |
| 4 | ST_LINKDIR | Hard link to a directory |
| -3 ($FFFFFFFD) | ST_FILE | File header, file extension block |
| -4 ($FFFFFFFC) | ST_LINKFILE | Hard link to a file |

## Checksum

The same rule for every block that has a checksum (root, directory, file header, extension, OFS data, bitmap, directory cache). It is not the rule of the boot block.

```text
set the checksum long to 0
sum = 0
for each big-endian long L of the block (BSIZE / 4 of them):
    sum = (sum + L) AND $FFFFFFFF          (carries are dropped)
checksum = (0 - sum) AND $FFFFFFFF
```

To check: the sum of all longs of the block, with the checksum in place, is 0.

The checksum long is at offset 20, except in the bitmap block, where it is at offset 0.

## Dates

A date is three longs:

| Long | Content |
|---|---|
| days | Days since 1 January 1978. Day 0 is 1 January 1978. |
| mins | Minutes since midnight, 0 to 1,439 |
| ticks | Fiftieths of a second since the start of the minute, 0 to 2,999 |

The ticks are fiftieths on every machine, PAL or NTSC. The FAQ notes that many programs take a day count of 0 as "no date".

## Root block

| Offset | For 512 | Size | Name | Content |
|---|---|---|---|---|
| 0 | 0 | 4 | type | 2 |
| 4 | 4 | 4 | header_key | 0 |
| 8 | 8 | 4 | high_seq | 0 |
| 12 | 12 | 4 | ht_size | Size of the hash table in longs = BSIZE/4 - 56. 72 ($48) for 512 bytes. |
| 16 | 16 | 4 | first_data | 0 |
| 20 | 20 | 4 | chksum | Checksum |
| 24 | 24 | 4 x ht_size | ht[] | Hash table: pointers to the first entry of each chain |
| BSIZE-200 | 312 | 4 | bm_flag | $FFFFFFFF = the bitmap is valid. 0 = not valid; the system rebuilds it before writing. |
| BSIZE-196 | 316 | 4 x 25 | bm_pages[] | Pointers to the bitmap blocks. 0 ends the list. |
| BSIZE-96 | 416 | 4 | bm_ext | Pointer to the first bitmap extension block, or 0 |
| BSIZE-92 | 420 | 12 | r_days, r_mins, r_ticks | Date the root directory was last changed |
| BSIZE-80 | 432 | 1 | name_len | Length of the disk name, 1 to 30 |
| BSIZE-79 | 433 | 30 | diskname | Disk name |
| BSIZE-49 | 463 | 1 | | 0 |
| BSIZE-48 | 464 | 8 | | 0 |
| BSIZE-40 | 472 | 12 | v_days, v_mins, v_ticks | Date anything on the disk was last changed |
| BSIZE-28 | 484 | 12 | c_days, c_mins, c_ticks | Date the disk was formatted |
| BSIZE-16 | 496 | 4 | next_hash | 0 |
| BSIZE-12 | 500 | 4 | parent_dir | 0 |
| BSIZE-8 | 504 | 4 | extension | 0 (FFS with directory cache: first cache block) |
| BSIZE-4 | 508 | 4 | sec_type | 1 |

The Kickstart 1.2 structure had 26 bitmap pointers and no bm_ext field; the later layout made the last of them the extension pointer (Amiga Mail, "Notes on 1.2 Amiga Trackdisk Format"; AmigaOS wiki, which says the 1.x file system wrote protection bits over that place by mistake and so could not use partitions above about 53 MB).

## Bitmap block

One bit for each block. 1 = free, 0 = in use.

| Offset | Size | Content |
|---|---|---|
| 0 | 4 | Checksum |
| 4 | BSIZE - 4 | Map: BSIZE/4 - 1 longs (127 for 512 bytes), 32 blocks each |

The map starts with the first block after the reserved blocks (block 2 on a floppy). The reserved blocks have no bits. In each long, bit 0 (the lowest) is the lowest block number.

```text
n     = block - reserved
long  = n / 32            (map long number, 0 first; file offset 4 + 4 x long)
bit   = n MOD 32
```

Examples on a floppy: block 2 is long 0 bit 0. Block 880 is long 27 bit 14. Block 1759 is long 54 bit 29.

One bitmap block covers 127 x 32 = 4,064 blocks at 512 bytes. A floppy needs one. Bits past the last block of the disk are 0 in the last used long; the longs after it are not used.

Number of bitmap blocks = (blocks - reserved) / ((BSIZE/4 - 1) x 32), rounded up.

### Bitmap extension block

Used when more than 25 bitmap blocks are needed (hard disks).

| Offset | Size | Content |
|---|---|---|
| 0 | BSIZE - 4 | Pointers to bitmap blocks (127 for 512 bytes) |
| BSIZE-4 | 4 | Pointer to the next bitmap extension block, 0 for the last |

It has no type and no checksum.

## Directory hash

To find a name in a directory, compute its hash, take the pointer in that place of the hash table, and follow the chain of `hash_chain` pointers until the name matches.

```text
hash = length of the name
for each character c of the name, in order:
    hash = hash x 13
    hash = hash + upper(c)
    hash = hash AND $7FF
hash = hash MOD ht_size          (72 for 512-byte blocks)
```

`upper(c)` for OFS without the international mode: `a` to `z` (97 to 122) become `A` to `Z`; every other code stays. Names are compared with the same rule, so "Readme" and "README" are the same name.

The international variants use a different `upper`; see [FFS](ffs.md).

A new entry whose place in the table is already taken is put in the chain. The FAQ says it is added at the end; it also passes on a note that the chain is kept sorted by block number. A reader must follow the whole chain and not rely on the order. A writer that keeps the chain sorted by rising block number satisfies both.

To list a directory, walk all places of the hash table and all chains.

## Directory block

| Offset | For 512 | Size | Name | Content |
|---|---|---|---|---|
| 0 | 0 | 4 | type | 2 |
| 4 | 4 | 4 | header_key | This block's own number |
| 8 | 8 | 12 | | 0 |
| 20 | 20 | 4 | chksum | Checksum |
| 24 | 24 | 4 x ht_size | ht[] | Hash table |
| BSIZE-200 | 312 | 4 | | 0 |
| BSIZE-196 | 316 | 2 | UID | Owner number (0 unless a multi-user system is used) |
| BSIZE-194 | 318 | 2 | GID | Group number |
| BSIZE-192 | 320 | 4 | protect | Protection bits |
| BSIZE-188 | 324 | 4 | | 0 |
| BSIZE-184 | 328 | 1 | comm_len | Length of the comment, 0 to 79 |
| BSIZE-183 | 329 | 79 | comment | Comment |
| BSIZE-104 | 408 | 12 | | 0 |
| BSIZE-92 | 420 | 12 | days, mins, ticks | Date of the last change |
| BSIZE-80 | 432 | 1 | name_len | Length of the name, 1 to 30 |
| BSIZE-79 | 433 | 30 | dirname | Name |
| BSIZE-49 | 463 | 1 | | 0 |
| BSIZE-48 | 464 | 8 | | 0 |
| BSIZE-40 | 472 | 4 | next_link | First hard link to this directory, or 0 (FFS) |
| BSIZE-36 | 476 | 20 | | 0 |
| BSIZE-16 | 496 | 4 | hash_chain | Next entry with the same hash in the parent directory, or 0 |
| BSIZE-12 | 500 | 4 | parent | The directory this one is in |
| BSIZE-8 | 504 | 4 | extension | 0 (FFS with directory cache: first cache block) |
| BSIZE-4 | 508 | 4 | sec_type | 2 |

### Protection bits

| Bit | When set |
|---|---|
| 0 | Cannot be deleted |
| 1 | Cannot be run |
| 2 | Cannot be written |
| 3 | Cannot be read |
| 4 | Archived (has been backed up) |
| 5 | Pure (can be kept in memory and shared) |
| 6 | Script |
| 7 | Hold |
| 8-11 | Group: delete, execute, write, read (multi-user systems) |
| 12-15 | Others: delete, execute, write, read (multi-user systems) |
| 16-30 | Reserved |
| 31 | Run as the owner (multi-user systems) |

Bits 0 to 3 are turned over compared with what a user sees: 0 means the action is allowed. A new file has all bits 0.

## File header block

| Offset | For 512 | Size | Name | Content |
|---|---|---|---|---|
| 0 | 0 | 4 | type | 2 |
| 4 | 4 | 4 | header_key | This block's own number |
| 8 | 8 | 4 | high_seq | Number of data block pointers used in this block |
| 12 | 12 | 4 | data_size | 0 |
| 16 | 16 | 4 | first_data | Pointer to the first data block, or 0 |
| 20 | 20 | 4 | chksum | Checksum |
| 24 | 24 | 4 x (BSIZE/4 - 56) | data_blocks[] | Data block pointers, filled from the end (see below). 72 for 512 bytes. |
| BSIZE-200 | 312 | 4 | | 0 |
| BSIZE-196 | 316 | 2 | UID | Owner number |
| BSIZE-194 | 318 | 2 | GID | Group number |
| BSIZE-192 | 320 | 4 | protect | Protection bits |
| BSIZE-188 | 324 | 4 | byte_size | Size of the file in bytes |
| BSIZE-184 | 328 | 1 | comm_len | Length of the comment |
| BSIZE-183 | 329 | 79 | comment | Comment |
| BSIZE-104 | 408 | 12 | | 0 |
| BSIZE-92 | 420 | 12 | days, mins, ticks | Date of the last change |
| BSIZE-80 | 432 | 1 | name_len | Length of the name |
| BSIZE-79 | 433 | 30 | filename | Name |
| BSIZE-49 | 463 | 1 | | 0 |
| BSIZE-48 | 464 | 4 | | 0 |
| BSIZE-44 | 468 | 4 | real_entry | 0 |
| BSIZE-40 | 472 | 4 | next_link | First hard link to this file, or 0 (FFS) |
| BSIZE-36 | 476 | 20 | | 0 |
| BSIZE-16 | 496 | 4 | hash_chain | Next entry with the same hash, or 0 |
| BSIZE-12 | 500 | 4 | parent | The directory the file is in |
| BSIZE-8 | 504 | 4 | extension | Pointer to the first extension block, or 0 |
| BSIZE-4 | 508 | 4 | sec_type | -3 ($FFFFFFFD) |

**The pointer table is filled backward.** The pointer to the first data block is in the last place of the table (offset BSIZE-204, which is 308 for 512 bytes). The second is in the place before it, and so on. With 512-byte blocks: data block k of the file (k from 0) is at offset 308 - 4 x k. A file with 7 data blocks uses the places at offsets 308 down to 284 and has high_seq = 7.

An empty file is a file header alone: byte_size 0, high_seq 0, first_data 0, no pointers.

## File extension block

Holds the pointers that do not fit in the file header: the 73rd to 144th in the first extension block, and so on.

| Offset | For 512 | Size | Name | Content |
|---|---|---|---|---|
| 0 | 0 | 4 | type | 16 |
| 4 | 4 | 4 | header_key | This block's own number |
| 8 | 8 | 4 | high_seq | Number of pointers used in this block |
| 12 | 12 | 8 | | 0 |
| 20 | 20 | 4 | chksum | Checksum |
| 24 | 24 | 4 x (BSIZE/4 - 56) | data_blocks[] | Data block pointers, filled from the end like the file header |
| BSIZE-200 | 312 | 184 | | 0 |
| BSIZE-16 | 496 | 4 | | 0 |
| BSIZE-12 | 500 | 4 | parent | The file header block |
| BSIZE-8 | 504 | 4 | extension | The next extension block, 0 for the last |
| BSIZE-4 | 508 | 4 | sec_type | -3 |

## Data block (OFS)

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | type | 8 |
| 4 | 4 | header_key | The file header block |
| 8 | 4 | seq_num | Number of this data block in the file. The first is 1. |
| 12 | 4 | data_size | Bytes of file data in this block, at most BSIZE-24 (488) |
| 16 | 4 | next_data | The next data block, 0 for the last |
| 20 | 4 | chksum | Checksum |
| 24 | BSIZE-24 | data | File data |

Every data block but the last is full (488 bytes). Bytes after the data in the last block are not part of the file.

A file can be read in two ways: by the pointer tables of the header and extension blocks, or by starting at first_data and following next_data. Both must give the same blocks.

Number of blocks for a file of n bytes at 512 bytes a block: data blocks d = n / 488 rounded up; extension blocks = (d - 72) / 72 rounded up when d is above 72; plus one header block.

## Links

Links came with the FFS but use the same block shape.

**Hard link.** A block like a file header with:

| Offset | For 512 | Content |
|---|---|---|
| 0 | 0 | type 2 |
| 4 | 4 | Own block number |
| 20 | 20 | Checksum |
| BSIZE-192 | 320 | protect |
| BSIZE-184 | 328 | comm_len, comment |
| BSIZE-92 | 420 | days, mins, ticks |
| BSIZE-80 | 432 | name_len, name of the link |
| BSIZE-44 | 468 | real_entry: the file header or directory block the link stands for |
| BSIZE-40 | 472 | next_link: the next link to the same real entry, or 0 |
| BSIZE-16 | 496 | hash_chain |
| BSIZE-12 | 500 | parent |
| BSIZE-4 | 508 | sec_type: -4 for a link to a file, 4 for a link to a directory |

All other bytes are 0. The real entry's next_link points to the newest link, each link's next_link to the one made before it, and the oldest has 0. Every link's real_entry points straight to the real entry, never to another link.

**Soft link.** The same, with sec_type 3, no real_entry and no next_link. The path it stands for is at offset 24 as text ended by a zero byte, at most BSIZE-224-1 characters (287 for 512 bytes).

## Deleting

When a file is deleted, its header is taken out of the hash table or chain and its blocks are marked free in the bitmap. The blocks themselves are not cleared.

## How it maps to the real disk

Block n is at byte n x BSIZE of the image or partition. On a floppy, see [ADF](adf.md) for block to cylinder, side and sector.

## Variants and faulty files

- `DOS\2` is OFS with the international `upper`; `DOS\4` is OFS with directory cache; `DOS\6` is OFS with long names. All are on the [FFS](ffs.md) page.
- Hard disk partitions can have blocks larger than 512 bytes (1,024 up to 32,768; Linux affs documentation). Then every "BSIZE" value above changes: the hash table has BSIZE/4 - 56 places, and the hash is taken modulo that.
- A root block with bm_flag = 0 means the bitmap cannot be trusted. A reader can ignore the bitmap. A writer must rebuild it first: mark all blocks free, then walk every directory and file and mark each block found.
- Disks from Kickstart 1.x may have no usable date in v_days.
- The ticks value can be above 2,999 or the minutes above 1,439 on damaged disks. Check before turning them into a time.

## A worked example

### Hash values

With 72 places (512-byte blocks) and the plain `upper`:

| Name | Hash |
|---|---|
| `s` | 24 |
| `c` | 8 |
| `Devs` | 22 |
| `Startup-Sequence` | 49 |
| `file_1a`, `file_24`, `file_5u` | 56, all three |

Step by step for `c`: hash = 1 (the length); 1 x 13 + 67 (`C`) = 80; 80 AND $7FF = 80; 80 MOD 72 = 8. The pointer for `c` is at offset 24 + 4 x 8 = 56 of the directory block.

The three `file_` names share place 56, so two of them are reached through hash_chain.

### A blank double density disk

Three things are written: the boot block, the root block at 880 and the bitmap block at 881. All bytes not named are 0.

Boot block: `44 4F 53 00` at offset 0.

Root block (block 880, file offset $6E000), disk name "Empty", all three dates day 6,000 (6 June 1994), minute 750 (12:30), tick 1,500 (30 seconds):

| Offset | Bytes | Meaning |
|---|---|---|
| 0 | 00 00 00 02 | type 2 |
| 12 | 00 00 00 48 | 72 hash places |
| 20 | 86 41 2E 27 | checksum |
| 312 | FF FF FF FF | bitmap valid |
| 316 | 00 00 03 71 | bitmap block 881 |
| 420 | 00 00 17 70, 00 00 02 EE, 00 00 05 DC | root date |
| 432 | 05 45 6D 70 74 79 | length 5, "Empty" |
| 472 | 00 00 17 70, 00 00 02 EE, 00 00 05 DC | disk date |
| 484 | 00 00 17 70, 00 00 02 EE, 00 00 05 DC | format date |
| 508 | 00 00 00 01 | secondary type 1 |

The sum of all longs without the checksum is $79BED1D9, and 0 - $79BED1D9 = $86412E27.

Bitmap block (block 881):

| Offset | Bytes | Meaning |
|---|---|---|
| 0 | C0 00 C0 37 | checksum |
| 4 to 111 | FF FF FF FF x 27 | blocks 2 to 865 free |
| 112 | FF FF 3F FF | long 27: bits 14 and 15 clear, blocks 880 and 881 in use |
| 116 to 219 | FF FF FF FF x 26 | blocks 898 to 1729 free |
| 220 | 3F FF FF FF | long 54: blocks 1730 to 1759 free; the top two bits have no block |
| 224 to 511 | 00 | not used |

## Sources

- [The .ADF format FAQ by Laurent Clevy](https://github.com/adflib/ADFlib/blob/master/doc/FAQ/adf_info.txt), version 1.14: sections 4.2 to 4.6 (all block layouts, hash, checksum, dates, links) and 5.1 (blank disk).
- [Amiga Mail, "Notes on 1.2 Amiga Trackdisk Format"](https://discmaster.textfiles.com/file/18/Amiga%20Developer%20CD%20v2.1.iso/Reference/Amiga_Mail_Vol1/Trackdisk/Notes1.2Track), Amiga, Inc.: root block at 880, bitmap at 881, how the first bitmap is filled, the 1.2 root block with 26 bitmap pointers.
- [AmigaOS wiki, "DCFS and LNFS Low Level Data Structures"](https://wiki.amigaos.net/wiki/DCFS_and_LNFS_Low_Level_Data_Structures), Olaf Barthel: the root and directory block structures with field notes (bitmap flag, bitmap extension and the 53 MB limit).
- [Linux kernel documentation, Amiga file system](https://github.com/torvalds/linux/blob/master/Documentation/filesystems/affs.rst): block sizes.
- The hash values, checksums and the date in the worked example were computed for this page.
