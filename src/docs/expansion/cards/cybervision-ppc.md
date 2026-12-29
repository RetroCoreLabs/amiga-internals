# CyberVision PPC, BlizzardVision PPC and G-REX

Three products plug into the PCI connector on the phase5 PowerPC cards:

- **CyberVision PPC** (phase5, 1998): graphics card for the [CyberStorm PPC](cyberstorm-ppc.md) and the CyberStorm Mk III.
- **BlizzardVision PPC**, also written BVision (phase5, 1998, later DCE): the same for the [BlizzardPPC](blizzard-ppc.md) in an Amiga 1200.
- **G-REX** (DCE, 2001): a board with PCI slots for normal PC cards. There are three models.

The address of every PCI area, and the registers of the bridge, are on the page [PowerUP card logic](powerup-logic.md#pci-bridge).

## The two graphics cards

| Item | CyberVision PPC | BlizzardVision PPC |
|---|---|---|
| Graphics chip | Permedia 2 by 3Dlabs, made by Texas Instruments as TVP4020 | The same |
| Memory | 8 MB SGRAM, 64 bits wide | The same |
| Digital to analog converter | 230 MHz, inside the chip | The same |
| Highest pixel clock | 145 MHz in 24-bit packed modes, 100 MHz in 32-bit modes | The same |
| PCI clock | 25 MHz | 25 MHz |
| Interlaced modes | None | None |
| Monitor plug | 15-pin | 15-pin |
| Shutter glasses plug | 3-pin mini DIN, revision 1.1 only | 4-pin by the database, 3-pin mini DIN by the manual |
| Autoconfig | Maker 8512, product 68 by the database. The NetBSD wiki says that older flash ROMs make no entry, and that one that knows the G-REX lists the card as 8512, product 101 | Not listed in the database |

Source: Amiga Hardware Database, [CyberVision PPC](https://amiga.resource.cx/exp/cybervisionppc) and [BlizzardVision PPC](https://amiga.resource.cx/exp/blizzardvision). The converter being inside the chip is from the TVP4020 manual.

Revision 1.0 of the CyberVision PPC has one edge connector and stands upright on the processor card. It does not fit that way in an Amiga 3000. Revision 1.1 has two connectors and can also lie flat. Both cards need a new version of the flash ROM on the processor card. There is no socket to pass the normal Amiga picture through. Source: the same pages.

### Highest screen modes: sources disagree

| Source | 24 or 32 bits a pixel | 16 bits a pixel |
|---|---|---|
| Database, CyberVision PPC | 1280 x 1024 in 32 bits, 1600 x 1200 in 24 bits | |
| Database, BlizzardVision PPC | 1280 x 1024 in 24 bits | 1600 x 1200 |
| phase5 manual, CyberVision PPC, text | 1152 x 900 at 80 Hz | 1600 x 1200 at 80 Hz |
| phase5 manual, CyberVision PPC, table | 1152 x 900 at 75 to 100 Hz | 1600 x 1200 at 60 to 75 Hz |

The clocks above and the 8 MB of memory set the real limit, and later drivers may offer more than the manual. That is worked out, not tested.

## The Permedia 2

The [TVP4020 Programmer's Reference Manual](https://ftp.icm.edu.pl/packages/NetBSD/misc/cegger/hw_manuals/3dlabs/p2_prm.pdf) by Texas Instruments describes every register. A few facts from it:

| PCI area | Size | What it is |
|---|---|---|
| Configuration | 256 bytes | PCI configuration registers |
| Region 0 | 128 KB | Control registers: 64 KB as they are, then the same 64 KB with the bytes swapped |
| Region 1 | 8 MB | First window on the graphics memory |
| Region 2 | 8 MB | Second window on the graphics memory |
| ROM | 64 KB | Expansion ROM |
| SVGA | fixed | VGA addresses, optional |

Region 0, from the same manual (table 3.2):

| Offset | Registers |
|---|---|
| $0000 | Control and status |
| $1000 | Memory control |
| $2000 | Input queue of the graphics processor |
| $3000 | Video control |
| $4000 | RAMDAC |
| $5000 | Video streams bus |
| $5800 | Video streams control |
| $6000 | SVGA control |
| $8000 to $FFFF | Graphics processor |
| $10000 to $1FFFF | The same, bytes swapped (video streams at $15000 to $15FFF are not swapped) |

All registers are 32 bits wide and stand 8 bytes apart. A write to a drawing register goes into a queue of 256 entries.

The chip answers PCI configuration with maker $104C (Texas Instruments) and device $3D07: [NetBSD, p5pbreg.h lines 82 to 84](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/pci/p5pbreg.h#L82-L84).

### Where it sits in memory

!!! info "Not in the Commodore documents"
    The configuration registers are at $FFFC0000. Where the three regions sit is up to the software:

    | Region | As the card's ROM leaves it (NetBSD) | As old Linux sets it |
    |---|---|---|
    | 0, registers | $E1000000 | $EF000000 |
    | 1, graphics memory | $E0000000 | $E0000000 |
    | 2, graphics memory | $E0800000 | $E1000000 |
    | ROM | not listed | $E2000000 |

    Source: [NetBSD, p5pbreg.h lines 38 to 41](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/pci/p5pbreg.h#L38-L41), [NetBSD, p5pbreg.h lines 76 to 80](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/pci/p5pbreg.h#L76-L80); [Linux 2.6.22, apus_pci.h lines 16 to 31](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_pci.h#L16-L31), [Linux 2.6.22, apus_pci.c lines 182 to 196](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_pci.c#L182-L196).

    The card's interrupt reaches the Amiga on level 2.
    Source: [NetBSD, p5pb.c lines 437 to 444](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/pci/p5pb.c#L437-L444).

### What a program needs from it

!!! info "Not in the Commodore documents"
    - The normal Amiga drivers use only the graphics processor mode, not the VGA part.
    - The drivers use the byte swapping of the two memory windows.
    - AmigaOS 4 reads the register that counts lines. If it does not count, the machine hangs at the start picture.
    - AmigaOS 4 does not look for other PCI cards in the slot meant for the graphics card.
    - Flash ROM versions before 44.71 know the graphics cards but not the G-REX.

    Source: [WinUAE, winuaechangelog.txt line 1285](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L1285), [WinUAE, winuaechangelog.txt line 1320](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L1320), [WinUAE, winuaechangelog.txt lines 1373 to 1412](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L1373-L1412).

On the last point the [NetBSD wiki](https://wiki.netbsd.org/users/rkujawa/g-rex) says that version 44.69 also knows the G-REX.

## G-REX

| Model | For | PCI slots | Other slots | Transfer speed |
|---|---|---|---|---|
| [G-REX 1200](https://amiga.resource.cx/exp/grex1200) | Amiga 1200 with BlizzardPPC | 5. Bus mastering in one slot on early boards, in two on later ones | None | 14 to 18 MB/s |
| [G-REX 4000D](https://amiga.resource.cx/exp/grex4000d) | Amiga 4000 with CyberStorm PPC; takes the place of the slot board | 4, all with bus mastering | Four Zorro III, one video slot | up to 50 MB/s |
| [G-REX 4000T](https://amiga.resource.cx/exp/grex4000t) | Amiga 4000 tower with CyberStorm PPC | 3, all with bus mastering | None listed | up to 50 MB/s |

All run PCI at 33 MHz and give the cards 1.76 GB of address space. All need new flash ROM on the processor card. Drivers exist for Voodoo 3, 4 and 5, Permedia 2, ViRGE and SiS6326 graphics, Brooktree TV cards, some Realtek network cards and some ESS and ForteMedia sound cards. USB drivers were announced and never came out. Source: the linked pages.

The writer of the NetBSD driver passes on a rumour that most G-REX 4000T boards were called back because of a hardware fault. No proof was found. Source: [NetBSD wiki](https://wiki.netbsd.org/users/rkujawa/g-rex).

!!! info "Not in the Commodore documents"
    WinUAE maps the G-REX like this: PCI memory from $80000000, PCI I/O at $FFFA0000, configuration at $FFFC0000, bridge registers at $FFFE0000. The graphics card answers at the start of the configuration area, slot 1 at $1000, slot 2 at $2000, slot 3 at $4000, each next one at twice the offset.
    Source: [WinUAE, pci.cpp lines 2144 to 2204](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/pci.cpp#L2144-L2204).

## Not known

| What | What would settle it |
|---|---|
| Name and data sheet of the bridge chip | A readable photo of the boards |
| How a PCI card reads and writes memory through the bridge | A test on a real G-REX |
| What the bridge does with bits that no driver uses | The same |

## Sources

- phase5 digital products, *CyberVision PPC User's Guide*, German and English: <https://amiga.resource.cx/manual/CVPPC.pdf>. Read.
- *BlizzardVision PPC* user manual, English translation: <https://amiga.resource.cx/manual/BVisionPPC.pdf>. Read.
- Texas Instruments, *TVP4020 Programmer's Reference Manual*: <https://ftp.icm.edu.pl/packages/NetBSD/misc/cegger/hw_manuals/3dlabs/p2_prm.pdf>. Chapter 3 read, the rest not.
- Radoslaw Kujawa, *Programming the G-REX PCI bridge*, version 0.4: <https://wiki.netbsd.org/users/rkujawa/g-rex>. Read.
- Amiga Hardware Database pages linked above. Read.
- WinUAE, NetBSD and Linux source at the lines linked above. Read.
