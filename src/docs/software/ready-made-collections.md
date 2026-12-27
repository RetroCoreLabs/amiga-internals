# Ready-made game and demo collections

A ready-made collection is a hard disk image that already holds an installed AmigaOS, a menu program and several thousand installed games and demos. This page describes one such project, AmigaVision, because it states in public, checkable files which machine it expects. Everything here was read on 26 December 2026 from the project's web site and from its source repository at commit `eeba36ea17558571187bfc1d6b878aba970d12d9`. Each fact names the page or file it came from.

No ROM, game or disk image is linked from this page. The links go to the project's own pages and source files only.

## What the project is

AmigaVision describes itself as a set of game and demo settings, a small Workbench setup and a menu program ("launcher") to start the titles. It was first called MegaAGS. Source: [Setting Up AmigaVision](https://amiga.vision/docs), introduction and the question "What is the difference between AmigaVision, MegaAGS and AGS?".

The project team says it does not hand out Amiga software. It keeps an open source build script that makes the hard disk image when the person running it supplies the games and demos. The same notice says that built images found on archive.org are not built by the team and not handed out by the team. Source: the notice at the top of the [Download](https://amiga.vision/download) page and of every platform page under it.

The build scripts are under the MIT licence, copyright 2019 to 2024 David Lindecrantz and Alex Limi. Source: [LICENSE](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/LICENSE). The licence covers the scripts, not the games.

How many titles: the 2026.12.12 release note says 3,402 games and 1,302 demo scene productions have settings. The home page says more than 3,000 games and almost 600 demos. The title table in the repository has 5,734 rows, of which 980 are marked as not included by default (`redundant` = 1). Sources: [release note 2026.12.12](https://amiga.vision/2026.12.12), [home page](https://amiga.vision/), [data/db/titles.csv](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/db/titles.csv) (rows counted with a script).

## What is delivered

### Files

| File | What it is | Source |
|---|---|---|
| `AmigaVision.hdf` | The main hard disk image. A whole-disk image with a Rigid Disk Block, the PFS3 file system stored in the Rigid Disk Block area, and two PFS3 partitions: `DH0` (volume `Amiga`, bootable, the system) and `DH1` (volume `Data`, the launcher and the installed titles). | [build/make_hdf.py lines 20 to 85](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/make_hdf.py#L20-L85), [configs/AmigaVision.clonescript](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/AmigaVision.clonescript) |
| `AmigaVision-Saves.hdf` | A second, small hard disk image, volume `Saves`. Holds save games, favourites and the user's own start-up script. It is kept when the main image is replaced. | [Setting Up AmigaVision](https://amiga.vision/docs), sections "Upgrading" and "Custom Scripts" |
| `AmigaVision.rom` | The Kickstart ROM file the settings files point to. | [Amiberry settings file line 26](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Amiberry/AmigaVision-Amiberry.uae#L26) |
| `Shared/` | An empty folder on the host computer, shown inside the Amiga as a third disk. | [Amiberry settings file lines 182 to 183](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Amiberry/AmigaVision-Amiberry.uae#L182-L183) |
| Settings files | One per emulator or FPGA core: `.uae` files, a `.toml` file, MiSTer `.cfg`, `.mgl` and `.ini` files. | [content folder](https://github.com/amigavision/AmigaVision/tree/eeba36ea17558571187bfc1d6b878aba970d12d9/content) |

### Sizes

- The main image and the ECS image are capped at 15,800,000,000 bytes, rounded down to whole cylinders. One cylinder is counted as 512 × 16 × 63 bytes. `DH0` gets the system files plus 5 % plus a 40 MiB reserve; `DH1` gets the rest. Sources: [build guide, section "Incremental PFS image updates"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md), [build/avs_partition_layout.py](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/avs_partition_layout.py).
- The partitions are made with block size 512, MaxTransfer `0x0001FE00`, Mask `0x7FFFFFFE` and 300 buffers. Source: [build/make_hdf.py lines 62 to 85](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/make_hdf.py#L62-L85).
- Both partitions are formatted with file names up to 96 characters. Source: [configs/AmigaVision.clonescript](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/AmigaVision.clonescript).
- The site gives the download size as 2 to 10 GB and the installed size as 4 to 16 GB, depending on the build. Source: [AmigaVision vs. Other Setups](https://amiga.vision/vs), table "Distribution & Curation".
- A card of at least 16 GB is needed for the real-Amiga image, and at least 32 GB for the Raspberry Pi image. Sources: [Amiga hardware](https://amiga.vision/download/amiga), [Raspberry Pi](https://amiga.vision/download/pi).
- The build for TheA500 Mini keeps the image under 4,294,967,295 bytes, because that machine reads it from a FAT32 stick. Source: [build guide, section "Mini size budget"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md).

The exact size of a released download was not read. It is not on the project's own pages.

### Builds per machine

| Build | For | What differs | Source |
|---|---|---|---|
| Emulators | Amiberry, WinUAE and Copperline on Windows, Mac and Linux; also RetroArch on phones and tablets | The two `.hdf` files, the ROM file, the `Shared` folder and one settings file per emulator. A Windows installer is included. | [Windows](https://amiga.vision/download/windows), [Mac](https://amiga.vision/download/mac), [Linux](https://amiga.vision/download/linux), [iPhone and iPad](https://amiga.vision/download/ios), [Android](https://amiga.vision/download/android), [Other](https://amiga.vision/download/other), [build guide, "make emulators"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md) |
| MiSTer | MiSTer FPGA, Minimig core | The same `.hdf` files under `games/Amiga`, plus core settings, video filters and a second "Amiga 500" entry with no hard disk for floppy images | [MiSTer](https://amiga.vision/download/mister), [Setting Up AmigaVision](https://amiga.vision/docs), "Using the Amiga Cores" |
| Analogue Pocket | Pocket Amiga core | The same hard disk files and ROM as MiSTer | [Analogue Pocket](https://amiga.vision/download/pocket) |
| Raspberry Pi | Pi 5 (Pi 4 runs slower) with RePlayOS | A whole SD card image, `AmigaVision-RPi-<date>.img.xz`, with the main image inside | [Raspberry Pi](https://amiga.vision/download/pi), [RePlayOS](https://amiga.vision/download/replay) |
| Amiga, AGA | Real Amiga 1200, 4000 and CD32 with an SD or CF card on the IDE port | `AmigaVision-Amiga-<date>.img.xz`, written to the card as it is. Saves go to `DH0:WHDSaves`, there is no separate saves disk. | [Amiga hardware](https://amiga.vision/download/amiga), [Setting Up AmigaVision](https://amiga.vision/docs), "Amiga Hardware Setup" |
| Amiga, ECS | Real Amiga 500, 600, 1000, 2000, 3000 and CDTV | Only titles that run without AGA (3,920 of 4,634), a menu with fewer colours, and WHDLoad installs that need less memory where there is a choice | [release note 2026.11.29](https://amiga.vision/2026.11.29), [README](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/README.md) |
| PiStorm AGA and ECS | Real Amiga with a PiStorm processor board | An SD card image with a 64 MiB FAT32 start partition followed by the Amiga disk. Marked as a trial build. | [README](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/README.md) |
| Mini | TheA500 Mini | About 2,000 games, image under 4 GB, on a FAT32 USB stick | [TheA500 Mini](https://amiga.vision/download/mini), [news item](https://amiga.vision/a500-mini) |
| CD32 for MiSTer | MiSTer | A separate package that starts CD32 disc images from the MiSTer menu. The disc images are not part of it. | [CD32 setup](https://amiga.vision/cd32) |
| Extras | MiSTer and emulators | Two more hard disk setups (Amiga 500 with Workbench 1.3, Amiga 600 with Workbench 2.x) for programs, not games, and empty larger saves disks | [Extras.md](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_mister/Extras.md) |

## What the user must supply

- **To build an image:** the WHDLoad archives (LhA files) for games and demos, a Kickstart ROM file (the `KICKSTART_ROM` setting), the base system folder "AV-Base" that becomes `DH0`, and the Amiberry emulator. Sources: [build guide, "Prerequisites"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md), [.env.example](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/.env.example).
- **To run a built image in an emulator:** the settings files expect a ROM file named `AmigaVision.rom` in the `ROMs` folder. The note beside the settings files says "Existing images and ROMs must be supplied separately." Source: [WinUAE README in the repository](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/WinUAE/README.md).
- **On a real Amiga:** Kickstart 3.0 or later in the machine. Source: [release note 2026.11.29](https://amiga.vision/2026.11.29), sections on ECS support and on Kickstart 3.0 and 3.1.
- **For CD32 on MiSTer:** the user's own CD32 disc images in CHD form. Source: [CD32 setup](https://amiga.vision/cd32), "Adding Games".

How to get a Kickstart ROM lawfully: the pages that were read do not say. None of them names a seller of licensed ROM files.

Which Kickstart version `AmigaVision.rom` is: Not known. No page that was read gives the version or a checksum. Opening a release package and reading the version string in the ROM file would settle it. The comparison page says the standard setup uses AmigaOS 3.1 ([AmigaVision vs. Other Setups](https://amiga.vision/vs), footnote on the A500HD and A600HD setups).

## How the collection is built

```mermaid
flowchart TD
    A["WHDLoad archives (LhA)<br/>supplied by the builder"] --> D["Python build scripts"]
    B["Title table titles.csv<br/>one row per title"] --> D
    C["Base system folder<br/>and Kickstart ROM"] --> D
    D --> E["Folder tree on the host:<br/>DH0 system, DH1 launcher and titles,<br/>one start script per title"]
    E --> F["Emulator run: format two PFS3<br/>partitions and copy the tree in"]
    F --> G["AmigaVision.hdf"]
    G --> H["Packages per machine"]
    style A fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style B fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style C fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style D fill:#E0F7FA,stroke:#00838F,color:#00838F
    style E fill:#E0F7FA,stroke:#00838F,color:#00838F
    style F fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style G fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style H fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
```

### Where the titles come from

- Most titles are WHDLoad installs. In the title table, 5,320 of 5,734 rows name a WHDLoad "slave" file. 404 rows are in folders named `...-notwhdl`: titles that are started straight from AmigaOS with their own start script. Source: [data/db/titles.csv](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/db/titles.csv), columns `slave_path` and `archive_path` (counted with a script).
- The build expects the archives in `titles/game` and `titles/demo` under the builder's content folder. `make update` pulls archives "from the configured source"; the example settings leave that source empty. The repository does not name where the archives are to be had. Sources: [build guide, "Prerequisites" and "Standard Release Flow"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md), [.env.example](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/.env.example).
- For each archive the repository holds a list of the files inside it with a SHA-256 checksum for each, under `content/manifests`. Source: [content/manifests](https://github.com/amigavision/AmigaVision/tree/eeba36ea17558571187bfc1d6b878aba970d12d9/content/manifests).
- Screenshots come from OpenRetro.org with permission; missing pictures and missing facts about a game come from LemonAmiga and Hall of Light. Source: [Setting Up AmigaVision](https://amiga.vision/docs), "Credits".

### The build steps

1. `make env` sets up Python 3.11. `make update` fetches archives and brings the title table up to date. `make image` builds `AmigaVision.hdf`. `make distros` makes the package for each machine. Source: [build guide, "Standard Release Flow"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md).
2. The whole file tree is first laid out on the host computer. An empty image is made with a Rigid Disk Block, the PFS3 file system and the partitions. Source: [build/make_hdf.py lines 20 to 85](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/make_hdf.py#L20-L85).
3. An emulator (Amiberry) is then started with the empty image as a hard disk and the file tree as a folder disk named `tmp:`. An AmigaDOS script inside formats `DH0:` and `DH1:` with `pfsformat` and copies the tree in with `copy ... all clone`, then shuts the emulator down. The emulator is used because the scripts have no other way to write PFS3. Sources: [build guide, "Dependencies"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md), [configs/AmigaVision.clonescript](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/AmigaVision.clonescript), [data/cloner/template.uae](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/cloner/template.uae).
4. Later builds can change only the files that differ. Source: [build guide, "Incremental PFS image updates"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md).

### The launcher on the Amiga side

The menu program is Arcade Game Selector, first written by Per Olofsson and now kept up by the AmigaVision team. In the current source its files are named `AVS`, `AVSMenu` and `AVSHelper`, with the settings in `AVS.conf`. Sources: [Setting Up AmigaVision](https://amiga.vision/docs), "Credits" and FAQ; [build guide, "Launcher naming"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md).

- A menu is a folder whose name ends in `.avs`. A title is an AmigaDOS script whose name ends in `.run`. Pictures are IFF files beside them. Source: [build guide, "Literal directories and actions"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md).
- The menu tree is written in YAML files under `configs`. Source: [configs/AmigaVision.yaml](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/AmigaVision.yaml).
- The launcher screen asks for display mode `$19000` with 8 bitplanes. Source: [data/avs/AVS.conf](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/avs/AVS.conf). The high-resolution launcher uses the DblPAL or DblNTSC monitor with a 640 × 432 picture. Sources: [build guide, "MiSTer capture defaults"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md), [S/avs-launcher-monitors](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/avs-launcher-monitors).
- The launcher itself runs in NTSC, so that a screen that shows only NTSC can show the menu. Source: [Setting Up AmigaVision](https://amiga.vision/docs), FAQ on black and white pictures.
- The start-up script `S:startup-sequence` sets the names `AVS:` (launcher files, `Data:AVS`), `WHD0:` (installed titles, `Data:WHD`) and `WHDSaves:` (save games), then runs `AVS:AVS`. Leaving the launcher goes on to Workbench. Source: [S/startup-sequence](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/startup-sequence).

### Where the settings for each title are kept

All settings for a title are one row in a text table with `;` between the fields. The build turns each row into that title's `.run` script. Source: [data/db/titles.csv](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/db/titles.csv), [build/avs_make.py lines 857 to 943](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/avs_make.py#L857-L943).

| Column | Meaning | Values seen (rows) |
|---|---|---|
| `hardware` | What the title needs; shown in the menu and used to leave titles out of the ECS build | OCS 4,954; AGA 501; CD32 136; OCS/MT-32 31; CDTV 25; AGA/060 22; Arcadia 18; AGA/CD 14; OCS/020 10; OCS/CD 9; ECS 5; AGA/030 4; AGA/020 2; AGA/040 1 |
| `aga` | 1 when the title needs AGA | 1 in 684 rows |
| `ntsc` | Video mode: 0 or empty = PAL 50 Hz; 1 = NTSC 60 Hz; 2 = PAL picture shape at 60 Hz; 3 = PAL timing with the NTSC picture shape | 0 in 4,139; 1 in 1,358; 3 in 8; empty in 229 |
| `scale`, `vshift`, `hshift` | Picture crop for MiSTer: whole-number zoom (4, 5 or 6) and how far to move the picture | scale 5 in 2,117; 4 in 415 |
| `killaga` | 1 = start WHDLoad through the `killaga` command | 3 rows |
| `slave_args` | Extra words added to the WHDLoad command line, for example `CUSTOM1=1`, `NOCACHE`, `PAL`, `QuitKey=89` | 438 rows have one |
| `slave_path`, `archive_path` | The WHDLoad slave file and the archive it comes from | |
| `gamepad`, `lightgun`, `players` | Controls | |
| `issues` | A known fault, shown in the menu | 64 rows |
| `redundant`, `preferred_version` | Leave this version out; use this version | redundant in 980 rows |
| `hol_id`, `lemon_id`, `demozoo_id`, `pouet_id` | The title's number at Hall of Light, LemonAmiga, Demozoo and Pouet | |

The meaning of the `ntsc` values is from the [build guide, "Title video modes"](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md). The counts were made with a script over the table.

There is no column for processor speed or memory size. The table does not change the processor, the chip set or the memory of the machine for a title. The machine is set once, in the emulator or core settings, and stays the same for every title.

### How the settings are applied when a title starts

The `.run` script for a WHDLoad title does this, in order. Source: [configs/AmigaVision.runscript](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/AmigaVision.runscript).

1. Changes to the title's folder under `WHD0:`.
2. Runs `avs-vadjust` with the title's zoom and shift. This writes the crop for the MiSTer picture scaler. It can be turned off.
3. Runs `whdload "<slave>" PAL` or `whdload "<slave>" NTSC`, with `BUTTONWAIT`, the title's extra words, and the quit key. The video mode is given to WHDLoad as a word on its command line. If the user picked "Force PAL" or "Force NTSC" in the menu, that choice is used.
4. Runs `avs-vadjust` with no words to put the crop back.

A title that does not use WHDLoad is started by its own script, after `setpal` or `setntsc` has been run. Source: [build/avs_make.py lines 881 to 899](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/avs_make.py#L881-L899).

WHDLoad is given these standing settings: `ButtonWait`, `NoFilter`, `NoFlushMem`, `NoNetwork`, `Preload`, `SavePath=WHDSaves:`. The ECS build adds `NoAutoVec`. Sources: [S/WHDLoad.prefs](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/WHDLoad.prefs), [ECS S/WHDLoad.prefs](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/ECS/DH0/S/WHDLoad.prefs).

What the 48-byte commands `setpal` and `setntsc` write to the hardware: Not known. Only the compiled files are in the repository. Taking the two files apart would settle it.

## The machine it expects

The project gives the machine in three settings files. They do not agree on every point.

| Item | UAE settings (Amiberry, WinUAE) | MiSTer settings | Copperline settings |
|---|---|---|---|
| Model | A1200 | A1200 | A1200 |
| Chip set | AGA, PAL, 49.920410 Hz | AGA, TV standard PAL | from the A1200 profile |
| Processor | 68030, no JIT, cycle-exact on | 68020 (or 68030 at 50 MHz if the core has it), D-Cache off | 68030 at 25 MHz |
| Maths chip | 68881 | not given | on |
| Addresses | 32 bits (`cpu_24bit_addressing=false`) | not given | not given |
| Chip memory | `chipmem_size=4`, which is 4 × 512 KB = 2 MB | 2 MB | from the A1200 profile |
| Fast memory | 256 MB of Zorro III memory at `0x40000000`; no Zorro II memory; no trapdoor memory | 384 MB fast memory; no slow memory | 8 MB |
| Hard disk 0 | `AmigaVision.hdf` on the emulator's own hard disk driver, unit 0, start priority 0, geometry read from the Rigid Disk Block | A600/A1200 IDE, "Fast-IDE (68020)" on, primary master | unit 0 |
| Hard disk 1 | `AmigaVision-Saves.hdf`, unit 1, start priority -128 | IDE primary slave | unit 1 |
| Shared folder | Host folder `Shared` as disk `DH2`, volume `Shared`, start priority -128 | The MiSTer `shared` folder, mounted as `MiSTer:` | none |
| Floppy drives | One, empty | df0 and df1 empty | not given |
| Real time clock | MSM6242B | not given | not given |
| Ports | Mouse in port 1, joystick in port 2 | Joystick type CD32 | not given |
| Graphics card | RTG settings present | RTG used for Workbench up to 1920 × 1080 | none |
| Sound | Filter emulated | Filter follows the LED | not given |

Sources: [Amiberry settings file](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Amiberry/AmigaVision-Amiberry.uae) (lines 129 to 183), [WinUAE settings file](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/WinUAE/default.uae), [Copperline settings file](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Copperline/AmigaVision.toml), and for MiSTer [Setting Up AmigaVision](https://amiga.vision/docs), "What are the details of the MiSTer configuration?".

How the UAE fields are read:

- `chipmem_size` counts in steps of 512 KB (`0x80000` bytes). Source: [WinUAE, cfgfile.cpp lines 6483 to 6491](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L6483-L6491).
- `z3mem_size` counts in megabytes. Source: [WinUAE, cfgfile.cpp line 92](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L92).
- The last field of a `hardfile2` line names the controller. `uae0` means the emulator's own hard disk driver, unit 0, and not an IDE or SCSI chip. Source: [WinUAE, cfgfile.cpp lines 5055 to 5080](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L5055-L5080).

So the emulator packages do not use the A1200 IDE port for the disks, though the port is switched on (`ide=a600/a1200`). The MiSTer and real-Amiga builds do use the IDE port.

### Screen modes

- Each title runs in PAL or NTSC as its row says. Titles made in Europe run in PAL, titles made in the USA in NTSC, so that speed and picture shape are right. Source: [Setting Up AmigaVision](https://amiga.vision/docs), "Features".
- The project wants PAL pixels shown close to square (16:15) and NTSC pixels shown tall (5:6). Source: [Pixel Aspect Ratios on the Amiga](https://amiga.vision/ntsc).
- On a 1080-line screen, a PAL title that uses about 200 lines is shown zoomed 5 times with a 216-line window; a title that uses more is shown zoomed 4 times with a 270-line window. Source: [Per-Game 5× PAL Integer Overscaling](https://amiga.vision/overscale), and [Setting Up AmigaVision](https://amiga.vision/docs), "5×PAL overscaling".
- Workbench starts at 640 × 200 and can be changed to graphics card modes. Source: [Setting Up AmigaVision](https://amiga.vision/docs), "Workbench".

### Start-up on a real Amiga

The start-up script asks a helper what it runs on. If the answer is neither "mister" nor "uae", and exec.library is older than version 47, and scsi.device is older than version 43, it loads a newer `scsi.device` from the disk so that a disk larger than 4 GB works with Kickstart 3.0 and 3.1. Source: [S/startup-sequence, top](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/startup-sequence), and [release note 2026.11.29](https://amiga.vision/2026.11.29), "Kickstart 3.0 & 3.1 Support on Real Hardware".

## Manuals and other documents

Manuals are not on the hard disk. For about 3,000 games the launcher shows a QR code beside the screenshot. Scanning it with a phone or tablet opens a copy of the manual on the internet, so the manual can be read on a second screen while the game runs. Sources: [home page](https://amiga.vision/), [release note 2026.04.16](https://amiga.vision/2026.04.16), "2,955 Game Manuals Added".

- The QR codes are ready-made IFF pictures, one per title, named `<title id>-qr.iff`. The repository holds 3,041 of them. Source: [data/img/qr](https://github.com/amigavision/AmigaVision/tree/eeba36ea17558571187bfc1d6b878aba970d12d9/data/img/qr) (counted from the file list), [build/avs_make.py lines 226 to 228](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/avs_make.py#L226-L228).
- Where on the screen the code is drawn is set in `AVS.conf` (`qrcode_x`, `qrcode_y`). Source: [data/avs/AVS.conf](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/avs/AVS.conf).
- The project thanks Hall of Light "for making so many Amiga game manuals available". Source: [Setting Up AmigaVision](https://amiga.vision/docs), "Credits".

Which web address a QR code holds: Not known. Reading one of the QR pictures with a QR reader would settle it.

Nothing about manuals asks anything of the Amiga hardware beyond showing a picture.

## Save games and updates

- WHDLoad keeps a game's saved data in memory and writes it to disk only when the game is left with the quit key. The quit key is DEL unless the user picks another in the launcher's Options menu. A game that is not left this way loses its save. Source: [Setting Up AmigaVision](https://amiga.vision/docs), "Save Files".
- Saves are written under `WHDSaves:`. That name points to `Saves:WHDSaves` when the saves disk is there, and to `SYS:WHDSaves` when it is not. Sources: [S/WHDLoad.prefs](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/WHDLoad.prefs), [S/startup-sequence](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/startup-sequence).
- Favourites are kept in `WHDSaves:Favorites/`. Source: [data/avs/AVS.conf](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/avs/AVS.conf).
- An update is a full new install: every file is replaced except the saves disk. A saves file with the old name `MegaAGS-Saves.hdf` is to be renamed `AmigaVision-Saves.hdf`. Source: [Setting Up AmigaVision](https://amiga.vision/docs), "Upgrading".
- On a real Amiga there is one disk only, so the folder `DH0:WHDSaves` has to be copied out before the card is written again. Source: [Setting Up AmigaVision](https://amiga.vision/docs), "A note about save files & upgrading on Amiga hardware".
- If `Saves:custom-startup` is there, the start-up script runs it. This is where a user's own settings go so that an update does not remove them. Sources: [Setting Up AmigaVision](https://amiga.vision/docs), "Custom Scripts"; [S/startup-sequence](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/startup-sequence).
- A user's own games go on the saves disk, with their menu entries in the Favorites folder. Source: [Setting Up AmigaVision](https://amiga.vision/docs), "Can I add my own games?".
- Releases are listed with dates on the [News](https://amiga.vision/news/) page. The newest read here is 2026.12.12.

## Hardware behaviour the project says must be right

- **Exact timing.** The project says Amiga software is unusually sensitive to cycle timing, chip set behaviour, input delay and picture scaling. Source: [AmigaVision vs. Other Setups](https://amiga.vision/vs), "Why not RetroArch or generic emulation?". Its UAE settings switch on cycle-exact processor, memory and blitter timing and switch JIT off. Source: [Amiberry settings file lines 158 to 169](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Amiberry/AmigaVision-Amiberry.uae#L158-L169).
- **A plain Amiga 500 for hard cases.** For demos and games that load their own disk tracks or depend on exact timing, the project ships a second MiSTer setup: a stock Amiga 500 with memory expansion, no hard disk, floppy images only. Sources: [home page](https://amiga.vision/), [Setting Up AmigaVision](https://amiga.vision/docs), "Features".
- **A faster processor breaks older titles.** On MiSTer, switching the processor data cache on makes the machine about as fast as a 68030 at 50 MHz, and "introduces lots of subtle glitches in many (mostly older) games and demos". A few 3D titles run better with it on. Source: [Setting Up AmigaVision](https://amiga.vision/docs), "MiSTer: CPU Performance Notes".
- **PAL and NTSC switching while running.** A title started in NTSC from a PAL machine must get NTSC timing: the project says some games and their music run at the wrong speed in the wrong mode. Source: [Pixel Aspect Ratios on the Amiga](https://amiga.vision/ntsc). TheA500 Mini cannot switch, and the project lists that as a fault of that machine. Source: [news item on TheA500 Mini](https://amiga.vision/a500-mini), "Limitations".
- **68060 demos.** One menu holds 19 demos that need AGA and a 68060. The note says they do not run on MiSTer, and on an emulator the processor has to be changed to 68060 by hand. Source: [configs/Lists/Demos-060.yaml](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Lists/Demos-060.yaml).
- **A maths chip.** One demo is marked "Requires FPU". Source: the `issues` column of the title table.
- **Disks over 4 GB.** The image is up to 15.8 GB. The hard disk driver must reach all of it. Sources: build guide and start-up script, as above; [news item on the Analogue Pocket](https://amiga.vision/lba48).

### Titles the project lists as faulty

The `issues` column of the title table has 64 entries. The site says that most of them are features of the processor or chip set that the MiSTer core does not have yet. Source: [Setting Up AmigaVision](https://amiga.vision/docs), "MiSTer: Non-working Games". The entries, copied from [data/db/titles.csv](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/db/titles.csv):

| Fault as written | Titles |
|---|---|
| Graphical glitches on MiSTer | Double Intro, Mighty Bomb Jack, Shadow Dancer, Street Fighter II: The World Warrior, Skrull, Tusker, Vroom (three entries), Vroom: Data Disc, Vroom: Multi-Player, World Darts, Tangentopolis, Oh Five! |
| Glitches on the Minimig AGA core | Rink a Dink: REDUX (some parts), Banshee (intro), Lemonade (intro), Future of Limits (HAM mode) |
| Sprite faults | Apidya and Apidya: Special Edition (level 3) |
| Graphics corruption | Dynamite Düx (also crashes now and then), Burger Man, Burger Man Crack Intro (scroller), Teenage Mutant Hero Turtles: The Coin-Op! (bottom of screen) |
| Interlace made by software glitches in the MiSTer scaler | Big Time Sensuality |
| Sound glitches on MiSTer | RoboCop 3, Danger Freak (picture as well) |
| "CPU core error" | Jinxter, Sliders, Super Monaco GP, Dragon's Lair, Cool World |
| Processor exception | Danish Know How (illegal instruction after the intro), Copper Slave (line-F exception, vector `$2C`) |
| Wrong on a fast machine | Another Amiga First Crack Intro (vectors glitch), Grand Prix Circuit Crack Intro ("Requires 68000?"), Don't Be Square ("Only runs on A500"), Cybersphere Plus (not on 68060 setups) |
| Needs the data cache on | Savage (to get past mode selection) |
| Needs a maths chip | When We Ride on Our Enemies |
| Black, blank or flashing screen | Earwig, Boundless Void (first part), Pierre Le Chef Is ... Out to Lunch (two entries), Ankh in Popland |
| Freezes | D.A.N.E. (tunnel part), Crayon Shinchan, Absolute Inebriation, Super Street Fighter II: The New Challengers (intro), Window Wizard (two entries), Persistence Megademo |
| Crashes | Motion, European Championship 1992 (at match start), NewTek Demo Reel 1 & 2, NewTek Demo Reel 3 |
| Faulty install, not a hardware matter | Dylan Dog: The Murderers, Embryo, Crystal Dragon (two entries), Genesia (two entries), Cogs N Logs (Demo), Wolfenstein 3D (Wolf500) |

These are the project's own notes, mostly made on the MiSTer core. They are a list of titles worth testing, not a statement of what each title needs. What each one does to the hardware is Not known; tracing the title on a real machine or in a reference implementation would settle it.

## Other places the project points to

| Place | What the project uses it for | Source |
|---|---|---|
| archive.org, software section search | Where built images made by other people can be found. The team says it did not build them and is not answerable for them. | [Download](https://amiga.vision/download) |
| [Aminet](https://aminet.net) | Free Amiga software, fetched from Workbench with the included `amiget` tool | [release note 2024.10.10](https://amiga.vision/2024.10.10) |
| [Hall of Light](https://amiga.abime.net) | Game manuals, pictures and facts about games | [Setting Up AmigaVision](https://amiga.vision/docs), "Credits" |
| [LemonAmiga](https://lemonamiga.com) | Pictures and facts about games | same |
| [OpenRetro.org](https://openretro.org) | Screenshots | same |
| Demozoo and Pouet | Title numbers for demos, kept in the title table | [data/db/titles.csv](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/db/titles.csv) |

No page that was read says which of these hold software that is free to copy, and none names a lawful seller of games or ROM files.

## What an emulator needs to run it

Each line is a fact from the project's own files, with its source. Where a line is drawn from several facts it says so.

| Need | Fact | Source |
|---|---|---|
| Processor | 68020 or 68030 with 32-bit addresses. The project's settings use 68020 (MiSTer) or 68030 (emulators). | Settings files and MiSTer list, see "The machine it expects" |
| Processor timing | Speed of a real 68020 or 68030 machine, not "as fast as possible". The project's settings have cycle-exact timing on and JIT off, and it reports faults in older titles when the processor runs faster. | [Amiberry settings file lines 158 to 169](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Amiberry/AmigaVision-Amiberry.uae#L158-L169); [Setting Up AmigaVision](https://amiga.vision/docs), "MiSTer: CPU Performance Notes" |
| Maths chip | 68881 in the emulator settings. One listed demo needs it. | [Amiberry settings file line 161](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Amiberry/AmigaVision-Amiberry.uae#L161) |
| 68060 | Only for the 19 titles in the "060 Demos" menu. | [configs/Lists/Demos-060.yaml](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Lists/Demos-060.yaml) |
| Chip set | AGA, set up as an A1200, for the main image. The ECS image runs on OCS or ECS machines and leaves the AGA titles out. | Settings files; [release note 2026.11.29](https://amiga.vision/2026.11.29) |
| Kickstart | Version 3.0 or later. | [release note 2026.11.29](https://amiga.vision/2026.11.29) |
| Chip memory | 2 MB. | Settings files and MiSTer list |
| Fast memory | 256 MB of Zorro III memory at `0x40000000` (emulators), 384 MB (MiSTer), 8 MB (Copperline). The smallest amount that works for every title is Not known; starting each title with less memory would settle it. | Settings files and MiSTer list |
| Hard disk image | A whole-disk image up to 15,800,000,000 bytes with a Rigid Disk Block. The emulator must start the system from the first partition of such a disk. | [build guide](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md), [build/make_hdf.py](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/make_hdf.py#L20-L85) |
| File system from the disk | The file system is PFS3 and is stored on the disk itself, in the Rigid Disk Block area. Kickstart loads it from there. Nothing on the disk uses the ROM file system. | [build/make_hdf.py lines 54 to 68](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/make_hdf.py#L54-L68) |
| Two hard disks | The main image as unit 0 (start priority 0) and the saves image as unit 1 (start priority -128). Both must be writable. | [Amiberry settings file lines 178 to 181](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Amiberry/AmigaVision-Amiberry.uae#L178-L181) |
| Hard disk controller | A1200 IDE port with master and slave (MiSTer and real Amiga), or the emulator's own hard disk driver (UAE settings). With the IDE port and Kickstart 3.0 or 3.1, the start-up script loads a newer `scsi.device` unless the helper `avs-uname` reports "mister" or "uae". Drawn from the script: an emulator that reports neither is treated as a real Amiga, and its IDE port must then work with that newer driver for the part of the disk past 4 GB. | [Setting Up AmigaVision](https://amiga.vision/docs), MiSTer list; [S/startup-sequence](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/startup-sequence) |
| Folder as a disk | Not needed to start. The UAE settings add a host folder as volume `Shared`. On MiSTer the per-title picture crop is passed through the shared folder; elsewhere the start-up script makes `RAM:MiSTer` in its place. | [Amiberry settings file lines 182 to 183](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Amiberry/AmigaVision-Amiberry.uae#L182-L183); [S/mount-misterfs](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/mount-misterfs) |
| PAL and NTSC | The machine starts as PAL. The launcher opens an NTSC or double-scan screen, and each title is started with `PAL` or `NTSC` on the WHDLoad command line. The emulator must change line count and frame rate while running when the software asks for the other standard. | [configs/AmigaVision.runscript](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/AmigaVision.runscript); [Setting Up AmigaVision](https://amiga.vision/docs), FAQ |
| Launcher screen | AGA screen with 8 bitplanes, mode `$19000`; the high-resolution launcher uses the DblPAL and DblNTSC monitors (640 × 432 picture). | [data/avs/AVS.conf](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/avs/AVS.conf); [S/avs-launcher-monitors](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S/avs-launcher-monitors) |
| Keyboard | The quit key (DEL by default) must reach the Amiga while a title runs, or saves are lost. | [Setting Up AmigaVision](https://amiga.vision/docs), "Save Files" |
| Controls | Mouse in port 1, joystick in port 2. Many titles are patched for more buttons; the MiSTer setup uses the CD32 pad. The Arcadia titles use a two-button joystick in port 1. | [Setting Up AmigaVision](https://amiga.vision/docs), "Joystick & Gamepad support" and FAQ |
| Clock | A battery clock (MSM6242B) is in the emulator settings. Whether anything fails without it is Not known; starting without the clock would settle it. | [Amiberry settings file line 136](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators/Amiberry/AmigaVision-Amiberry.uae#L136) |
| Not needed | Floppy drives are empty. A graphics card is used only for large Workbench screens. Network, CD drive and MIDI are extras for some titles (31 titles are marked OCS/MT-32). | Settings files; title table |

## Sources

Pages read on the project's site:

- [Home page](https://amiga.vision/)
- [Setting Up AmigaVision (documentation, FAQ, troubleshooting, credits)](https://amiga.vision/docs)
- [Download](https://amiga.vision/download) and the platform pages: [Windows](https://amiga.vision/download/windows), [Mac](https://amiga.vision/download/mac), [Linux](https://amiga.vision/download/linux), [Amiga hardware](https://amiga.vision/download/amiga), [MiSTer](https://amiga.vision/download/mister), [Raspberry Pi](https://amiga.vision/download/pi), [iPhone and iPad](https://amiga.vision/download/ios), [Android](https://amiga.vision/download/android), [RePlayOS](https://amiga.vision/download/replay), [Analogue Pocket](https://amiga.vision/download/pocket), [TheA500 Mini](https://amiga.vision/download/mini), [Other](https://amiga.vision/download/other)
- [News (list of releases)](https://amiga.vision/news/) and the release notes [2026.12.12](https://amiga.vision/2026.12.12), [2026.11.29](https://amiga.vision/2026.11.29), [2026.04.16](https://amiga.vision/2026.04.16), [TheA500 Mini](https://amiga.vision/a500-mini), [2024.10.10](https://amiga.vision/2024.10.10), [Analogue Pocket large disks](https://amiga.vision/lba48)
- [AmigaVision vs. Other Setups](https://amiga.vision/vs)
- [Pixel Aspect Ratios on the Amiga](https://amiga.vision/ntsc)
- [Per-Game 5× PAL Integer Overscaling](https://amiga.vision/overscale)
- [CD32 setup for MiSTer](https://amiga.vision/cd32)
- [Understanding the Amiga Platform](https://amiga.vision/context)

Files read in the [source repository](https://github.com/amigavision/AmigaVision/tree/eeba36ea17558571187bfc1d6b878aba970d12d9), all at commit `eeba36ea17558571187bfc1d6b878aba970d12d9`:

- [README.md](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/README.md), [LICENSE](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/LICENSE), [.env.example](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/.env.example)
- [build/README-Build.md](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/README-Build.md), [build/make_hdf.py](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/make_hdf.py), [build/avs_make.py](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/avs_make.py) (lines 660 to 945), [build/avs_partition_layout.py](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/build/avs_partition_layout.py)
- [configs/AmigaVision.yaml](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/AmigaVision.yaml), [configs/AmigaVision.runscript](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/AmigaVision.runscript), [configs/AmigaVision.clonescript](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/AmigaVision.clonescript), [configs/MiSTer-Amiga.ini](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/MiSTer-Amiga.ini), [configs/Lists/Demos-060.yaml](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Lists/Demos-060.yaml)
- Start-up files under [configs/Layers/Base/DH0/S](https://github.com/amigavision/AmigaVision/tree/eeba36ea17558571187bfc1d6b878aba970d12d9/configs/Layers/Base/DH0/S): `startup-sequence`, `WHDLoad.prefs`, `avs-launch`, `avs-cd`, `setvmode`, `mount-misterfs`, `avs-launcher-monitors`; and the ECS `WHDLoad.prefs`
- [data/db/titles.csv](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/db/titles.csv), [data/avs/AVS.conf](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/avs/AVS.conf), [data/cloner/template.uae](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/data/cloner/template.uae)
- Emulator settings under [content/distro_emulators](https://github.com/amigavision/AmigaVision/tree/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_emulators): the Amiberry and WinUAE `.uae` files, the WinUAE `README.md`, the Amiberry `INSTALL.txt`, the Copperline `.toml` file
- [content/distro_mister/Extras.md](https://github.com/amigavision/AmigaVision/blob/eeba36ea17558571187bfc1d6b878aba970d12d9/content/distro_mister/Extras.md)

Reference code read for the meaning of the UAE settings fields: [WinUAE cfgfile.cpp](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp), lines 92, 5055 to 5080 and 6483 to 6491.
