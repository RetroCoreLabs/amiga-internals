# Software for the PowerPC Amigas

What runs on the [PowerPC Amigas](index.md), what each system needs from the hardware, how it is loaded, and where it can be had.

## Overview

| Software | Machines | Price |
|---|---|---|
| PowerUP (`ppc.library`) | CyberStorm PPC, BlizzardPPC | Free |
| WarpOS (`powerpc.library`) | The same; PCI cards with SonnetAmiga | Free |
| AmigaOS 4 | Classic cards, AmigaOne, Pegasos II, Sam, X1000, X5000, A1222 | Must be bought, a version for each machine |
| MorphOS | Pegasos, Efika, Sam460ex, X5000, Mirari, some Apple computers; old versions on the classic cards | 79 euro for one computer, 49 euro for Efika and Sam460. The one for classic cards is free |
| Linux | All | Free |
| NetBSD | Classic cards | Free |

## PowerUP and WarpOS

Both run beside the normal 68k AmigaOS 3. The 68k stays the main processor. A program has parts for the 68k and parts for the PowerPC, and the two kernels pass tasks and messages between them.

| | PowerUP | WarpOS (WarpUp) |
|---|---|---|
| Made by | Ralph Schmidt for phase5 | Sam Jordan, Haage & Partner |
| Year | 1997 | 1997, last version 2007 |
| Library | `ppc.library` | `powerpc.library` |
| Program format | ELF | Amiga hunk format with PowerPC parts |
| Where it lives | In the flash ROM of the card, newer versions on disk | On disk |

