# FFS

The Fast File System, type `DOS\1`, and the later variants of the Amiga file system: international names, directory cache and long file names. The ADF FAQ dates FFS to AmigaDOS 2.04 and the old file system to AmigaDOS 1.2.

FFS uses the blocks of the old file system with one main change: data blocks hold only data. This page gives the changes. Every block that is not changed is on the page [OFS](ofs.md), which must be read first.

## What it holds and cannot hold

The same as OFS: directories, files, names of up to 30 characters (107 in the long name variants), comments, protection bits, dates, and also hard links and soft links.

Compared with OFS it holds more data on the same disk (512 bytes in a data block, not 488) and is faster to read, because whole runs of data blocks can be read straight into memory. What it gives up: a data block cannot be checked or traced back to its file, so a lost file header means the file's blocks cannot be found again.

It cannot hold files of 4 GB or more, or names that differ only in upper and lower case.

## How to recognise it

The fourth byte of the [boot block](boot-block.md):

| Type | Data blocks | Names hashed with | Directory cache | Name length |
|---|---|---|---|---|
| `DOS\0` | OFS, with header | plain upper case | no | 30 |
| `DOS\1` | FFS, data only | plain upper case | no | 30 |
| `DOS\2` | OFS | international | no | 30 |
| `DOS\3` | FFS | international | no | 30 |
| `DOS\4` | OFS | international | yes | 30 |
| `DOS\5` | FFS | international | yes | 30 |
| `DOS\6` | OFS | international | no | 107 |
| `DOS\7` | FFS | international | no | 107 |

Sources: ADF FAQ, section 4.1 (0 to 5); AmigaOS wiki, "DCFS and LNFS Low Level Data Structures" (6 and 7).

On a hard disk partition the same value is also in the field `de_DosType` of the partition block ([Rigid Disk Block](rigid-disk-block.md)).

## Layout: what FFS changes

### Data block

| Offset | Size | Content |
|---|---|---|
| 0 | BSIZE | File data |

No type, no pointer back to the header, no sequence number, no checksum. A file of n bytes uses n / BSIZE data blocks, rounded up. The last block is used only up to the file size (`byte_size` in the file header).

### File header and extension blocks

The same layout as in OFS. The differences in use:

- `first_data` (offset 16) still points to the first data block.
- The data blocks can be found only through the pointer tables of the file header and the extension blocks. There is no chain through the data blocks.
- With 512-byte blocks the header reaches 72 x 512 = 36,864 bytes of file; each extension block 36,864 more.

Source: ADF FAQ, section 4.4.

### Everything else

Root block, bitmap blocks, bitmap extension blocks, directory blocks, the hash function, checksums and dates are the same as on the [OFS](ofs.md) page.

## Links

Hard links and soft links came with FFS. Their blocks are on the [OFS](ofs.md) page, because the block shape is the same for all variants. The FAQ notes that soft links did not work well and that AmigaDOS 3.0 took the support for them out again.

## International mode (`DOS\2`, `DOS\3`, and all higher types)

Only one thing changes: the upper-case rule used in the hash function and when names are compared.

```text
upper(c):
    if c is 97 to 122 ("a" to "z"):            c - 32
    if c is 224 to 254 and c is not 247:       c - 32
    otherwise:                                 c
```

Codes 224 to 254 are the small accented letters of ISO 8859-1; their capital forms are 192 to 222. Code 247 is the division sign and stays (its partner 215 is the multiplication sign).

The plain rule of `DOS\0` and `DOS\1` changes only "a" to "z". So a name with an accented letter can land in a different place of the hash table in the two modes, and "É" and "é" are the same name only in the international mode.

Source: ADF FAQ, section 5.4.

## Directory cache (`DOS\4`, `DOS\5`)

Added in Kickstart 3.0. Each directory gets a list of cache blocks that hold a short copy of every entry (name, size, date, protection, comment), so a directory can be listed without reading every header block. The normal blocks and hash chains are all still there and must be kept right; the cache is a copy.

The first cache block of a directory is in the field `extension` at BSIZE-8 (offset 504) of the root block or directory block. Every directory has at least one cache block, also when it is empty.

### Directory cache block

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | type | 33 ($21) |
| 4 | 4 | header_key | This block's own number |
| 8 | 4 | parent | The directory the cache belongs to |
| 12 | 4 | records_nb | Number of records in this block |
| 16 | 4 | next_dirc | The next cache block of the same directory, 0 for the last |
| 20 | 4 | chksum | Checksum, the normal rule |
| 24 | BSIZE-24 | records | The records, one after the other |

