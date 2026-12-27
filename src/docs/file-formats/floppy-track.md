# Floppy track

The bits of one track of a normal AmigaDOS floppy disk, as the head reads them. This is what Paula delivers to memory and what the disk driver (trackdisk.device) packs and unpacks. Every image format that keeps raw tracks holds these bits, and a plain [ADF](adf.md) file must be turned into them before an Amiga program can read it through the [floppy drive](../components/floppy-drive.md) hardware.

## What a track holds

- A gap, then 11 sectors (double density) or 22 sectors (high density), one after the other with nothing between them.
- Each sector holds a header, 16 bytes of label and 512 bytes of data.
- A whole track is always written in one go. There is no way to write one sector alone.
- The track may start at any place on the turn of the disk. The index pulse is not used.

Source: ADF FAQ, sections 2.2 and 2.3, which quote the ROM Kernel Reference Manual, Libraries and Devices, appendix C.

## The MFM clock rule

Every data bit becomes two bits on the disk: first a clock bit, then the data bit.

| Data bit | Bit before it | On the disk (clock, data) |
|---|---|---|
| 1 | any | 0 1 |
| 0 | 0 | 1 0 |
| 0 | 1 | 0 0 |

So the clock bit is 1 only when the data bits on both sides of it are 0. The rule runs across the borders of bytes and words: the clock bit at the start of a word depends on the last data bit of the word before.

Source: Amiga Hardware Reference Manual, chapter 8, "ADKCON and ADKCONR"; ADF FAQ, section 2.1.

Examples: the byte $00 after a 0 bit becomes $AAAA. The byte $FF becomes $5555. The byte $A1 becomes $44A9.

## The sync word $4489

$4489 is the byte $A1 coded as MFM with one clock bit left out on purpose ($44A9 with the clock bit of the sixth data bit removed). The clock rule can never produce $4489 from data, so it marks the start of a sector without doubt. Paula looks for it with the DSKSYNC register.

Source: ADF FAQ, section 2.3 ("encoded version of the 0xA1 byte"); Amiga Hardware Reference Manual, chapter 8, "DSKSYNC".

## The odd and even split

The Amiga format does not code bytes one after the other. A block of data is split in two halves:

1. All the odd bits (bits 31, 29, 27, ... 1 of each 32-bit long).
2. Then all the even bits (bits 30, 28, ... 0).

Each half is stored with its data bits in the even positions of the MFM long (mask $55555555), and the clock bits in the other positions.

For one long `v`:

```text
odd  = (v >> 1) AND $55555555
even =  v       AND $55555555
```

To get it back:

```text
v = ((odd AND $55555555) << 1) OR (even AND $55555555)
```

For a block of several longs, all the odd longs come first and then all the even longs. The 512 data bytes are 128 odd longs followed by 128 even longs. The 16 label bytes are 4 odd longs followed by 4 even longs.

Source: ADF FAQ, sections 2.1, 2.3 and 2.4.

This split lets the disk driver decode with a few shifts and masks on whole longs, and lets the blitter do it.

## One sector on the disk

Offsets are in bytes of MFM from the start of the sector. All values are big-endian. One sector is 1,088 bytes of MFM (544 words).

| Offset | Size | Coding | Content |
|---|---|---|---|
| 0 | 4 | MFM of two $00 bytes | $AAAA $AAAA. When the data bit before it is 1 the first word is $2AAA. |
| 4 | 2 | raw | Sync word $4489 |
| 6 | 2 | raw | Sync word $4489 |
| 8 | 4 | odd bits | Info long |
| 12 | 4 | even bits | Info long |
| 16 | 16 | odd bits | Sector label, 4 longs |
| 32 | 16 | even bits | Sector label, 4 longs |
| 48 | 4 | odd bits | Header checksum |
| 52 | 4 | even bits | Header checksum |
| 56 | 4 | odd bits | Data checksum |
| 60 | 4 | even bits | Data checksum |
| 64 | 512 | odd bits | Data, 128 longs |
| 576 | 512 | even bits | Data, 128 longs |
| 1088 | | | Next sector |

Source: ADF FAQ, section 2.3.

### The info long

Four bytes after decoding:

| Byte | Content |
|---|---|
| 0 | $FF. Marks the "Amiga 1.0" format. |
| 1 | Track number = cylinder x 2 + side. 0 to 159 on an 80-cylinder disk. |
| 2 | Sector number, 0 to 10 (double density) or 0 to 21 (high density). |
| 3 | Number of sectors from this one to the gap, this one counted. 11 for the first sector written after the gap, 1 for the last. |

Source: ADF FAQ, section 2.3.

The sectors do not have to be in order 0 to 10 after the gap. The disk driver reads a track from a random place into a buffer, uses byte 3 to find where the gap lies, and joins the two parts. When it writes the track back, the sector that happened to be first in its buffer is written first after the gap, and byte 3 is counted again. Byte 3 therefore changes when a track is rewritten. Bytes 1 and 2 never change.

