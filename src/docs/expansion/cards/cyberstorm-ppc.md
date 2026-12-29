# CyberStorm PPC

The CyberStorm PPC by phase5 digital products (Germany, 1997) is a processor card for the [Amiga 3000](../../machines/a3000/index.md) and [Amiga 4000](../../machines/a4000/index.md), desktop and tower. It has two processors: a PowerPC 604e and a 68040 or 68060. Both share the card's memory and the whole Amiga. DCE went on making it after phase5.

The control registers, interrupts, start-up order and PCI bridge are the same as on the BlizzardPPC. They are on the page [PowerUP card logic](powerup-logic.md).

## At a glance

| Item | Value | Source |
|---|---|---|
| PowerPC | 604e at 150, 180, 200 or 233 MHz | Database. The manual names 150, 180 and 200 |
| PowerPC bus | A third of the processor clock in the manual, 66 MHz on the 200 MHz card | Manual, page 6 |
| 68k | 68040 at 25 or 40 MHz, or 68060 at 50 MHz, in a socket. The card does not work without it | Manual, page 7 |
| Memory | Four 72-pin SIMM sockets, 128 MB at most, 64 bits wide | Database, manual |
| Memory speed | Up to 68 MB/s for the 68060, about 160 MB/s for the PowerPC | Manual, page 6 |
| Second level cache | None | Manual, page 6 |
| SCSI | Symbios 53C770, Ultra Wide (Fast-20, 16 bits), 40 MB/s, bus master, 68-pin plug | Manual |
| Flash ROM | 128 KB on phase5 cards | WinUAE, see [PowerUP card logic](powerup-logic.md) |
| Expansion | 120-pin slot for the [CyberVision PPC](cybervision-ppc.md) | CyberVision PPC manual |
| Autoconfig | Maker 8512, product 100 | Database; NetBSD |