### One record

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | header | Block number of the entry's header block (for a link: the link block) |
| 4 | 4 | size | File size in bytes; 0 for a directory or link |
| 8 | 4 | protect | Protection bits |
| 12 | 2 | UID | Owner number |
| 14 | 2 | GID | Group number |
| 16 | 2 | days | Date: days since 1 January 1978, cut to 16 bits |
| 18 | 2 | mins | Minutes since midnight |
| 20 | 2 | ticks | Fiftieths of a second in the minute |
| 22 | 1 | type | The entry's secondary type as one signed byte: 2 directory, -3 ($FD) file, 3 soft link, 4 link to directory, -4 ($FC) link to file |
| 23 | 1 | name_len | Length of the name, 1 to 30 |
| 24 | name_len | name | Name |
| 24 + name_len | 1 | comm_len | Length of the comment |
| 25 + name_len | comm_len | comment | Comment |
| | 0 or 1 | | One zero byte if needed to make the record an even number of bytes |

The size of a record is not stored. It is 25 + name_len + comm_len, plus 1 if that is odd.

Rules from the AmigaOS wiki:

- The number of records must be equal to `records_nb`.
- If there is room left after the last record, the list ends with a long of 0.
- A block type of 32 marks an early test form of the record without the UID and GID fields. It was never released and must not be written.
- The date has only 16 bits for the days, so it covers about 179 years from 1978.
- Empty space in a cache block is not joined up again when entries are deleted.

The ADF FAQ gives the longest comment in a record as 22 characters and the record size as 26 to 77 bytes. The wiki gives no such limit. A reader must take the lengths from the record. Which limit the Commodore file system keeps when it writes: Not known. Writing a file with a 79-character comment on a `DOS\5` disk under Kickstart 3.1 and looking at the cache block would settle it.

Sources: ADF FAQ, sections 4.7 and 5.3; AmigaOS wiki, "DCFS and LNFS Low Level Data Structures".

## Long file names (`DOS\6`, `DOS\7`)

Added in 2001 in the version of the file system that shipped with AmigaOS 4. Names of files, directories and links can have up to 107 characters. The name of the disk stays at 30. Hashing is always international. There is no directory cache.

The root block, bitmap, data blocks and the hash function do not change. Two things change.

### Header blocks: name and comment share one field

In file header, directory, hard link and soft link blocks, the area from BSIZE-184 to BSIZE-49 is laid out anew:

| Offset | For 512 | Size | Old layout | Long name layout |
|---|---|---|---|---|
| BSIZE-184 | 328 | 80 | comment (length byte + 79) | start of NaC |
| BSIZE-104 | 408 | 12 | unused | NaC goes on |
| BSIZE-92 | 420 | 12 | date | NaC goes on |
| BSIZE-80 | 432 | 8 | start of name | end of NaC (NaC is 112 bytes, 328 to 439) |
| BSIZE-72 | 440 | 4 | name goes on | CommentBlock: pointer to a comment block, or 0 |
| BSIZE-68 | 444 | 8 | name goes on | 0 |
| BSIZE-60 | 452 | 12 | end of name (up to 463) | date: days, mins, ticks |
| BSIZE-48 | 464 | | as before | as before |

`NaC` holds two texts one after the other, each as a length byte and its characters: first the name, then the comment. Example: name "barney", comment "fred" is stored as `06 62 61 72 6E 65 79 04 66 72 65 64`. A name "wilma" with no comment here is `05 77 69 6C 6D 61 00`.

If name and comment do not both fit in 112 bytes, the comment length in NaC is 0 and the comment is put in a block of its own, named by CommentBlock. So a comment length of 0 in NaC means "no comment" only if CommentBlock is also 0.

### Comment block

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | Type | 64 |
| 4 | 4 | OwnKey | This block's own number |
| 8 | 4 | HeaderKey | The header block the comment belongs to |
| 12 | 8 | | 0 |
| 20 | 4 | Checksum | The normal rule |
| 24 | 80 | Comment | Length byte and up to 79 characters |
| 104 | 408 | | 0 |

### Root block: two more fields

