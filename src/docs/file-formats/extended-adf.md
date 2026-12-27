# Extended ADF

A disk image that can hold raw MFM tracks next to normal AmigaDOS tracks. It keeps the `.adf` name ending but starts with a signature. There are two kinds: the old one with the signature `UAE--ADF` and the newer one with `UAE-1ADF`.

No Commodore document describes these formats. The whole layout on this page is given the way the working reference code reads and writes it.

!!! info "Not in the Commodore documents"
    Every layout, value and rule on this page is taken from the reference code.

    Source: [WinUAE, disk.cpp lines 99 to 107](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L99-L107) (new kind, summary), [WinUAE, disk.cpp lines 1042 to 1079](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L1042-L1079) (new kind, reading the header), [WinUAE, disk.cpp lines 1528 to 1560](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L1528-L1560) (recognising both kinds, old kind table), [WinUAE, disk.cpp lines 2489 to 2514](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2489-L2514) (reading a track), [WinUAE, disk.cpp lines 4697 to 4704](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4697-L4704) (old kind raw tracks read from the start), [WinUAE, disk.cpp lines 2527 to 2550](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2527-L2550) and [WinUAE, disk.cpp lines 2844 to 2895](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2844-L2895) (writing), [WinUAE, disk.cpp lines 3151 to 3165](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3151-L3165) (making a new file), [WinUAE, disk.cpp lines 3800 to 3803](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3800-L3803) (unformatted track).

## What the file holds and cannot hold

It holds, track by track, either the plain sector data of an AmigaDOS track (as in an [ADF](adf.md)) or the raw MFM bits of the track.

It cannot hold:

- the timing of single bits (bits that are longer or shorter than normal, as used by some copy protection),
- bits that read differently each time (weak bits),
- where the index pulse lies. The data of a raw track is taken to start where the track starts.
- sector labels of AmigaDOS tracks.

For those, see [IPF](ipf.md), [SCP](scp.md) and [FDI](fdi.md).

## How to recognise it

| First 8 bytes (ASCII) | Kind |
|---|---|
| `UAE--ADF` (55 41 45 2D 2D 41 44 46) | Old kind. Always 160 tracks. Read only. |
| `UAE-1ADF` (55 41 45 2D 31 41 44 46) | New kind. Track count in the header. Can be written. |

All numbers are big-endian. Tracks are numbered cylinder x 2 + side, as in an ADF.

## Old kind: UAE--ADF

| Offset | Size | Content |
|---|---|---|
| 0 | 8 | `UAE--ADF` |
| 8 | 160 x 4 | Track table, one entry for each of 160 tracks |
| 648 | | Track data, track 0 first, each track right after the one before |

One track table entry:

| Offset in entry | Size | Content |
|---|---|---|
| 0 | 2 | Sync word. 0 = AmigaDOS track. Any other value = raw track, and this is the word the track starts with. |
| 2 | 2 | Length of this track's data in the file, in bytes |

The data of track n starts at 648 + the sum of the lengths of tracks 0 to n-1.

**AmigaDOS track (sync = 0).** The data is the sector bytes, 11 x 512 = 5,632 bytes, sector 0 first. It is turned into a track as on the page [Floppy track](floppy-track.md).

**Raw track (sync not 0).** The data is MFM bytes as they are on the disk, most significant bit first, without the sync word. A reader puts the 16-bit sync word in front of the data. The track length is then 16 + length x 8 bits. A track with length 0 is unformatted.

The data of a raw track always starts right after the sync word. A read of such a track is therefore started from the first bit of the track each time, so that a program that waits for the sync word gets the data in the order the file has it.

A program must not write to this kind. A writer of image files should use the new kind.

## New kind: UAE-1ADF

| Offset | Size | Content |
|---|---|---|
| 0 | 8 | `UAE-1ADF` |
| 8 | 2 | Reserved, 0 |
| 10 | 2 | Number of tracks n. 160 for a normal disk. |
| 12 | n x 12 | Track table |
| 12 + n x 12 | | Track data, track 0 first |

One track table entry:

| Offset in entry | Size | Content |
|---|---|---|
| 0 | 2 | Reserved, 0 |
| 2 | 1 | Number of turns of the disk held, minus 1. Normally 0. |
| 3 | 1 | Type: 0 = AmigaDOS track, 1 = raw MFM track |
| 4 | 4 | Room kept for this track in the file, in bytes. Must be even. |
| 8 | 4 | Length of the track in bits |

Only the low three bytes of the two 4-byte fields are used by the reference reader, so both must be below 16,777,216.

The data of track n starts at 12 + count x 12 + the sum of the "room" fields of tracks 0 to n-1. The count used here is the one in the header, also when it is larger than the reader can use.

**AmigaDOS track (type 0).** The data is the sector bytes: 5,632 bytes (11 sectors) or 11,264 bytes (22 sectors), sector 0 first. The bit length field holds sectors x 512 x 8 (45,056 or 90,112) after such a track is written. The rest of the room is not used.

**Raw track (type 1).** The data is (bits + 7) / 8 bytes of MFM (whole number division), most significant bit first, exactly as they pass the head. Nothing is added in front. The last byte may be only partly used. The track on the disk is exactly "length in bits" long, so the last bit is followed by the first bit again.

**Unformatted track.** Type not 0 and a bit length of 0. Reading gives no sync and no usable data.

**High density.** There is no flag for it. If any track has more than 20,000 bytes of room, the disk is taken as high density (22 sectors on AmigaDOS tracks).

**Turns.** The byte at offset 2 says how many turns of the disk follow each other in the data. Files made by the reference code always have 0 there (one turn).

### Writing to the new kind

The room of each track never changes, so a track can be written in place.

- When the Amiga program writes a normal AmigaDOS track (every sector found, checksums good), the sector bytes are stored at the start of the track's room and the entry becomes type 0, bit length sectors x 512 x 8.
- Any other write is stored as raw MFM. The entry becomes type 1 with the bit length of what was written. If the written track is longer than the room, the end is cut off.
- When the new content is shorter than the room, the whole room is first filled with zeros.
- The entry of track t is at offset 12 + 12 x t. Its bytes 0 to 2 are written as zero.

### Making an empty file of the new kind

A blank double density disk: 160 tracks, each with room for one full turn (12,784 bytes, the longer NTSC value, is a good choice; see [Floppy track](floppy-track.md)), type 1, bit length 0. That is a fully unformatted disk. The file is 12 + 160 x 12 + 160 x 12,784 = 2,047,372 bytes.

## Checksums

None in either kind.

## How it maps to the real disk

One entry is one track of one side. Track t is cylinder t / 2, side t AND 1. Raw data goes to Paula bit by bit at the normal rate; see [Floppy drive](../components/floppy-drive.md).

## Variants and faulty files

- The ADF FAQ does not describe these files.
- Files of the old kind with a track count other than 160 do not exist; the count is fixed.
- Files of the new kind may have more than 160 tracks (up to 166 are used; more are ignored, but still counted when finding where the data starts).
- A file cut short: tracks past the end of the file read as unformatted.

## A worked example

The first bytes of a new-kind file with 160 tracks, where track 0 is an AmigaDOS track and track 1 is a raw track of 101,344 bits, each with 12,784 bytes ($31F0) of room:

```text
offset 0   55 41 45 2D 31 41 44 46    "UAE-1ADF"
offset 8   00 00                      reserved
offset 10  00 A0                      160 tracks
offset 12  00 00 00 00                track 0: one turn, type 0
offset 16  00 00 31 F0                room 12,784 bytes
offset 20  00 00 B0 00                45,056 bits (11 x 512 x 8)
offset 24  00 00 00 01                track 1: one turn, type 1
offset 28  00 00 31 F0                room 12,784 bytes
offset 32  00 01 8B E0                101,344 bits
```

Data of track 0 starts at 12 + 160 x 12 = 1,932. Data of track 1 starts at 1,932 + 12,784 = 14,716 and is (101,344 + 7) / 8 = 12,668 bytes long.

## Sources

- The layout is from the reference code, as said in the box at the top of the page.
- [The .ADF format FAQ by Laurent Clevy](https://github.com/adflib/ADFlib/blob/master/doc/FAQ/adf_info.txt), version 1.14, section 3, for the plain ADF this format grew from.