"Database" is the [Amiga Hardware Database](https://amiga.resource.cx/exp/cyberstormppc), "Manual" the [user manual](https://amiga.resource.cx/manual/CSPPC.pdf).

## Block diagram

```mermaid
flowchart LR
    SLOT["200-pin processor slot<br/>of the Amiga"]
    LOG["Card logic<br/>$F60000"]
    PPC["PowerPC 604e<br/>150 to 233 MHz"]
    M68["68040 or 68060"]
    RAM["4 x 72-pin SIMM<br/>up to 128 MB, 64 bits"]
    ROM["Flash ROM<br/>128 KB, $F00000"]
    SCSI["53C770<br/>Ultra Wide SCSI, $F40000"]
    SLOT2["120-pin slot<br/>CyberVision PPC, G-REX 4000"]
    SLOT <--> LOG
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
    class SLOT,SLOT2 bus
    class LOG chip
    class PPC,M68 cpu
    class RAM mem
    class ROM,SCSI disk
```

## Memory map

!!! info "Not in the Commodore documents"
    | Address | What is there |
    |---|---|
    | $08000000 and up | Card RAM, up to $0FFFFFFF |
    | $80000000 and up | PCI memory with a G-REX; $E0000000 with a CyberVision PPC |
    | $F00000-$F3FFFF | Flash ROM (128 KB, seen twice) |
    | $F40000 | 53C770 registers |
    | $F41000-$F41FFF | 4 KB of RAM inside the 53C770 for its programs (by the chip's data manual; WinUAE has 8 KB, up to $F42FFF) |
    | $F60000 | Control registers |
    | $FFF00000-$FFF7FFFF | The top of card RAM once more, for the PowerPC's vectors |
    | $FFFA0000, $FFFC0000, $FFFE0000 | PCI I/O, PCI configuration, PCI bridge |

    Source: [WinUAE, memory.cpp lines 2725 to 2729](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L2725-L2729) and [WinUAE, cpuboard.cpp line 146](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L146) (RAM), [WinUAE, cpuboard.cpp lines 1443 to 1460](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1443-L1460), [WinUAE, ncr_scsi.cpp lines 48 to 50](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ncr_scsi.cpp#L48-L50), [WinUAE, ncr_scsi.cpp lines 518 to 524](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ncr_scsi.cpp#L518-L524), [WinUAE, cpuboard.cpp lines 1161 to 1186](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1161-L1186); [NetBSD, cbiiisc.c lines 121 to 132](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/cbiiisc.c#L121-L132). "Seen twice" is worked out from the size of the chip and of the window.

RAM at $08000000 is the place the A3000 and A4000 keep for memory on a processor card; see the [Amiga 4000 page](../../machines/a4000/index.md).

## Memory modules

- 4, 8, 16 and 32 MB SIMMs, 60 or 70 ns.
- The card has 11 address lines for DRAM, so it takes chips laid out as 2048 by 2048. Chips laid out as 1024 by 4096 need 12 lines. With those only half the memory is found.

Source: Amiga Hardware Database.

## Fitting it: jumpers and the Amiga 3000 change

| Machine | Setting | Source |
|---|---|---|
| Amiga 4000 | The two clock jumpers on "EXT": the clocks come from the card. The manual names them J100 and J104 for the Amiga 4000T only | Manual |
| Amiga 3000 | BRDCLK on EXT, CPUCLK on INT, QUADCLK on EXT | Manual |
| Amiga 3000 | The processor slot has no INT2 line. The PowerPC and the SCSI chip need it, so a wire has to be put between two pins under the main board | Manual; the database says the same of the SCSI chip |

Kickstart 3.x is needed.

## SCSI

The [NCR 53C710 page](../../chips/ncr53c710/index.md) tells how this family of chips works. The 53C770 is a later, larger member with a 16-bit SCSI bus and RAM of its own for its programs.

| Item | Value | Source |
|---|---|---|
| Registers | $F40000 | [NetBSD, cbiiisc.c lines 123 to 125](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/cbiiisc.c#L123-L125) |
| Clock | 50 MHz | [NetBSD, cbiiisc.c lines 127 to 132](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/cbiiisc.c#L127-L132) |
| Own SCSI address | 7; 16 addresses on the bus | [NetBSD, cbiiisc.c lines 148 to 154](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/cbiiisc.c#L148-L154) |
| Interrupt | Amiga level 2 | [NetBSD, cbiiisc.c lines 161 to 164](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/cbiiisc.c#L161-L164). The driver marks this line with a question mark |
| Its own RAM | 4 KB by the data manual, 8 KB in WinUAE. The chip shows it at $1000 from its registers only while bit 2 of its CTEST5 register is 1 and bit 1 is 0 | Data manual, revision 2.0 |
| Reset | Bit 0 of the RESET register | [PowerUP card logic](powerup-logic.md) |

## Processor details

!!! info "Not in the Commodore documents"
    WinUAE runs the card as a "604e" with $A0000000 in HID1, a clock ratio of 4 to 1.
    Source: [WinUAE, ppc.cpp lines 507 to 526](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ppc/ppc.cpp#L507-L526).

The processor's version register has 9 or 10 in its upper half on a 604e: [NetBSD, machdep.c lines 279 to 296](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c#L279-L296).

!!! info "Not in the Commodore documents"
    The start program in the flash ROM switches on the 68k's memory management unit and moves $EA0000-$EFFFFF to another place. The remark in the source names the CyberStorm PPC, but the line under it tests for the BlizzardPPC. The change log also names the BlizzardPPC: [WinUAE, winuaechangelog.txt lines 7986 to 7987](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L7986-L7987). So it holds for that card. Whether it holds for the CyberStorm PPC is not known.
    Source: [WinUAE, expansion.cpp lines 2417 to 2419](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L2417-L2419).

    The code in the flash ROM uses instructions that only a 68040 or 68060 has.
    Source: [WinUAE, winuaechangelog.txt lines 7906 to 7907](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L7906-L7907).

## CyberStorm Mk III

The same card without the PowerPC: 68040 or 68060, the same 53C770, the same registers, the same slot for the graphics card. It has the same Autoconfig number; the letter F at $F00010 tells it apart. Source: [NetBSD, p5bus.c lines 108 to 121](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/p5bus.c#L108-L121).

## Not known

| What | What would settle it |
|---|---|
| Names and equations of the card's logic chips | A readable photo and chip dumps |
| How many cards were made | phase5 or DCE records |
| Which bus clock the 150, 180 and 233 MHz cards had | Card letters from real cards. A third of the clock would give 50, 60 and 78 MHz; Linux only knows 50, 60 and 67 |

## Sources

- phase5 digital products, *CyberStorm PPC* user manual, German and English: <https://amiga.resource.cx/manual/CSPPC.pdf>. Read (German part).
- Amiga Hardware Database, *CyberStorm PPC*: <https://amiga.resource.cx/exp/cyberstormppc>. Read.
- Symbios Logic, *SYM53C770 Data Manual*, version 2.0, July 1996: <https://bitsavers.computerhistory.org/components/ncr_symbios/scsi/53C770/SYM53C770_V2.0_199607.pdf>. Read in part.
- NetBSD and WinUAE source at the lines linked above. Read.
- Not found: a phase5 schematic or a programmer's document.
