# DMS

Disk Masher System. A packed floppy disk image made by the Amiga program DMS. It was the usual way to send whole disks over modems and bulletin boards. The name ending is `.dms`.

Commodore had no part in this format. No official description exists. This page follows two public descriptions: a note on the header by Laurent Clevy, and the public domain unpacker xDMS by Andre Rodrigues de la Rocha, whose source code was read for the packing modes.

## What the file holds and cannot hold

It holds the sector data of an AmigaDOS floppy disk, one cylinder (both sides) at a time, packed. It can also hold a text shown before unpacking (the banner) and a short description (FILE_ID.DIZ). It can hold only a part of a disk, for example cylinders 0 to 39.

It cannot hold anything a plain [ADF](adf.md) cannot hold: no sector labels, no raw tracks, no copy protection.

## How to recognise it

The first four bytes are `DMS!` (44 4D 53 21). The header is 56 bytes and ends with a CRC that must match.

## Layout

All numbers are big-endian.

```text
file header (56 bytes)
track header (20 bytes) + packed data
track header (20 bytes) + packed data
...
```

### File header, 56 bytes

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | | `DMS!` |
| 4 | 4 | | ` PRO` (a space, then PRO) or `FILE`. The note gives the two values without saying what sets them. |
| 8 | 4 | infobits | Flag bits, see below |
| 12 | 4 | date | Date the file was made, seconds since 1 January 1970 |
| 16 | 2 | lowtrack | First cylinder in the file. Can be wrong when cylinders were appended later. |
| 18 | 2 | hightrack | Last cylinder in the file. Can be wrong for the same reason. |
| 20 | 4 | packedsize | Total size of the packed data |
| 24 | 4 | unpackedsize | Total size after unpacking, normally 901,120 |
| 28 | 2 | OS_Version | Version of the operating system that made the file. Bit 15 set = machine with the AGA chip set. |
| 30 | 2 | OS_Revision | |
| 32 | 2 | MachineCPU | 0 = 68000, 1 = 68010, 2 = 68020, 3 = 68030, 4 = 68040, 5 = 68060 |
| 34 | 2 | CPUCopro | Floating point chip: 0 = none, 1 = 68881, 2 = 68882 |
| 36 | 2 | MachineType | 0 = unknown, 1 = Amiga, 2 = PC, 3 = Atari, 4 = Macintosh |
| 38 | 2 | DisketteType2 | Used by DMS version 2. Same values as DisketteType. |
| 40 | 2 | CPUmhz | Processor speed in MHz times 100 (2500 = 25 MHz) |
| 42 | 4 | Timecreate | The note gives no meaning |
| 46 | 2 | VersionCreator | Version of DMS that made the file, times 100 (111 = version 1.11) |
| 48 | 2 | VersionNeeded | Lowest version that can unpack the file |
| 50 | 2 | DisketteType | 0 = unknown, 1 = OFS (also used for a disk that is not AmigaDOS), 2 = FFS, 3 = OFS international, 4 = FFS international, 5 = OFS directory cache, 6 = FFS directory cache, 7 = not a disk image but a file archive ("FMS") |
| 52 | 2 | Compressionmode | The packing mode used most: 0 to 6, see the track header |
| 54 | 2 | InfoHeaderCRC | CRC of bytes 4 to 53 |

infobits:

| Value | Meaning |
|---|---|
| 1 | NOZERO: blocks marked free in the bitmap were not cleared before packing |
| 2 | ENCRYPT: the track data is encrypted with a password |
| 4 | APPENDS: cylinders were appended to the file later |
| 8 | BANNER: a banner text is in the file |
| 16 | HIGHDENSITY: high density disk |
| 32 | PC: MS-DOS disk |
| 64 | DMS_DEVICE_FIX |
| 128 | Made by the registered version |
| 256 | A FILE_ID.DIZ text is in the file |

A reader needs only: the signature, the CRC, infobits bit 2 (password needed) and DisketteType 7 (refuse). Everything else is for showing to the user.

Sources: DMS header note by Laurent Clevy (all fields); xDMS source file `pfile.c` (the fields it reads, the meaning of bit 128, the CRC range).