Example from the FAQ, track 1 of a double density disk, written in the order sector 9, 10, 0, 1, ... 8:

```text
$FF01090B $FF010A0A $FF010009 $FF010108 $FF010207 $FF010306
$FF010405 $FF010504 $FF010603 $FF010702 $FF010801
```

### The sector label

16 bytes for each sector, kept by the operating system for recovery data. AmigaDOS writes zeros. Only trackdisk.device gives programs access to it (`TD_LABELSIZE` = 16 in `devices/trackdisk.h`). A plain ADF file has no room for it.

Source: ADF FAQ, section 2.3; include file `devices/trackdisk.h`.

### The two checksums

Both are an exclusive OR of 32-bit longs, with only the data bits kept.

**Header checksum**, over the 10 MFM longs at offsets 8 to 47 (info and label, both halves):

```text
sum = 0
for each of the 10 longs L at offset 8, 12, 16, ... 44:
    sum = sum XOR L
sum = sum AND $55555555
```

**Data checksum**, over the 256 MFM longs at offsets 64 to 1087:

```text
sum = 0
for each of the 256 longs L at offset 64, 68, ... 1084:
    sum = sum XOR L
sum = sum AND $55555555
```

The result has only even bits. It is stored like every other long, as an odd half and an even half. The odd half is therefore always zero data bits (MFM $AAAAAAAA, or $2AAAAAAA after a 1 bit) and the even half holds the sum.

A reader checks a sector like this: XOR the longs of the area together with the two stored checksum longs and mask with $55555555. The result must be 0.

Source: ADF FAQ, sections 2.3 and 2.4.

## The whole track

| Part | Double density | High density |
|---|---|---|
| Gap, filled with MFM of $00 bytes ($AAAA...) | what is left of the turn | what is left of the turn |
| Sectors | 11 x 1,088 = 11,968 bytes | 22 x 1,088 = 23,936 bytes |

"Nulls written as a gap, then 11 or 22 sectors of data. No gaps written between sectors." (ROM Kernel Reference Manual, quoted in the ADF FAQ, section 2.3.)

The disk driver reads more than one turn, because it does not know where on the turn it starts. How much depends on the version:

| Version | Words asked for | Turns (PAL, 6,334 words) | Source |
|---|---|---|---|
| Kickstart 1.3 | $1CBE = 7,358 | 1.16 | Seen on a real Amiga 500 with a logic analyser ([From Flux to Filenames](https://www.techtravels.org/?p=2618), step 5), and in an emulator with the real ROM |
| Kickstart 3.1.4 | $1A9E = 6,814 | 1.08 | Seen in an emulator with the real ROM |
| not named | $1900 = 6,400 | 1.01 | ADF FAQ, section 2.2 |

7,358 words are one turn and nearly two sectors more, so every sector comes whole at least once, wherever the read starts.

!!! info "Not in the Commodore documents"
    - One turn of a double density disk holds 12,668 bytes of MFM on a PAL machine and 12,784 on an NTSC machine (colour clock divided by 7 clocks for a bit, 5 turns a second and 8 bits in a byte). The gap is what is left after the 11 sectors: 700 bytes on PAL, 816 on NTSC.
    - A high density track is twice as long: 25,336 bytes on PAL with a gap of 1,400 bytes, 25,568 on NTSC with a gap of 1,632 bytes.
    - When a track is built from a sector image, sector 0 comes first after the gap and byte 3 of the info long of sector n is the sector count minus n.
    - The clock rule is applied over the whole track as one stream of bits, so the first word of each sector and the first word after the gap depend on the bit before.

    Source: [WinUAE, disk.cpp lines 79 to 84](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L79-L84) (track and gap length), [WinUAE, disk.cpp lines 2196 to 2260](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2196-L2260) (building the track).

## High density

The format is the same with 22 sectors. Sector numbers run 0 to 21 and byte 3 of the info long runs 22 down to 1. The bit time at Paula is the same, because the drive turns the disk at half speed. See [Floppy drive](../components/floppy-drive.md).

Source: ADF FAQ, sections 2.2 and 3.

## Reading a track into sectors

1. Search the buffer for $4489 at any bit position. After the last $4489 of a run the info long starts.
2. Decode the info long. Byte 0 must be $FF, byte 1 the expected track, byte 2 below the sector count.
3. Check the header checksum. Check the data checksum.
4. Decode the 512 data bytes and store them at sector number x 512.
5. Go on until all sectors are found. A sector that is missing or fails a check makes the track bad.

Where the sync word is found depends on Paula's WORDSYNC bit:

- **WORDSYNC on** (Kickstart 3.1.4): the words are lined up at each sync word, so $4489 is always on a word border. The first $4489 of the first sector is not stored. The buffer begins with the second one, then the info long.
- **WORDSYNC off** (Kickstart 1.3): the words begin at any bit. All sync words of one read then have the same shift, 0 to 15 bits, as long as the read does not run over the place where the track was written over its own start. On the real Amiga 500 of the measurement above, 26 sync words of one read all began at bit 6 of a word (counted from the left, the first is 0), and those of the next read at bit 4.
- A reader of raw track images must search at every bit, because the image may not be lined up.

Kickstart 1.3 does not try all shifts one by one. The two words before the sync are zero bytes, which read as $AAAA or $5555 at any shift. A table of 8 values for each of the two gives the shift from the next long word, and the blitter then moves the data into place (the author's answer to a reader below the same article).

Paula can leave out the last word it was asked for; see [Paula, the disk part](../chips/paula/index.md#reading-the-last-word-can-be-lost).

## Writing a track from sectors

1. For each sector build the info long, the label, then the two checksums over the halves without clock bits.
2. Split everything into odd and even halves in the order of the table above.
3. Put the two $4489 words in as they are.
4. Run the clock rule over the whole track, skipping the sync words.
5. Fill the rest of the turn with $AAAA.
6. Ask Paula for at least one word more than is needed, because the last three bits sent are lost (Amiga Hardware Reference Manual, chapter 8, [DSKLEN](https://amigadev.grimore.org/Hardware_Manual_guide/node0192.html)). With a gap at the end this does no harm.

A trap when writing in MFM: the clock rule must also hold between the last bit of one part and the first bit of the next, above all after a sync word and after a checksum. The first word of a sector is $AAAA or $2AAA for this reason.

## A worked example

Sector 0 of track 0 of a blank disk, first sector after the gap. The data starts with the four bytes "DOS" and 0 ($444F5300) and the other 508 bytes are zero. The label is zero.

Info long: $FF, track 0, sector 0, 11 sectors to the gap = $FF00000B.

```text
odd  = ($FF00000B >> 1) AND $55555555 = $55000005
even =  $FF00000B       AND $55555555 = $55000001
```

Header checksum: $55000005 XOR $55000001 XOR eight zero label longs = $00000004. Its odd half is $00000000, its even half $00000004.

First data long $444F5300:

```text
odd  = ($444F5300 >> 1) AND $55555555 = $00050100
even =  $444F5300       AND $55555555 = $44455100
```

All other data longs are zero, so the data checksum is $00050100 XOR $44455100 = $44405000. Its odd half is $00000000, its even half $44405000.

With clock bits added, the sector on the disk is:

| Offset | MFM bytes | What |
|---|---|---|
| 0 | AAAA AAAA | two zero bytes |
| 4 | 4489 4489 | sync |
| 8 | 552A AAA5 | info, odd |
| 12 | 552A AAA9 | info, even |
| 16 | 2AAA AAAA, then AAAA AAAA x 3 | label, odd |
| 32 | AAAA AAAA x 4 | label, even |
| 48 | AAAA AAAA | header checksum, odd |
| 52 | AAAA AAA4 | header checksum, even |
| 56 | AAAA AAAA | data checksum, odd |
| 60 | 444A 52AA | data checksum, even |
| 64 | AAA5 292A, then AAAA AAAA x 127 | data, odd |
| 576 | 4445 512A, then AAAA AAAA x 127 | data, even |

Checks a reader makes on this sector:

- Info: (($552AAAA5 AND $55555555) << 1) OR ($552AAAA9 AND $55555555) = $AA00000A OR $55000001 = $FF00000B.
- Header: XOR of the ten longs at offsets 8 to 47 is $8000000C; masked with $55555555 it is $00000004, the same as the stored value $AAAAAAA4 masked.
- First data long: (($AAA5292A AND $55555555) << 1) OR ($4445512A AND $55555555) = $444F5300.

## Tracks that are not in this format

Games often use their own track format with another sync word, longer tracks or no sectors at all, to stop copying. Such a track cannot be kept in a plain ADF file. It needs a format that keeps the raw bits: [extended ADF](extended-adf.md), [IPF](ipf.md), [SCP](scp.md) or [FDI](fdi.md).

## Sources

- [The .ADF format FAQ by Laurent Clevy](https://github.com/adflib/ADFlib/blob/master/doc/FAQ/adf_info.txt), version 1.14, sections 2.1 to 2.4 and 3. The FAQ takes the track layout from the ROM Kernel Reference Manual: Libraries and Devices, appendix C.
- [Amiga Hardware Reference Manual, chapter 8, ADKCON and ADKCONR](https://amigadev.grimore.org/Hardware_Manual_guide/node0194.html) for the clock rule, and [DSKSYNC](https://amigadev.grimore.org/Hardware_Manual_guide/node0195.html) for the sync word.
- Keith Monahan, [From Flux to Filenames](https://www.techtravels.org/?p=2618), 17 August 2026: a track read by a real PAL Amiga 500 with Kickstart 1.3, followed with a logic analyser. The disk came from a drive replacement that plays an image.
- Include file [devices/trackdisk.h](http://amigadev.elowar.com/read/ADCD_2.1/Includes_and_Autodocs_3._guide/node0604.html), release 44.1: 11 sectors, 512 bytes, 16 label bytes.
- The worked example was computed for this page from the rules above.
