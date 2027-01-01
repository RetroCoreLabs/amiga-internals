# Amiga Unix

Amiga Unix (often called "Amix") is Commodore's version of AT&T Unix System V Release 4 for the Amiga, from 1990. It does not run on top of Kickstart. It starts from its own boot floppy and then uses the hardware directly, so it is a hard test for a model of an Amiga 3000: it needs the memory management unit, the floating point unit and the SCSI controller to be right.

Almost everything on this page comes from the Amiga Unix wiki at [amigaunix.com](https://www.amigaunix.com/). The page of the wiki is named beside each part.

## Machines

| Machine | What |
|---|---|
| Amiga 2500UX | One of the two models Commodore sold for Amiga Unix. |
| Amiga 3000UX | The other one. The same machine as a normal Amiga 3000, with a "3000UX" badge, a 200 MB hard disk, at least 8 MB of fast memory, and Amiga Unix already installed. The A2065 network card and the A3070 tape drive were common extras. |
| Any other Amiga | Works if it meets the needs in the next section. Not an Amiga 4000: the kernel takes it for an Amiga 3000 and uses a SCSI controller that is not there. |

Sources: Amiga Unix wiki, [home page](https://www.amigaunix.com/doku.php/home) and [Compatible hardware](https://www.amigaunix.com/doku.php/requirements).

## What it needs

| Part | Need |
|---|---|
| Processor | A full 68020 or 68030 **with** memory management unit (MMU) and floating point unit (FPU). |
| Processors that do not work | 68000; 68020 or 68030 without FPU; 68040; 68060. |
| Disk controller | The SCSI controller on the Amiga 3000 main board, or an A2090 or A2091 card. |
| Hard disk | SCSI. The smallest install of version 2.1 takes less than 70 MB; everything on the tape takes about 300 MB. Drives up to at least 4 GB work. Partitions should stay near 1 GB at most. |
| Fast memory | 4 to 16 MB. With more than 16 MB on the board of an Amiga 3000 the kernel does not find the SCSI controller. The reason is [how the kernel knows an Amiga 3000](amiga-unix-amigaux.md#how-commodores-kernel-knows-an-amiga-3000). |
| Chip memory | The wiki's set-up uses 2 MB. |
| Kickstart | Not needed to run Amiga Unix. A machine that loads Kickstart from disk does not have to load it first. The wiki uses an Amiga 3000 ROM, 2.04 (37.175) or 3.1 (40.68). |
| Chipset | The wiki's set-up uses ECS with the Amiga 3000 extras. |

Sources: Amiga Unix wiki, [Compatible hardware](https://www.amigaunix.com/doku.php/requirements) and [Installation](https://www.amigaunix.com/doku.php/installation).

The Amiga 3000 SCSI controller is a [WD33C93](../chips/wd33c93/index.md) with its data mover. The cards are: [A2091](../expansion/cards/a2091-a590.md), [A2090](../expansion/cards/a2090.md).

## The version for newer Amigas

Everything on this page is about Commodore's own version. A changed version, made by hobby programmers, also runs on an Amiga 1200 or 4000 with the right processor, from the IDE port too. It has a page of its own: [Amiga Unix on more Amigas](amiga-unix-amigaux.md). That page also explains why Unix needs the parts in the table above.

## Cards and devices with drivers in the kernel

| Device | Use | Notes |
|---|---|---|
| Amiga 3000 main board SCSI | disks and tape | |
| [A2090](../expansion/cards/a2090.md), [A2091](../expansion/cards/a2091-a590.md) | disks and tape | |
| [A2065](../expansion/cards/a2065.md) Ethernet card | network | The only network card that works without extra drivers. The Ameristar AE2000 is the same card. The network device is called `aen0`. |
| [A2410](../expansion/cards/a2410.md) graphics card | colour X Window display | 8 bits for each dot. Without it (or another display) X is black and white only. Started with `olinit -- -tiga` for 1024 × 768 or `olinit -- -tiga -tm 3` for 800 × 600. |
| [A2232](../expansion/cards/a2232.md) serial card | terminals | Seven ports on each card. |
| A3070 tape drive | install and backup | External SCSI tape drive for 150 MB QIC cartridges (also reads the 120 MB kind). |
| A2024 monitor | high resolution black and white display | Switched on or off with the `A2024` command. |

Known not to work: the A2060 ARCnet card, some Zorro II memory cards (ADSG ProRAM 2000 with version 1.1), the DKB 3128 Zorro III memory card (version 2.1). Amiga Unix cannot use Zorro III cards: its memory handling does not know them.

More drivers (Village Tronic Ariadne Ethernet, GVP SCSI, several graphics cards in Zorro II mode) came later on the "Gateway! Volume 2" CD and are not part of Commodore's product.

Sources: Amiga Unix wiki, [Compatible hardware](https://www.amigaunix.com/doku.php/requirements), [Networking](https://www.amigaunix.com/doku.php/networking), [X11](https://www.amigaunix.com/doku.php/x11), [A2232](https://www.amigaunix.com/doku.php/a2232), [Tape](https://www.amigaunix.com/doku.php/tape-creation), [History](https://www.amigaunix.com/doku.php/history).

## SCSI numbers that are fixed

| Device | SCSI ID |
|---|---|
| Install tape | 4 |
| Hard disk to install on | 6 |

The install script has these numbers built in. It looks nowhere else for the tape.

Tape drives that work: the Commodore A3070; Caliper, Sankyo and Wangtek QIC-150 drives (Wangtek 5150ES and Sankyo CP-150SE checked by users); the Archive Viper 150 MB after typing `viper_kludge` at the first install prompt. The Tandberg TDC4120 does not work.

Sources: Amiga Unix wiki, [Installation](https://www.amigaunix.com/doku.php/installation) and [Tape](https://www.amigaunix.com/doku.php/tape-creation).

### What the tape driver asks for

Each time a program opens the tape, the kernel sends REQUEST SENSE and asks for 14 bytes. Two of them hold the state of the drive in the form of the older QIC-02 tape interface:

| Byte | Bit | Name | Meaning | What the kernel does |
|---|---|---|---|---|
| 8 | 6 | CNI | No cartridge in the drive | The open fails (error 6) |
| 8 | 4 | WRP | Write protected | An open for writing fails (error 30) |
| 9 | 3 | BOM | The tape stands at its beginning | It forgets the state of the tape and sets the density again (MODE SELECT) |

After every rewind the driver refuses all reads until an open has found BOM set. A drive that leaves the bit 0 can be read once, up to the first rewind; every read after that gives an I/O error, and no command reaches the drive.

This is why the choice of drive matters. The Wangtek drives have the bits. The Archive Viper has zeros there, and that fits the special word it needs.

The error report itself is given once. The drive forgets it when REQUEST SENSE has fetched it, or when the next command comes. The state bits are not part of the report: they always tell the state of the moment.

Sources: Wangtek 5525ES OEM manual, 63156-001, section 4.11.18 with figure 4-36; Wangtek 5150EQ OEM manual, 63046-001, section 4.8.1; Archive Viper Theory of Operation and Maintenance, 21981-001, section 5.6.3 (all on [bitsavers.org](https://bitsavers.org/pdf/)); SCSI-2, section 8.2.14; the tape driver of kernel 2.03, routines `ctopen` at `$AD58` and `machine` at `$B1FA` in the program part.

## Install media

Version 2.1 comes as:

| Medium | What |
|---|---|
| Boot floppy | The machine starts from it. |
| Root floppy | Asked for after the boot floppy. It holds the small file system the install script runs from. |
| Install tape | QIC cartridge, about 100 MB of data for version 2.1. A row of files written one after the other with a block size of 32 KB. The first file holds `Version` and `List`; `List` gives the order of the rest. Version 2.1 uses the high density tape device, earlier versions the low density one. |
| Patch disk | Floppy that brings 2.1 up to patch level 2a, with kernel 2.1c. It is a shell script with the packed files after it, read straight from the raw floppy. |

The wiki calls the floppies 720 KB. The image files it offers have the Amiga's normal size, 880 KB (901,120 bytes). What is on the floppies and on the tape, byte by byte, is on the page [Amiga Unix boot floppies and install tape](../file-formats/amiga-unix-tape.md).

Sources: Amiga Unix wiki, [Installation](https://www.amigaunix.com/doku.php/installation), [Tape](https://www.amigaunix.com/doku.php/tape-creation), [Patch disk](https://www.amigaunix.com/doku.php/patch-disk).

## How an install goes

Versions 2.01, 2.03 and 2.1 install the same way, each from its own boot floppy, root floppy and tape. Version 1.1 is older and different: see [Version 1.1](#version-11).

![Amiga Unix 2.1 is installed from its floppies and its tape: questions about keyboard, disk and packages, the packages one by one, the questions of the first start, and the first login](../assets/unix/install-tape.gif)

1. Start from the boot floppy. When `Insert floppy disk 2 (root file system) and press RETURN` appears, swap to the root floppy.
2. The kernel prints its version and the memory it found. With 2 MB of chip memory and 16 MB of fast memory it says `Graphics (chip) memory = 2097152` and `Total Unix memory = 16775168`.
3. Choose the keyboard from a list of 14 (12 is American, the default), then `install`. The other choice is `repair`.
4. `Insert UNIX installation tape and press RETURN.` The script looks for disks on the SCSI bus and names the one at ID 6 with its size.
5. Say how the disk is divided: megabytes for AmigaDOS (0 is proposed), for the root file system and for swap. The script takes 2 MB more for the boot partition and prints the partition table: `UNIX_Root`, `UNIX_Swap`, `UNIX_Boot`.
6. Choose the file system type of the root partition: `s5`, "Traditional UNIX file system", is the default; `ufs` is the Berkeley file system. The wiki says to take `ufs`.
7. Choose what to install: (1) the standard set, (2) everything on the tape, or (3) a list to pick from. In the list each package has `yes` or `no` in front; typing its name turns it, the total is counted again, and `GO` starts.
8. The script makes the file systems, winds the tape to and fro once, and prints `Installing` with the name of each package as it reads it. The manual says the standard install takes about an hour.
9. At the end of the tape two lines appear that look like errors: `tape ct4: blank check` and `dd: read error: No space left on device`. The script has read past the last file. It goes on with `Done reading tape`, winds the tape back and prints `Patching kernel...`.
10. When it says `The system is halted; you may reboot or turn off power.`, take out the floppy and the tape and restart the machine.

![The install script of version 2.01 after its questions: keyboard 12, a disk of 299 megabytes at SCSI id 6, 282 megabytes for the root file system, 15 for swap, file system type ufs, and the choice between the standard installation, everything on the tape and a custom selection](../assets/unix/unix-2.01-install.png)

### What differs between the versions

| | 2.01 | 2.03 | 2.1 |
|---|---|---|---|
| First line of the kernel | `AT&T Amiga Version 2.01` | `AT&T Amiga Version 2.03` | `AT&T Amiga (Unlimited) Version 2.1 0800430` |
| Proposed for a disk of 299 MB: root and swap | 282 and 15 | 267 and 30 | |
| Proposed for a disk of 449 MB: root and swap | | | 417 and 30 |
| Standard set | 69.1 MB | 64.2 MB | 67.4 MB |
| Everything on the tape | 148.2 MB | 184.6 MB | 296.7 MB |
| Tape device the script reads | low density | low density | high density |
| Questions of the first start | up to the monitor | up to the monitor | also X Windows on a colour card, and Netnews |

The swap partition of 2.01 is the smallest: with 16 MB of memory it is smaller than the memory.

The tape of 2.03 holds 25 packages:

![The package list of the tape of version 2.03 with every package switched on except gnusrc: 25 packages from the essential components (13.3 MB) to the X window source code (42.3 MB), 162.9 MB together](../assets/unix/unix-2.03-packages.png)

### The first start

The first start from the hard disk prints `date: bad conversion` and a date, then asks:

| Question | Default | Remark |
|---|---|---|
| `What is the nodename of this machine?` | `localhost` | |
| `What is this machine's network domain?` | `uucp` on 2.01, `.uucp` later | |
| `Do you want to create a small network hosts file with two addresses?` | `n` | It is asked also when no network card is fitted |
| `What timezone are you in?` | 47, `US/Eastern` | A list of 56. Central Europe is 16, `CET`, or 33, `MET` |
| `What is the current date (mmddyy)?` and `time (hhmm)?` | what the clock says | It cannot take a year after 1999. A fixed clock program is on the wiki |
| `Would you like to assign a password to all of the system accounts?` | `y` | Asks for the password twice. Without one anybody can log in as `root` |
| `Would you like to assign a password to the guest account?` | `y` on 2.01 and 2.03, `n` on 2.1 | |
| `Would you like to create a user account?` | `n` | |
| `Are you using an A2024 or Moniterm high resolution monitor?` | `n` | |
| `Do you wish to configure X Windows for a color graphics card?` | `n` | 2.1 only |
| `Do you wish to configure an X Windows login screen?` | `n` | Only after the patch disk |
| `Do you wish to configure Netnews for either local or networked operation?` | `n` | 2.1 only |

It then shows the answers, asks `Do you wish to change any of these?`, and goes on with `The system is coming up. Please wait.`, `Print services started.` and `The system is ready.` After that the login appears. `uname -a` answers `UNIX_System_V localhost 4.0 2.01 Amiga m68k` on 2.01 and the same with `2.03` on 2.03.

Stop the system with `shutdown -y -g0 -i0` before the machine is switched off. It ends with `The system is halted; you may reboot or turn off power.`

With everything on the tape of 2.1, about 310 MB of the disk are in use.

### The patch disk

The patch disk brings an installed 2.1 to patch level 2a. It wants 7 MB free on the hard disk.

1. Log in as `root`, put the floppy in, and type `sh /dev/dsk/fd0`. The script on the floppy copies itself to `/var/patch` (`Pre-loading /dev/dsk/fd0 into /var/patch/...`) and shows a text about what it does. It lists the packages it touches and says whether all of them are installed.
2. `Do you want to view the detailed list of changes?` The list is also in `/var/patch/changes`.
3. The script ends by saying that the patches must be put in at the single user run level. Take the floppy out and type `shutdown -iS`; `shutdown -y -g0 -iS` does it at once and without a question. `INIT: SINGLE USER MODE` appears, then a `#` prompt.
4. Type `/var/patch/apply`. It shows the text again and asks two things: whether it should build and install the new kernel right after the patches (`y`, unless the kernel configuration was changed by hand), and whether it should make a floppy that starts the machine with the old 2.1 kernel.
5. `Type go or quit:` After `go` it replaces the files, keeps the old ones in `/var/patch/old1`, rebuilds the index of the manual pages ("This will take a few minutes"), builds the new kernel and loads it into the boot partition of the hard disk.
6. It ends with `Changing /etc/motd Amiga Version to 2.1p2a.` Restart with `cd /` and `shutdown -i6`; `shutdown -y -g0 -i6` does it at once.

![The end of the patch run: the new kernel is built and loaded into the boot partition, the version text is changed to 2.1p2a, and the script says to restart with shutdown -i6](../assets/unix/patch-disk-applied.png)

The restarted system prints `Version 2.1c 0800430` in its first line and asks the questions of the first start once more, now with the one about an X Windows login screen. The passwords are not asked again when the answers are gone through a second time. After the login the system names itself `Amiga Version 2.1p2a`, and `uname -a` gives `4.0 2.1c 0800430`.

![After the patch disk: the questions of the first start with the new one about an X Windows login screen, the login of root, Amiga Version 2.1p2a, and uname with kernel 2.1c](../assets/unix/patch-disk-login.png)

### Version 1.1

Version 1.1 has two floppies, boot and root. Its install script is a shell script on the root floppy.

1. Start from the boot floppy. `Insert ROOT filesystem floppy and press RETURN.` appears; swap and press RETURN.
2. The kernel prints `UNIX(R) System V Release 4.0 AT&T Amiga Version 1.1` and two memory lines. On an Amiga 3000 with 16 MB of fast memory it says `Total real memory = 6291456`, which is 6 MB.
3. `Amiga Unix install script` lists the disks: `SCSI id 6` with its size.
4. `Do you want to reserve space for AmigaDOS? [y]`, then `Enter root filesystem size, in megabytes:`. For a disk of 299 MB it proposes 287, which leaves 10 MB for swap and 2 MB for the boot partition; 10 MB is the smallest swap space the script allows. It prints the partition table (`Unix_Root`, `Unix_Swap`, `Unix_Boot`).
5. `Insert Unix installation tape and press return:` The script reads ONE `cpio` archive from the tape at SCSI ID 4 (`cpio -icdmuB < /dev/rmt/4`). There is no keyboard list, no choice of file system and no choice of packages.
6. The script picks one of four kernels from the archive by the place of the machine's memory: `A2500unix`, `A3000unix`, `A3008unix` or `A3016unix`.

Without a tape the script prints `tape ct4: SCSI timeout`, `/dev/rmt/4: cannot open` and `Read from tape failed.`

CTRL and C during the script gives a shell on the floppy: `Running interactive shell:` and a `#` prompt. The floppy holds a small set of programs: in `/bin` `cat`, `chmod`, `cp`, `cpio`, `dd`, `expr`, `fsck`, `ln`, `ls`, `mkdir`, `mknod`, `mv`, `rm`, `sh`, `sleep`, `stty`, `swap` and `sync`; in `/etc` among others `mkfs`, `mount`, `umount`, `rdb` and `uadmin`. `cat /dev/machid` names the machine: `A3000 2 07000000`.

![Version 1.1 started from its two floppies on an Amiga 3000: the install script has found the disk, CTRL and C has opened a shell, and /dev/machid answers A3000 2 07000000](../assets/unix/unix-1.1-shell.png)

**Not known:** what is on the tape of version 1.1. No copy of it is known, so 1.1 cannot be installed today; it starts from its floppies and its shell works. A tape image would settle it.

Sources: Amiga Unix wiki, [Installation](https://www.amigaunix.com/doku.php/installation), [Patch disk](https://www.amigaunix.com/doku.php/patch-disk); the install script on the root floppy of version 1.1; versions 2.01, 2.03 and 2.1 installed from their floppies and tapes, the patch disk run on the installed 2.1, and version 1.1 started from its floppies, all on a model of an Amiga 3000 with a 68030, a 68882, Kickstart 2.04, 2 MB of chip memory and 16 MB of fast memory.

## Device names inside Amiga Unix

| Device | Name |
|---|---|
| Network card | `aen0` |
| Serial card ports, first card | `/dev/term/ql00` to `/dev/term/ql06` |
| Tape at SCSI ID 4 | `/dev/rmt/4` (low density), `/dev/rmt/4h` (high density); with `n` at the end the tape is not wound back after use |
| Floppy drive | `/dev/dsk/fd0` |

Sources: Amiga Unix wiki, [Networking](https://www.amigaunix.com/doku.php/networking), [A2232](https://www.amigaunix.com/doku.php/a2232), [Tape](https://www.amigaunix.com/doku.php/tape-creation), [Patch disk](https://www.amigaunix.com/doku.php/patch-disk).

## Versions

| Version | First line of the kernel | Media |
|---|---|---|
| 1.1 | `AT&T Amiga Version 1.1`, copyright Commodore-Amiga 1990 | Boot and root floppy. Tape: not known |
| 2.01 | `AT&T Amiga Version 2.01`, copyright 1990, 1991 | Boot floppy, root floppy, tape |
| 2.03 | `AT&T Amiga Version 2.03`, copyright 1990, 1991 | Boot floppy, root floppy, tape |
| 2.1 | `AT&T Amiga (Unlimited) Version 2.1 0800430`, copyright 1990, 1991, 1992 | Boot floppy, root floppy, tape |
| 2.1p2a | `Version 2.1c 0800430` | 2.1 with the patch disk. The last one |

The wiki also names versions 2.0 and 2.02.

**Not known:** the full list of versions with dates. Commodore's release notes would settle it.

Sources: the first lines each kernel prints; Amiga Unix wiki, [Compatible hardware](https://www.amigaunix.com/doku.php/requirements), [Patch disk](https://www.amigaunix.com/doku.php/patch-disk), [home page](https://www.amigaunix.com/doku.php/home).

## Background

- The code is based on AT&T's System V Release 4 for the 3B2 computer, not on the 68000 version, according to people quoted on the wiki.
- Amiga Unix does not run AmigaOS programs and makes little use of the Amiga's picture and sound chips.
- Commodore stopped supporting it before the company closed in 1994.

Source: Amiga Unix wiki, [History](https://www.amigaunix.com/doku.php/history).

## Manuals

"Learning Amiga Unix", "Installing Amiga Unix" and "Using Amiga Unix" are Commodore's manuals. The wiki's [box and manuals page](https://www.amigaunix.com/doku.php/boxed) links to scans. See also [Manuals](../reference/manuals.md).

## What a model of the machine must get right

What Unix asks of the processor is on the page [Amiga Unix on more Amigas](amiga-unix-amigaux.md#what-a-model-of-the-machine-must-get-right). The rest, for Commodore's own version:

- A 68030 or 68020 with a working MMU and FPU (the wiki's set-up: 68030 with MMU and 68882).
- The SCSI controller with a disk at ID 6 and a tape drive at ID 4. The tape must behave as a tape: files one after the other, 32 KB blocks, winding back.
- The tape drive must tell where its tape stands, see [What the tape driver asks for](#what-the-tape-driver-asks-for). Without that, the install stops with `can't read index from tape`.
- A 68030 whose freeze bits in CACR can be read back, see [How Kickstart tells them apart](../chips/mc68000-family/index.md#how-kickstart-tells-them-apart).
- 4 to 16 MB of fast memory at the place an Amiga 3000 has it.
- For a network: the A2065. For colour X: the A2410. For terminals: the A2232.

## Sources

- Amiga Unix wiki, [amigaunix.com](https://www.amigaunix.com/): home page, Compatible hardware, Installation, Creating an installation tape, Networking, A2232, X11, Patch disk, History, Box and manuals.
