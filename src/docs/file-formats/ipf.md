# IPF

Interchangeable Preservation Format. A floppy disk image made by the Software Preservation Society (first called CAPS) for keeping original, copy-protected disks. The name ending is `.ipf`.

The makers have not published a description of the file. Their media type registration says so: there is no official documentation, and the format is read through their own library. What is public is a description worked out by Jean Louis-Guerin from the files and from the library's source. This page gives that description. Its author warns that it may hold errors.

## What the file holds and cannot hold

It holds, for each track, a description of the track as the mastering machine wrote it: blocks of sync marks, data and gaps, the place of the first block after the index pulse, the size of the gaps, areas of weak bits, and a mark for tracks whose bit rate changes along the track.

It does not hold the raw signal read from the disk. The file is made by a program that first works out the format of each track. Because of that:

- The timing measured from the disk is not stored. A track with bits of changing length is stored only as the name of a known protection.
- The description gives no way to store a track written by an Amiga program. A program should treat the file as read only.

Source: IPF Documentation by Jean Louis-Guerin, chapters 1 and 2.

## How to recognise it

The first four bytes are `CAPS` (43 41 50 53). The media type registration gives the same: the magic number is "CAPS" at offset 0.

## Layout

All numbers are 32 bits, big-endian, unless said. The file is a list of records. Each record starts with a 12-byte header.

```text
CAPS record
INFO record
IMGE record   (one for each track and side)
IMGE record
...
DATA record   (one for each IMGE record) + its extra data block
DATA record   + its extra data block
...
```

### Record header, 12 bytes

| Offset | Size | Content |
|---|---|---|
| 0 | 4 | Type, four ASCII capital letters |
| 4 | 4 | Length of the whole record in bytes, header included |
| 8 | 4 | CRC-32 of the whole record, computed with this field as zero |

The next record starts `length` bytes after the start of this one. The one exception is the DATA record: its extra data block comes after the record and is not counted in `length`.

Types: `CAPS`, `INFO`, `IMGE`, `DATA`. Also `CTEI` and `CTEX`, which are found in the side file `.ipx` and are not needed to read a disk. The description also lists `DUMP` and `TRCK` with the note that their content is unknown to its author.

### CAPS record, 12 bytes

Only the header. Type `CAPS`, length 12.

### INFO record, 96 bytes

| Offset in record | Name | Content |
|---|---|---|
| 12 | mediaType | 1 = floppy disk |
| 16 | encoderType | 1 = CAPS (the older kind), 2 = SPS (the newer kind). Some later fields mean different things for the two. |
| 20 | encoderRev | 1 |
| 24 | fileKey | Number of this release in the makers' list. Disks of one game can share it. |
| 28 | fileRev | Revision of the file, starts at 1 |
| 32 | origin | CRC-32 of the source file the image was made from |
| 36 | minTrack | Lowest cylinder, normally 0 |
| 40 | maxTrack | Highest cylinder, normally 83 |
| 44 | minSide | Lowest side, normally 0 |
| 48 | maxSide | Highest side, normally 1 |
| 52 | creationDate | Date the file was made, coded |
| 56 | creationTime | Time the file was made, coded |
| 60 | platforms | Four values, 16 bytes: 0 = none, 1 = Amiga, 2 = Atari ST, 3 = PC, 4 = Amstrad CPC, 5 = Spectrum, 6 = Sam Coupe, 7 = Archimedes, 8 = C64, 9 = Atari 8-bit |
| 76 | diskNumber | Number of the disk in a set, or 0 |
| 80 | creatorId | Who made the image |
| 84 | reserved | 12 bytes |

How the date and time are coded: Not known from the description. Comparing the two fields of a few files with the dates shown by the makers' own tool would settle it.

### IMGE record, 80 bytes

One for each track of each side.