Source: Wikipedia, [PowerUP](https://en.wikipedia.org/wiki/PowerUP_(accelerator)) and [WarpOS](https://en.wikipedia.org/wiki/WarpOS).

What they need from the hardware:

- Both processors must see the same memory at the same addresses.
- The registers for interrupts between the processors, see [PowerUP card logic](../../expansion/cards/powerup-logic.md#interrupts).
- The memory unit of the PowerPC. WarpOS uses it.
- Cache clearing at each change of processor. This is slow, and programs try to change seldom.

Only one of the two kernels can have the PowerPC. On the BlizzardPPC the PowerUP kernel starts from the flash by itself and has to be removed before WarpOS runs.

Where to get them:

| What | Where |
|---|---|
| PowerUP developer kit, version 46.19 | Aminet, [misc/os/ppc-dev-4619](http://aminet.net/package/misc/os/ppc-dev-4619) |
| Flash updates 44.69 and 44.71 | Aminet, [driver/other/FlashUpdates-09042000](http://aminet.net/package/driver/other/FlashUpdates-09042000) and [FlashUpdates-26042002](http://aminet.net/package/driver/other/FlashUpdates-26042002) |
| Fix for the WarpOS library | Aminet, [util/libs/PowerPCLibFix](http://aminet.net/package/util/libs/PowerPCLibFix) |
| WarpOS itself | It was given away free of charge (Wikipedia). A place that still has the full package was not found |

## AmigaOS 4

### Versions

| Version | When | Machines |
|---|---|---|
| Pre-release | April 2004 | AmigaOne, for developers |
| 4.0 | December 2006 | AmigaOne; November 2007 for the classic cards |
| 4.1 | September 2008 | AmigaOne, Sam440ep, later the others |
| 4.1 Final Edition, Update 3 | 18 October 2025 | All |

Source: [Wikipedia, AmigaOS 4](https://en.wikipedia.org/wiki/AmigaOS_4). The kernel, the Kickstart folder and some drivers differ from machine to machine; nearly all the rest is the same.

It is sold for one machine at a time by [Hyperion Entertainment](https://www.hyperion-entertainment.com/) and by dealers.

### Starting AmigaOS 4

On a machine without a 68k the steps are:

1. The firmware sets up memory, PCI and the graphics card, and reads the first program from disk.
2. A loader (`amigaboot.of`, the SLB, or a command in the firmware) looks for a partition with the file `Kickstart/Kicklayout`.
3. It reads the kernel files named there into memory.
4. It jumps to the first file.

`Kicklayout` is a text file. Each `LABEL` line starts a set, which can be shown in a menu. The one `EXEC` line names the kernel loader. Each `MODULE` line names one more file. A line that starts with `;` is a remark. Source: [BBoot, boot_aos.c lines 136 to 192](https://github.com/derfsss/bboot/blob/2450f44d9df965df55119ae9200546b872f0d31c/boot_aos.c#L136-L192).

!!! info "Not in the Commodore documents"
    The jump was measured on an X5000 and is the same in two independent loaders. The first file is entered at its first byte, and it can be at any address.

    | Register | What it holds |
    |---|---|
    | r1 | A stack |
    | r3 | Address of the text `AmigaOS4` |
    | r4 | Address of the list of files |
    | r5 | Address of the board data |
    | r6 | Address of the command line |

    The list is a normal Exec list with the short head (MinList). Each file has an entry of 36 bytes:

    | Offset | Size | What it is |
    |---|---|---|
    | 0, 4 | 4 each | Next and previous entry |
    | 8 | 4 | Address of the file name |
    | 12 | 4 | Address of options, or 0 |
    | 16 | 2 | 1 for the EXEC file, 2 for a MODULE |
    | 18 | 2 | Always 3 |
    | 20, 24 | 4 each | For the loader's own use |
    | 28 | 4 | Address of the file in memory |
    | 32 | 4 | Its size |

    The memory from $01000000 to $010078A4 must be free: the kernel loader copies itself there.

    Source: [U-Boot for the X5000, booting-amigaos.md lines 66 to 118](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/docs/booting-amigaos.md#L66-L118), [BBoot, boot_aos.c lines 14 to 42](https://github.com/derfsss/bboot/blob/2450f44d9df965df55119ae9200546b872f0d31c/boot_aos.c#L14-L42).

The board data is the one of U-Boot, and it differs from machine to machine. On the X5000 it is 72 bytes long:

!!! info "Not in the Commodore documents"
    | Offset | What it is |
    |---|---|
    | 0, 4 | Start and size of memory |
    | 44, 48 | Clock of the processor and of the bus, in Hz |
    | 52 | Speed of the serial port |
    | 60 | $12345678 |
    | 64, 66 | Version 0 and length 72, two bytes each |
    | 68 | Address of a device tree with the processors and the memory |

    Source: [U-Boot for the X5000, booting-amigaos.md lines 120 to 160](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/docs/booting-amigaos.md#L120-L160).

What AmigaOS takes over from the firmware and does not set up itself:

- The addresses and interrupt numbers of all PCI cards. Linux and MorphOS look for them on their own; AmigaOS does not: [BBoot, README.rst lines 29 to 36](https://github.com/derfsss/bboot/blob/2450f44d9df965df55119ae9200546b872f0d31c/README.rst#L29-L36).
- On the AmigaOne, one routine in the boot ROM, see [AmigaOne](../amigaone/index.md#firmware).
- On the Pegasos II, the calls of the Open Firmware, see [Pegasos](../pegasos/index.md#firmware).
- On the Sam460ex, the timer tick, the interrupt polarity and the table of address translations, see [Sam460ex](../sam460ex/index.md#start-up).

The start program [BBoot](https://zero.eik.bme.hu/~balaton/qemu/amiga/aos_bboot.html) does all this without any firmware, for emulated AmigaOne and Pegasos II machines. Its source is a good list of what the kernel wants.

### On a classic Amiga

1. The machine starts from its normal Kickstart, version 3.0 or later, on the 68k.
2. AmigaOS 4 starts from disk on the 68k, resets the machine and changes to the PowerPC: [WinUAE, winuaechangelog.txt line 1263](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L1263).
3. The 68k is turned off early in the start. From then on all runs on the PowerPC, with the custom chips. Zorro and other old cards can still use their 68k drivers.

Source for steps 1 and 3: [*AmigaOS 4 on classic hardware*, IntuitionBase, October 2004](https://intuitionbase.com/articles/amigaos4-classic-hardware), written about a test version. The register writes that do step 3 are on [PowerUP card logic](../../expansion/cards/powerup-logic.md#reset-and-start-up-order), as seen in NetBSD and Linux.

It needs an Amiga 1200, 3000 or 4000 with a CyberStorm PPC or BlizzardPPC and about 700 MB of disk. A graphics card is advised, but AGA works. It needs 128 MB of memory. It can be bought as a download. The maker says that WinUAE and FS-UAE are not supported: [Hyperion](https://www.hyperion-entertainment.com/).

## MorphOS

- On the **classic cards**: versions up to 1.4.5 (Wikipedia gives August 2005 in its table and February 2006 in its text). Free. Without registering, which is also free, it slows down after each two hours. It starts from a running AmigaOS 3 and uses parts of it.
- On **whole machines**: version 2.0 (2008) and later. The newest is 3.22, December 2026. The [MorphOS site](https://morphos-team.net/) gives a CD image free of charge. Without a licence it has all functions, but slows down after 30 minutes until the next restart. A licence is for one computer.

Source: [Wikipedia, MorphOS](https://en.wikipedia.org/wiki/MorphOS); [MorphOS questions and answers](https://morphos-team.net/faq).

It scans and sets up the PCI cards itself, and so needs less from the firmware than AmigaOS: [BBoot, README.rst lines 29 to 36](https://github.com/derfsss/bboot/blob/2450f44d9df965df55119ae9200546b872f0d31c/README.rst#L29-L36). Machines: [hardware list](https://morphos-team.net/hardware).

## Linux and NetBSD

| System | Machine | Where |
|---|---|---|
| Linux, the "APUS" port | Classic cards | In the Linux kernel up to the 2.6 series, folder `arch/ppc`: [Linux 2.6.22, apus_setup.c lines 1 to 40](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_setup.c#L1-L40) |
| NetBSD/amigappc | Classic cards | [NetBSD, machdep.c](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c) |
| Linux | AmigaOne | Still in the kernel: [Linux, setup.c](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/amigaone/setup.c). Old Debian disks at [SourceForge](https://sourceforge.net/projects/amigaone-linux/files/debian-installer/) |
| Linux | Pegasos I and II | Still in the kernel, part "chrp". Debian 8.11 starts on the Pegasos II |
| Linux | Sam440ep | Still in the kernel: [Linux, sam440ep.dts](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/boot/dts/sam440ep.dts) |
| Linux | X1000 | Still in the kernel, part "pasemi": [Linux, setup.c](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/pasemi/setup.c) |
| Linux | Efika | Still in the kernel: [Linux, efika.c](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/52xx/efika.c) |

Linux is the best first system for testing a new machine: it is free, its source is open, and it prints what it finds on the serial port.

## State of the emulators

| Emulator | Machine | What runs |
|---|---|---|
| WinUAE, FS-UAE | Classic Amiga with CyberStorm PPC or BlizzardPPC | AmigaOS 4.1: [WinUAE, winuaechangelog.txt line 341](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L341). WarpOS seemed to work from the first version on: [WinUAE, winuaechangelog.txt line 7949](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L7949). A later version made PowerUP work as well: [WinUAE, winuaechangelog.txt line 7900](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L7900). MorphOS was not checked |
| QEMU `amigaone`, from version 8.2 | AmigaOne XE | AmigaOS 4, Linux |
| QEMU `pegasos2`, from version 6.1 for MorphOS, 8.0 for AmigaOS | Pegasos II | AmigaOS 4, MorphOS, Linux |
| QEMU `pegasos1`, from version 10.2 | Pegasos I | MorphOS, Linux |
| QEMU `sam460ex`, from version 3.0 for AmigaOS | Sam460ex | AmigaOS 4. MorphOS starts only with older versions: the page used here recommends one before 8.1, because the fault is also in late versions of 8.1 |
| QEMU `mac99` | Apple PowerMac G4 | MorphOS, with faults in USB and network |
| Emu68, for the PiStorm card | Classic Amiga | PowerPC work started in February 2026, not usable yet ([Generation Amiga](https://www.generationamiga.com/2026/02/11/emu68-alpha-update-marks-major-step-forward-in-emulator-performance/)) |

Source: [QEMU for Amiga systems](https://qmiga.codeberg.page/); [MorphOS in QEMU](https://zero.eik.bme.hu/~balaton/qemu/amiga/); QEMU's own [documentation](https://www.qemu.org/docs/master/system/ppc/amigang.html). The WinUAE cards use the PowerPC part of QEMU for the processor: [WinUAE, ppc.cpp lines 507 to 526](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ppc/ppc.cpp#L507-L526).

AmigaOS 4 for the AmigaOne and the Pegasos II has no driver on its CD for the graphics card that QEMU gives by default. A driver and a newer kernel have to be added: [BBoot page](https://zero.eik.bme.hu/~balaton/qemu/amiga/aos_bboot.html).

## Not known

| What | What would settle it |
|---|---|
| The exact start of AmigaOS 4 on a classic card, file by file | Reading the start program on the CD |
| Where the full WarpOS package can be had today | A search in old CD archives |
| How WarpOS and PowerUP use each register | A trace of an emulated machine |

## Sources

- U-Boot for the X5000, QEMU and BBoot at the lines linked above. Read.
- Wikipedia articles linked above. Used for dates and prices.
- IntuitionBase, Hyperion, MorphOS and QEMU pages linked above. Read.
