# BlizzardPPC 603e and 603e+

The BlizzardPPC by phase5 digital products (Germany, 1998, later made by DCE) is a processor card for the trapdoor slot of the [Amiga 1200](../../machines/a1200/index.md). It has two processors: a PowerPC 603e and a 68040 or 68060. The 603e+ also has SCSI.

The control registers, interrupts, start-up order and PCI bridge are the same as on the CyberStorm PPC. They are on the page [PowerUP card logic](powerup-logic.md).

## At a glance

| Item | Value | Source |
|---|---|---|
| PowerPC | 603e at 160, 200 or 240 MHz | Database |
| | 603e at 160, 200 or 250 MHz | DCE manual, June 2000 |
| PowerPC bus | 50, 60 or 66 MHz | Database |
| | 60 or 66 MHz | DCE manual |
| 68k | 68LC040 or 68040 at 25 MHz, or 68060 at 50 MHz | Database |
| Memory | Two 72-pin SIMM sockets, 256 MB at most, 32 bits wide | Database |
| SCSI (603e+ only) | Symbios 53C710, Fast SCSI-2, 10 MB/s, bus master | DCE manual |
| Flash ROM | 512 KB | WinUAE, see [PowerUP card logic](powerup-logic.md) |
| Expansion | Slot for the [BlizzardVision PPC](cybervision-ppc.md) | Database |
| Autoconfig | Maker 8512, product 110 | Database; NetBSD |