| Offset in record | Name | Content |
|---|---|---|
| 12 | track | Cylinder, 0 to 83 |
| 16 | side | 0 or 1 |
| 20 | density | 1 = noise (unformatted), 2 = auto (all bits the same length, fitted to the track), 3 = Copylock Amiga, 4 = Copylock Amiga new, 5 = Copylock ST, 6 = Speedlock Amiga, 7 = old Speedlock Amiga, 8 = Adam Brierley Amiga, 9 = Adam Brierley density key Amiga |
| 24 | signalType | 1 = bits of 2 microseconds |
| 28 | trackBytes | Size of the track in bytes on the disk (clock and data bits), rounded |
| 32 | startBytePos | startBitPos in bytes, rounded |
| 36 | startBitPos | Place of the first bit of the first block, in bits on the disk, counted from the index pulse |
| 40 | dataBits | Bits on the disk (clock and data) inside all blocks |
| 44 | gapBits | Bits on the disk in all gaps between blocks |
| 48 | trackBits | dataBits + gapBits: the length of the track |
| 52 | blockCount | Number of blocks, and so the number of block descriptors in the DATA record |
| 56 | encoderProcess | 0 |
| 60 | trackFlags | Bit 0 = the track has weak bits |
| 64 | dataKey | Number that ties this record to its DATA record |
| 68 | reserved | 12 bytes |

The density values 3 to 9 name copy protections whose bits are not all the same length. The file does not store the bit lengths; the reading program knows for each name where on the track the bits are longer or shorter and by how much. Those rules are not in the description. For each of the values 3 to 9: Not known. The makers' library source, or a flux image of the same disk, would settle them.

### DATA record, 28 bytes, and the extra data block

| Offset in record | Name | Content |
|---|---|---|
| 12 | length | Size in bytes of the extra data block that follows. Can be 0. |
| 16 | bitSize | length x 8 |
| 20 | CRC | CRC-32 of the extra data block |
| 24 | dataKey | Same number as in the IMGE record it belongs to |

The extra data block starts right after the record. The next record starts `length` bytes after the start of the extra data block.

The extra data block holds `blockCount` block descriptors of 32 bytes, then the data area.

### Block descriptor, 32 bytes

| Offset | Name | Content |
|---|---|---|
| 0 | dataBits | Size of the block on the disk in bits (clock and data) |
| 4 | gapBits | Size of the gap after the block, in bits on the disk |
| 8 | dataBytes (CAPS) or gapOffset (SPS) | CAPS: size of the block in decoded bytes. SPS: offset of the block's gap list, from the start of the extra data block. |
| 12 | gapBytes (CAPS) or cellType (SPS) | CAPS: size of the gap in decoded bytes. SPS: 1 = bits of 2 microseconds. |
| 16 | encoderType | 1 = MFM, 2 = raw |
| 20 | blockFlags | SPS only; 0 for CAPS. Bit 0: a forward gap list is present. Bit 1: a backward gap list is present. Bit 2: sizes in the data list are in bits, not bytes. |
| 24 | gapDefault | Value the gap is filled with when there is no gap list |
| 28 | dataOffset | Offset of the block's data list, from the start of the extra data block |

The first descriptor is the first block written after the place where the mastering machine started writing. `startBitPos` gives where that block lies after the index pulse. The blocks and gaps follow each other around the track, and the gap of the last block runs up to the first block again.

### Data list

At `dataOffset`. A list of elements, ended by a zero byte.

| Part | Size | Content |
|---|---|---|
| head | 1 | Bits 7-5: number of bytes w in the size field. Bits 4-0: type. |
| size | w | Big-endian. Size of the sample, in bytes, or in bits if blockFlags bit 2 is set. |
| sample | size | The bytes. A size in bits is rounded up to whole bytes. Not present for type 5. |

Types:

| Type | Name | Sample |
|---|---|---|
| 1 | Sync | Stored as it is on the disk, clock bits included. `44 89 44 89` is two sync words. |
| 2 | Data | Stored decoded. The reader adds MFM clock bits by the normal rule, so each sample byte becomes 16 bits on the disk. |
| 3 | Gap | Stored decoded, like data. A gap inside a block. |
| 4 | Raw | Raw bits |
| 5 | Fuzzy | No sample. The size says how many weak bits there are. The reader gives random bits, new ones on every turn of the disk. |

