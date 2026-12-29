# Other boards: Efika, Mirari and Apple computers

Computers that run MorphOS but were not sold as Amigas, or are too new or too little documented for a page of their own. The overview is [Amigas with a PowerPC](index.md).

## Efika 5200B

A very small board, 118 x 153 mm, by Genesi and bplan, the makers of the [Pegasos](../pegasos/index.md). Genesi ended it on 10 September 2007.

| Part | Detail |
|---|---|
| Processor | Freescale MPC5200B at 400 MHz, a chip with an e300 core and most of the computer in it |
| Memory | 128 MB DDR, soldered |
| Disk | One 44-pin IDE plug |
| Slot | One PCI, 33 or 66 MHz, brought out as an AGP slot by a riser card |
| Other | USB, 100 Mbit network, stereo sound, serial |
| Firmware | Open Firmware, with a small PC emulator for graphics card ROMs |
| Systems | MorphOS, Linux, others |

Source: [Wikipedia, Efika](https://en.wikipedia.org/wiki/Efika).

!!! info "Not in the Commodore documents"
    The firmware calls the machine `EFIKA5K2`. Linux gets PCI configuration, time, restart and power off through calls to the firmware (RTAS).
    Source: [Linux, efika.c lines 33 to 75](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/52xx/efika.c#L33-L75), [Linux, efika.c lines 197 to 235](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/52xx/efika.c#L197-L235).

The parts inside the chip are in Freescale's *MPC5200B User's Manual*. It was not read for this page. No emulator of the board was found.

## Mirari

A new board, shown in April 2025, designed by Harald Kanning and paid for by Dave Koelman. It is sold through an order form at 550 to 600 euro.

| Part | Detail |
|---|---|
| Size | Micro-ATX, narrow |
| Processor | NXP T1042, four e5500 cores, 1.4 GHz |
| Memory | One DDR3L SO-DIMM, up to 32 GB |
| PCI Express | One long slot with 4 lanes, one x4 slot with 1 lane, one x1 slot |
| Disk | Two SATA, two M.2 NVMe. The second NVMe and the second SATA port share their wires |
| USB | Eight USB 2.0, four USB 3 |
| Network | Gigabit |
| Sound | Analogue and optical |
| Firmware | U-Boot 2024 on microSD |
| Systems | MorphOS, Linux. AmigaOS 4 is wanted, not there yet |

Source: [amiga-news.de, April 2025](https://amiga-news.de/en/news/AN-2025-04-00129-EN.html); [The Oasis BBS](https://theoasisbbs.com/mirari-amiga-ng-board-runs-morphos-on-new-powerpc-hardware/). The first announcement also allowed for the T1022 and the T2081 processors.

Not known: how many were delivered, and a memory map. The U-Boot source for the board would settle the second.

## Apple computers

MorphOS runs on many Apple machines with a G4 and some with a G5:

- Mac mini G4, eMac at 1.25 and 1.42 GHz, Power Mac G4 and Cube
- PowerBook G4 and iBook G4, only those with a Radeon
- Power Mac G5, types 7,2 and 7,3

Source: [MorphOS hardware list](https://morphos-team.net/hardware). They have Apple's own chips and Open Firmware. They are not Amigas, so they are not described further here. AmigaOS 4 does not support them.

## Sources

- The pages linked above. Read.
- Linux source at the lines linked above. Read.
