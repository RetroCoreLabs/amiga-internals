# CD images

Files that hold the content of a compact disc, for use with a CD drive on an Amiga SCSI or IDE controller, a CDTV or a CD32. Commodore defined none of them. This page covers the two plain kinds:

- **ISO** (`.iso`): the user data of one data track, 2,048 bytes for each sector.
- **BIN + CUE** (`.bin` and `.cue`): one or more files with the sectors of all tracks, and a text file that says where each track is and of what kind.

## What a CD has

A CD is a row of sectors, 75 for each second of playing time. Each sector carries 2,352 bytes.

- In an **audio track** the 2,352 bytes are sound: 588 samples, each a left and a right 16-bit value. 75 x 588 = 44,100 samples a second.
- In a **data track** the 2,352 bytes are a sync pattern, an address, a mode byte, the user data and, in mode 1, checking and correcting codes.

A place on the disc is given either as a block number (LBA) or as a time: minutes, seconds and frames (MSF), with 75 frames in a second.

```text
frames = (minutes x 60 + seconds) x 75 + frames_part
LBA    = frames - 150
```

The 150 frames (2 seconds) are the pause before the first track, which the standard asks for: block 0, the first sector of the first track, has the address 00:02:00.

Source: ECMA-130, clauses 14, 20 and 21; libodraw, "CUE sheet format", section MSF (00:02:00 on the disc is block 0).

## The data sector, 2,352 bytes

| Offset | Size | Content |
|---|---|---|
| 0 | 12 | Sync: 00, ten times FF, 00 |
| 12 | 1 | Address: minutes |
| 13 | 1 | Address: seconds |
| 14 | 1 | Address: frames (0 to 74) |
| 15 | 1 | Mode: 00, 01 or 02 |
| 16 | 2,336 | Depends on the mode |

Mode 00: bytes 16 to 2,351 are all 0.

Mode 01:

| Offset | Size | Content |
|---|---|---|
| 16 | 2,048 | User data |
| 2,064 | 4 | EDC, error detection code over bytes 0 to 2,063 |
| 2,068 | 8 | Zeros |
| 2,076 | 172 | P parity, over bytes 12 to 2,075 |
| 2,248 | 104 | Q parity, over bytes 12 to 2,247 |

Mode 02: bytes 16 to 2,351 are user data (2,336 bytes), with no codes defined by this standard.

On the disc itself bytes 12 to 2,351 are also scrambled (ECMA-130, clause 15 and annex B). Image files hold the sectors not scrambled, as a drive gives them.

Source: ECMA-130, clause 14.

