# Amigas with a PowerPC

In 1997 the first cards appeared that put a PowerPC processor beside the 68k in a classic Amiga. From 2002 on, whole machines followed that have only a PowerPC. This page lists all that were found, compares them, and says how well each is documented.

There are two very different kinds:

- **A classic Amiga with a PowerPC card.** All the custom chips are there. The 68k starts the machine, and both processors use the same memory.
- **A PC-style board with a PowerPC.** It has PCI or PCI Express slots, IDE or SATA and USB, and no custom chip. It is an Amiga because AmigaOS 4 or MorphOS runs on it. Old Amiga programs run through a 68k emulator inside the operating system.

```mermaid
flowchart LR
    CLASSIC["Classic Amiga<br/>1200, 3000, 4000"]
    CARD["PowerPC card, 1997 on<br/>CyberStorm PPC, BlizzardPPC"]
    SOFT1["PowerUP, WarpOS<br/>MorphOS 1.4, AmigaOS 4"]
    NB["Board with north and south bridge<br/>AmigaOne, Pegasos, X1000"]
    SOC["Board with all in one chip<br/>Sam, X5000, A1222, Efika, Mirari"]
    SOFT2["AmigaOS 4, MorphOS<br/>Linux"]
    CLASSIC --> CARD --> SOFT1
    NB --> SOFT2
    SOC --> SOFT2

    classDef cpu fill:#1565C0,stroke:#90CAF9,stroke-width:2px,color:#fff
    classDef bus fill:#455A64,stroke:#B0BEC5,stroke-width:2px,color:#fff
    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    classDef disk fill:#7B1FA2,stroke:#CE93D8,stroke-width:2px,color:#fff
    class CLASSIC cpu
    class CARD bus
    class NB,SOC chip
    class SOFT1,SOFT2 disk
```

The X1000 is between the two: memory control is in the processor chip, but it has a south bridge.

## All of them

