# ADF

Amiga Disk File. The 512-byte sectors of a floppy disk, one after the other, with nothing added.

## What the file holds and cannot hold

It holds the decoded data bytes of every sector of an AmigaDOS floppy disk: 901,120 bytes for a double density disk, 1,802,240 bytes for a high density disk.

It cannot hold:

- the sector labels (16 bytes for each sector),
- the gap, the sync words, the checksums, or the order of sectors on the track,
- tracks that are not in the AmigaDOS format (most copy protection, tracks longer than normal, tracks with other sync words),
- a track that is unformatted or damaged on purpose.

For those, see [extended ADF](extended-adf.md), [IPF](ipf.md), [SCP](scp.md) and [FDI](fdi.md).

Source: ADF FAQ, sections 2 and 3.

## How to recognise it

There is no header and no magic number. The file is recognised by its size and its name ending (`.adf`).

| Size in bytes | Disk |
|---|---|
| 901,120 | Double density: 80 cylinders x 2 sides x 11 sectors x 512 bytes |
| 1,802,240 | High density: 80 cylinders x 2 sides x 22 sectors x 512 bytes |

The first four bytes are the first bytes of the [boot block](boot-block.md). On an AmigaDOS disk they are "DOS" and a number 0 to 7. A disk that is not AmigaDOS can have anything there. The file is still a valid ADF.

Source: ADF FAQ, section 3.

## Layout

The file is a list of 512-byte blocks. Block 0 is first.

| Disk | Cylinders | Sides | Sectors on a track | Blocks |
|---|---|---|---|---|
| Double density | 80 | 2 | 11 | 1,760 |
| High density | 80 | 2 | 22 | 3,520 |

The order is: all sectors of cylinder 0 side 0, then cylinder 0 side 1, then cylinder 1 side 0, and so on.

```text
block  = (cylinder x 2 + side) x sectors_per_track + sector
offset = block x 512

track    = block / sectors_per_track        (whole number division)
cylinder = track / 2
side     = track AND 1
sector   = block MOD sectors_per_track
```

The "track" number here (cylinder x 2 + side) is the same number that is written in the info long of each sector on the real disk.

Side 0 is the lower side of the disk. Cylinder 0 is at the outer edge.

Source: ADF FAQ, section 3.

The data inside the blocks is big-endian wherever the file system stores numbers. See [boot block](boot-block.md), [OFS](ofs.md) and [FFS](ffs.md).

## Checksums

None in the file. The checksums of the real disk are made again when the file is turned into a track. The file system inside has its own checksums.

## How it maps to the real disk

To give an Amiga program the disk, each track is built from 11 or 22 blocks of the file as described on the page [Floppy track](floppy-track.md): gap, then for each sector the sync words, the info long, a label of 16 zero bytes, the two checksums and the data, all coded as MFM.

To write back, the track written by the Amiga program is searched for sync words, each sector is checked and decoded, and its 512 bytes go to `(track x sectors_per_track + sector) x 512` in the file.

!!! info "Not in the Commodore documents"
    - A write that does not hold every sector of the track with good checksums cannot be stored in an ADF. It is a track in another format.
    - A file shorter than 901,120 bytes is taken as a disk with fewer tracks: tracks = size / 5,632 (whole number division). Tracks past the end read as unformatted.

    Source: [WinUAE, disk.cpp lines 2844 to 2866](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2844-L2866) (writing sectors back), [WinUAE, disk.cpp lines 1766 to 1770](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L1766-L1770) (short files).

Measured in an emulator: a track of 11 sectors, coded in memory with new data and written with DMA from a random place on the turn, gives the same 5,632 bytes back in the file. When the same write left one old bit on the disk after every few words (see [Floppy drive](../components/floppy-drive.md#how-many-words-go-by-in-one-line)), no sector could be decoded and nothing was stored.

What this means for a program that keeps an ADF open while the Amiga writes:

- Store the track only after the write has ended, not bit by bit. In the middle of a write the track holds a mix of old and new sectors.
- Look for the sync words at every bit. The new sectors do not lie where the old ones were.
- Check the track number in each info long. Sectors of another track mean a head in the wrong place, and must not go in the file.
- When not all sectors are good, keep the old bytes in the file and tell the user.

## Variants and faulty files

!!! info "Not in the Commodore documents"
    Sizes that also turn up, and how they are read:

    | Size | Meaning |
    |---|---|
    | up to 901,631 bytes | Double density, 11 sectors, tracks = size / 5,632 |
    | c x 2 x 11 x 512 for c = 81, 82, 83 (912,384, 923,648, 934,912) | Double density with more than 80 cylinders. Some drives can step to cylinder 81 or 82. |
    | c x 2 x 22 x 512 for c = 80 to 83 (1,802,240 to 1,869,824) | High density |
    | c x 2 x 11 x 528 or c x 2 x 22 x 528 for c = 80 to 83 | Sector data followed by the sector labels. All the 512-byte blocks come first. The labels follow, 16 bytes for each sector in the same order, starting at offset tracks x sectors x 512. |
    | any other size above 901,631 | Taken as high density |

    The largest disk handled this way has 83 cylinders (166 tracks).

    The same code also takes files of c x 2 x 12 x 512 and c x 2 x 24 x 512 bytes as disks of another, non-Commodore sector format with 12 or 24 sectors on a track. That format is not covered on this page.

    Source: [WinUAE, disk.cpp lines 1720 to 1785](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L1720-L1785) (sizes), [WinUAE, disk.cpp lines 159 to 159](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L159-L159) (track limit).

Workbench disks as ADF: what was found in a set of them.

- The four bytes at the start tell the file system and say nothing about the version. Workbench 2.04 has DOS0 (OFS), 3.1 has DOS1 (FFS).
- The volume name is not always the version: the disk of Workbench 2.04 is called `Workbench2.0`, and the disks of 1.0 and 1.1 are called `Workbench`.
- An ADF does not say whether the disk was changed after it was sold. A checksum over the whole file, compared with a known list, does. Work on a copy: the Amiga can write to it.

Known faulty files:

- Files with a few extra bytes at the end (a transfer program added padding). Use the size rules above; ignore the tail.
- Files of a protected disk made with a plain sector copier. The protected tracks are missing or hold rubbish, and the program on the disk fails its check. The file cannot be repaired; the disk must be read again into a format that keeps raw tracks.
- Files with a bad boot block checksum or bad file system checksums. The ADF itself is fine; the disk inside is damaged or was never AmigaDOS.

## A worked example

Where is the root block of a double density disk? The root block is block 880 ([OFS](ofs.md)).

```text
offset   = 880 x 512 = 450,560 = $6E000
track    = 880 / 11  = 80
cylinder = 80 / 2    = 40
side     = 80 AND 1  = 0
sector   = 880 MOD 11 = 0
```

So the root block is sector 0 of cylinder 40, side 0, and it starts at byte $6E000 of the file.

The last block is 1,759: track 159, cylinder 79, side 1, sector 10, at offset 900,608 = $DBE00.

## Sources

- [The .ADF format FAQ by Laurent Clevy](https://github.com/adflib/ADFlib/blob/master/doc/FAQ/adf_info.txt), version 1.14, sections 2 and 3 (geometry, block order, sizes). The same text is on [the author's page](http://lclevy.free.fr/adflib/adf_info.html).
- Include file [devices/trackdisk.h](http://amigadev.elowar.com/read/ADCD_2.1/Includes_and_Autodocs_3._guide/node0604.html), release 44.1: 11 sectors on a track, 512 bytes in a sector, 16 label bytes.