!!! info "Not in the Commodore documents"
    The three address bytes are written as two decimal digits each (BCD): 59 seconds is the byte $59. The address in the header of block n is the time of n + 150 frames.

    Source: [WinUAE, cdrom.cpp lines 213 to 236](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cdrom.cpp#L213-L236) and [WinUAE, blkdev_cdimage.cpp lines 946 to 955](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blkdev_cdimage.cpp#L946-L955).

### EDC

A 32-bit CRC over bytes 0 to 2,063. The standard gives the polynomial as (x^16 + x^15 + x^2 + 1) x (x^16 + x^2 + x + 1), with the lowest bit of each byte used first. Multiplied out this is x^32 + x^31 + x^16 + x^15 + x^4 + x^3 + x + 1. With bits taken lowest first, the working constant is $D8018001:

```text
crc = 0
for each byte B of bytes 0 to 2,063:
    crc = crc XOR B
    repeat 8 times:
        if crc AND 1:  crc = (crc >> 1) XOR $D8018001
        else:          crc = crc >> 1
store crc at 2,064, lowest byte first
```

Source: ECMA-130, clause 14.3 (polynomial, bit order, place). The start value 0, no final change, and the byte order of the stored value:

!!! info "Not in the Commodore documents"
    The EDC starts from 0, is not turned over at the end, and is stored lowest byte first.

    Source: [WinUAE, cdrom.cpp lines 218 to 236](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cdrom.cpp#L218-L236).

### P and Q parity

Needed only by a program that must make a full 2,352-byte sector from 2,048 bytes of data. A reader of images can skip them.

Bytes 12 to 2,351 are taken as 1,170 words of two bytes. Word n is byte (12 + 2n), the low byte, and byte (13 + 2n), the high byte. The code is worked twice: once on all the low bytes, once on all the high bytes. In each pass, "byte n" below means the low (or the high) byte of word n.

Arithmetic is in the field of 256 elements made by x^8 + x^4 + x^3 + x^2 + 1, with the element a = 2.

**P parity.** For each column Np from 0 to 42: take the 24 bytes numbered 43 x Mp + Np, for Mp = 0 to 23. Two parity bytes follow them: byte 1,032 + Np and byte 1,075 + Np. Call the 26 bytes v0 to v25. They satisfy:

```text
v0 + v1 + ... + v25 = 0
a^25 x v0 + a^24 x v1 + ... + a x v24 + v25 = 0
```

**Q parity.** For each diagonal Nq from 0 to 25: take the 43 bytes numbered (44 x Mq + 43 x Nq) MOD 1,118, for Mq = 0 to 42. This covers the P parity bytes too. Two parity bytes follow: byte 1,118 + Nq and byte 1,144 + Nq. Call the 45 bytes v0 to v44. They satisfy:

```text
v0 + v1 + ... + v44 = 0
a^44 x v0 + a^43 x v1 + ... + a x v43 + v44 = 0
```

To find the two parity bytes p0 and p1 of a vector with k data bytes (k = 24 or 43), worked out from the two equations ("+" is XOR in this field):

```text
A  = v0 + v1 + ... + v(k-1)
B  = a^(k+1) x v0 + a^k x v1 + ... + a^2 x v(k-1)
p0 = (A + B) / 3
p1 = A + p0
```

Source: ECMA-130, annex A. The last four lines are algebra done for this page.

## ISO

### What the file holds and cannot hold

It holds the 2,048 user data bytes of each sector of one mode 1 data track, from block 0 on.

It cannot hold audio tracks, more than one track, mode 2 sectors of 2,336 bytes, the codes of the sector, or the subcode channels.

### How to recognise it

The size is a multiple of 2,048. With an ISO 9660 file system on it, the five bytes `CD001` are at offset 32,769 (block 16, byte 1).

An Amiga CD can carry other file systems. Without `CD001` the file may still be a good image.

### Layout

Block n is at file offset n x 2,048. Nothing comes before block 0 and nothing is between blocks.

### The file system inside, in short

A full description of ISO 9660 is outside this page; the standard is ECMA-119. What is needed to find one's way:

- Blocks 0 to 15 are the system area. Its content is not defined by the standard.
- From block 16 on come the volume descriptors, one in each block, until one of type 255.

A volume descriptor:

| Offset | Size | Content |
|---|---|---|
| 0 | 1 | Type: 0 boot record, 1 primary, 2 supplementary or enhanced, 3 partition, 255 end of the list |
| 1 | 5 | `CD001` |
| 6 | 1 | Version |
| 7 | 2,041 | Depends on the type |

The standard numbers bytes from 1 ("BP 1"); the tables here count from 0.

Numbers in the file system are often stored twice, first lowest byte first and then highest byte first: a 16-bit value $1234 as 34 12 12 34, a 32-bit value $12345678 as 78 56 34 12 12 34 56 78.

Fields of the primary volume descriptor (type 1) needed to start:

| Offset | Size | Content |
|---|---|---|
| 8 | 32 | System name |
| 40 | 32 | Volume name |
| 80 | 8 | Number of logical blocks of the volume, 32 bits in both byte orders |
| 128 | 4 | Logical block size in bytes, 16 bits in both byte orders (normally 2,048) |
| 132 | 8 | Size of the path table |
| 156 | 34 | Directory record of the root directory |

A directory record:

| Offset | Size | Content |
|---|---|---|
| 0 | 1 | Length of this record |
| 1 | 1 | Length of the extended attribute record |
| 2 | 8 | First block of the file or directory, both byte orders |
| 10 | 8 | Length in bytes, both byte orders |
| 18 | 7 | Date and time: years since 1900, month, day, hour, minute, second, and offset from GMT in quarter hours (signed) |
| 25 | 1 | Flags: bit 0 hidden, bit 1 directory, bit 2 associated file, bit 3 record format given, bit 4 protection given, bit 7 not the last record of this file |
| 26 | 1 | File unit size |
| 27 | 1 | Interleave gap size |
| 28 | 4 | Volume sequence number, 16 bits in both byte orders |
| 32 | 1 | Length of the name |
| 33 | | The name; then one zero byte when the name length is an even number; then system use bytes up to the record length |

Source: ECMA-119, clauses 6.2.1, 6.7, 7.2.3, 7.3.3, 8.1, 8.4 and 9.1.

### How it maps to the real disc

Block n of the file is the user data (bytes 16 to 2,063) of the mode 1 sector at address n + 150 frames. The disc is taken to have one data track that starts at 00:02:00.

!!! info "Not in the Commodore documents"
    A file with no CUE sheet is taken as one data track when it is at least 16,384 bytes long and its size divides by 2,048 or by 2,352. If it divides by 2,048 the sectors are 2,048 bytes; otherwise they are 2,352 bytes (full sectors). A size that divides by both is taken as 2,048.

    When a full sector is asked for from a 2,048-byte image, the missing parts are made: sync, address of block + 150, mode 01, EDC, zeros and parity. When 2,048 bytes are asked for from a 2,352-byte image, the mode byte at offset 15 is looked at: mode 2 gives the 2,048 bytes from offset 24, other modes the 2,048 bytes from offset 16.

    Source: [WinUAE, blkdev_cdimage.cpp lines 2165 to 2180](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blkdev_cdimage.cpp#L2165-L2180) (plain file), [lines 946 to 955](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blkdev_cdimage.cpp#L946-L955) and [lines 980 to 990](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blkdev_cdimage.cpp#L980-L990) (making and cutting sectors).

The offset 24 for mode 2 is the place of the data in a "mode 2 form 1" sector, which has 8 more bytes of header after the mode byte. That layout is not in ECMA-130; it comes from the CD-ROM XA standard, which was not opened for this page.

## BIN + CUE

### What the files hold and cannot hold

They hold every track of a disc, data and audio, with the kind and start of each, index points, the control flags, the catalogue number and track codes.

They cannot hold the subcode channels as recorded, unless the track type has 2,448-byte sectors.

### How to recognise it

The CUE file is text. It has lines that start with `FILE`, `TRACK` and `INDEX`. The BIN file has no signature; a data track of 2,352-byte sectors starts with the sync pattern 00 FF FF FF FF FF FF FF FF FF FF 00.

### The CUE sheet

One command on each line. Words are split by spaces. A file name with spaces is put in double quotes. Leading spaces mean nothing.

| Command | Meaning |
|---|---|
| `FILE name type` | The lines that follow, up to the next `FILE`, are about this file |
| `TRACK nn type` | Starts track nn (01 to 99). Track numbers after the first go up by one. |
| `INDEX nn mm:ss:ff` | Index point nn of the track, at this time **counted from the start of the current file** |
| `PREGAP mm:ss:ff` | A pause of this length comes before the track. It is **not** in the file. Comes before the `INDEX` lines of the track. |
| `POSTGAP mm:ss:ff` | A pause of this length comes after the track. Not in the file. Comes after the `INDEX` lines. |
| `FLAGS ...` | Flags of the track: `DCP` (digital copy permitted), `4CH` (four channel audio), `PRE` (pre-emphasis, audio only), `SCMS` (serial copy management). After `TRACK`, before `INDEX`; once for a track. |
| `CATALOG number` | The media catalogue number of the disc |
| `ISRC code` | The recording code of the track |
| `TITLE`, `PERFORMER`, `SONGWRITER` | Text, for the disc when before the first `TRACK`, else for the track |
| `REM ...` | Remark |

File types:

| Type | Content of the file |
|---|---|
| `BINARY` | Raw sectors; audio samples lowest byte first |
| `MOTOROLA` | Raw sectors; audio samples highest byte first |
| `WAVE`, `AIFF`, `MP3` | A sound file of that kind, 44.1 kHz, 16 bits, stereo |

Track types and the size of one sector in the file:

| Type | Bytes for each sector | What is stored |
|---|---|---|
| `AUDIO` | 2,352 | 588 stereo samples |
| `MODE1/2048` | 2,048 | User data of a mode 1 sector (bytes 16 to 2,063) |
| `MODE1/2352` | 2,352 | The whole sector |
| `MODE2/2336` | 2,336 | Bytes 16 to 2,351 of a mode 2 sector |
| `MODE2/2352` | 2,352 | The whole sector |
| `CDG` | 2,448 | Audio with 96 bytes of subcode |
| `CDI/2336`, `CDI/2352` | 2,336, 2,352 | As the mode 2 kinds, for CD-i discs |

Index numbers: 0 is the start of the pause before the track when that pause is in the file; 1 is the start of the track itself; 2 to 99 are points inside the track.

Source: libodraw, "CUE sheet format".

### Where a sector is in the file

For a track whose `INDEX 01` is at time T in a file, with sector size S for every track of that file:

```text
frames       = (mm x 60 + ss) x 75 + ff
file offset  = frames x S
```

When the tracks of one file have different sector sizes, the offset is the sum over the tracks before it of (their length in frames x their sector size). The times in `INDEX` lines still count frames from the start of the file.

The length of a track is the distance to the next track's first index in the same file, or to the end of the file for the last one.

### Where a track is on the disc

Going through the sheet from the top, keep a running total of the gaps that are not in the file:

```text
block of a track's INDEX 01 = (frames of INDEX 01)
                              + all PREGAP lengths so far, this track's included
                              + all POSTGAP lengths of tracks before it
                              + for sheets with several files: the frames of all files before this one
disc address (MSF) = that block + 150 frames
```

!!! info "Not in the Commodore documents"
    The rule above, and these points:

    - `FLAGS` sets bits in the track's control value: `PRE` is bit 0, `DCP` bit 1, `4CH` bit 3. Bit 2 is set for every track that is not `AUDIO`.
    - Reading a sector that lies in a `PREGAP` (not in the file) gives silence.
    - A file given as `WAVE` (or `BINARY` that starts with `RIFF` and `WAVE`) has its header passed over: the chunks are walked until the one named `data`, and the samples start after its 8-byte chunk header.
    - Track types accepted: `AUDIO`, `MODE1/2048`, `MODE1/2352`, `MODE2/2336`, `CDI/2336`, `MODE2/2352`, `CDI/2352`.

    Source: [WinUAE, blkdev_cdimage.cpp lines 1717 to 1729](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blkdev_cdimage.cpp#L1717-L1729) (flags), [lines 1745 to 1761](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blkdev_cdimage.cpp#L1745-L1761) (track types), [lines 1820 to 1876](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blkdev_cdimage.cpp#L1820-L1876) (gaps and index), [lines 138 to 146](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blkdev_cdimage.cpp#L138-L146) (silence), [lines 1880 to 1897](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/blkdev_cdimage.cpp#L1880-L1897) (sound file header).

ECMA-130, clause 22.3.1, gives the same four bits as the control field of the disc's q-channel: 0100 is digital data that may not be copied, 0110 digital data that may be copied. The audio settings are in IEC 908, which was not opened for this page.

### Audio bytes

In a `BINARY` file each audio sector is 588 groups of 4 bytes: left low, left high, right low, right high. Samples are signed 16-bit numbers.

Source: libodraw (`BINARY` is lowest byte first; 16-bit stereo). That the left sample comes first: Not known from the sources opened; the Red Book or a test with a disc of known content would settle it.

## Checksums

The files have none of their own. A 2,352-byte mode 1 sector has the EDC and the parity above. A reader may check the EDC to find a damaged sector.

## Variants and faulty files

- **`.iso` with 2,352-byte sectors.** Recognise by the sync pattern at offset 0 and a size that divides by 2,352.
- **`MODE2/2352` tracks**: the 2,048 data bytes are at offset 24 in sectors of form 1; see the note above.
- **Other image kinds** (CCD/IMG/SUB, MDS/MDF, NRG, CHD) are not covered on this page.

## A worked example

**An ISO.** A file of 1,228,800 bytes is 600 blocks. At offset 32,768 it has

```text
01 43 44 30 30 31 01 00
```

type 1 (primary volume descriptor), `CD001`, version 1. Block 16 is the sector at 16 + 150 = 166 frames = 00:02:16.

**The same block as a full mode 1 sector**, with the user data being those 7 bytes and then zeros:

| Offset | Bytes | Meaning |
|---|---|---|
| 0 | 00 FF FF FF FF FF FF FF FF FF FF 00 | Sync |
| 12 | 00 02 16 | Address 00:02:16 |
| 15 | 01 | Mode 1 |
| 16 | 01 43 44 30 30 31 01 00 ... | User data |
| 2,064 | F2 6A B9 58 | EDC $58B96AF2, lowest byte first |
| 2,068 | 00 x 8 | Zeros |
| 2,076 | 00 F7 EF F5 F5 89 78 20 ... | P parity |
| 2,248 | 00 41 00 00 00 00 00 00 ... | Q parity |

The EDC and parity bytes were computed for this page with the rules above and tested against the standard's two check equations. They were not compared with a sector read from a real disc.

**A CUE sheet** for a disc with one data track and two audio tracks in one file:

```text
FILE "GAME.BIN" BINARY
  TRACK 01 MODE1/2352
    INDEX 01 00:00:00
  TRACK 02 AUDIO
    PREGAP 00:02:00
    INDEX 01 00:40:00
  TRACK 03 AUDIO
    INDEX 00 03:10:00
    INDEX 01 03:12:00
```

| Track | INDEX 01 in the file | File offset | Block on the disc | Disc address |
|---|---|---|---|---|
| 1 | 0 frames | 0 | 0 | 00:02:00 |
| 2 | 40 x 75 = 3,000 | 3,000 x 2,352 = 7,056,000 | 3,000 + 150 = 3,150 | 00:44:00 |
| 3 | (3 x 60 + 12) x 75 = 14,400 | 14,400 x 2,352 = 33,868,800 | 14,400 + 150 = 14,550 | 03:16:00 |

Track 1 is 3,000 sectors long in the file. The pause before track 2 (150 frames) is not in the file, so every block after it is 150 higher than its frame number in the file. The pause before track 3 is in the file, from 03:10:00 to 03:12:00 (150 frames), and belongs to track 3 as index 0.

## Sources

- [ECMA-130, "Data interchange on read-only 120 mm optical data disks (CD-ROM)"](https://ecma-international.org/wp-content/uploads/ECMA-130_2nd_edition_june_1996.pdf), 2nd edition, June 1996: the sector, EDC, parity, addresses.
- [ECMA-119, "Volume and file structure of CDROM for information interchange"](https://ecma-international.org/wp-content/uploads/ECMA-119_4th_edition_june_2019.pdf), 4th edition, June 2019 (the same as ISO 9660): the file system fields.
- [libodraw, "CUE sheet format"](https://github.com/libyal/libodraw/blob/main/documentation/CUE%20sheet%20format.asciidoc), Joachim Metz: the CUE commands, file types and track types.
- The reference code linked in each box.
