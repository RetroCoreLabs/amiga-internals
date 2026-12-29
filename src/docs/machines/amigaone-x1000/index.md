# AmigaOne X1000

A large PowerPC machine for AmigaOS 4, ordered by A-EON Technology and designed by Varisys (both in Britain). It was shown in June 2010 and sold from January 2012 with AmigaOS 4.1 Update 5. The board is called "Nemo"; the sold boards are revision 2.1. Source: [Wikipedia, AmigaOne X1000](https://en.wikipedia.org/wiki/AmigaOne_X1000); *AmigaONE X1000 Quick Start Guide*.

Its processor, the PA6T-1682M by P.A. Semi, comes from a company that Apple bought in April 2008. The chip was still made after that, but not developed further ([Wikipedia, PWRficient](https://en.wikipedia.org/wiki/PWRficient)). There is no public technical manual of the board: the *Technical Reference Manual* was only on the AmigaOS CD that came with the machine. This page has what other sources give.

## What is on the board

| Part | Detail |
|---|---|
| Size | ATX |
| Processor | P.A. Semi PA6T-1682M, two 64-bit cores, 1.8 GHz |
| Memory | Four DDR2 sockets, 1.8 V, 800 MHz type |
| South bridge | ATI SB600 |
| Second processor | XMOS XS1-L2 at 500 MHz, called "Xena" |
| PCI Express | Two long slots (one with 16 lanes, or two with 8), and small slots with one lane |
| Xorro slot | A slot in the form of PCI Express x8 that carries the pins of the Xena chip |
| PCI | Two slots, 32 bits, 33 MHz, 5 V |
| Disk | Four SATA, one IDE, one CompactFlash |
| USB | Eight USB 2.0 ports at the back, two inside |
| Network | One gigabit port, in the processor chip |
| Sound | 7.1 channel HD audio |
| Serial | Two RS-232, on pins inside |
| Graphics | None on the board. It was sold with a Radeon HD 4650 |

Source: *Quick Start Guide*, first edition, December 2011; [AmigaOS wiki](https://wiki.amigaos.net/wiki/AmigaOne_X1000); [IntuitionBase](https://intuitionbase.com/system/amigaone-x1000).

The sources do not agree on the number of one-lane slots. The guide counts three, one of them in line with the Xorro slot. IntuitionBase and Wikipedia count two.

The first machines had a PCI sound card and a PCI network card in them, because AmigaOS had no drivers for the ones on the board. Source: *Quick Start Guide*, page 6.

## Block diagram

This is put together from the lists above and from the Linux source. It is not the maker's drawing.

```mermaid
flowchart LR
    CPU["PA6T-1682M<br/>two cores, memory control<br/>PCI Express, network, serial"]
    RAM["Four DDR2 sockets"]
    ROM["SPI flash<br/>CFE firmware"]
    PLD["Programmable chip<br/>on the local bus"]
    XENA["XMOS XS1-L2<br/>Xena"]
    XORRO["Xorro slot"]
    PCIE["PCI Express slots"]
    CF["CompactFlash"]
    SB["ATI SB600<br/>bus 5"]
    IO["SATA, IDE, USB<br/>sound, clock, PCI slots"]
    CPU <--> RAM
    CPU <--> ROM
    CPU <--> PLD
    CPU <--> XENA
    XENA <--> XORRO
    CPU <--> CF
    CPU <--> PCIE
    CPU <--> SB
    SB <--> IO

    classDef cpu fill:#1565C0,stroke:#90CAF9,stroke-width:2px,color:#fff
    classDef mem fill:#2E7D32,stroke:#A5D6A7,stroke-width:2px,color:#fff
    classDef disk fill:#7B1FA2,stroke:#CE93D8,stroke-width:2px,color:#fff
    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    classDef bus fill:#455A64,stroke:#B0BEC5,stroke-width:2px,color:#fff
    classDef out fill:#AD1457,stroke:#F48FB1,stroke-width:2px,color:#fff
    class CPU cpu
    class RAM mem
    class ROM,CF disk
    class PLD,XENA,SB chip
    class XORRO,PCIE bus
    class IO out
```

## Known addresses

| Address | What it is | Source |
|---|---|---|
| $E0000000, 256 MB | PCI configuration of every bus. Address = bus x $100000 + device and function x $1000 + register | [Linux, pci.c lines 26 to 44](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/pasemi/pci.c#L26-L44), [Linux, pci.c lines 235 to 239](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/pasemi/pci.c#L235-L239) |
| $E00A3000 | Network port, in the same space | AmigaOS wiki |
| $F0000000 | CompactFlash | AmigaOS wiki |
| $F5000007 | Writing 1 here presses the power button of the SB600, which turns the machine off | [Linux, setup.c lines 66 to 73](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/pasemi/setup.c#L66-L73) |
| $FC101100 | Writing $06000000 here restarts the machine | [Linux, setup.c lines 56 to 64](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/pasemi/setup.c#L56-L64), [Linux, setup.c lines 150 to 153](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/pasemi/setup.c#L150-L153) |
| $FCFF03F8 | Serial port, 16550 type | AmigaOS wiki |
| $FFE00000, 2 MB | Flash ROM: 1 MB for the operating system, 1 MB for the start program | AmigaOS wiki |

I2C channel 0 has a 24LC128 memory at $57 and a TMP423 heat sensor at $4C. The clock is in the SB600, at the old PC ports $70 and $71. Source: AmigaOS wiki, list of devices printed by the firmware; [Linux, setup.c lines 75 to 85](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/pasemi/setup.c#L75-L85).

## Interrupts

!!! info "Not in the Commodore documents"
    The PA6T has an OpenPIC interrupt controller inside. The SB600 has the old 8259 pair of a PC. The 8259 reports to input 3 of the OpenPIC, active high.
    Source: [Linux, setup.c lines 207 to 237](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/pasemi/setup.c#L207-L237).

    The SB600 sits on bus 5, behind a PCI Express port of the processor. Linux tells that port to ignore errors while it looks for devices there.
    Source: [Linux, pci.c lines 133 to 146](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/pasemi/pci.c#L133-L146).

## Start-up

The firmware is CFE, a [start program by Broadcom](https://en.wikipedia.org/wiki/Common_Firmware_Environment). It has a command line and a menu made of settings called `MENU_x_LABEL` and `MENU_x_COMMAND`. A typical command:

`boot -fs=amigafs ide0.0:amigaboot.of`

CFE can read ISO 9660, FFS, ext2 and FAT. It must be told which. It starts only from SATA plugs 0 and 2. The program `amigaboot.of` then looks on all disks for a partition with AmigaOS and loads the kernel files. Source: [AmigaOS wiki](https://wiki.amigaos.net/wiki/AmigaOne_X1000).

## Operating systems

- AmigaOS 4.1 from Update 5.
- Linux. The kernel has a setting for the "Nemo" board.
- MorphOS does not list it ([hardware list](https://morphos-team.net/hardware)).

## In emulators

No emulator of this machine was found.

## Not known

| What | What would settle it |
|---|---|
| Registers of the PA6T | Its manual. No public copy was found |
| Registers of the programmable chip | The board's *Technical Reference Manual* |
| How the Xena chip appears in the memory map | The same |
| Largest memory: 8 GB or 16 GB, sources differ | The same |
| Source of the CFE version on the board | Not found in public |

## Sources

- A-EON, *AmigaONE X1000 Quick Start Guide*, first edition, December 2011: <https://intuitionbase.com/sites/default/files/2024-08/x1000_quickstartguide.pdf>. Read.
- *AmigaOne X1000*, AmigaOS documentation wiki: <https://wiki.amigaos.net/wiki/AmigaOne_X1000>. Read.
- Linux source at the lines linked above. Read.
- Wikipedia, *AmigaOne X1000*. Used for history.