### Track header, 20 bytes

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 2 | | `TR` (54 52) |
| 2 | 2 | number | Cylinder number 0 to 79. 80 = FILE_ID.DIZ text. $FFFF = banner text. |
| 4 | 2 | | Not used |
| 6 | 2 | pklen1 | Number of bytes of packed data that follow this header in the file |
| 8 | 2 | pklen2 | Number of bytes after the first unpacking stage |
| 10 | 2 | unpklen | Number of bytes after the last unpacking stage. 11,264 for a double density cylinder. |
| 12 | 1 | flags | Bit 0: keep the unpacker state for the next track (0 = set it back to the start after this track). Bit 1: (heavy modes) new code tables are in this track. Bit 2: (heavy modes) a run-length stage follows. |
| 13 | 1 | cmode | Packing mode 0 to 6 |
| 14 | 2 | usum | Sum of all bytes of the unpacked data, low 16 bits |
| 16 | 2 | dcrc | CRC of the pklen1 bytes as they are in the file |
| 18 | 2 | hcrc | CRC of bytes 0 to 17 of this header |

The packed data follows right after the header. The next track header follows right after the data.

One "track" is one cylinder: side 0 then side 1, 22 sectors, 11,264 bytes. Unpacked cylinder n goes to offset n x 11,264 of the [ADF](adf.md).

Rules the unpacker follows:

- The file ends at the end of the data or at the first place where a track header does not start with `TR`. Some files have text or zeros after the last track.
- Only headers with number below 80 and unpklen above 2,048 are disk data.
- A header with number 0 and unpklen 1,024 is not disk data. It is a made-up boot block with advertising, put in by some packers. Skip it.
- The sizes pklen1, pklen2 and unpklen are never above 32,000.

Source: xDMS source file `pfile.c`; DMS header note by Laurent Clevy for the field names.

## Checksums

**CRC.** The 16-bit CRC known as CRC-16 of the ARC archiver: start value 0, for each byte XOR it into the low byte of the CRC, then eight times: shift right one bit, and XOR with $A001 if the bit shifted out was 1. Nothing is done to the result at the end. The CRC of the nine ASCII characters "123456789" is $BB3D.

It is used three times: file header (bytes 4 to 53, stored at 54), track header (bytes 0 to 17, stored at 18), packed track data (stored at 16 of the track header).

**Sum.** `usum` is the plain sum of all unpacked bytes of the track, cut to 16 bits.

Source: xDMS source file `crc_csum.c`. The check value $BB3D was computed for this page.

## Password

When infobits bit 2 is set, the packed bytes of every track except number 80 are encrypted. The key is 16 bits. It starts as the CRC (as above) of the password text and runs on through the whole file, from track to track.

For each packed byte, in order:

```text
t    = stored byte
out  = t XOR (low 8 bits of key)
key  = ((key >> 1) + t) AND $FFFF
```

The dcrc in the track header is over the stored (encrypted) bytes. A wrong password shows as a failed unpack or a wrong usum.

Source: xDMS source files `pfile.c` and `xdms.c`.

## Packing modes

| cmode | Name | Stages |
|---|---|---|
| 0 | NOCOMP | None. The data is the cylinder. |
| 1 | SIMPLE | Run-length |
| 2 | QUICK | Quick, then run-length |
| 3 | MEDIUM | Medium, then run-length |
| 4 | DEEP | Deep, then run-length |
| 5 | HEAVY1 | Heavy with a 4 KB window. Then run-length only if flags bit 2 is set. |
| 6 | HEAVY2 | Heavy with an 8 KB window. Then run-length only if flags bit 2 is set. |

The first stage produces pklen2 bytes. The run-length stage produces unpklen bytes. In mode 1 the run-length stage reads the stored data directly.

All of quick, medium, deep and heavy copy from a window of earlier output. The unpacker has one window buffer and four write positions, one for each of these modes. They are set at the start of the file, and again after every track whose flags bit 0 is 0:

| What | Start value |
|---|---|
| Window | first $3FC8 bytes are zero |
| Quick position | 251 |
| Medium position | $3FBE |
| Deep position | $3FC4 |
| Heavy position | 0 |
| Deep code tree | back to its start form |

