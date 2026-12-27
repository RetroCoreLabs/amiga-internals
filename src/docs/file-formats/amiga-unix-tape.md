# Amiga Unix boot floppies and install tape

Amiga Unix ("Amix") is Commodore's version of AT&T Unix System V Release 4 for the A3000UX and A2500UX. It was installed from two floppy disks and one cartridge tape. This page describes those three media so that a program can read them: what is on each, how the data is laid out, and how the copies found on the net are packed.

Where this page says **Measured**, the fact was read out of the version 2.1 media files offered by the Amiga Unix wiki (downloaded 26 December 2026) with a small script, and the page says what was seen. No Commodore document describes these layouts byte by byte.

## The three media

| Medium | Label | What it holds | Source |
|---|---|---|---|
| Floppy 1 | "disk 1 (BOOT)" | An Amiga boot block, a small loader and the packed Unix kernel | Installing Amiga Unix, chapter "Loading Amiga UNIX from tape"; layout measured |
| Floppy 2 | "disk 2 (ROOT)" | A System V (s5) file system with the install programs and the install script | Same chapter; layout measured |
| Tape | "Amiga UNIX installation tape" | The system itself, as a row of cpio archives, one tape file each | Same chapter; layout measured |

The order of use, from the Commodore manual: the machine starts from floppy 1. After about a minute it prints `Insert ROOT filesystem floppy and press RETURN`. The user swaps in floppy 2 and presses RETURN. The kernel then runs the install script from floppy 2, which asks for the tape. (Installing Amiga Unix, "Loading Amiga UNIX from tape", pages 9 to 21.)

