# SCP

The image file of the SuperCard Pro disk copier. It holds the raw signal from the drive head: the time between each change of magnetic direction (flux change) on the track. The name ending is `.scp`.

The format is defined by the maker of the copier, Jim Drew, in a public text file. It is not a Commodore format.

## What the file holds and cannot hold

It holds, for each track and side, the times between flux changes for one or more full turns of the disk, and the length of each turn. That is everything a drive gives out, so any disk can be kept: AmigaDOS tracks, protected tracks, long tracks, bits of odd length, unformatted tracks, and bits that read differently on each turn (when more than one turn is stored).

It cannot hold:

- decoded data. A reader must turn the times into bits itself.
- the strength of the signal.

## How to recognise it

The first three bytes are `SCP` (53 43 50).

## Layout

Numbers of four bytes in the headers are little-endian. The flux times are 16-bit big-endian. Offsets are from the start of the file unless said.

### File header

| Offset | Size | Content |
|---|---|---|
| $00 | 3 | `SCP` |
| $03 | 1 | Version of the program that made the file: high 4 bits version, low 4 bits revision ($39 = 3.9). 0 when a footer is present. |
| $04 | 1 | Disk type. High 4 bits: maker (0 = Commodore, 1 = Atari, 2 = Apple, 3 = PC, 4 = Tandy, 5 = Texas Instruments, 6 = Roland, 8 = other). Low 4 bits: machine. For Commodore: $00 = C64, $04 = Amiga, $08 = Amiga high density. |
| $05 | 1 | Number of turns stored for each track (1 to 5 as a rule) |
| $06 | 1 | First track in the file, 0 to 167 |
| $07 | 1 | Last track in the file, 0 to 167 |
| $08 | 1 | Flags, see below |
| $09 | 1 | Width of one flux time in bits. 0 = 16 bits. Other values are for later use. |
| $0A | 1 | Sides in the file: 0 = both, 1 = only side 0 (lower), 2 = only side 1 (upper) |
| $0B | 1 | Time unit: (value + 1) x 25 nanoseconds. 0 = 25 ns. |
| $0C | 4 | Checksum. 0 when flag bit 4 is set. |
| $10 | 168 x 4 | Track table: for each track 0 to 167 the offset of its track header, or 0 if the track is not in the file |
| $2B0 | | The first track header is normally here |

Track number = cylinder x 2 + side. Side 0 is the lower head. This is the same numbering as in an [ADF](adf.md) and in the sector headers of an Amiga disk.

Flags (byte $08):

| Bit | Name | 0 | 1 |
|---|---|---|---|
| 0 | INDEX | Reading started at a random place on the track | Reading started right at the index pulse |
| 1 | TPI | 48 tracks to the inch | 96 tracks to the inch (5.25 inch drives only) |
| 2 | RPM | 300 turns a minute | 360 turns a minute |
| 3 | TYPE | Signal as read | Signal has been tidied to make the file pack better |
| 4 | MODE | Read only | Can be written to. Each track has spare room and only one turn. |
| 5 | FOOTER | No footer | A footer is at the end of the file |
| 6 | EXTENDED MODE | Floppy disk image | Image of other media. The track table starts at $80, not $10. |
| 7 | FLUX CREATOR | Made by the SuperCard Pro | Made by something else |

When bit 0 is clear, the index pulse is taken to come every 200 milliseconds (300 turns a minute) or 166.6667 milliseconds (360 turns a minute).

### Track header

At the offset given in the track table.

| Offset in track header | Size | Content |
|---|---|---|
| 0 | 3 | `TRK` (54 52 4B) |
| 3 | 1 | Track number, the same as its place in the track table |
| 4 | 12 x turns | For each turn, three 4-byte numbers |

For each turn:

| Size | Content |
|---|---|
| 4 | Length of the turn in time, from index pulse to index pulse, in units of 25 ns |
| 4 | Number of flux times stored for this turn |
| 4 | Offset of the flux times of this turn, **from the start of this track header** |

The flux times of the turns normally follow each other without a break, as if the disk had been read for several turns in one go.

### Flux data

Each entry is 16 bits, big-endian: the time since the flux change before, in units of 25 ns (or the unit of byte $0B).

An entry of $0000 means the time ran past 16 bits: add 65,536 and go on to the next entry. Several $0000 entries add 65,536 each. Example from the specification: $0000, $0000, $7FFF = 65,536 + 65,536 + 32,767 = 163,839 units = 4,095,975 ns.

The number of bytes for one turn is twice the number of flux times.

### After the flux data

A text with the date and time may follow, for example `1/05/2014 5:15:21 PM`. Its form depends on the language of the computer that made the file, and some programs do not write it.

If flag bit 5 is set, the file ends with a footer of 48 bytes. Offsets in it are from the start of the file; 0 means not present. Each text it points to is: a 16-bit little-endian length, the text in UTF-8, a zero byte.

