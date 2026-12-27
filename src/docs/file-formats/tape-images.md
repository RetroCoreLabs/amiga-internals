# Tape images

A file that holds the content of a magnetic tape, for use with a SCSI tape drive on an Amiga SCSI controller. Commodore defined no such file. The one format with a public description that keeps everything a tape has is the SIMH tape format, name ending `.tap`. This page gives it byte by byte.

## What a tape has that a disk has not

A tape is not a row of equal blocks. It is a row of:

- **Data records**, each with its own length. A program that reads a record gets the length back from the drive.
- **Tape marks** (also called file marks), which carry no data and split the tape into files.
- **Gaps** of erased tape.
- An **end of the recorded data**.

A plain file with only the data bytes loses the record lengths and the tape marks. The SIMH format keeps them.

## What the file holds and cannot hold

It holds records with their exact lengths, tape marks, erased gaps, an end-of-medium mark, and a flag for a record that had a read error.

It cannot hold: the recording density, the length of the tape, the write protect state of the cartridge, or how long a gap is in millimetres.

## How to recognise it

There is no signature. The file is a chain of the objects below from the first byte. A test: walk the chain from offset 0; at each record the length before the data and the length after it must be equal, and the walk must end exactly at the end of the file or at an end-of-medium mark.

## Layout

Offset 0 of the file is the beginning of the tape. The end of the file is the end of the medium. In between is a row of objects, each either a 4-byte mark or a data record.

All 4-byte values are **little-endian** (lowest byte first).

### Marks

| Value | Bytes in the file | Meaning |
|---|---|---|
| $00000000 | 00 00 00 00 | Tape mark |
| $FFFFFFFF | FF FF FF FF | End of medium |
| $FFFFFFFE | FE FF FF FF | Erase gap |
| $FF000000 to $FFFFFFFD | | Reserved |

### Data record

| Offset in the record | Size | Content |
|---|---|---|
| 0 | 4 | Record length word |
| 4 | n, rounded up to an even number | The n data bytes. If n is odd, one more byte follows; it should be 0. |
| 4 + (n rounded up) | 4 | The same record length word again |

The record length word:

| Bits | Meaning |
|---|---|
| 31 | 1 = the record has an error; 0 = no error |
| 30 to 24 | Must be 0 |
| 23 to 0 | n, the number of data bytes. Not 0. |

The number of data bytes stored is (n + 1) AND NOT 1. The length word gives the exact n, not the rounded one.

The length is stored before and after the data so that the record can be found going forward and going backward.

Source: "SIMH Magtape Representation and Handling", Bob Supnik, revised 5 May 2017.

## Checksums

None.

## How it maps to the real tape

What a drive does with the file, as the SIMH document gives it. "Position" is a byte offset in the file.

| Drive action | On the file |
|---|---|
| Read forward | Read 4 bytes at the position, passing over any gap. A record length: give the data, move past the second length word. A tape mark: report a tape mark, move past it. End of medium or end of file: report no more data, do not move. |
| Read backward | At position 0: report beginning of tape. Else read the 4 bytes before the position, passing over any gap. A record length: give the data, move to before the first length word. A tape mark: report it, move to before it. End of medium: report no more data, move to before that mark. |
| Write | Write length word, data, length word at the position. Move past them. |
| Write tape mark | Write 00 00 00 00. Move past it. |
| Space forward or backward by records | As reading, without giving the data, for the count asked. Stops early at a tape mark (reported, and passed), at end of medium, or at the beginning of the tape. |
| Space forward or backward by files | Pass over records; each tape mark passed counts one, until the count asked is reached. |
| Erase to the end (security erase) | Write an end-of-medium mark at the position. Do not move. |
| Write erase gap | Fill the stretch with erase gap marks. If the gap ends inside an old record, that record is made shorter. |

Writing in the middle of the file makes everything after the new data unusable, as on a real tape. A writer should cut the file after what it wrote, or write an end-of-medium mark there.

How a SCSI drive's fixed and variable block modes map to records is not described on this site yet.

Source for the table: the SIMH document, "Magtape Operations". The sentence on cutting the file after a write is advice of this page.

## Variants and faulty files

- **Gap that ends inside an old record.** The SIMH document says such a record is shortened by the writer. How the bytes of a gap shorter than 4 bytes are written: Not known from the document; the tape library source of SIMH (sim_tape.c) would settle it.
- **Lengths that do not match.** The file is damaged from that point. Report a read error; the position cannot be moved past the record because its size is not known. The SIMH document notes that this differs from a real tape, which would move.
- **File ends inside a record.** Treat as end of medium before that record.
- **Plain data file.** Only the data bytes, no lengths, no marks. This is not the SIMH format; record lengths and tape marks are lost.

## The reference programs

!!! info "Not in the Commodore documents"
    Neither reference program reads a tape image file. Both take a folder (or an archive) of host files and treat each host file as one tape file, with a tape mark after it. That is those programs' own shortcut and is not described here.

    Source: [WinUAE, scsitape.cpp lines 56 to 102](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scsitape.cpp#L56-L102); [FS-UAE, scsitape.cpp lines 56 to 102](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/scsitape.cpp#L56-L102).

## A worked example

A tape with one file of two records ("HELLO", 5 bytes, and "AMIGA!", 6 bytes), then two tape marks:

| Offset | Bytes | Meaning |
|---|---|---|
| 0 | 05 00 00 00 | Record of 5 bytes |
| 4 | 48 45 4C 4C 4F 00 | "HELLO" and one padding byte |
| 10 | 05 00 00 00 | Length again |
| 14 | 06 00 00 00 | Record of 6 bytes |
| 18 | 41 4D 49 47 41 21 | "AMIGA!" |
| 24 | 06 00 00 00 | Length again |
| 28 | 00 00 00 00 | Tape mark |
| 32 | 00 00 00 00 | Tape mark |

The file is 36 bytes long. Reading backward from offset 28: the 4 bytes before it (offset 24) are 6, so the data is the 6 bytes before those (offset 18 to 23), and the new position is 18 - 4 = 14.

A record of 5 bytes with a read error would have the length word $80000005, bytes 05 00 00 80.

## Sources

- ["SIMH Magtape Representation and Handling"](https://github.com/open-simh/simh/blob/master/doc/simh_magtape.doc), Bob Supnik, 30 August 2006, revised 5 May 2017: the whole layout and the drive actions.
- The reference code linked in the box.