The two sources disagree about the fastest version (240 or 250 MHz) and about a 50 MHz bus. A card, or the card letters in its flash ROM, would settle it. "Database" is the [Amiga Hardware Database](https://amiga.resource.cx/exp/blizzardppc).

## Block diagram

```mermaid
flowchart LR
    TRAP["Trapdoor slot<br/>of the Amiga 1200"]
    LOG["Card logic<br/>$F60000"]
    PPC["PowerPC 603e<br/>160 to 240 or 250 MHz"]
    M68["68040 or 68060"]
    RAM["2 x 72-pin SIMM<br/>up to 256 MB, 32 bits"]
    ROM["Flash ROM<br/>512 KB, $F00000"]
    SCSI["53C710, 603e+ only<br/>Fast SCSI-2, $F40000"]
    SLOT2["Slot for BlizzardVision PPC<br/>or G-REX 1200"]
    TRAP <--> LOG
    PPC <--> LOG
    M68 <--> LOG
    LOG <--> RAM
    LOG --> ROM
    LOG <--> SCSI
    LOG <--> SLOT2

    classDef bus fill:#455A64,stroke:#B0BEC5,stroke-width:2px,color:#fff
    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    classDef cpu fill:#1565C0,stroke:#90CAF9,stroke-width:2px,color:#fff
    classDef mem fill:#2E7D32,stroke:#A5D6A7,stroke-width:2px,color:#fff
    classDef disk fill:#7B1FA2,stroke:#CE93D8,stroke-width:2px,color:#fff
    class TRAP,SLOT2 bus
    class LOG chip
    class PPC,M68 cpu
    class RAM mem
    class ROM,SCSI disk
```

## Memory map

!!! info "Not in the Commodore documents"
    The RAM is centred on $48000000: it starts half its size below that address and ends half its size above it.

    | RAM on the card | First address | Last address |
    |---|---|---|
    | 64 MB | $46000000 | $49FFFFFF |
    | 128 MB | $44000000 | $4BFFFFFF |
    | 256 MB | $40000000 | $4FFFFFFF |

    | Address | What is there |
    |---|---|
    | $E0000000 | BlizzardVision PPC. With a G-REX, PCI memory from $80000000 |
    | $F00000-$F3FFFF | Flash ROM; up to $F5FFFF while the SCSI chip is held in reset |
    | $F40000 | 53C710 registers |
    | $F60000 | Control registers |
    | $FFF00000-$FFF7FFFF | The top of card RAM once more, for the PowerPC's vectors |
    | $FFFA0000, $FFFC0000, $FFFE0000 | PCI I/O, PCI configuration, PCI bridge |

    Source: [WinUAE, cpuboard.cpp lines 2167 to 2181](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L2167-L2181), [WinUAE, cpuboard.cpp lines 1443 to 1460](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1443-L1460), [WinUAE, cpuboard.cpp lines 1116 to 1159](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1116-L1159); [NetBSD, bppcsc.c lines 84 to 85](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/bppcsc.c#L84-L85). The first and last addresses are worked out from the rule in the first line.

## Memory modules

SIMMs of 4, 8, 16, 32, 64 and 128 MB, 60 or 70 ns. The sizes may differ, the speed must be the same. The size is found without jumpers. At least one SIMM must be fitted or the PowerPC does not work. The 603e could use a 64-bit bus, but the card uses 32 bits. Source: DCE manual; Amiga Hardware Database.

## Switching the card off

Hold the key 2 (not the one on the number pad) during a reset: the Amiga then starts without the card. Everything on the card goes with it: memory, SCSI and graphics card. Holding Ctrl and the two Amiga keys for more than 10 seconds brings the card back. Source: DCE manual.

## SCSI on the 603e+

The [NCR 53C710](../../chips/ncr53c710/index.md) is the chip of the Amiga 4000 tower as well.

| Item | Value | Source |
|---|---|---|
| Registers | $F40000 | [NetBSD, bppcsc.c line 84](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/bppcsc.c#L84) |
| Clock | 50 MHz | [NetBSD, bppcsc.c lines 133 to 138](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/bppcsc.c#L133-L138) |
| Own SCSI address | 7; 8 addresses on the bus | [NetBSD, bppcsc.c lines 154 to 160](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/bppcsc.c#L154-L160) |
| Interrupt | Amiga level 2 | [NetBSD, bppcsc.c lines 164 to 167](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/bppcsc.c#L164-L167) |

AmigaOS 4 had no driver for this SCSI port in 2015, so a SCSI disk works only until the 68k is switched off: [Hyperion forum](https://forum-quelle.hyperion-entertainment.com/viewtopic.php?p=32492). Whether that changed later is not known.

## Processor details

!!! info "Not in the Commodore documents"
    - WinUAE runs the card as a "603ev" with $C0000000 in HID1, and its remark says that this means 4 times the bus clock. In the table of NetBSD the same value means 1.5 times, and $A0000000 means 4 times: [NetBSD, machdep.c lines 254 to 257](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c#L254-L257). The two disagree; the user manual of the 603e would settle it.
      Source: [WinUAE, ppc.cpp lines 507 to 526](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ppc/ppc.cpp#L507-L526).
    - A RESET instruction on the 68k apparently also resets the processor itself from outside (the source is not sure).
      Source: [WinUAE, winuaechangelog.txt line 2649](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L2649).
    - Zorro III cards cannot be used with this card on an Amiga 1200.
      Source: [WinUAE, winuaechangelog.txt lines 7852 to 7853](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L7852-L7853).

The processor's version register has 6 (603e) or 7 (603ev) in its upper half: [NetBSD, machdep.c lines 279 to 296](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c#L279-L296).

Card revision 0 does not work with the G-REX busboard; revision 2 does. Revision 1 is not known. Source: [NetBSD wiki](https://wiki.netbsd.org/users/rkujawa/g-rex).

## What was announced and changed

In May 1997 phase5 announced the plain "Blizzard 603e" with a 175 MHz PowerPC, a socket for a 68030 at 50 MHz, 64 MB and SCSI, and the 603e+ at 200 MHz with a 68040 or 68060. The card sold in 1998 is the one described above. Source: [phase5 press release, 12 May 1997](https://cucug.org/amiga/aminews/1997/970514-phase5.html).

## Not known

| What | What would settle it |
|---|---|
| Names and equations of the card's logic chips | A readable photo and chip dumps |
| What is at $F70000-$F7FFFF | A test on a card. phase5's own programs use $F60000 |
| Which clock ratio each speed uses | HID1 read on real cards |

## Sources

- DCE computer service, *Blizzard 603e / 603e+ Power Board* user manual, German, June 2000: <https://amiga.resource.cx/manual/BlizzardPPC-de.pdf>. Read.
- Amiga Hardware Database, *Blizzard PPC / 603e & 603e Plus*: <https://amiga.resource.cx/exp/blizzardppc>. Read.
- NetBSD and WinUAE source at the lines linked above. Read.
- Not found: a phase5 or DCE schematic or programmer's document.
