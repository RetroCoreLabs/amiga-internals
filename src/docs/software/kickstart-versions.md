# Kickstart versions

Kickstart is the part of the Amiga's operating system that sits in ROM. It sets up the hardware after a reset and then starts the rest of the system from a disk (see [Boot sequence](boot-sequence.md)).

This page lists the Kickstart versions: the name on the box (such as "1.3"), the version and revision numbers inside the ROM (such as 34.5), the ROM size, and the machines each one was made for.

## How a Kickstart is numbered

Each Kickstart has two numbers:

- a **release name**, such as 1.2, 1.3, 2.04, 3.1;
- a **version and revision** written as two numbers with a dot, such as 34.5. The first is the version (often written "V34"); programs test it to see what the system can do. The second is the revision, which counts builds.

| Release | Version |
|---|---|
| 1.0 | V1 in the ROM itself; V30 in Wikipedia |
| 1.1 | V31, both NTSC and PAL |
| 1.2 | V33 |
| 1.3 | V34 |
| 2.0 | V36 |
| 2.04, 2.05 | V37 |
| 3.0 | V39 |
| 3.1 | V40 |

Sources: Wikipedia, [Kickstart (Amiga)](https://en.wikipedia.org/wiki/Kickstart_(Amiga)), "Version summary" table, which gives the Amiga ROM Kernel Reference Manual: Includes and Autodocs as its source for V30 to V34; Amiga Hardware Reference Manual, appendix, [coldreboot.asm](https://amigadev.grimore.org/Hardware_Manual_guide/node02e3.html) (tests for V36 before it calls the reboot routine added in release 2.0). 1.0 and 1.1: read in the ROM images, see [What the ROM images say](#what-the-rom-images-say).

### What the ROM images say

Every module in a Kickstart carries its own version and a text with its date. These were read from the ROM images themselves.

| Release | Word at offset 12 | Word at offset 16 | Version | exec.library | trackdisk.device | Workbench |
|---|---|---|---|---|---|---|
| 1.0 (NTSC) | `$FFFF` | 1, then 2 | 1.2 | 1.2 (28 Aug 1985) | 1.48 (5 Sep 1985) | 1.239 (10 Sep 1985) |
| 1.1 (PAL) | `$FFFF` | 31, then 34 | 31.34 | 31.34 (23 Nov 1985) | 31.58 (23 Nov 1985) | 31.334 (23 Nov 1985) |
| 1.2 | 33, then 180 | | 33.180 | 33.192 (8 Oct 1986) | 33.127 (8 Oct 1986) | 33.771 (8 Oct 1986) |
| 1.3 | 34, then 5 | | 34.5 | 34.2 (28 Oct 1987) | 34.1 (18 Aug 1987) | 34.1 (18 Aug 1987) |
| 2.04 (A500 Plus) | 37, then 175 | | 37.175 | not read | not read | not read |
| 3.1 (A500, A600, A2000) | 40, then 63 | | 40.63 | 40.10 (15 Jul 1993) | 40.1 (12 Mar 1993) | 40.5 (24 May 1993) |
| 3.1.4 (A500, A600) | 46, then 143 | | 46.143 | 46.45 (18 Sep 2018) | 45.1 (14 Jul 2018) | not in the ROM, see below |

- The NTSC image of 1.1 has the same two words as the PAL image, 31 and 34.
- The modules of one Kickstart do not all have the same number. The number of the ROM (33.180) is not the number of exec.library in it (33.192).
- A program that reads offset 12 of a 1.0 or 1.1 ROM gets 65,535, more than any real version. Read `lib_Version` of exec.library in place of it.

Source: read from the ROM images: the words at the offsets named, and the name and text of each resident module (the structure that starts with `$4AFC`, `struct Resident` in the include file `exec/resident.h`).

## The ROM image

| Fact | Value | Source |
|---|---|---|
| Where the ROM is seen | It ends at `$FFFFFF`, the top of the 24-bit address range. A 512 KB ROM fills `$F80000` to `$FFFFFF`. A 256 KB ROM fills `$FC0000` to `$FFFFFF`. | HRM `coldreboot.asm` (ROM end `$01000000`) |
| At reset | A copy of the ROM is also seen from address 0, until the OVL bit of an 8520 chip switches it off. | HRM, [Reset and Early Startup](https://amigadev.grimore.org/Hardware_Manual_guide/node0171.html) |
| First word | An ID code. | the same |
| Second word | `$4EF9`, a jump instruction. | the same |
| Third and fourth word | The address jumped to. The processor also takes it as its start address after reset, because the ROM copy sits at address 0 then. | the same |
| ROM size | A 32-bit number 20 bytes before the end of the ROM (at end − `$14`). | HRM `coldreboot.asm` |

See [Reset and overlay](../components/reset-and-overlay.md), the [Memory map](../components/memory-map.md) and [Kickstart ROM file](../file-formats/kickstart-rom.md).

!!! info "Not in the Commodore documents"
    - The ID code (first word) is `$1111` in a 256 KB ROM and `$1114` in a 512 KB ROM.
    - A 256 KB ROM is seen twice in the 512 KB area: at `$F80000` and again at `$FC0000`.
    - The version number is the 16-bit word at offset 12 of the ROM. In the 1.0 and 1.1 ROMs that word is `$FFFF` and the version is the word at offset 16.
    - Checksum: add up all 32-bit words of the ROM (high byte first). Each time the sum goes past `$FFFFFFFF`, add 1. A good ROM gives `$FFFFFFFF`.
    - A ROM file on a computer may start with an extra header. A file that starts with the letters `KICK` is a copy of an Amiga 1000 Kickstart disk: the ROM image starts 512 bytes in.
    - For the Amiga 3000, 4000, 4000T and 1200 the ROM is two 256 KB chips: one with the even bytes and one with the odd bytes.

    Source: [WinUAE, rommgr.cpp lines 1344 to 1372](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L1344-L1372) (checksum, size and ID test), [memory.cpp line 3316](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3316) (ROM mapped over all of `$F80000` to `$FFFFFF`), [memory.cpp lines 2216 to 2220](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L2216-L2220) (version word), [rommgr.cpp lines 157 to 203](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L157-L203) (even and odd chips), [memory.cpp lines 1741 to 1744](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1741-L1744) (`KICK` file). FS-UAE: [rommgr.cpp lines 1344 to 1372](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/rommgr.cpp#L1344-L1372), [memory.cpp lines 2213 to 2217](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L2213-L2217).

## Commodore's Kickstarts

Size is the size of the ROM image. "Part number" is Commodore's number for the ROM chip where the source gives one. A pair of numbers means two chips (even bytes / odd bytes).

| Release | Version.revision | Size | Made for | Part number | Notes |
|---|---|---|---|---|---|
| 1.0 | 1.2 | 256 KB | Amiga 1000 (NTSC) | on disk | Loaded from the Kickstart floppy. |
| 1.1 | 31.34 | 256 KB | Amiga 1000 (NTSC) | on disk | |
| 1.1 | 31.34 | 256 KB | Amiga 1000 (PAL) | on disk | Wikipedia gives V32 for the PAL build; the ROM image says 31.34. |
| 1.2 | 33.166 | 256 KB | Amiga 1000 | on disk | |
| 1.2 | 33.180 | 256 KB | Amiga 500, 1000, 2000 | 315093-01 | |
| 1.3 | 34.5 | 256 KB | Amiga 500, 1000, 2000 | 315093-02 | First that can start from a hard disk card (autoboot). |
| 1.3 | 34.5 | 256 KB | Amiga 3000 | | Build for early Amiga 3000 machines, which load Kickstart from the hard disk. |
| 1.4 | 36.16 | 512 KB | Amiga 3000 | 390629-02 / 390630-02 | Start ROM of early Amiga 3000 machines: it loads the real Kickstart (1.3 or 2.0) from the hard disk. |
| 2.04 | 37.175 | 512 KB | Amiga 500 Plus | 390979-01 | |
| 2.04 | 37.175 | 512 KB | Amiga 3000 | 390629-03 / 390630-03 | |
| 2.05 | 37.299 | 512 KB | Amiga 600 | 391388-01 | |
| 2.05 | 37.300 | 512 KB | Amiga 600HD, 600 | 391304-01 | |
| 2.05 | 37.350 | 512 KB | Amiga 600HD, 600 | 391304-02 | |
| 3.0 | 39.106 | 512 KB | Amiga 1200 | 391523-01 / 391524-01 | |
| 3.0 | 39.106 | 512 KB | Amiga 4000 | 391513-02 / 391514-02 | |
| 3.1 | 40.63 | 512 KB | Amiga 500, 600, 2000 | | |
| 3.1 | 40.68 | 512 KB | Amiga 1200 | 391773-01 / 391774-01 | |
| 3.1 | 40.68 | 512 KB | Amiga 3000 | | |
| 3.1 | 40.68 | 512 KB | Amiga 4000 | | |
| 3.1 | 40.70 | 512 KB | Amiga 4000 | | |
| 3.1 | 40.70 | 512 KB | Amiga 4000T | 391657-01 / 391658-01 | |
| 3.1 | 40.60 | 512 KB + 512 KB | CD32 | 391640-03 (both parts in one 1 MB chip) | Kickstart plus the CD32 "extended ROM". |

Other Commodore ROMs that go with a Kickstart:

| ROM | Version | Size | For | Part number |
|---|---|---|---|---|
| CDTV extended ROM | 1.0 | 256 KB | CDTV | |
| CDTV extended ROM | 2.7 | 256 KB | CDTV | |
| CDTV / A570 extended ROM | 2.30 | 256 KB | CDTV, A570 CD drive | 391298-01 |
| CDTV-CR extended ROM | 3.32, 3.44 | 256 KB | CDTV-CR (not sold) | |
| Amiga 1000 start ROM | | 8 KB (also as two 4 KB chips) | Amiga 1000 | 252179-01 / 252180-01 |

Early and unfinished builds: 23.93 for the "Velvet" developer machine (128 KB); 43.1 for the "Walker" (1996, not sold).

!!! info "Not in the Commodore documents"
    The table above (version and revision numbers, sizes, machines and part numbers) is the list of known ROMs kept by WinUAE and FS-UAE. Both hold the same list.

    The CD32 extended ROM is seen at `$E00000`. The CDTV extended ROM is seen at `$F00000`.

    Source: [WinUAE, rommgr.cpp lines 134 to 366](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L134-L366) and [memory.cpp lines 1885 to 1894](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1885-L1894); [FS-UAE, rommgr.cpp lines 134 to 366](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/rommgr.cpp#L134-L366) and [memory.cpp lines 1882 to 1891](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L1882-L1891).

### Kickstart 1.4: the sources do not agree on the version

| Source | Version of "1.4" |
|---|---|
| Wikipedia version table | V35 |
| WinUAE ROM list | 36.16 |
| FS-UAE ROM list | 36.16 |

**This site uses** 36.16, the number stored in the ROM image that the two programs identify by its checksum.

## Later Kickstarts, not from Commodore

After Commodore closed, the rights holders went on.

| Release | Version.revision | Size | Made for | From |
|---|---|---|---|---|
| "3.X" | 45.57 | 512 KB | Amiga 4000 | Cloanto |
| 3.1.4 | 46.143 | 512 KB | separate ROMs for Amiga 500 (also 600, 2000), 1200, 3000, 4000, 4000T | Hyperion Entertainment, 2018 |
| 3.2 | 47.96 | 512 KB | the same five kinds; the Amiga 500 ROM also serves the 600, 2000, 1000 and CDTV | Hyperion Entertainment, 2020 |
| 3.2.1 | 47.102 | 512 KB | the same | |
| 3.2.2 | 47.111 | 512 KB | the same | |
| 3.2.3 | 47.115 | 512 KB | the same | |

Sources: the WinUAE and FS-UAE ROM list linked in the box above (lines 204 to 310); Wikipedia version table (3.1.4 = V46, 2018; 3.2 = V47, 2020).

## What each release added

| Release | Added (as far as start-up and hardware go) |
|---|---|
| 1.1 and 1.2 | Autoconfig of expansion cards is in the ROM, but no start from a hard disk. |
| 1.3 | Start from a hard disk card with a boot ROM. |
| 2.0 and later | The "early boot menu". 512 KB ROM. |
| 2.05 and later | Start from the built-in hard disk port and from the card slot of the Amiga 600 and 1200. |
| 3.1 | Finds the size of the memory by itself on more machines. |

Sources: Wikipedia version table (columns "Autoconfig present in ROM", "Early boot menu", "Boot from PCMCIA and ATA", "Autodetect memory"); Amiga ROM Kernel Reference Manual: Libraries, chapter 32, [ROM Based and Autoboot Drivers](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node041B.html) (autoboot from release 1.3).

## The Amiga 1000

The Amiga 1000 has no Kickstart ROM. It has a small start ROM and 256 KB of special memory. At power-on the start ROM asks for the Kickstart floppy, copies Kickstart into that memory, and write-protects it. From then on the machine acts as if it had a ROM.

Source: Wikipedia, Kickstart (Amiga) (the 256 KB "writable control store").

!!! info "Not in the Commodore documents"
    While the start ROM is running, the Kickstart memory at `$FC0000` to `$FFFFFF` can be written. The first write to an address in the ROM area below `$FC0000` ends this: the start ROM is hidden and the Kickstart memory can no longer be written. A reset brings the start ROM back.

    Source: [WinUAE, memory.cpp lines 1060 to 1084](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1060-L1084) and [lines 1190 to 1198](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L1190-L1198); FS-UAE: [memory.cpp lines 1057 to 1081](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L1057-L1081) and [lines 1187 to 1195](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/memory.cpp#L1187-L1195).

## Which Kickstart starts which Workbench on an Amiga 500

Tested in an emulator of a PAL Amiga 500: 68000, 512 KB of chip memory, 512 KB of slow memory for 1.0 to 1.3 and 1.5 MB for the later ones, and one floppy drive unless the table says otherwise. The time is emulated time from power-on until the last change on the screen, or until the desktop was first seen in pictures taken every 5 seconds.

| Kickstart | Workbench disk | Result | Seconds |
|---|---|---|---|
| 1.0 (NTSC, made for the A1000) | 1.0 | desktop | 28 |
| 1.1 (PAL, made for the A1000) | 1.1 (31.334, German) | desktop | 23 |
| 1.2 (33.180) | 1.2 (33.56) | desktop | 51 to 55 |
| 1.3 (34.5) | 1.3 (34.20) | desktop | 65 |
| 2.04 (37.175) | 2.04 (37.67) | asks a question at 45, then the desktop | 9 after the answer |
| 3.1 (40.63) | 3.1 (40.42) | desktop | 47 |
| 3.1.4 (46.143) | 3.1.4, one drive | asks for icon.library | 24 |
| 3.1.4 (46.143) | 3.1.4, with the Install3.1.4 disk in the second drive | desktop | 70 |

**What a real Amiga 500 does with Kickstart 1.0 or 1.1** is not known here: no report of someone who tried was found. Both are software of the Amiga 1000. In the emulator they start and show the desktop. Putting either of the two in the ROM socket of a real A500 would settle it.

What differs for the older ones:

- **1.0 and 1.1 do not count the slow memory at `$C00000` as free memory.** With 512 KB + 512 KB the title bar shows 429,984 (1.0) and 426,712 (1.1) bytes free; 1.2 shows 917,608.
- **1.0 and 1.1 show only the Workbench disk on the desktop;** from 1.2 on the RAM disk stands beside it.

### Questions and requesters that are not faults

- **Workbench 2.04 asks "Do you wish to continue ? (1 = Yes / 0 = No)"** under the title "KeyMap Selection" the first time the disk is started. The script `S/Startup-Sequence` on the disk calls `PickMap` as long as the variable `sys/keyboard` is not set. 0 and Return goes on to the desktop.
- **Kickstart 3.1.4 asks "Please insert a volume containing LIBS/icon.library in any drive."** when only the Workbench3.1.4 disk is there. See the next heading.

### icon.library and workbench.library in 3.1.4

Kickstart 3.1.4 lists both libraries among its modules (45.22 and 45.194), and a program that searches the ROM for their names finds them. They are not there. What the ROM holds is a small stand-in: the two together fill the 878 bytes from `$FF34AC` to `$FF381A`. Among those bytes are the names `LIBS:` and `:LIBS/` and the text of the requester, "Please insert a volume containing LIBS/%s in any drive.", so the requester comes from the ROM and not from the disk.

The real files are 34,692 bytes (icon.library) and 169,436 bytes (workbench.library). They are on the Install3.1.4 disk and not on the Workbench3.1.4 disk. So a machine with one floppy drive and no hard disk must change disks to reach the desktop, and one with two drives needs both disks in.

Source: those bytes of the A500/A600 ROM; the file lists of the two disks; the file `Documentation/FAQ.readme` that comes with AmigaOS 3.1.4, "Why are workbench.library and icon.library no longer in ROM?" (they became too large to fit).

## A free replacement

The AROS project makes a ROM that can take the place of Kickstart. See [AROS ROM](aros-rom.md).

## Not known

- Why Wikipedia gives V30 for release 1.0 and V32 for the PAL build of 1.1. The ROM images read for this page say 1.2 and 31.34.
- What a real Amiga 500 does with Kickstart 1.0 or 1.1 in its ROM socket.
- Part numbers of the 3.1 ROM chips for the Amiga 500/600/2000, 3000 and 4000. Commodore's service manuals or photos of the chips would settle it.

## Sources

- Amiga Hardware Reference Manual, 3rd edition: chapter 7 "Reset and Early Startup Operation", and `coldreboot.asm`.
- Amiga ROM Kernel Reference Manual: Libraries, 3rd edition, chapter 32.
- Wikipedia, "Kickstart (Amiga)".
- WinUAE and FS-UAE source code, files `rommgr.cpp` and `memory.cpp`, linked in the boxes above.