| Offset in footer | Size | Content |
|---|---|---|
| $00 | 4 | Offset of the text: maker of the drive |
| $04 | 4 | Offset of the text: model of the drive |
| $08 | 4 | Offset of the text: serial number of the drive |
| $0C | 4 | Offset of the text: name of the user |
| $10 | 4 | Offset of the text: name of the program that made the file |
| $14 | 4 | Offset of the text: comments |
| $18 | 8 | When the file was made: seconds since 1 January 1970 UTC, signed, little-endian |
| $20 | 8 | When the file was last changed, same form |
| $28 | 1 | Version of the program, high and low 4 bits |
| $29 | 1 | Version of the copier hardware |
| $2A | 1 | Version of the copier firmware |
| $2B | 1 | Revision of the format, $16 at the time of writing |
| $2C | 4 | `FPCS` (46 50 43 53), the last four bytes of the file |

Source for the whole layout: SuperCard Pro Image File Specification, version 2.5.

## Checksums

The 32-bit number at $0C is the sum of all bytes of the file from offset $10 to the end, each byte added as a number 0 to 255, with anything above 32 bits dropped. It is stored little-endian. It is 0, and not checked, when flag bit 4 (can be written to) is set.

Source: SuperCard Pro Image File Specification, version 2.5.

## How it maps to the real disk

The flux times are what the drive's read line gives: one pulse for each flux change. On an MFM disk a pulse is a 1 bit and the time between pulses says how many 0 bits lie between. With bits of 2 microseconds (80 units of 25 ns), the times on an Amiga double density track are close to 160 (4 microseconds, bits `01`), 240 (6 microseconds, `001`) and 320 (8 microseconds, `0001`).

On a high density Amiga disk read in a normal drive at 300 turns a minute the bits are 1 microsecond long, so the times are close to 80, 120 and 160. A reader for the Amiga must double them, because the Amiga's own drive turns such a disk at half speed (see [Floppy drive](../components/floppy-drive.md)).

!!! info "Not in the Commodore documents"
    One way to turn the times into bits, as the reference code does it:

    - Keep a clock period, starting at 2,000 ns, and a count of time not yet used.
    - Add each flux time to the count. Then take one clock period away at a time. If at least half a period is left, that period was a 0 bit. If less than half a period is left, the pulse lies in this period: it is a 1 bit.
    - After each 1 bit, correct the clock. If one to three 0 bits came before it, add one tenth of (time left over divided by number of bits since the last pulse) to the period. Otherwise move the period one tenth of the way back to 2,000 ns. Keep the period between 1,800 and 2,200 ns.
    - After each 1 bit, carry half of the time left over into the next bit.
    - Keep, for each 8 bits, how long they took. This gives the true bit rate along the track, which protection checks that measure speed need.
    - With several turns stored, play the turns one after the other and then start again with the first. Bits that differ between the turns then read differently each time, as on the real disk.

    The length of the track in bits is not stored. It comes out of this step: about 100,000 bits for a double density track.

    Source: [WinUAE, scp.cpp lines 77 to 82](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scp.cpp#L77-L82) (clock limits), [WinUAE, scp.cpp lines 194 to 228](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scp.cpp#L194-L228) (reading flux times, turns one after the other), [WinUAE, scp.cpp lines 230 to 273](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scp.cpp#L230-L273) (bits from times), [WinUAE, scp.cpp lines 275 to 305](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scp.cpp#L275-L305) (track length and speed along the track).

The index pulse comes at the start of each turn's data when flag bit 0 is set.

## Variants and faulty files

- Files with flag bit 6 set are images of hard disks or tapes. Their track table starts at $80. They are not floppy images.
- Files of one side only (byte $0A = 1 or 2) use only the even or only the odd places in the track table.
- Images of 40-track single-sided disks (not Amiga) use the track numbers for half tracks.
- Files made by other tools may have flag bit 7 set and a time unit other than 25 ns. Always use byte $0B.
- Some tools leave the checksum wrong. A reader can warn and go on.
- Files that can be written to (flag bit 4) hold one turn for each track with spare room after it.

## A worked example

A file with both sides of an Amiga disk, one turn for each track, tracks 0 to 159, read from the index pulse by another tool:

```text
offset $00   53 43 50      "SCP"
offset $03   00            version
offset $04   04            Commodore, Amiga
offset $05   01            one turn
offset $06   00            first track 0
offset $07   9F            last track 159
offset $08   81            flags: index + made by another device
offset $09   00            16-bit flux times
offset $0A   00            both sides
offset $0B   00            25 ns
offset $0C   xx xx xx xx   sum of all bytes from $10 to the end
offset $10   B0 02 00 00   track 0 header at $2B0
```

The header of track 0 at $2B0, for a turn of exactly 200 ms (8,000,000 units = $7A1200) with 50,000 flux times:

```text
54 52 4B 00       "TRK", track 0
00 12 7A 00       8,000,000 units of 25 ns
50 C3 00 00       50,000 flux times
10 00 00 00       flux data starts 16 bytes after the "T"
```

The flux data `00 A0 00 F0 01 40` is three times: 160, 240 and 320 units = 4, 6 and 8 microseconds, which is the bit row `01 001 0001`.

## Sources

- [SuperCard Pro Image File Specification v2.5, by Jim Drew](https://www.cbmstuff.com/downloads/scp/scp_image_specs.txt), 11 February 2024: every field on this page.
- The worked example was built for this page from that specification.