When flags bit 0 is 1, the window, the positions and the deep tree carry over to the next track, so a track can copy from the tracks before it.

Bits are read from the packed data most significant bit first.

Source for all of this section: xDMS source files `pfile.c`, `u_init.c`, `getbits.c`, `u_rle.c`, `u_quick.c`, `u_medium.c`, `u_deep.c`, `u_heavy.c`, `maketbl.c` and `tables.c`.

### Run-length (mode 1, and second stage of the others)

Read bytes until unpklen bytes are produced:

| Input | Output |
|---|---|
| a byte that is not $90 | that byte |
| $90 $00 | one byte $90 |
| $90 n b, with n from $01 to $FE | byte b, n times |
| $90 $FF b hi lo | byte b, (hi x 256 + lo) times |

A run that would go past unpklen is an error.

### Quick (mode 2)

Window of 256 bytes. Position p (kept modulo 256).

Until pklen2 bytes are produced:

- Read 1 bit. If it is 1: read 8 bits, that is a literal byte. Output it and store it at window[p]; p goes up by 1.
- If it is 0: read 2 bits, length = that + 2 (2 to 5). Read 8 bits d. Copy `length` bytes, one at a time, from window[p - d - 1], each also stored at window[p]; both go up by 1.

After the track: p = (p + 5) AND 255.

### The two tables used by medium and deep

Two tables of 256 entries, indexed by an 8-bit value i:

| i | d_code[i] | d_len[i] |
|---|---|---|
| $00-$1F | 0 | 3 |
| $20-$4F | 1, 2, 3 (16 entries each) | 4 |
| $50-$8F | 4 to 11 (8 entries each) | 5 |
| $90-$BF | 12 to 23 (4 entries each) | 6 |
| $C0-$EF | 24 to 47 (2 entries each) | 7 |
| $F0-$FF | 48 to 63 (1 entry each) | 8 |

They are a fixed code for the top 6 bits of a number: common small values get short codes. "Extend i" below means: u = d_len[i]; read u more bits; i = ((i << u) OR those bits) AND $FF.

### Medium (mode 3)

Window of 16,384 bytes (positions AND $3FFF).

Until pklen2 bytes are produced:

- Read 1 bit. If 1: read 8 bits, a literal byte, output and store as in quick.
- If 0: read 8 bits c. length = d_code[c] + 3. Extend c. Then high = d_code[c]; extend c again; distance = high x 256 + c. Copy `length` bytes from window[p - distance - 1].

After the track: p = (p + 66) AND $3FFF.

### Deep (mode 4)

Window of 16,384 bytes. The symbols are coded with a Huffman tree that changes after every symbol (the method of the program LZHUF by Haruyasu Yoshizaki).

There are 314 symbols: 0 to 255 are literal bytes; 256 to 313 mean "copy", with length = symbol - 253 (3 to 60).

The tree has 627 nodes, numbered so that the counts never go down with the node number. Node 626 is the root. Each node has a count. At the start every symbol has count 1 and is a leaf at node 0 to 313 in symbol order; node 314 + k is the parent of nodes 2k and 2k + 1 and its count is the sum of theirs.

To read one symbol: start at the root. Read one bit; 0 takes the lower-numbered of the two children, 1 the higher. Repeat until a leaf is reached.

After each symbol the tree is updated:

1. If the root's count is $8000, rebuild first: keep only the leaves, in node order, with count = (count + 1) / 2; then make the parents again in pairs, putting each new parent at the place that keeps the counts in order.
2. Starting at the leaf of the symbol and going up to the root: add 1 to the node's count. If the count is now larger than the next node's count, swap this node (with what hangs under it) with the last node further up the list whose count is smaller than the new count, and go on from that place.

For a copy symbol, the distance follows: read 8 bits i; high = d_code[i]; extend i; distance = high x 256 + i. Copy from window[p - distance - 1].

After the track: p = (p + 60) AND $3FFF.

### Heavy (modes 5 and 6)

Window of 4,096 bytes (mode 5, positions AND $0FFF) or 8,192 bytes (mode 6, positions AND $1FFF). Two fixed Huffman codes are used: one for literal and length symbols (510 symbols, lengths up to 16 bits), one for the distance class (14 symbols in mode 5, 15 in mode 6).