That sync samples are stored coded and data samples decoded is taken from the example dumps in the description (chapter 4), where a block of 562 decoded bytes has dataBits = 8,992 and its sync elements are shown as `44 89`. The description does not state it as a rule.

### Gap list

SPS files only, at `gapOffset`, when gapBits is not zero.

| blockFlags bits 1-0 | Meaning |
|---|---|
| 00 | No list. Fill the gap with the gapDefault byte, repeated, coded as MFM. |
| 01 | One list, filling the gap forward from the end of the block |
| 10 | One list, filling the gap backward from the start of the next block |
| 11 | Two lists, forward first then backward. The place where they meet is where the mastering machine stopped writing. |

Each list is a row of elements ended by a zero byte:

| Part | Size | Content |
|---|---|---|
| head | 1 | Bits 7-5: number of bytes w in the size field. Bits 4-0: type, 1 = repeat count, 2 = sample. |
| size | w | Type 1: how many times the sample that follows is repeated. Type 2: size of the sample in bits. |
| sample | size bits, rounded up to bytes | Only for type 2 |

A sample with no repeat count before it is repeated as often as needed to fill the gap.

## Checksums

Every record has a CRC-32 over its own bytes, with the CRC field counted as zero. The extra data block has its own CRC-32 in the DATA record.

Which CRC-32 it is, is not said in the description. Not known for certain; the same CRC-32 as gzip uses (see [ADZ](adz.md)) is the first to try, and computing it over the 12-byte CAPS record of any file settles it.

## How it maps to the real disk

To turn one track into bits:

1. Find the IMGE record for the cylinder and side, and the DATA record with the same dataKey.
2. Make a bit buffer of trackBits bits.
3. Start at bit startBitPos. For each block: lay down its data list (sync as stored, data and gap with clock bits added, weak areas with random bits), then its gap for gapBits bits.
4. Wrap around at the end of the buffer.
5. Bit 0 of the buffer passes the head when the index pulse comes.

The bits then go to Paula as on the page [Floppy drive](../components/floppy-drive.md). For density 2 every bit has the same length: one turn (200 milliseconds) divided by trackBits.

How the makers' program cuts a normal AmigaDOS track into blocks and elements (for example whether the odd and even halves of a sector are stored as plain data bytes): Not known. Listing the elements of track 0 of any Amiga IPF file would settle it. The result on the disk must be the track described on the page [Floppy track](floppy-track.md).

## Variants and faulty files

- CAPS files (encoderType 1) and SPS files (encoderType 2) differ in the block descriptor as shown above.
- `.ipx` files hold `CTEI` (76 bytes) and `CTEX` (44 bytes) records with notes from the program that worked out the disk. They hold no disk data.

## A worked example

The first 24 bytes of every IPF file:

```text
43 41 50 53   "CAPS"
00 00 00 0C   record length 12
xx xx xx xx   CRC-32 of these 12 bytes with this field as zero (the same in every file)
49 4E 46 4F   "INFO"
00 00 00 60   record length 96
xx xx xx xx   CRC-32 of the INFO record
```

A data list with two zero bytes, two sync words and four data bytes has this shape:

```text
22 02 00 00           head $22: one size byte, type 2 (data); size 2; two bytes $00 $00
21 04 44 89 44 89     head $21: one size byte, type 1 (sync); size 4; the two sync words
22 04 12 34 56 78     head $22: data; size 4; four decoded bytes
00                    end of list
```

This example was built by hand from the rules above, not taken from a file.

## Sources

- [IPF Documentation, version 1.6, by Jean Louis-Guerin](https://www.kryoflux.com/download/ipf_documentation_v1.6.pdf): all record layouts on this page (chapter 3) and the example dumps (chapter 4).
- [Media type registration application/vnd.softpres-ipf-disk-image](https://www.iana.org/assignments/media-types/application/vnd.softpres-ipf-disk-image): the magic number, and the statement that there is no official documentation.
