# Other PowerPC cards for the classic Amigas

Only two PowerPC cards made for the classic Amigas are known to have been sold: the [CyberStorm PPC](cyberstorm-ppc.md) and the [BlizzardPPC](blizzard-ppc.md). This page lists the rest: PowerPC cards made for other computers that were made to work on a PCI board in an Amiga, and cards that were announced and never sold.

## Cards for other computers, on a PCI board

A free program library, [SonnetAmiga](https://github.com/Sakura-IT/SonnetAmiga), runs WarpOS programs on PowerPC cards that sit in a PCI slot of an Elbox Mediator board. The PowerPC works out of its own memory on its card; the 68k runs AmigaOS as before.

| Card | Processor and bridge | Memory |
|---|---|---|
| Sonnet Crescendo 7200 | The PCI card for the Power Macintosh 7200. Processor and clock vary | 168-pin FPM modules on the card, up to 128 MB, or 256 MB with a Voodoo 3 |
| Force PowerPMC-250 | MPC7410 | Tested with 256 MB on the card |
| Motorola PrPMC800, PrPMC815 | Harrier bridge chip | 128, 256 or 512 MB on the card |
| Killer NIC M1 | e300 core at 400 MHz | 64 MB |
| Killer NIC K1 | e300 core at 333 MHz | 64 MB |

What it needs: an Amiga 3000, 3000T, 4000 or 4000T; a Mediator with 3.3 V in its PCI slots; a Voodoo 3, 4 or 5 or a Radeon 9200; the pci.library by Elbox, version 13.8 or later. The makers call it beta. Its powerpc.library must not be mixed with the one from WarpUp. Source: [SonnetAmiga, README.md lines 1 to 114](https://github.com/Sakura-IT/SonnetAmiga/blob/34077367f68847729bc079d67167da38dfdeee96/README.md#L1-L114).

This library does not give a machine that AmigaOS 4 or MorphOS can start on. Its aim is to be compatible with the powerpc.library of WarpOS, and nothing else is claimed.

## Announced, not sold

| Name | Maker | What was said | What became of it |
|---|---|---|---|
| Blizzard 2604e | phase5 | For the Amiga 1500 and 2000. 604e at 150 to 200 MHz, 68040 or 68060, up to 128 MB of 64-bit memory, Wide Ultra SCSI, slot for the CyberVision PPC. [Press release, 12 May 1997](https://cucug.org/amiga/aminews/1997/970514-phase5.html) | Only a prototype, says [Wikipedia, PowerUP](https://en.wikipedia.org/wiki/PowerUP_(accelerator)) |
| BrainStormer | Haage & Partner's list names no maker here | A G3 board without a 68k. A working title. [Haage & Partner page on an Amiga Format disc, January 2000](https://discmaster.textfiles.com/file/1060/Amiga%20Format%20CD49%20%282000-01-17%29%28Future%20Publishing%29%28GB%29%28Track%201%20of%203%29%5B%21%5D%5Bissue%202000-02%5D.iso/-websites-/haage/ppc/hardware-e.htm) | No proof of sale found |
| CyberStorm G3 and G4 | phase5 | PowerPC only, with a PCI bus. The same page | No proof of sale found |
| joeCARD-Amiga | met@box | For the Amiga 1200, 2000, 3000 and 4000, with PCI and USB. The same page | No proof of sale found |
| SharkPPC | Elbox | G3 or G4 on a PCI card for the Mediator, EUR 390 at 400 MHz to EUR 520 at 550 MHz. [Elbox, October 2000](https://elbox.com/news_00_10_12.html) | In June 2001 Elbox said production would start [when AmigaOS 4.0 was ready](https://amiga-news.de/en/news/AN-2001-06-00288-EN.html); in September 2002 it named [the end of 2002](https://amiga-news.de/en/news/AN-2002-09-00163-EN.html). No proof of sale found |
| AmigaOne-1200 and AmigaOne-4000 | Eyetech, designed by Escena | Boards that would use a classic Amiga for its custom chips | Stopped at the design stage in 2001, says [Wikipedia, AmigaOne](https://en.wikipedia.org/wiki/AmigaOne). The name went to a [different machine](../../machines/amigaone/index.md) |

"No proof of sale found" means a search found no photo of a sold card, no test report and no driver. It is not proof that no card exists.

## Sources

- SonnetAmiga, README file, at the link above. Read.
- phase5, Haage & Partner and Elbox texts linked in the table. Read.
- Wikipedia articles linked in the table. Used only where nothing better was found.