If flags bit 1 is set, the track starts with new code tables. Otherwise the tables of the track before are used.

**Table of the symbol code:** read 9 bits n.

- n > 0: read n times 5 bits; these are the code lengths of symbols 0 to n-1. Symbols n to 509 have length 0 (not used).
- n = 0: read 9 bits s. The code has only the symbol s, coded with 0 bits.

**Table of the distance code:** read 5 bits n.

- n > 0: read n times 4 bits; the code lengths of classes 0 to n-1. The others have length 0.
- n = 0: read 5 bits s. Only class s, coded with 0 bits.

**Codes from lengths.** The codes are given out in the usual way for such tables: go through the lengths 1, 2, 3, ... and for each length through the symbols in rising order; each symbol with that length gets the next free code, counting up from all zero bits, most significant bit first. The lengths must fill the code space exactly.

**Data.** Until pklen2 bytes are produced, read a symbol c:

- c below 256: a literal byte. Output and store at window[p].
- c from 256 to 509: copy, with length = c - 253 (3 to 256). Read a distance class j:
    - j = (number of classes - 1), that is 13 in mode 5 and 14 in mode 6: the distance is the same as the last one used.
    - j = 0: distance 0.
    - j = 1: distance 1.
    - other j: read j - 1 bits b; distance = (1 << (j - 1)) + b.
    - In all cases but the first, remember the distance as the last one used.
  Copy from window[p - distance - 1].

The heavy position is not changed after the track.

## How it maps to the real disk

Unpack every data track to its place in a 901,120-byte (or 1,802,240-byte) buffer. The result is an [ADF](adf.md). Cylinders not in the file stay zero.

## Variants and faulty files

- Modes above 6 (7 to 9, "HEAVY3" to "HEAVY5") are named in the header note. The unpacker read for this page refuses them. How they work: Not known. A file packed in such a mode and a program that unpacks it would settle it.
- Files with a banner track ($FFFF) before the first disk track, and a FILE_ID.DIZ track (80) at the end.
- Files with the made-up boot block (track 0, 1,024 bytes) before the real track 0.
- Files with rubbish after the last track.
- lowtrack and hightrack in the header can be wrong. Use the track headers.
- Many old files have a bad dcrc in one track from modem errors. The unpacked data of that track cannot be trusted.

## Writing a DMS file

A writer does not need the hard modes. Mode 0 or mode 1 with flags = 0 in every track gives a valid file that every unpacker reads. Set VersionCreator and VersionNeeded to 111, DisketteType to 1, and fill the three CRCs and the sum.

## A worked example

A cylinder 0 that is all zero bytes, packed in mode 1. The run-length data is five bytes: `90 FF 00 2C 00` (byte $00 repeated $2C00 = 11,264 times).

```text
54 52        "TR"
00 00        cylinder 0
00 00        not used
00 05        5 bytes in the file
00 05        5 bytes after the first stage
2C 00        11,264 bytes when unpacked
00           flags
01           mode 1
00 00        sum of 11,264 zero bytes
C9 EC        CRC of 90 FF 00 2C 00
9D 8B        CRC of the 18 bytes above
90 FF 00 2C 00
```

A file header to go with it (cylinders 0 to 79, made by "version 1.11", OFS disk, mode 1, sizes filled in as 2,000 and 901,120):

```text
44 4D 53 21  20 50 52 4F  00 00 00 00  00 00 00 00
00 00 00 4F  00 00 07 D0  00 0D C0 00  00 00 00 00
00 00 00 00  00 00 00 00  00 00 00 00  00 00 00 6F
00 6F 00 01  00 01 23 59
```

The last two bytes, $2359, are the CRC of bytes 4 to 53.

## Sources

- [DMS header structure note by Laurent Clevy](http://lclevy.free.fr/amiga/DMS.txt), version 1.01: the fields of the file header and the track header.
- [xDMS 1.3.2, public domain DMS unpacker by Andre Rodrigues de la Rocha](https://zakalwe.fi/~shd/foss/xdms/xdms-1.3.2.tar.bz2), source files named in each section: header fields used, track rules, CRC, sum, password, all packing modes.
- The worked example and the CRC check value were computed for this page from those rules.