A third floppy, the "2.1 patch disk", is offered by the wiki. It is not needed to read the install media and is described only briefly [below](#the-patch-floppy).

## Hardware the installer expects

| Item | Value | Source |
|---|---|---|
| Tape drive | Commodore A3070, an external SCSI drive for QIC-120 and QIC-150 quarter-inch cartridges | Amiga Unix wiki, "Creating a real installation tape" |
| Tape drive SCSI ID | 4, fixed | Wiki, same page and install page; measured in the install script (below) |
| Hard disk SCSI ID | 6 on a standard A3000UX. The script accepts any ID where a disk answers, except 4 | Installing Amiga Unix, page 12; measured in the install script |
| Tape cartridge | DC6150 (150 MB) for version 2.1 | Wiki, "Creating a real installation tape" |

**Measured, SCSI ID 4:** the install script on floppy 2 (`/etc/profile`) sets the tape device names once, at its top, to `/dev/rmt/4hn` and `/dev/rmt/4h`. When the user is asked for the SCSI ID of the hard disk and answers 4, the script refuses with the text "SCSI device 4 must be used for the tape drive". The `/dev/rmt` directory on floppy 2 holds device files for unit 4 only. The `/dev/dsk` and `/dev/rdsk` directories hold device files for SCSI IDs 0, 1, 2, 3, 5 and 6, and none for 4 or 7.

The device names follow one pattern (measured on floppy 2, 12 names): `4` plain, `h` for high density, `l` for low density, `n` for "do not rewind when closed", `a` meaning not known. The wiki says the high density name (`4hn`) is the 150 MB format used by version 2.1 and the plain name (`4n`) is the 120 MB format used by earlier versions.

!!! info "Not in the Commodore documents"
    A tape drive that the installer accepts answers MODE SENSE with a block length of 512 bytes and density code `$10` (QIC-150). A READ that runs into the end of a tape file ends with CHECK CONDITION and the "file mark" bit set in the sense data, and the next READ starts in the next tape file.
    Source: [WinUAE, scsitape.cpp lines 66](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scsitape.cpp#L66-L66), [lines 571 to 626](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scsitape.cpp#L571-L626) and [lines 628 to 667](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scsitape.cpp#L628-L667).

## The floppy image files

Both floppies are offered as files named `.adf`.

**Measured:** each file is 901,120 bytes. That is a plain sector image of an Amiga double density disk: 80 cylinders, 2 sides, 11 sectors of 512 bytes, 1,760 sectors, in the order described on the [ADF page](adf.md). The wiki's install page calls them "720k" floppies; the files are not 720 KB images.

Only floppy 1 has an Amiga boot block. Neither floppy holds an AmigaDOS file system, so a tool that lists AmigaDOS files finds nothing sensible on either.

| File | First bytes | What it is |
|---|---|---|
| Boot floppy | `44 4F 53 00` ("DOS", 0) | Amiga boot block, then raw data. Not an AmigaDOS disk, in spite of the "DOS" mark |
| Root floppy | 512 zero bytes, then an s5 superblock at offset 512 | A bare s5 file system over the whole disk |

## Floppy 1: the boot floppy

All numbers are big-endian. All of this section is **measured** on the version 2.1 boot floppy image.

| Offset | Size | What is there |
|---|---|---|
| `$00000` | 1,024 | Amiga boot block. Starts "DOS", 0. The checksum over the 1,024 bytes is valid (see the [boot block page](boot-block.md)). The long word at offset 8 is 880. The code starts at offset 12 |
| `$00400` | 512 | Info block 1, marked "IBLK". Describes the loader |
| `$00600` | 8,192 | The loader: 68000 code that runs under Kickstart |
| `$02600` | 512 | Info block 2, marked "IBLK". Describes the kernel |
| `$02800` | 668,322 | The kernel, packed with Unix `compress` |
| `$A5AA2` to `$DBFFF` | | Not covered by any info block. Holds stray data (parts of it look like unpacked 68000 code). What it is for: Not known. A reader can leave it alone |

The boot block code opens `expansion.library`, reads 512 bytes at offset `$400`, checks for the "IBLK" mark, then reads the loader that the info block describes. The loader holds the texts "Load boot volume %d", "WARNING! Kernel file checksum mismatch.", "Decompression failed!" and the Unix `compress` error texts "Bad magic number" and "Bad number of bits (%u)". It opens `intuition.library` and uses AllocMem, so Kickstart must be running when the floppy starts. That fits the wiki's remark that the floppy boots like any Amiga disk.

### Info block ("IBLK")

An info block is 512 bytes. The data it describes starts 512 bytes after the start of the info block.

| Offset | Size | Info block 1 (loader) | Info block 2 (kernel) | Meaning |
|---|---|---|---|---|
| 0 | 4 | "IBLK" | "IBLK" | Mark, `$49424C4B` |
| 4 | 4 | 0 | 0 | Not known |
| 8 | 4 | `$00002000` (8,192) | `$000A32A2` (668,322) | Length in bytes of the data as stored on the disk |
| 12 | 4 | 0 | `$0011DF00` (1,171,200) | Length after unpacking; 0 when the data is not packed |
| 16 | 4 | `$0000B748` | `$0000156D` | Checksum of the stored data |
| 20 | 4 | `$FFFFFFFF` | `$FFFFFFFF` | Not known |
| 24 | 488 | 0 | 0 | Unused |

The meaning of offsets 8, 12 and 16 was found by test: the lengths fit the data exactly and the checksum below gives the stored value for both blocks. Offsets 4 and 20 hold the same value in both blocks, so their meaning cannot be told from these two samples. Reading the loader code would settle it.

### Checksum

Add all bytes of the stored data as unsigned numbers into a 32-bit sum. Then fold the sum twice: `sum = (sum >> 16) + (sum & $FFFF)`. The result is the value at offset 16.

- Loader: 8,192 bytes from `$600` give `$B748`.
- Kernel: 668,322 bytes from `$2800` give `$156D`.

### The kernel

The data at `$2800` starts `1F 9D 90`. That is the Unix `compress` format (LZW): the two mark bytes `$1F $9D`, then one byte whose low 5 bits give the largest code width (16 here) and whose top bit (`$80`) says that the code table may be cleared and started again. (Mark bytes and flag byte: ncompress source, `compress.c`, lines 101 to 107.)

Unpacked with a standard `compress` reader, the 668,322 bytes give 1,171,200 bytes, the same as the value at offset 12 of info block 2. The result starts `7F 45 4C 46 01 02 01`: an ELF file, 32-bit, big-endian, for the Motorola 68000 family. This is the Unix kernel that the loader places in memory and starts.

### The boot floppy of other versions

**Measured** on the boot floppies of versions 1.1, 2.01 and 2.03.

**2.01 and 2.03** are laid out as 2.1 is, and the loader has the same length and checksum. Only the kernel differs. All checksums fit.

| Version | Packed kernel at `$2800` | Unpacked | Checksum |
|---|---|---|---|
| 2.01 | 667,033 | 1,173,316 | `$7A0D` |
| 2.03 | 662,193 | 1,165,676 | `$1814` |
| 2.1 | 668,322 | 1,171,200 | `$156D` |

**1.1** has no info blocks and no loader, and its kernel is not packed. The boot block starts "DOS", 0 too, and its checksum is valid. At `$400` a program file in the Unix COFF format starts, with the mark `$0150` and big-endian numbers:

| Section | Size | Offset in the file | Address |
|---|---|---|---|
| `.text` | 703,304 | 168 | `$07C00000` |
| `.data` | 117,532 | 703,472 | `$07CABB48` |
| `.bss` | 313,948 | not in the file | `$07CC8664` |

The file ends with its `.data` section, so it is 821,004 bytes long. It has no symbol table. The disk after it is zero.

## Floppy 2: the root floppy

The whole disk is one System V file system of the old kind, called **s5**. Block 0 (the first 512 bytes) is all zero. There is no Amiga boot block and no partition table.

The s5 layout is a public format. The field lists below follow the Linux kernel's reader for it (`include/linux/sysv_fs.h` and `fs/sysv/super.c`, kernel 6.1), which names the System V Release 4 form "sysv4". Every value was then checked against the root floppy image (**measured**). All numbers on this disk are big-endian.

### Overall layout

The file system counts in blocks of 1,024 bytes on this disk (superblock field `s_type` = 2).

| Byte offset | Size | What is there |
|---|---|---|
| 0 | 512 | Unused, all zero |
| 512 | 512 | Superblock |
| 1,024 | 1,024 | Block 1, unused on this disk |
| 2,048 | 16 × 1,024 | Inode list: blocks 2 to 17, 64 bytes for each inode, 16 inodes in a block, 256 inodes |
| 18,432 | to the end | Data blocks: blocks 18 to 879 |

The inode list always starts at block 2. The first data block number is the superblock field `s_isize` (18 here). Inode numbers start at 1; inode number *n* is at byte offset 2,048 + (*n* − 1) × 64. The root directory is inode 2.

### Superblock (512 bytes at byte offset 512)

| Offset | Size | Name | Value on the root floppy | Meaning |
|---|---|---|---|---|
| 0 | 2 | `s_isize` | 18 | Number of the first data block |
| 2 | 2 | padding | 0 | |
| 4 | 4 | `s_fsize` | 880 | Size of the file system in blocks. 880 × 1,024 = 901,120 bytes, the whole disk |
| 8 | 2 | `s_nfree` | 23 | How many entries of `s_free` are in use |
| 10 | 2 | padding | 0 | |
| 12 | 200 | `s_free[50]` | | Numbers of free blocks, 4 bytes each. Entry 0 is the block that holds the next part of the free list |
| 212 | 2 | `s_ninode` | 0 | How many entries of `s_inode` are in use |
| 214 | 2 | padding | 0 | |
| 216 | 200 | `s_inode[100]` | | Numbers of free inodes, 2 bytes each |
| 416 | 1 | `s_flock` | 0 | Lock flag, only used in memory |
| 417 | 1 | `s_ilock` | 0 | Lock flag, only used in memory |
| 418 | 1 | `s_fmod` | 0 | "Superblock changed" flag |
| 419 | 1 | `s_ronly` | 0 | "Mounted read only" flag |
| 420 | 4 | `s_time` | `$29CD7DA3` | Time of the last superblock update, seconds since 1 January 1970 (23 March 1992) |
| 424 | 8 | `s_dinfo[4]` | 1, 22, 0, 0 | Device information, 2 bytes each. The 22 fits the 22 sectors of one Amiga floppy cylinder; the meaning is not stated in the Linux header |
| 432 | 4 | `s_tfree` | 72 | Total free blocks |
| 436 | 2 | `s_tinode` | 59 | Total free inodes |
| 438 | 2 | padding | 0 | |
| 440 | 6 | `s_fname` | zero bytes | File system name |
| 446 | 6 | `s_fpack` | zero bytes | Pack name |
| 452 | 48 | `s_fill[12]` | 0 | Unused |
| 500 | 4 | `s_state` | `$CB096F43` | State. A cleanly unmounted file system has `$7C269D38 − s_time` here. The root floppy does not, so a reader must not refuse the disk on this field |
| 504 | 4 | `s_magic` | `$FD187E20` | Mark of an s5 file system |
| 508 | 4 | `s_type` | 2 | Block size: 1 = 512 bytes, 2 = 1,024 bytes |

How to recognise the disk: the long word at byte offset 1,016 of the image (512 + 504) is `$FD187E20`. The Linux reader finds the byte order the same way: it tests the mark in both orders.

### Inode (64 bytes)

| Offset | Size | Name | Meaning |
|---|---|---|---|
| 0 | 2 | `i_mode` | File type and permissions, the usual Unix bits (see the table under [cpio](#the-cpio-header)) |
| 2 | 2 | `i_nlink` | Number of directory entries that point here |
| 4 | 2 | `i_uid` | Owner |
| 6 | 2 | `i_gid` | Group |
| 8 | 4 | `i_size` | Size in bytes |
| 12 | 39 | `i_data` | 13 block numbers of 3 bytes each |
| 51 | 1 | `i_gen` | Generation number |
| 52 | 4 | `i_atime` | Time of last read |
| 56 | 4 | `i_mtime` | Time of last change |
| 60 | 4 | `i_ctime` | Time of last inode change |

The 13 block numbers: numbers 0 to 9 name the first ten data blocks of the file. Number 10 names a block that holds 256 more block numbers of 4 bytes each. Number 11 names a block of 256 such blocks, and number 12 goes one level deeper again. A block number of 0 inside a file means a block of zero bytes that is not stored.

**Measured:** on this disk the three bytes of a block number are stored highest byte first (the root directory's first block number is `00 00 13`, block 19). For a device file the `i_data` area holds the device number and no block numbers.

**Device numbers, measured** on the root floppies of versions 1.1, 2.01, 2.03 and 2.1. Read `i_data` as 3-byte numbers, highest byte first, as for a file:

| Offset in the inode | Number | Meaning on 2.01, 2.03 and 2.1 | On 1.1 |
|---|---|---|---|
| 12 | 0 | 2.01: major × 256 + minor. 2.03 and 2.1: the minor number again | Major × 256 + minor |
| 15 | 1 | 1 | 0 |
| 18 | 2 | Major number | 0 |
| 21 | 3 | Minor number | 0 |

So a reader looks at number 1: when it is 1, the major and minor number are in numbers 2 and 3; when it is 0, both are in number 0, 8 bits each. Example, `/dev/null` on the 2.1 floppy: `00 00 02`, `00 00 01`, `00 00 03`, `00 00 02`, which is major 3, minor 2.

This was checked against the install tapes: of the 352 device files on the three newer floppies, 349 are also in the "core" archive of the tape of the same version, and all 349 have the same major and minor number there. For 1.1 there was no tape to compare with; that its number 0 is major × 256 + minor is concluded from version 2.01, where number 0 has that form.

### Directory

A directory is a file of 16-byte entries.

| Offset | Size | Meaning |
|---|---|---|
| 0 | 2 | Inode number. 0 means the entry is empty |
| 2 | 14 | Name, filled up with zero bytes. A name of 14 letters has no zero at the end |

A symbolic link (file type `$A000` in `i_mode`) holds the target path as its file data.

### What is on the root floppy

**Measured** by walking the file system. The main entries:

| Path | Size in bytes | What it is |
|---|---|---|
| `/etc/profile` | 19,351 | The install script. The first shell that starts reads it |
| `/bin/amixpkg` | 12,216 | The program that reads the packages from the tape |
| `/bin/cpio`, `/bin/zcat`, `/bin/dd`, `/bin/sh` | | The tools the script and `amixpkg` call |
| `/bin/mkfs_s5`, `/bin/mkfs_ufs`, `/bin/fsck_s5`, `/bin/fsck_ufs` | | Make and check the hard disk file systems |
| `/etc/rdb` | 18,416 | Reads and writes the Rigid Disk Block (the Amiga partition table) on the hard disk |
| `/bin/mtret` | 16,380 | Winds the tape to its end and back ("retension") |
| `/bin/viper_kludge`, `/viper.README` | 7,336 and 1,884 | A patch for the Archive Viper 2150S tape drive. The text file says it must not be used with the A3070 |
| `/usr/lib/libc.so.1` | 206,796 | The shared C library |
| `/etc/kmap/` | | Keyboard maps |
| `/dev/` | | Device files; see [Hardware the installer expects](#hardware-the-installer-expects) |

### Worked example

Find the root directory of the root floppy image:

1. Read 4 bytes at offset 1,016: `FD 18 7E 20`. It is an s5 file system, big-endian.
2. Read 4 bytes at offset 1,020: `00 00 00 02`. Blocks are 1,024 bytes.
3. The root directory is inode 2, at offset 2,048 + 64 = 2,112. Its 64 bytes start `41 FF 00 0A 00 00 00 00 00 00 00 C0 00 00 13`: mode `$41FF` (a directory, all permissions), 10 links, owner 0, group 0, size 192 bytes, first block number 19.
4. Block 19 is at offset 19 × 1,024 = 19,456. The 192 bytes there are 12 directory entries of 16 bytes.

## The install tape

### Layout

The tape is a row of tape files. Each tape file ends with a file mark. **Measured** on the version 2.1 tape copy: there are 29 tape files, numbered here from 0.

| Tape file | Package name | Size in bytes as stored | Packed with `compress` | Content |
|---|---|---|---|---|
| 0 | (list) | 5,120 | no | cpio archive with two files: `List` (1,841 bytes) and `Version` (23 bytes: "Amiga UNIX Version 2.1" and a line feed) |
| 1 | (contents) | 2,333,184 | no | cpio archive with the directory `tmp` and one content list for each of the 27 packages, named `tmp/<package>.cont` |
| 2 | `core` | 11,183,104 | no | Amiga Unix essential components |
| 3 | `bsd` | 1,635,840 | no | Berkeley compatibility package |
| 4 | `Cdev` | 10,272,768 | no | C development system |
| 5 | `lp` | 2,168,832 | no | Print spooler |
| 6 | `man` | 6,034,944 | no | Manual pages |
| 7 | `net` | 3,025,408 | no | Networking commands |
| 8 | `public` | 7,468,544 | no | Shareware and public domain programs |
| 9 | `sysadm` | 2,512,384 | yes | System administration |
| 10 | `terminfo` | 2,023,424 | no | Support for other terminals |
| 11 | `text` | 1,458,688 | no | Text processing tools |
| 12 | `uucp` | 882,176 | no | UUCP networking |
| 13 | `Xcore` | 8,095,744 | no | X Window System essential components |
| 14 | `Xbasic` | 766,976 | no | X Window System basic components |
| 15 | `olcore` | 2,192,896 | no | Open Look |
| 16 | `Xtras` | 4,470,784 | yes | X extras |
| 17 | `Xdev` | 2,863,616 | no | X development tools |
| 18 | `oldev` | 2,064,384 | no | Open Look development tools |
| 19 | `conf` | 2,776,576 | no | Kernel configuration package |
| 20 | `emacs` | 3,334,656 | yes | GNU Emacs |
| 21 | `games` | 2,347,520 | no | Games |
| 22 | `amigasrc` | 591,360 | yes | Amiga source code |
| 23 | `emacsrc` | 4,467,712 | yes | GNU Emacs source code |
| 24 | `gnusrc` | 8,239,616 | yes | Other GNU source code, part 1 |
| 25 | `gnusrc2` | 13,987,328 | yes | Other GNU source code, part 2 |
| 26 | `pubsrc` | 8,051,200 | yes | Shareware and public domain source |
| 27 | `Xsource` | 16,837,120 | yes | X Window source code, X11R4 |
| 28 | `X11r5src` | 19,743,744 | yes | X Window source code, X11R5 |

Together the 29 files are 151,835,648 bytes.

Every tape file is one cpio archive of the "new ASCII" kind (mark "070701"), as written by the System V Release 4 command `cpio -c`. Ten of them are packed with `compress` on top: those start with `1F 9D 90` and give a cpio archive when unpacked. The file names inside the package archives are paths without a leading slash (`bin`, `etc/.login`, `usr/bin/whatis`), to be unpacked in the root of the new system.

The version 2.1 tape differs from the tape of the first release. The Commodore manual of 1990 describes a tape with four parts: Amiga Unix with manual pages, X Window System development tools, System V Release 4 documentation, and public domain source code, the last three packed with `compress`. (Installing Amiga Unix, "Installing optional files", pages 35 to 39.)

### Block size

**Measured:** the size of every tape file in the copy is a multiple of 512 bytes. The cpio archive or the packed data ends before that, and the rest up to the 512-byte border is zero bytes (49 zero bytes at the end of tape file 9, 893 at the end of tape file 28). Tape file 0 is exactly 5,120 bytes, which is one record of `cpio -B`.

The data is a plain stream of bytes. The reading programs ask for it in different record sizes (5,120 bytes with `cpio -B`, 262,144 bytes with `dd bs=256k`, see below), and the wiki's script writes it with `dd bs=32k`. So the record size used on the tape does not matter to the content; a tape drive with fixed 512-byte blocks carries it.

### The list file

`List` in tape file 0 is text, one line for each package, in tape order starting with tape file 2:

```text
pkg=core     size=27124	 name="Amiga Unix essential components"
pkg=sysadm   size=13668	 name="System administration utility"    zcat=y
pkg=Xtras    size=18816	 name="X extras"                         zcat=y opt=y
```

| Word | Meaning |
|---|---|
| `pkg=` | Package name |
| `size=` | Space needed. The script hands `amixpkg` the free space counted in 512-byte disk blocks, so this is most likely in the same unit (inferred, not proven) |
| `name=` | Text shown to the user |
| `zcat=y` | The tape file is packed with `compress`. **Measured:** the ten lines with this word are exactly the ten packed tape files |
| `opt=y` | Meaning not proven. It is on the lines from `Xtras` on, which fits "optional: not part of the standard installation" |

### The cpio header

The "new ASCII" cpio format is a public format. Layout from the libarchive manual page cpio(5), section "New ASCII Format"; checked against the tape files (**measured**).

Every file in the archive has a header of 110 bytes, all ASCII. Each number is 8 hexadecimal digits, highest digit first.

| Offset | Size | Name | Meaning |
|---|---|---|---|
| 0 | 6 | `c_magic` | "070701". ("070702" is the same layout with a checksum in `c_check`) |
| 6 | 8 | `c_ino` | Inode number on the disk the archive was made from |
| 14 | 8 | `c_mode` | File type and permissions, see below |
| 22 | 8 | `c_uid` | Owner |
| 30 | 8 | `c_gid` | Group |
| 38 | 8 | `c_nlink` | Number of links |
| 46 | 8 | `c_mtime` | Time of last change, seconds since 1 January 1970 |
| 54 | 8 | `c_filesize` | Size of the file data in bytes |
| 62 | 8 | `c_devmajor` | Device the file was on, major number |
| 70 | 8 | `c_devminor` | Device the file was on, minor number |
| 78 | 8 | `c_rdevmajor` | For a device file: its major number. Otherwise 0 |
| 86 | 8 | `c_rdevminor` | For a device file: its minor number. Otherwise 0 |
| 94 | 8 | `c_namesize` | Length of the path name, counting the zero byte that ends it |
| 102 | 8 | `c_check` | 0 with mark "070701". With "070702": the sum of all bytes of the file data, low 32 bits |

After the header comes the path name with its zero byte, then zero bytes until the offset from the start of the header is a multiple of 4. Then comes the file data, then zero bytes until the offset is again a multiple of 4. The next header follows at once.

The archive ends with an entry whose name is `TRAILER!!!` and whose size is 0. What follows it is filler.

`c_mode`, from the same manual page:

| Bits (octal) | Meaning |
|---|---|
| 0170000 | Mask for the file type |
| 0140000 | Socket |
| 0120000 | Symbolic link; the file data is the target path |
| 0100000 | Plain file |
| 0060000 | Block device |
| 0040000 | Directory |
| 0020000 | Character device |
| 0010000 | Named pipe |
| 0004000, 0002000, 0001000 | Set user ID, set group ID, sticky bit |
| 0000777 | Read, write and run permission for owner, group and others |

Files that are links to one another have the same `c_ino`, `c_devmajor` and `c_devminor`, and only one of the entries carries the data; the others have `c_filesize` 0.

For comparison, the two other cpio kinds, from the same manual page. Neither is used on this tape.

| Kind | Mark | Header |
|---|---|---|
| Old ASCII ("odc") | "070707" as 6 ASCII digits | 76 bytes of octal ASCII digits: magic 6, dev 6, ino 6, mode 6, uid 6, gid 6, nlink 6, rdev 6, mtime 11, namesize 6, filesize 11. No filler after name or data |
| Binary | The 16-bit number octal 070707 | 26 bytes: magic, dev, ino, mode, uid, gid, nlink, rdev as 16-bit numbers; mtime as two 16-bit halves, high half first; namesize 16-bit; filesize as two 16-bit halves. The byte order of the 16-bit numbers is found from the mark. Name and data are each filled up to an even length |

### Worked example

The first 116 bytes of tape file 0:

```text
070701 00006604 000081a4 00000005 00000005 00000001 29cf90c3 00000731
       00000012 00000046 00000000 00000000 00000005 00000000 List\0 \0\0
```

(Spaces and the line break are added here for reading; the file has none.) Inode `$6604`, mode `$81A4` (a plain file, octal 0644), owner 5, group 5, 1 link, time `$29CF90C3`, size `$731` = 1,841 bytes, device 18/70, name length 5 ("List" and a zero byte). Header and name are 115 bytes, so one zero byte brings the offset to 116. The 1,841 data bytes follow, then 3 zero bytes, then the header of `Version` at offset 1,960.

## How the installer reads the tape

**Measured** from the install script `/etc/profile` and from the texts inside `/bin/amixpkg` on the root floppy.

1. The script asks for the tape and for the hard disk, makes a small s5 file system on the root partition and mounts it on `/mnt`.
2. In `/mnt/tmp` it runs `cpio -icdmuB` with its input from `/dev/rmt/4hn`. This reads tape file 0 and leaves `List` and `Version`. The tape is not rewound. If the read fails, the script prints "Read from tape failed." and asks for the tape again.
3. `amixpkg -i -m -d -r /mnt -y standard -s <blocks>` shows the package choice ("Standard Amiga UNIX installation", "Everything on the tape", "Custom selection") from `List` and writes the choice to the file `options`.
4. The script makes the real file systems (s5 or ufs, as the user chose), opens `/dev/rmt/4h` once to rewind the tape, and runs `mtret` to wind the tape to its end and back.
5. `amixpkg -b -v -r /mnt <options>` reads the tape from the start. It reads tape file 0 again with `cpio -imdcuB < /dev/rmt/4hn`, then the content lists with `dd if=/dev/rmt/4hn bs=256k | cpio -imdcu`, then each chosen package with `dd if=/dev/rmt/4hn bs=256k | cpio -imdcu`, or with `zcat` between `dd` and `cpio` for a packed one. It prints "Installing" and the package name for each, and "Done reading tape." at the end.
6. The script rewinds the tape, patches the kernel on the hard disk with the root and swap partition, writes the boot partition and halts.

Each read ends at a file mark, and because the device name has `n` in it the tape stays just after that mark, at the start of the next tape file.

How `amixpkg` gets past a package that was not chosen (a tape "skip file" command, or reading it and throwing the data away): Not known. The program holds the text "can't seek tape". Watching the SCSI commands during a "Standard" installation would settle it.

Partition marks the script writes into the Rigid Disk Block, for a reader of an installed disk (**measured** from the script): file system type `$554E4900` ("UNI", 0) for the boot partition, `$554E4901` for the root partition, `$72657376` ("resv") for swap.

## How the tape copies on the net are packed

The Amiga Unix wiki offers two ZIP files of the version 2.1 tape. **Measured** on both:

| ZIP file | Size | Content |
|---|---|---|
| "installation tape" (`amix_21_tape.zip`) | 106,572,009 bytes | 29 files named `00` to `28`, one for each tape file, and a text file `index.tape` |
| "installation tape with seglist" (`amix_21_tape_seglist.zip`) | 106,582,714 bytes | The same 29 files `00` to `28`, a text file `seglist`, and Mac OS side files under `__MACOSX/` that are not part of the tape |

- Each numbered file is the plain content of one tape file, byte for byte, with nothing added. A file mark is not stored; it is understood at the end of each file.
- `index.tape` lists the 29 file names in tape order, one on a line, lines ending with carriage return and line feed (116 bytes).
- `seglist` lists 29 names in tape order: `amixlist`, `unixcont`, then the 27 package names of the table above. These are the names the tape files had before they were numbered; the files in the ZIP are not called that. The wiki's write script reads names from `seglist`, so with this ZIP the list has to be changed to `00` to `28` first.

!!! info "Not in the Commodore documents"
    One program that uses these copies reads the tape as a folder or an archive with one file for each tape file. If a file named `index.tape` is there, its lines give the order, and it is not itself a tape file. A line that ends with a line feed means a file mark follows that tape file; an empty line means one more file mark. Without `index.tape`, the files are taken in the order the folder or archive gives them. Blocks are 512 bytes.
    Source: [WinUAE, scsitape.cpp line 21](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scsitape.cpp#L21-L21), [lines 52 to 103](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scsitape.cpp#L52-L103) and [lines 205 to 305](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/scsitape.cpp#L205-L305).

To write a real tape, the wiki's method is: on a running Amiga Unix, wind the tape (`mt retension`), then copy each file in order with `dd if=<file> of=/dev/rmt/4hn bs=32k`, then `mt rewind`. Each `dd` ends with the device being closed, which writes the file mark. For versions before 2.1 the device is `/dev/rmt/4n`. (Amiga Unix wiki, "Creating a real installation tape".)

To read the copy without a tape drive at all, a program needs only the rules of this page: take the files in the order of `index.tape`, unpack those that start `1F 9D` with a `compress` reader, and read each result as a "070701" cpio archive.

## The patch floppy

**Measured**, briefly: the 2.1 patch disk image is also 901,120 bytes. It has no boot block and no file system. It starts with a shell script (`#!/sbin/sh`, with the comment "THIS FILE 1024 CHARACTERS MAX"), filled with zero bytes up to offset 1,024. At offset 1,024 a "070701" cpio archive starts; its first entry is the directory `var/patch`.

## Not found

- The meaning of info block offsets 4 and 20 on the boot floppy.
- What the data after the packed kernel on the boot floppy (`$A5AA2` to `$DBFFF`) is for.
- How `amixpkg` skips a tape file.
- The unit of `size=` and the exact meaning of `opt=y` in `List`.
- The meaning of the letter `a` in the tape device names.
- For versions other than 2.1, only the boot floppy and the device numbers of the root floppy are described here. The wiki's download list page gave an error on the day it was opened, so only the files linked from its install and tape pages were looked at.
- The ufs file system: it is not on any of the three media. It is only made on the hard disk during installation, so it is not described here.

## Sources

- Commodore, *Installing Amiga Unix* (System V Release 4, 1990), scan with text at the [Internet Archive](https://archive.org/details/commodore-amiga-unix-system-v-release-4-installing-amiga-unix). Backs: the order of the media, the labels of the floppies, the boot messages, SCSI 6 for the hard disk, the four-part tape of the first release, the `cpio` and `uncompress` commands for the optional parts.
- Amiga Unix wiki: [Installation](https://www.amigaunix.com/doku.php/installation) and [Creating a real installation tape / Using a tape drive](https://www.amigaunix.com/doku.php/tape-creation). Back: the A3070 drive, SCSI ID 4 and 6, the tape device names for 2.1 and earlier, the write method, and the links to the media files that were measured.
- The media files themselves, measured: the 2.1 boot floppy, root floppy, patch floppy and the two tape ZIP files linked from those two wiki pages; and the boot and root floppies of 1.1, 2.01 and 2.03 and the tapes of 2.01 and 2.03. Back: every statement marked "Measured".
- libarchive, [cpio(5) manual page](https://github.com/libarchive/libarchive/blob/master/libarchive/cpio.5). Backs: the three cpio header layouts and the mode bits.
- Linux kernel 6.1, [include/linux/sysv_fs.h](https://github.com/torvalds/linux/blob/v6.1/include/linux/sysv_fs.h) (superblock lines 66 to 96, inode lines 192 to 203, directory entry lines 205 to 210) and [fs/sysv/super.c](https://github.com/torvalds/linux/blob/v6.1/fs/sysv/super.c) (mark `$FD187E20` and block size lines 207 to 250, inode list start and sizes lines 309 to 327). Back: the s5 superblock, inode and directory layouts.
- ncompress, [compress.c](https://github.com/vapier/ncompress/blob/main/compress.c), lines 101 to 107. Backs: the `compress` mark bytes and flag byte.
- WinUAE, `scsitape.cpp`, linked in the two boxes above. Backs: the tape drive answers and the `index.tape` rules.