| Offset | For 512 | Size | Name | Content |
|---|---|---|---|---|
| BSIZE-44 | 468 | 4 | NumBlocksUsed | Number of blocks marked in use in the bitmap. Valid only when bm_flag says the bitmap is valid. 0 = not known, count from the bitmap. |
| BSIZE-16 | 496 | 4 | FileSystemType | The same four bytes as at the start of the boot block (`DOS\6` or `DOS\7`). 0 on all other types. |

Source: AmigaOS wiki, "DCFS and LNFS Low Level Data Structures". That page gives the structures for 512-byte blocks; the BSIZE offsets here are worked out from them.

## Block sizes

Floppy disks always have 512-byte blocks. A hard disk partition can have larger blocks: the Linux documentation gives 512 to 32,768 bytes for all the types above. The block size is the sector size times `de_SectorPerBlock` of the partition. All offsets written BSIZE-n move with the block size, and the hash table has BSIZE/4 - 56 places.

## Other file systems seen in the type field

| Type | Meaning | Source |
|---|---|---|
| multi-user (muFS) forms of the six types | They use the UID, GID and the upper protection bits. Their type values are not given in the source read. | Linux affs documentation |
| `PFS` + byte | Professional File System, a different layout | ADF FAQ, section 4.1 |
| `UNI\0`, `UNI\1`, `UNI\2` | Unix partitions on an A3000UX | ADF FAQ, section 6 |

These are not described here.

## Checksums

The same as OFS: all longs of the block add up to 0. FFS data blocks have none.

## How it maps to the real disk

As OFS: block n is at byte n x BSIZE of the image or partition.

## Variants and faulty files

- The wiki notes that the FFS does not update the "disk changed" date of the root block (v_days) as it should; it changes the root date (r_days) in its place. Do not rely on v_days.
- A disk whose boot block says one type and whose blocks are written in another (for example data blocks with OFS headers under `DOS\1`) is damaged or was patched by hand. The type byte decides what the system does.
- Directory cache disks where the cache does not match the real entries: the real entries (hash table and header blocks) are right; the cache must be rebuilt.

## A worked example

### The same file on OFS and FFS

A file of 100,000 bytes on a floppy disk:

| | OFS | FFS |
|---|---|---|
| Bytes in a data block | 488 | 512 |
| Data blocks | 100,000 / 488 = 204.9, so 205 | 100,000 / 512 = 195.3, so 196 |
| Pointers in the file header | 72 | 72 |
| Extension blocks | (205 - 72) / 72 = 1.85, so 2 | (196 - 72) / 72 = 1.72, so 2 |
| Blocks in all, with the header | 208 | 199 |
| Bytes used in the last data block | 100,000 - 204 x 488 = 448 | 100,000 - 195 x 512 = 160 |

### The hash of a name in the two modes

The one-letter name "é" (code 233) with 72 hash places:

- Plain rule: hash = 1; 1 x 13 + 233 = 246; 246 MOD 72 = 30.
- International rule: 233 becomes 201 ("É"); 1 x 13 + 201 = 214; 214 MOD 72 = 70.

The name "É" (code 201) gives 70 in both modes.

### An empty directory cache block

For the root directory of a blank `DOS\5` floppy, at block 882:

| Offset | Bytes | Meaning |
|---|---|---|
| 0 | 00 00 00 21 | type 33 |
| 4 | 00 00 03 72 | own number 882 |
| 8 | 00 00 03 70 | belongs to block 880 |
| 12 | 00 00 00 00 | no records |
| 16 | 00 00 00 00 | no next block |
| 20 | FF FF F8 FD | checksum: 0 - ($21 + $372 + $370) |

The root block then has 882 at offset 504, and blocks 880, 881 and 882 are marked in use in the bitmap.

## Sources

- [The .ADF format FAQ by Laurent Clevy](https://github.com/adflib/ADFlib/blob/master/doc/FAQ/adf_info.txt), version 1.14: sections 4.1 (types), 4.4 (data blocks), 4.6 (links), 4.7 and 5.3 (directory cache), 5.4 (international mode), 6 (other types).
- [AmigaOS wiki, "DCFS and LNFS Low Level Data Structures"](https://wiki.amigaos.net/wiki/DCFS_and_LNFS_Low_Level_Data_Structures), Olaf Barthel: directory cache rules, the long name layout, the comment block, the root block fields.
- [Linux kernel documentation, Amiga file system](https://github.com/torvalds/linux/blob/master/Documentation/filesystems/affs.rst): the six types, block sizes, the multi-user types.
- The numbers in the worked examples were computed for this page.