| Name | Years | Processor | Main chips | Systems |
|---|---|---|---|---|
| [CyberStorm PPC](../../expansion/cards/cyberstorm-ppc.md), for the 3000 and 4000 | 1997 on | 604e, 150 to 233 MHz, with 68040 or 68060 | Own logic, 53C770 SCSI | PowerUP, WarpOS, AmigaOS 4, MorphOS up to 1.4.5, NetBSD, old Linux |
| [BlizzardPPC](../../expansion/cards/blizzard-ppc.md), for the 1200 | 1998 on | 603e, 160 to 240 or 250 MHz, with 68040 or 68060 | Own logic, 53C710 SCSI | The same |
| [Cards on a PCI board](../../expansion/cards/pci-powerpc.md) (Sonnet and others) | Made for other computers | G3, G4, e300 | Varies | WarpOS programs only |
| [AmigaOne SE](../amigaone/index.md) | 2002 to 2004 | 750CXe, 600 MHz | Articia S, VT82C686B | AmigaOS 4, Linux |
| [AmigaOne XE](../amigaone/index.md) | 2003 to 2004 | G3 or G4 module | The same | The same |
| [Micro-A1-C](../amigaone/index.md) | 2004 to 2005 | G3 module, 800 MHz | The same, with Radeon 7000 | The same |
| [Pegasos I](../pegasos/index.md) | On sale in 2003; first year not checked | 750CXe | Articia S, VT8231 | MorphOS, Linux |
| [Pegasos II](../pegasos/index.md) | 2004 to 2006 | 750CXe 600 MHz, MPC7447 1 GHz | MV64361, VT8231 | MorphOS, AmigaOS 4.1, Linux |
| [Efika 5200B](other-boards.md#efika-5200b) | Up to 2007 | MPC5200B, 400 MHz | All in one chip | MorphOS, Linux |
| [Sam440ep, Sam440ep-flex](../sam440ep/index.md) | 2007 on | 440EP, 533 to 800 MHz | All in one chip, SiI3114 | AmigaOS 4.1, Linux |
| [Sam460ex, cr, LE, AmigaOne 500](../sam460ex/index.md) | 2010 on | 460EX, up to 1.15 GHz | All in one chip, SM502 on the ex | AmigaOS 4.1, MorphOS, Linux |
| [AmigaOne X1000](../amigaone-x1000/index.md) | 2012 to 2015 | PA6T-1682M, two cores, 1.8 GHz | SB600, XMOS | AmigaOS 4.1, Linux |
| [AmigaOne X5000](../amigaone-x5000/index.md) | 2016 on | P5020 2.0 GHz or P5040 2.2 GHz | All in one chip, XMOS | AmigaOS 4.1, MorphOS, Linux |
| [AmigaOne A1222, A1222+](../a1222/index.md) | 2024 on | P1022, two cores, 1.2 GHz | All in one chip | AmigaOS 4.1, Linux |
| [Mirari](other-boards.md#mirari) | 2025 on | T1042, four cores, 1.4 GHz | All in one chip | MorphOS, Linux |
| [Apple computers with G4 and G5](other-boards.md#apple-computers) | Up to 2006 | G4, G5 | Apple's own | MorphOS |

The sources are on each page.

Never sold, or no proof of sale found:

| Name | What it was |
|---|---|
| Blizzard 2604e, BrainStormer, CyberStorm G3 and G4, joeCARD, SharkPPC, AmigaOne-1200 and -4000 | Cards for classic Amigas, see [Other PowerPC cards](../../expansion/cards/pci-powerpc.md#announced-not-sold) |
| Micro-A1-I | A smaller AmigaOne with gigabit network, see [AmigaOne](../amigaone/index.md) |
| AmigaOne X3500 | An X5000 with the P3041, see [X5000](../amigaone-x5000/index.md) |
| Power Amiga | Machines with the 604e that Amiga Technologies announced in November 1995 ([Wikipedia, PowerUP](https://en.wikipedia.org/wiki/PowerUP_(accelerator))) |

## Processor families

The processors are not the same. The differences matter most for the kernel of an operating system, which must handle the memory unit.

| Family | Used in | Memory unit | Floating point | AltiVec |
|---|---|---|---|---|
| 603e | BlizzardPPC | BAT registers, segments, table search done by software | Normal | No |
| 604e | CyberStorm PPC | BAT registers, segments, table search done by the chip | Normal | No |
| 750 (G3) | AmigaOne, Pegasos | The same as the 604e | Normal | No |
| 7400, 7447, 7457 (G4) | AmigaOne, Pegasos II | The same as the 604e | Normal | Yes |
| 440 | Sam440ep, Sam460ex | Book E: 64 translations filled by software | Normal | No |
| e300 | Efika | As the 603e | Normal | No |
| PA6T | X1000 | 64-bit. The type was not checked | Normal | Yes |
| e5500 | X5000, Mirari | Book E type, 64-bit | Normal | No |
| e500v2 | A1222 | Book E type | **None.** SPE instructions in its place | No |

Source for the memory unit: [QEMU, cpu_init.c lines 3320 to 3352](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/target/ppc/cpu_init.c#L3320-L3352) (603e), [QEMU, cpu_init.c lines 3366 to 3399](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/target/ppc/cpu_init.c#L3366-L3399) (e300), [QEMU, cpu_init.c lines 3468 to 3500](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/target/ppc/cpu_init.c#L3468-L3500) (604e), [QEMU, cpu_init.c lines 3846 to 3878](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/target/ppc/cpu_init.c#L3846-L3878) (750CX), [QEMU, cpu_init.c lines 4469 to 4506](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/target/ppc/cpu_init.c#L4469-L4506) (7450, the family of the 7447 and 7457), [QEMU, cpu_init.c lines 2366 to 2437](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/target/ppc/cpu_init.c#L2366-L2437) (440EP, 460EX), [QEMU, cpu_init.c lines 3077 to 3107](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/target/ppc/cpu_init.c#L3077-L3107) (e500v2), [QEMU, cpu_init.c lines 3168 to 3203](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/target/ppc/cpu_init.c#L3168-L3203) (e5500). For floating point and AltiVec also Wikipedia: [e500](https://en.wikipedia.org/wiki/PowerPC_e500), [e5500](https://en.wikipedia.org/wiki/PowerPC_e5500), [PWRficient](https://en.wikipedia.org/wiki/PWRficient).

## How well each is documented

| Machine | Good sources | What is missing |
|---|---|---|
| Classic cards | Three independent programs that use the hardware: WinUAE, NetBSD and Linux | Any document by phase5 on its logic |
| AmigaOne SE, XE, Micro | User manuals, source of an early firmware, Linux and QEMU, data sheet of the south bridge | The Articia S data book |
| Pegasos II | Full schematics, manual, data sheet of the VT8231, Linux and QEMU | A public copy of the full MV64361 manual, source of the firmware |
| Sam440ep | Full schematics, data sheet of the 440EP | The programmable chip |
| Sam460ex | Source of the firmware, QEMU | Schematics, the programmable chip |
| X1000 | Linux | Manual of the PA6T, the board's own manual |
| X5000 | U-Boot, manuals by NXP | The board's own manual (needs an account) |
| A1222 | The board's own manual is public; notes on the firmware | Real clock settings |

## For somebody who wants to build an emulator

- **Fewest unusual chips:** the AmigaOne. Its parts are a PC south bridge and one odd north bridge of which few registers are needed. QEMU runs AmigaOS 4 and Linux on it.
- **Best paper:** the Pegasos II. It also runs both AmigaOS 4 and MorphOS.
- **Free firmware:** the Sam460ex, with the price of a processor of another family and many parts inside its chip.
- **Free software:** the classic cards. PowerUP and WarpOS cost nothing. But a complete Amiga 1200 or 4000 must work first, and two processors must share it.
- **The others** (X1000, X5000, A1222) have large chips with thousands of registers and no emulator to compare with.

What each system needs from the hardware, and how it is loaded, is on [Software for the PowerPC Amigas](software.md).

## Pages

- [Software for the PowerPC Amigas](software.md)
- [Other boards: Efika, Mirari and Apple computers](other-boards.md)
- [PowerUP card logic](../../expansion/cards/powerup-logic.md)
- [CyberVision PPC, BlizzardVision PPC and G-REX](../../expansion/cards/cybervision-ppc.md)

## Sources

- The pages linked above, each with its own sources.
- Wikipedia articles [AmigaOne](https://en.wikipedia.org/wiki/AmigaOne), [Genesi Pegasos](https://en.wikipedia.org/wiki/Genesi_Pegasos), [PowerUP](https://en.wikipedia.org/wiki/PowerUP_(accelerator)). Used for years.
- AmigaOS, [supported hardware](https://www.amigaos.net/content/72/supported-hardware); MorphOS, [hardware list](https://morphos-team.net/hardware). Read.
