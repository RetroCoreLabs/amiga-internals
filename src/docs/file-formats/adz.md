# ADZ

An [ADF](adf.md) file packed with gzip. The name ending is `.adz` (also seen as `.adf.gz`). The same packing on a hard disk image has the ending `.hdz`.

## What the file holds and cannot hold

Exactly what the ADF inside holds: the sector data of an AmigaDOS floppy disk. Nothing is added. It cannot hold anything an ADF cannot hold.

A packed file cannot be changed in place. A program that lets the Amiga write to the disk must unpack the whole image to memory or to a new file first, and pack it again when it saves.

## How to recognise it

The first two bytes are $1F $8B. The third byte is $08 (the deflate method).

After unpacking, the result is recognised as an ADF by its size (901,120 or 1,802,240 bytes), or as an [extended ADF](extended-adf.md) by its first eight bytes.

## Layout

The file is one gzip member. Numbers of more than one byte are little-endian (lowest byte first). This is the opposite of the Amiga's own byte order.

| Offset | Size | Name | Content |
|---|---|---|---|
| 0 | 1 | ID1 | $1F |
| 1 | 1 | ID2 | $8B |
| 2 | 1 | CM | Packing method. 8 = deflate. 0 to 7 are reserved. |
| 3 | 1 | FLG | Flag bits, see below |
| 4 | 4 | MTIME | Time the file was last changed, seconds since 1 January 1970 00:00 GMT. 0 = not given. |
| 8 | 1 | XFL | 2 = packed with the slowest, best method. 4 = packed with the fastest method. |
| 9 | 1 | OS | System the file was packed on. 0 = FAT, 1 = Amiga, 3 = Unix, 255 = unknown. |
| 10 | | | Optional parts, in this order, each only if its flag is set |
| | 2 + n | | FEXTRA: a 2-byte length n, then n bytes |
| | text + 1 | | FNAME: the first name of the file, ISO 8859-1, ended by a zero byte |
| | text + 1 | | FCOMMENT: a comment, ended by a zero byte |
| | 2 | | FHCRC: the low 16 bits of the CRC-32 of all header bytes before this field |
| | | | The packed data, in deflate format |
| end - 8 | 4 | CRC32 | CRC-32 of the unpacked data |
| end - 4 | 4 | ISIZE | Size of the unpacked data, modulo 2^32 |

FLG bits:

| Bit | Name | Meaning |
|---|---|---|
| 0 | FTEXT | The data is probably text. No effect on unpacking. |
| 1 | FHCRC | A 16-bit header check follows the header |
| 2 | FEXTRA | An extra field is present |
| 3 | FNAME | A file name is present |
| 4 | FCOMMENT | A comment is present |
| 5-7 | | Reserved, must be 0 |

Source: RFC 1952, section 2.3.

The deflate data format itself is not described on this page. Every system has a library for it (zlib). RFC 1952 names RFC 1951 as the description of deflate.

### Flag bits 1 and 5: where the standard and the reference code disagree

- **RFC 1952** says bit 1 is FHCRC (a 16-bit header check follows) and bit 5 is reserved and must be 0. It adds a note that gzip up to version 1.2.4 never set bit 1, although that version documented the bit with another meaning.
- **One reference implementation** treats bit 1 as "file in several parts" and bit 5 as "encrypted", and refuses a file with either bit set: [WinUAE, zfile.cpp lines 601 to 607](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/zfile.cpp#L601-L607).
- **A second reference implementation** does the same: [FS-UAE, zfile.cpp lines 601 to 607](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/zfile.cpp#L601-L607).
- **Search.** The note inside RFC 1952 itself explains the difference: the two meanings in the reference code are the ones of the older gzip program, before the format was written down as an RFC. No ADZ file with bit 1 or bit 5 set was found described anywhere.

This page uses the RFC 1952 meaning, because it is the published standard and all current gzip tools follow it. For files with both bits clear, which is every ADZ file seen, the two readings give the same result. This is not an Amiga hardware detail, so no real machine is involved.

## Checksums

CRC-32 as used in ISO 3309 and ITU-T V.42, over the unpacked bytes, stored at the end of the file (RFC 1952, section 2.3.1 and section 8, which holds sample code). In short: start with $FFFFFFFF; for each byte, XOR it into the low byte, then eight times shift right by one and XOR with $EDB88320 when the bit shifted out was 1; at the end turn all bits over.

A reader should check both the CRC and the size, and also that the size is a valid ADF size.

## How it maps to the real disk

Unpack, then use the result as an [ADF](adf.md).

## Variants and faulty files

- A gzip file may hold several members one after the other (RFC 1952, section 2.2). An ADZ has one.
- Some files named `.adz` are in fact ZIP files (first bytes "PK"). Check the first two bytes, not the name.
- A file cut short fails the CRC or ends inside the deflate data. Do not use the part that did unpack.
- ISIZE alone is not proof of the size; it is only the low 32 bits. For a floppy image that is always enough.

## A worked example

A blank ADF of 901,120 zero bytes, packed with no file name and no time, is 908 bytes long. Its first ten bytes:

```text
1F 8B    gzip
08       deflate
00       no optional parts
00 00 00 00   no time
02       best packing
FF       system unknown
```

Its last eight bytes:

```text
D0 82 53 0E   CRC-32 = $0E5382D0 (lowest byte first)
00 C0 0D 00   size = $000DC000 = 901,120
```

## Sources

- [RFC 1952, GZIP file format specification version 4.3](https://www.rfc-editor.org/rfc/rfc1952.txt), P. Deutsch, May 1996: sections 2.2, 2.3 and 8.
- The worked example was made for this page by packing 901,120 zero bytes.
