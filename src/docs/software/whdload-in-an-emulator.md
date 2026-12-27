# WHDLoad in an emulator

This page lists the ways an emulated Amiga can be made to run a [WHDLoad](whdload.md) install, what each way needs, and how the machine and the settings for one title are usually chosen. It is written for any emulator. Where it tells how one program does it, the program is named and the place in its source is linked.

WHDLoad is a normal AmigaOS program. The emulator does not run the Slave itself and does not need to understand it: it only has to give the emulated machine a volume with the right files on it and start WHDLoad there. Both ways below do that; they differ in who puts the files in place.

## Way A: a hard disk with Workbench, started by hand

The emulated machine has a hard disk with AmigaOS installed, as a real Amiga would. The user installs WHDLoad and each title there and starts a title by its icon.

What must be on the disk:

| What | Where | Who supplies it | Source |
|---|---|---|---|
| A Kickstart ROM for the emulated machine, version 2.0 (37) or later | In the emulator | The user must own it | whdload.de, [Requirements](https://whdload.de/docs/en/need.html) |
| AmigaOS (Workbench) on the hard disk | `SYS:` | The user must own it | Needed to start a program by its icon; not a WHDLoad rule |
| The program `WHDLoad` | `C:`, or the title's own drawer | Free download: `WHDLoad_usr.lha` from whdload.de | whdload.de, [Installation](https://whdload.de/docs/en/install.html) |
| The tools `DIC`, `RawDIC`, `Patcher` | `C:` | In the same package. Needed while a title is installed from its original disks, not while it runs | Same page |
| The install of the title: Slave, installer script, icons, read-me | Any drawer | Free download from whdload.de | whdload.de, [Download Installs](https://whdload.de/download.html) |
| The title's data: disk images `Disk.1` ... or files | The title's drawer | The user's own original disks, read by the installer script | Same page; [DIC](https://whdload.de/docs/en/dic.html) |
| Kickstart images for titles that want one, for example `kick34005.A500` | `DEVS:Kickstarts/` | The user must own them | whdload.de, Requirements |
| The matching relocation files, for example `kick34005.A500.RTB` | `DEVS:Kickstarts/` | Free download: `util/boot/skick346.lha` on Aminet | Same page |
| The XPK libraries | `LIBS:` | Free download from Aminet. Only for data files packed with XPK | Same page |
| The NTSC or PAL monitor driver | `DEVS:Monitors/` | Part of AmigaOS. Only when a title is run with the option `NTSC` on a PAL machine, or `PAL` on an NTSC machine | whdload.de, [Usage and Options](https://whdload.de/docs/en/opt.html) |
| `S:WHDLoad.prefs` | `S:` | Optional text file with options for all titles | Same page |

The exact Kickstart image names are in the table on the [WHDLoad page](whdload.md#kickstart-images).

Starting: the user double-clicks the title's icon. The icon's default tool is `WHDLoad`, and its tooltypes carry the options (`SLAVE=`, `PRELOAD`, and so on). From the Shell the same is `WHDLoad <name>.slave Preload ...`, typed inside the title's drawer. (whdload.de, [Programming WHDLoad](https://whdload.de/docs/en/howto.html); Usage and Options.)

In this way the emulator has to offer, beside the machine itself, a hard disk the emulated Amiga can write to: a hard disk image file, or a host folder shown to the Amiga as a volume. The installer scripts read the user's floppies, so the emulator must also be able to give the Amiga those disks, as images.

Per-title settings are made by the user in the icon's tooltypes, as on a real Amiga. The emulated machine stays the same for all titles unless the user changes it.

## Way B: a small boot volume built for one title

The emulator, or a helper program beside it, builds a fresh volume that holds one title and just enough else to start it, and boots the emulated machine straight from that volume. There is no Workbench on it. The first and only thing the machine does after booting is run WHDLoad with the title's Slave.

This way starts from a ready-made archive that already holds the Slave together with the title's data (see [How installs are passed on](whdload.md#how-installs-are-passed-on)). The install archives on whdload.de hold no data and cannot be used like this as they are.

What must be on the volume, in general terms:

| What | Path on the volume | Why |
|---|---|---|
| The title's drawer from the archive | As in the archive | Slave and data |
| `WHDLoad` | `C/WHDLoad` | The program itself |
| A start-up script | `S/Startup-Sequence` | AmigaDOS runs it after booting. It changes into the title's drawer and runs `WHDLoad` with the options |
| Kickstart images and relocation files | `Devs/Kickstarts/` | For titles whose Slave wants a Kickstart image |
| XPK libraries | `Libs/` | For titles with XPK-packed data |
| `S/WHDLoad.prefs` | | Optional, options for the run |

Kickstart 2.0 and later can run such a script with nothing else on the volume, because the Shell and its basic commands are in the ROM. This follows from WHDLoad's own needs (Kickstart 2.0, no library it cannot do without) and from the fact that the program below ships no Shell commands on its volume.

### How FS-UAE does it

FS-UAE has this way built in. Everything in this section is in one box because no Commodore document covers it; each point links to the code.

!!! info "Not in the Commodore documents"
    **The volume.** A new folder on the host is filled and given to the Amiga as hard drive `DH0:` with the volume name `WHDLoad`, readable and writable, through the emulator's own helper that shows a host folder as an AmigaDOS volume. Beside each file a small side file records protection bits, date and the Amiga file comment.
    Source: [runpreparation.py lines 53 to 61](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L53-L61), [lines 421 to 442](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L421-L442) and [lines 853 to 862](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L853-L862).

    **Is the archive a WHDLoad title?** Yes when it is an LHA archive with at least one file whose name ends in `.slave` (any drawer, any letter case) and with no `S/Startup-Sequence` at its top level. An archive with that script is taken to be a whole bootable disk and is not handled this way.
    Source: [runpreparation.py lines 538 to 551](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L538-L551).

    **Files added to the volume.**

    | File on the volume | Taken from |
    |---|---|
    | Every file of the archive | The archive, paths kept |
    | `C/WHDLoad` | The WHDLoad user package of the version chosen; 19.2 unless set otherwise |
    | `Devs/Kickstarts/kick33180.A500.RTB`, `kick34005.A500.RTB`, `kick40068.A1200.RTB`, `kick40068.A4000.RTB` | `skick346.lha` from Aminet |
    | `Libs/xpkmaster.library` and 16 libraries under `Libs/compressors/` | `xpk_User.lha` from Aminet |
    | `C/OSEmu.400` | `jst.lha` from Aminet. Used by some older Slaves as a stand-in for parts of AmigaOS |
    | `Devs/Kickstarts/kick33180.A500`, `kick34005.A500`, `kick40068.A1200`, `kick40068.A4000` | The user's own ROM files, found by their checksum. Each is copied only when the user has it. A coded Amiga Forever ROM is decoded first |
    | `C/uae-configuration` | A small Amiga program that passes a setting to the emulator |
    | `S/WHDLoad.prefs` | Written new: remarks only, plus `ButtonWait`, `SplashDelay` or `ConfigDelay` when set |
    | `S/Startup-Sequence` | Written new, see below |

    Source: [runpreparation.py lines 76 to 96](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L76-L96) and [lines 421 to 442](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L421-L442); [whdloadsupport.py lines 178 to 229](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsgameutil/whdloadsupport.py#L178-L229); [Resources/WHDLoad/README.md](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Resources/WHDLoad/README.md).

    **The start-up script** has three lines: change into the Slave's drawer (`cd "SYS:<drawer>"`), run `WHDLoad` with the options, and after WHDLoad comes back tell the emulator to quit. So pressing the WHDLoad quit key ends the emulator.
    Source: [runpreparation.py lines 894 to 905](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L894-L905).

    **Which Slave and which options.** All icons (`.info` files) in the archive are read. If exactly one has a tooltype `SLAVE=` that names a Slave in the archive, that Slave is used, WHDLoad is started from the icon's drawer, and the icon's other tooltypes become the options. Tooltypes are cleaned first: text after `;` is cut off, a tooltype in round brackets (switched off) is dropped, and reading stops at the first tooltype that starts with `***` (the picture data of some icon styles follows there). A tooltype `KEY=value with spaces` becomes `KEY="value with spaces"`. If no icon or more than one icon names a Slave, the Slave nearest the top of the archive is taken, first by name among equals, with the single option `PRELOAD`. A user-given option line takes the place of all this, and `PRELOAD` is added to it when missing.
    Source: [runpreparation.py lines 554 to 583](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L554-L583), [lines 594 to 611](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L594-L611) and [lines 664 to 689](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L664-L689).

    **The machine.** One machine for every title: an A1200 with Kickstart 3.1 (40.068, A1200), 68020 with 24-bit addressing, no floating point unit, AGA chip set, 2 MB chip memory, no slow memory, 8 MB fast memory on Zorro II, no Zorro III memory, exact processor and chip timing, no speed-up by translating code. The Kickstart 3.1 A1200 ROM must be owned by the user; without it the run is refused. The source remarks that with a faster, less exact machine (and 32 MB of Zorro III memory) some titles quit during their intro.
    Source: [runpreparation.py lines 908 to 931](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L908-L931); [uae/config/settings.py lines 314 to 321](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/uae/config/settings.py#L314-L321).

    **Settings taken from the archive name.** The archive name without `.lha` is split at `_`. The first part is the title; the others are marks. `AGA` or `CD32` sets the AGA chip set, `NTSC` sets NTSC video, `MT32` connects a Roland MT-32 sound module to the serial port. Every such title is noted as needing Kickstart 2.0 or later and 8,192 KB of fast memory.
    Source: [fsgameutil/whdload.py lines 109 to 133](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsgameutil/whdload.py#L109-L133).

### How WinUAE does it

!!! info "Not in the Commodore documents"
    In the WinUAE source at the commit read, no code builds a boot volume for a WHDLoad title. A search of the whole source for the word "WHDLoad" finds it in one remark in `filesys.cpp` and in the change log, nowhere else. With that program a title is run by way A, or by a boot volume the user or another tool has made. The one remark is about not raising an interrupt of the emulator's own while WHDLoad has the machine.
    Source: [WinUAE, filesys.cpp lines 1984 to 1991](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/filesys.cpp#L1984-L1991).

### A boot volume without a host-folder helper

Showing a host folder as an AmigaDOS volume needs code of the emulator's own inside the emulated machine. An emulator without that has to write the same files into a hard disk image with an AmigaDOS file system and a boot block or partition table that Kickstart will boot from. Neither program read for this page builds the volume that way, so there is no source for the details; the file list is the same.

## Which files the user must own

| File | Free to pass on? | Source |
|---|---|---|
| The Kickstart ROM of the emulated machine | No. Owned by the user | Not a WHDLoad matter |
| Kickstart images in `DEVS:Kickstarts/` (`kick34005.A500` and the others) | No. Taken from the user's own machine or from a bought Amiga Forever set | whdload.de, Requirements |
| The title itself (disk images or files) | No. The installs are written for the user's original | whdload.de, front page and Download Installs |
| AmigaOS / Workbench (way A only) | No | |
| WHDLoad | Free download from its site. Commercial use needs the author's written permission | whdload.de, [Copyright](https://whdload.de/docs/en/copy.html) |
| Installs (Slaves) from whdload.de | Free download | Download Installs |
| The `.RTB` relocation files | Free download from Aminet | Requirements |

## A machine that fits most titles

What whdload.de itself says about the machine:

- Least: 68000, Kickstart 2.0, 1 MiB. A 68010 or better is advised so that the quit key always works. (Requirements.)
- A Slave can demand a 68020 (flag Req68020) or AGA (flag ReqAGA); WHDLoad refuses to start it on less. (Autodoc, `ws_Flags`.)
- BaseMem can be up to 2 MiB of chip memory, and ExpMem comes on top, as fast memory when there is some. (Autodoc; [Features](https://whdload.de/docs/en/feat.html).)
- A machine with AGA is switched to OCS behaviour before the title starts, so an AGA machine also runs titles written for the older chip sets. (Autodoc, "CONVENTIONS for ws_GameLoader".)
- Kickstart 3.1 is "optional" but fixes problems of earlier versions and is faster with many files. (Requirements.)
- For a title that runs too fast or shows faults on a fast processor, the site's first advice is the option `NoCache`; then `NoVBRMove`, `NoAutoVec`, `PAL` or `NTSC`, `NoMMU`. ([FAQ](https://whdload.de/docs/en/faq.html); front page.)

Put together, these point to one machine that can start any Slave: a 68020 (so Req68020 is met and the vector base register is there), AGA (so ReqAGA is met), 2 MiB of chip memory, several MiB of fast memory for ExpMem and for preloading, Kickstart 3.1. That is an expanded A1200, and it is the machine FS-UAE uses for every title (box above). The WHDLoad site does not name a "best" machine itself; this is drawn from its rules.

Three more points for the emulator's settings:

- **Processor speed.** A title written for a 7 MHz 68000 may misbehave on a much faster processor. The Slaves are written to cope, and WHDLoad runs the title without caches by default, but the FS-UAE source notes titles that only work with exact timing. (whdload.de, [CPU Cache Handling](https://whdload.de/docs/en/cache.html); FS-UAE source, link in the box above.)
- **Memory management unit.** With an emulated 68040 or 68060, WHDLoad uses the MMU without asking. The emulator must then emulate the MMU, or the option `NoMMU` must be set. With a 68020 the question does not come up. (whdload.de, [WHDLoad and the MMU](https://whdload.de/docs/en/mmu.html).)
- **Memory size.** Preload only helps when there is room for all data files beside BaseMem, ExpMem and the saved chip memory. When there is room, WHDLoad never has to switch back to AmigaOS while the title runs, which avoids the register loss described on the WHDLoad page. (whdload.de, Usage and Options, `Preload`; [Bugs](https://whdload.de/docs/en/bugs.html).)

## How settings for one title are chosen

From most to least certain:

| Where the setting comes from | What it gives | Source |
|---|---|---|
| The Slave's header | 68020 needed, AGA needed, chip memory size, extra memory size, the Kickstart image wanted, the quit key, the list of other memory sizes | [WHDLoad page, header structure](whdload.md#header-structure) |
| The title's icon | The Slave name and the options the maker of the install or of the archive meant: `PRELOAD`, `NTSC` or `PAL`, `Custom1=` and so on | whdload.de, Programming WHDLoad; FS-UAE reads it this way (box above) |
| The install's read-me | The version of the title, memory, quit key, what the `Custom` options mean, which Kickstart image | whdload.de, Requirements and the page of each install |
| The archive name | Marks such as `AGA`, `CD32`, `NTSC` | FS-UAE (box above) |
| The user | Options on the command line or in the icon win over `S:WHDLoad.prefs` | whdload.de, Usage and Options |

A tool can read the first of these without running anything: the Slave header is at a fixed place in the file (see the [worked example](whdload.md#worked-example)). The tool WHDInfo on the Amiga prints the same fields. (whdload.de, [WHDInfo](https://whdload.de/docs/en/whdinfo.html).)

The video standard is the one setting the header does not carry. A title that needs PAL or NTSC is started with the option `PAL` or `NTSC`, or the Slave ends with the reason "needs PAL" or "needs NTSC" (codes 14 and 13). In an emulator the plain way is to start the emulated machine in the standard the title wants, so that no monitor driver is needed on the volume. (Usage and Options, `PAL` and `NTSC`; reason codes on the [WHDLoad page](whdload.md#the-function-table).)

## Not found

- A list on whdload.de of all titles with the machine each needs. Each install carries its own facts.
- How other emulators and front ends build their boot volumes. Only the two programs named were read.
- The details of building the boot volume as a hard disk image.

## Sources

- whdload.de, the pages linked above: Requirements, Installation, Usage and Options, Programming WHDLoad, Autodoc, Features, FAQ, Bugs, CPU Cache Handling, WHDLoad and the MMU, DIC, WHDInfo, Download Installs, Copyright, and the front page. They back way A, the ownership table, the machine rules and the option rules.
- FS-UAE source at commit 686a84f4, files `od-fs/Python/fsuae/whdload/runpreparation.py`, `od-fs/Python/fsgameutil/whdload.py`, `od-fs/Python/fsgameutil/whdloadsupport.py`, `od-fs/Python/uae/config/settings.py` and `od-fs/Resources/WHDLoad/README.md`, linked line by line in the boxes. They back the section "How FS-UAE does it" and the machine it uses.
- WinUAE source at commit d90954e2, `filesys.cpp`, linked in its box, and a search of that source for the word "WHDLoad".
