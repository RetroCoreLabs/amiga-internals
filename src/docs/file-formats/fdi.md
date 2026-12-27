# FDI

Formatted Disk Image, the file made by the PC program Disk2FDI by Vincent Joguin. It can keep each track of a floppy disk at one of three levels: plain sector data, MFM bits, or the raw pulses from the drive. The name ending is `.fdi`.

It is not a Commodore format. The layout below is from the author's own description of version 2.0.

## What the file holds and cannot hold

For each track one of:

- **High level**: the sector data of a standard track (Amiga double density, Amiga high density, and several PC, Atari, Apple and Commodore 1541 formats).
- **Middle level**: the bits of the track, either raw MFM or as a list of sync marks and decoded data.
- **Low level**: the time of each pulse from the drive, with the smallest and largest time seen over several turns and a mark for weak pulses.

Different tracks of one disk can use different levels. At the low level it holds what a flux image holds, weak bits included. It cannot hold sector labels of high-level Amiga tracks.

## How to recognise it

The file starts with the 27 bytes `Formatted Disk Image file` followed by $0D $0A. Byte 140 is the version: 2 for the format on this page.

## Layout

Numbers of two, three and four bytes are big-endian.

### File header, 512 bytes or more

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 27 | signature | `Formatted Disk Image file`, $0D, $0A |
| 27 | 30 | creator | Name of the program that made the file, filled with spaces ($20) |
| 57 | 2 | | $0D, $0A |
| 59 | 80 | comment | Text about the disk, filled with $1A |
| 139 | 1 | | $1A |
| 140 | 2 | version | 2, 0 |
| 142 | 2 | ltrack | Last cylinder (number of cylinders - 1) |
| 144 | 1 | lhead | Last head (number of heads - 1) |
| 145 | 1 | type | 0 = 8 inch, 1 = 5.25 inch, 2 = 3.5 inch, 3 = 3 inch |
| 146 | 1 | rotspeed | Turns a minute minus 128 (172 for 300 turns a minute) |
| 147 | 1 | flags | Bit 0: disk is write protected. Bit 1: the track data starts at the index pulse. |
| 148 | 1 | tpi | Tracks to the inch of the disk: 0 = 48, 1 = 67, 2 = 96, 3 = 100, 4 = 135, 5 = 192 |
| 149 | 1 | headwidth | Width of the head, same values as tpi |
| 150 | 2 | | Reserved, 0 |
| 152 | 2 for each track | tracks | Track table. The order is cylinder 0 head 0, cylinder 0 head 1, cylinder 1 head 0, and so on. |

The first 512 bytes have room for 180 track entries. With more tracks, the header grows by 512 bytes at a time.

