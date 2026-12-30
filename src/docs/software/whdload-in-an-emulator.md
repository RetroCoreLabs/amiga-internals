# WHDLoad in an emulator

This page lists the ways an emulated Amiga can be made to run a [WHDLoad](whdload.md) install, what each way needs, and how the machine and the settings for one title are usually chosen. It is written for any emulator.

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

Kickstart 2.0 and later can run such a script with nothing else on the volume, because the Shell and its basic commands are in the ROM. This follows from WHDLoad's own needs (Kickstart 2.0, no library it cannot do without).

### The files in full

!!! info "Not in the Commodore documents"
    | File on the volume | Taken from |
    |---|---|
    | Every file of the title's archive | The archive, paths kept |
    | `C/WHDLoad` | The WHDLoad user package |
    | `Devs/Kickstarts/kick33180.A500.RTB`, `kick34005.A500.RTB`, `kick40068.A1200.RTB`, `kick40068.A4000.RTB` | `skick346.lha` from Aminet |
    | `Libs/xpkmaster.library` and the libraries under `Libs/compressors/` | `xpk_User.lha` from Aminet |
    | `C/OSEmu.400` | `jst.lha` from Aminet. Used by some older Slaves as a stand-in for parts of AmigaOS |
    | `Devs/Kickstarts/kick33180.A500`, `kick34005.A500`, `kick40068.A1200`, `kick40068.A4000` | The user's own ROM files. Only those the user has |
    | `S/WHDLoad.prefs` | Written new. Holds `ButtonWait`, `SplashDelay` or `ConfigDelay` when they are wanted |
    | `S/Startup-Sequence` | Written new |

    The start-up script needs two lines: change into the Slave's drawer (`cd "SYS:<drawer>"`), and run `WHDLoad` with the options.

### An example machine

!!! info "Not in the Commodore documents"
    One machine for every title: an A1200 with Kickstart 3.1 (40.068, A1200), 68020 with 24-bit addressing, no floating point unit, AGA chip set, 2 MB chip memory, no slow memory, 8 MB fast memory on Zorro II, no Zorro III memory, exact processor and chip timing. The user must own the Kickstart 3.1 A1200 ROM. With a faster, less exact machine and 32 MB of Zorro III memory some titles quit during their intro.

### A boot volume without a host-folder helper

Showing a host folder as an AmigaDOS volume needs code of the emulator's own inside the emulated machine. An emulator without that has to write the same files into a hard disk image with an AmigaDOS file system and a boot block or partition table that Kickstart will boot from. No source was found for the details; the file list is the same.

## Which files the user must own

| File | Free to pass on? | Source |
|---|---|---|
| The Kickstart ROM of the emulated machine | No. Owned by the user | Not a WHDLoad matter |
| Kickstart images in `DEVS:Kickstarts/` (`kick34005.A500` and the others) | No. Taken from the user's own machine or from a bought set | whdload.de, Requirements |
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

Put together, these point to one machine that can start any Slave: a 68020 (so Req68020 is met and the vector base register is there), AGA (so ReqAGA is met), 2 MiB of chip memory, several MiB of fast memory for ExpMem and for preloading, Kickstart 3.1. That is an expanded A1200, and it is the example machine above. The WHDLoad site does not name a "best" machine itself; this is drawn from its rules.

Three more points for the emulator's settings:

- **Processor speed.** A title written for a 7 MHz 68000 may misbehave on a much faster processor. The Slaves are written to cope, and WHDLoad runs the title without caches by default, but some titles only work with exact timing. (whdload.de, [CPU Cache Handling](https://whdload.de/docs/en/cache.html).)
- **Memory management unit.** With an emulated 68040 or 68060, WHDLoad uses the MMU without asking. The emulator must then emulate the MMU, or the option `NoMMU` must be set. With a 68020 the question does not come up. (whdload.de, [WHDLoad and the MMU](https://whdload.de/docs/en/mmu.html).)
- **Memory size.** Preload only helps when there is room for all data files beside BaseMem, ExpMem and the saved chip memory. When there is room, WHDLoad never has to switch back to AmigaOS while the title runs, which avoids the register loss described on the WHDLoad page. (whdload.de, Usage and Options, `Preload`; [Bugs](https://whdload.de/docs/en/bugs.html).)

## How settings for one title are chosen

From most to least certain:

| Where the setting comes from | What it gives | Source |
|---|---|---|
| The Slave's header | 68020 needed, AGA needed, chip memory size, extra memory size, the Kickstart image wanted, the quit key, the list of other memory sizes | [WHDLoad page, header structure](whdload.md#header-structure) |
| The title's icon | The Slave name and the options the maker of the install or of the archive meant: `PRELOAD`, `NTSC` or `PAL`, `Custom1=` and so on | whdload.de, Programming WHDLoad |
| The install's read-me | The version of the title, memory, quit key, what the `Custom` options mean, which Kickstart image | whdload.de, Requirements and the page of each install |
| The archive name | Marks such as `AGA`, `CD32`, `NTSC` | Not from a document |
| The user | Options on the command line or in the icon win over `S:WHDLoad.prefs` | whdload.de, Usage and Options |

A tool can read the first of these without running anything: the Slave header is at a fixed place in the file (see the [worked example](whdload.md#worked-example)). The tool WHDInfo on the Amiga prints the same fields. (whdload.de, [WHDInfo](https://whdload.de/docs/en/whdinfo.html).)

The video standard is the one setting the header does not carry. A title that needs PAL or NTSC is started with the option `PAL` or `NTSC`, or the Slave ends with the reason "needs PAL" or "needs NTSC" (codes 14 and 13). In an emulator the plain way is to start the emulated machine in the standard the title wants, so that no monitor driver is needed on the volume. (Usage and Options, `PAL` and `NTSC`; reason codes on the [WHDLoad page](whdload.md#the-function-table).)

## Not found

- A list on whdload.de of all titles with the machine each needs. Each install carries its own facts.
- The details of building the boot volume as a hard disk image.

## Sources

- whdload.de, the pages linked above: Requirements, Installation, Usage and Options, Programming WHDLoad, Autodoc, Features, FAQ, Bugs, CPU Cache Handling, WHDLoad and the MMU, DIC, WHDInfo, Download Installs, Copyright, and the front page. They back way A, the ownership table, the machine rules and the option rules.