!!! info "Not in the Commodore documents"
    - Number of tracks = (ltrack + 1) x (lhead + 1).
    - Size of the header: 512 bytes for up to 180 tracks; 1,024 bytes for 181 to 436 tracks; 512 more for each further 256 tracks.
    - The data of the first track starts right after the header. Each track's data follows the one before, with the size taken from the track table.
    - Files of version 2.1 or later have a CRC-32 (the one gzip uses, see [ADZ](adz.md)) of header bytes 0 to 507 in bytes 508 to 511, big-endian. A reader checks it only when the version is 2.1 or higher.
    - Flag bit 2 (value 4) of byte 147 is read as "the two sides are swapped".
    - Version 1 files (byte 140 = 1) are accepted as well.

    Source: [WinUAE, fdi2raw.cpp lines 2025 to 2086](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/fdi2raw.cpp#L2025-L2086).

### Track table entry, 2 bytes

| Byte | Content |
|---|---|
| 0 | Type |
| 1 | Size of the track data in the file, in units of 256 bytes. Data that does not fill the last unit is padded with zeros. |

Two exceptions for the size:

- Type 1 (Amiga double density): the high 4 bits of the size byte are the number of the first sector on the track, and the low 4 bits are the size in units of 512 bytes.
- Types $80 to $BF (pulses): the size is 14 bits, in units of 256 bytes. The upper 6 bits are the low 6 bits of the type byte, the lower 8 bits are the size byte.

Types:

| Type | Meaning |
|---|---|
| $00 | Blank track. Size 0. |
| $01 | Standard Amiga double density track |
| $02 | Standard Amiga high density track |
| $03, $04 | Atari ST double density, 9 and 10 sectors |
| $05, $06 | PC double density, 8 and 9 sectors |
| $07 | PC high density, 15 sectors |
| $08 | PC high density, 18 sectors |
| $09 | PC extra high density, 36 sectors |
| $0A | Commodore 1541 |
| $0B, $0C | Apple II DOS 3.2 and 3.3 |
| $0D | Apple 3.5 inch |
| $0E | IBM single density, 10 sectors |
| $0F-$7F | Reserved |
| $80-$BF | Pulse streams |
| $Cn | FM or GCR, sync marks and decoded data |
| $Dn | FM or GCR, raw bits |
| $En | MFM, sync marks and decoded data |
| $Fn | MFM, raw bits |

For $En and $Fn the low 4 bits n give the bit rate: 0 = 125,000 bits a second, 1 = 150,000, 2 = 250,000, 3 = 300,000, 4 = 500,000, 5 = 1,000,000, 15 = not given. An Amiga double density track is 250,000 data bits a second (n = 2).

### Types $01 and $02: standard Amiga track

The data is the sectors, 512 bytes each, in sector order 0, 1, 2, ...: 11 sectors (5,632 bytes, size byte low 4 bits = 11) for type $01.

!!! info "Not in the Commodore documents"
    - The track is built as on the page [Floppy track](floppy-track.md). The first sector after the gap is the one named in the high 4 bits of the size byte; the others follow in rising order and wrap to 0.
    - Type $02 holds 22 sectors (11,264 bytes) and always starts with sector 0.

    Source: [WinUAE, fdi2raw.cpp lines 1167 to 1179](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/fdi2raw.cpp#L1167-L1179) and [WinUAE, fdi2raw.cpp lines 1234 to 1245](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/fdi2raw.cpp#L1234-L1245).

### Type $Fn: raw MFM track

| Offset | Size | Content |
|---|---|---|
| 0 | 4 | Exact length of the track in bits |
| 4 | 4 | Place of the index pulse, in bits from the start of the data |
| 8 | (bits + 7) / 8 | The MFM bits, most significant bit first |

After the last bit the track goes on with the first bit.

### Type $En: MFM track as a list

| Offset | Size | Content |
|---|---|---|
| 0 | 1 | Coding: 0 = standard MFM |
| 1 | 3 | Place of the index pulse, in bits of the coded track from the start |
| 4 | | List of elements |

Each element starts with a type byte:

| Type | Bytes that follow | Meaning on the disk |
|---|---|---|
| $00 | none | One bit 0 |
| $01 | none | One bit 1 |
| $02 | none | One sync word $4489 |
| $03 | none | One index sync word $5224 |
| $04 | none | One clock bit: 1 if the bits on both sides are 0, else 0 |
| $08 | 1 count, 1 byte | The byte repeated `count` times, already MFM coded (raw bits). Count 0 means 256. |
| $09 | 1 count, 1 byte | The byte repeated `count` times, decoded; the reader adds clock bits. Count 0 means 256. |
| $0A | 2 size in bits, then (size + 7) / 8 bytes | Raw MFM bits |
| $0B | 2 (size in bits - 65,536), then the bytes | Raw MFM bits, for more than 65,535 bits |
| $0C | 2 size in bits, then (size + 7) / 8 bytes | Decoded data bits; the reader adds clock bits |
| $0D | 2 (size in bits - 65,536), then the bytes | Decoded data bits, for more than 65,535 |
| $FF | none | End of the list |

The description's table names $0B "MFM-decoded data" in one column but places it with $0A; it is the long form of $0A.

For decoded data the two clock bits at the outer ends are not part of the element. For the sync words $02 and $03 the first clock bit is part of the word, and also the clock bit after it when decoded data ($0C or $0D) follows at once.

### Types $80 to $BF: pulse streams

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 4 | numpulses | Number of pulses on the track |
| 4 | 3 | averagesz | Size in bytes of the "average" stream, and how it is packed |
| 7 | 3 | minsize | Same for the "minimum" stream. 0 = not present. |
| 10 | 3 | maxsize | Same for the "maximum" stream. 0 = not present. |
| 13 | 3 | indexsize | Same for the "index" stream |
| 16 | | | The average stream, then the minimum stream, then the maximum stream, then the index stream |

In each 3-byte size the low 22 bits are the size and the top 2 bits say how the stream is packed: 0 = not packed, 1 = packed with a Huffman code, 2 and 3 reserved.

Each stream has one value for each pulse, in the same order. The last pulse comes right before the first.

- **Average stream.** 4 bytes for each pulse when not packed: the average time since the strong pulse before. The sum of the values of all strong pulses is the time of one whole turn (it fits in 32 bits). The unit is not fixed: true time of a pulse = value x (time of one turn) / (sum). One turn is 0.2 seconds at 300 turns a minute.
- **Minimum stream.** Optional. 4 bytes each. Stored as (average - true shortest time). True shortest = average - stored value.
- **Maximum stream.** Optional, only together with the minimum stream. 4 bytes each. True longest time = average + stored minimum value - stored maximum value.
- **Index stream.** 2 bytes each. High byte: how many times the index line was 1 just after this pulse, over all the turns read. Low byte: how many times it was 0. A pulse is strong when the sum of its two bytes is equal to the largest such sum in the stream. A pulse with a smaller sum is weak: it was not seen on every turn.

**Huffman packing.** A packed stream is cut into one or more parts. Each part carries a range of bits of every value (for example bits 8 to 15). The parts with the higher bits come first; the last part ends at bit 0.

Each part:

| Bytes | Content |
|---|---|
| 1 | Bits 0-6: lowest bit number of the range. Bit 7: 1 = the decoded values are sign-extended (from bit 7 or bit 15), 0 = filled with zeros. |
| 1 | Bits 0-6: highest bit number of the range. Bit 7: 1 = the tree holds 16-bit values, 0 = 8-bit values. |
| | The shape of the tree, as bits, most significant bit of each byte first. Bit 0 = a node with two branches; the next bit describes its left branch. Bit 1 = a leaf; the next bit describes the deepest right branch still open. When no right branch is open the tree is done. |
| | Starting at the next whole byte: the leaf values, 8 or 16 bits each, in the order the leaves came in the shape. |
| | The packed data, as bits, most significant bit first. Start at the root; 0 = go left, 1 = go right; at a leaf give out its value and start again. There are `numpulses` values. |

Source for the whole layout except the boxes: FDI file format version 2.0 description by Vincent Joguin.

## Checksums

None in version 2.0. From version 2.1 the header has the CRC-32 named in the box above.

## How it maps to the real disk

Track entry number = cylinder x (lhead + 1) + head.

- Types $01 and $02 are built into a track from sectors.
- Type $Fn is played as it is.
- Type $En is turned into bits by walking the list.
- Pulse tracks are turned into bits like any flux image: each strong pulse is a 1 bit, and the time between pulses, measured in bits of 2 microseconds, gives the 0 bits between. See the page [SCP](scp.md) for one way to do that. Weak pulses are given out on some turns and left out on others.

!!! info "Not in the Commodore documents"
    How often a weak pulse should appear, and how the minimum and maximum times are used to move pulses from turn to turn, is the reading program's own choice. The file gives only the limits. One working way is in the source linked here.

    Source: [WinUAE, fdi2raw.cpp lines 1551 to 1791](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/fdi2raw.cpp#L1551-L1791) (the routine that turns the pulse streams into bits).

## Variants and faulty files

- Version 1.0 files use only the high-level types and type $En with more element types. The version 2.0 description says the element types $00 to $0D and $FF are the same in both and all others were removed. The removed types: Not known. The version 1.0 description would settle it; it was not found.
- Version 2.1 adds the header CRC. Its description is said to be inside the Disk2FDI package; it was not read for this page. Other changes in 2.1: Not known.

## A worked example

A file of an 80-cylinder, two-sided Amiga disk with all tracks as type $01, first sector 0:

```text
offset 0     "Formatted Disk Image file" 0D 0A
offset 27    creator, 30 bytes
offset 57    0D 0A
offset 59    comment, 80 bytes of 1A
offset 139   1A
offset 140   02 00        version 2.0
offset 142   00 4F        last cylinder 79
offset 144   01           last head 1
offset 145   02           3.5 inch
offset 146   AC           300 - 128 = 172
offset 147   00           flags
offset 148   04           135 tracks to the inch
offset 149   04
offset 150   00 00
offset 152   01 0B        track 0: Amiga double density, first sector 0, 11 x 512 bytes
offset 154   01 0B        track 1
...
offset 470   01 0B        track 159
offset 512   sector 0 of cylinder 0 head 0
```

160 tracks fit in the first 512 bytes, so the header is 512 bytes. Track t starts at 512 + t x 5,632. The data part is the same as an [ADF](adf.md), and the file is 512 + 901,120 = 901,632 bytes.

## Sources

- [Formatted Disk Image (FDI) file format version 2.0 description, by Vincent Joguin](http://www.oldskool.org/disk2fdi/files/FDISPEC.pdf): every field outside the boxes.
- [Disk2FDI support page](http://www.oldskool.org/disk2fdi/support.html): says where the later description is kept.
- The worked example was built for this page from that description.
