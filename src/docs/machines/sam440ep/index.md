# Sam440ep and Sam440ep-flex

Two small boards from ACube Systems (Italy), built around the PowerPC 440EP. That is a chip with the processor, memory control, PCI, serial ports, USB and network all in one. They run AmigaOS 4.1 and Linux. The Sam440ep came first, in 2007. It was the only new hardware for AmigaOS 4 when version 4.1 came out in 2008. Source: [Wikipedia, Sam440ep](https://en.wikipedia.org/wiki/Sam440ep).

The processor in the 440EP follows the "Book E" rules. Its memory unit is not like the one in the 603, 604, 750 and 7400. The operating system fills a table of 64 translations by hand; there are no BAT registers and no hashed page table. Source: *PPC440EP Data Sheet*.

## Models

| | Sam440ep | Sam440ep-flex |
|---|---|---|
| Size | Mini-ITX, 170 x 170 mm | Flex-ATX, 216 x 170 mm |
| Processor clock | 533 or 667 MHz | 533 or 667 MHz in the user guide; 667, 733 and 800 MHz from revision 2, April 2009 |
| Memory | 512 MB DDR, soldered or in one socket | Two DIMM sockets, 1 GB at most |
| Graphics | ATI Radeon Mobility M9, 64 MB, on the board | None. A PCI card is needed |
| Slots | One PCI, one mini PCI, 33 MHz, 3.3 V | One PCI at 66 MHz, two at 33 MHz, 3.3 V |
| USB 2.0 chip | Philips ISP1561 | NEC, type not given |

Source: *Sam440ep User Guide* 1.1, *Sam440ep-flex User Guide* 0.2, Wikipedia for the flex clocks. According to Wikipedia the 733 and 800 MHz models run above the rating of the chip.

ACube calls earlier flex boards a prototype. Wikipedia also lists models of the Sam440ep with 128 and 256 MB.

## Block diagram

This is the Sam440ep, from its schematics.

```mermaid
flowchart LR
    CPU["AMCC 440EP<br/>processor, memory control<br/>PCI, UART, USB 1.1, network"]
    RAM["DDR memory<br/>512 MB, 32 bits wide"]
    EBC["Flash ROM 512 KB<br/>U-Boot"]
    FPGA["Lattice LFXP6C<br/>programmable chip"]
    I2C["Clock M41ST84W<br/>two settings memories"]
    PHY["Two LAN8700<br/>network ports"]
    BR["Pericom PI7C8150<br/>PCI to PCI bridge"]
    GFX["Radeon M9<br/>66 MHz PCI"]
    SATA["SiI3114, four SATA<br/>66 MHz PCI"]
    SLOW["33 MHz PCI: slot, mini PCI<br/>CS4281 sound, ISP1561 USB"]
    CPU <--> RAM
    CPU <--> EBC
    CPU <--> FPGA
    CPU <--> I2C
    CPU <--> PHY
    CPU <--> GFX
    CPU <--> SATA
    CPU <--> BR
    BR <--> SLOW

    classDef cpu fill:#1565C0,stroke:#90CAF9,stroke-width:2px,color:#fff
    classDef mem fill:#2E7D32,stroke:#A5D6A7,stroke-width:2px,color:#fff
    classDef disk fill:#7B1FA2,stroke:#CE93D8,stroke-width:2px,color:#fff
    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    classDef out fill:#AD1457,stroke:#F48FB1,stroke-width:2px,color:#fff
    classDef bus fill:#455A64,stroke:#B0BEC5,stroke-width:2px,color:#fff
    class CPU cpu
    class RAM mem
    class EBC,SATA disk
    class FPGA,I2C chip
    class PHY,GFX out
    class BR,SLOW bus
```

## Chips on the Sam440ep

| Part | Type | Where it is connected |
|---|---|---|
| Processor and system | AMCC PPC440EP | |
| Flash ROM | AM29LV040B, 512 KB | Local bus, 16 data bits |
| Programmable chip | Lattice LFXP6C | Local bus, 80 pins to an expansion plug |
| Clock chip | ST M41ST84W | I2C bus 0, address $68 |
| Settings memories | 24C04 and 24C08 type | I2C bus 0 |
| Network, cable side | Two LAN8700, 10/100 Mbit | In the 440EP |
| Graphics | Radeon M9 | PCI at 66 MHz |
| Disk | Silicon Image SiI3114, four SATA ports | PCI at 66 MHz |
| Bridge | Pericom PI7C8150 | From 66 to 33 MHz PCI |
| Sound | Cirrus CS4281 with Realtek ALC655 codec | PCI at 33 MHz |
| USB 2.0 | Philips ISP1561 | PCI at 33 MHz |

Source: *Sam440ep Schematics*, revision C2, May 2007. The I2C address of the clock is from [Linux, sam440ep.dts lines 190 to 202](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/boot/dts/sam440ep.dts#L190-L202).

The flex uses the same bridge, disk and sound chips.

## Memory map

These places are fixed in the 440EP or are the usual choice for it.

| Address | Size | What it is |
|---|---|---|
| $00000000 | up to 1 GB | Memory |
| $50000100 | | USB 2.0 device part |
| $80000000-$9FFFFFFF | 512 MB | Local bus: flash, programmable chip |
| $A0000000-$DFFFFFFF | 1 GB | PCI memory. Linux uses the first 512 MB |
| $E8000000 | 64 KB | PCI I/O |
| $E8800000 | 56 MB | More PCI I/O |
| $EEC00000 | 8 bytes | PCI configuration, address and data |
| $EED00000 | 4 bytes | PCI interrupt acknowledge and special cycle |
| $EF400000 | 64 bytes | Registers of the PCI bridge |
| $EF600000 | 256 bytes | General timer |
| $EF600300, 400, 500, 600 | 8 bytes each | Four serial ports, 16550 type |
| $EF600700, $EF600800 | | I2C buses 0 and 1 |
| $EF600900 | | SPI |
| $EF600B00, $EF600C00 | | General pins |
| $EF600D00 | | Switch for the network ports |
| $EF600E00, $EF600F00 | | Network ports 0 and 1 |
| $EF601000 | 128 bytes | USB 1.1 host, OHCI |
| $F0000000-$FFDFFFFF | 254 MB | Local bus |
| $FFE00000-$FFFFFFFF | 2 MB | Start area: the flash ROM |

Source: *PPC440EP Data Sheet*, memory map. The lengths and what Linux uses: [Linux, sam440ep.dts lines 146 to 287](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/boot/dts/sam440ep.dts#L146-L287).

The interrupt controllers, memory control, DMA and clock control are not in the memory map. They are DCRs, a set of registers of their own, read with `mfdcr` and written with `mtdcr`.

| DCR number | Part |
|---|---|
| $00C-$00D | Clock and reset control |
| $00E-$00F | System settings |
| $010-$011 | Memory control |
| $012-$013 | Local bus control |
| $0C0-$0CF | Interrupt controller 0 |
| $0D0-$0DF | Interrupt controller 1 |
| $100-$13F | DMA |
| $180-$1FF | DMA for the network ports |
| $300-$33F | Second DMA |

Source: *PPC440EP Data Sheet*, table 2.

## Interrupts

External lines of the 440EP on the Sam440ep:

| Line | Used by |
|---|---|
| 0, 1 | The two network cable chips |
| 2, 3 | 66 MHz PCI, lines A and B |
| 4, 6, 7 | 33 MHz PCI, lines A, B and C |
| 8 | Expansion plug |
| 9 | Programmable chip |

Source: schematics, revision C2, read from the names of the signals.

!!! info "Not in the Commodore documents"
    Controller 1 reports to inputs 30 and 31 of controller 0. Inside the chip, on controller 0: serial ports 0 to 3 use inputs 0, 1, 3 and 4; I2C uses 2 and 7; network DMA uses 10 and 11. On controller 1: the network ports use 28 to 31 and USB 8 and 9.
    Source: [Linux, sam440ep.dts lines 67 to 263](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/boot/dts/sam440ep.dts#L67-L263).

## PCI select lines

| Bus | Select line | Device |
|---|---|---|
| 66 MHz | AD20 | Bridge |
| 66 MHz | AD22 | Radeon |
| 66 MHz | AD24 | SiI3114 |
| 33 MHz | AD20 | ISP1561 |
| 33 MHz | AD21 | CS4281 |
| 33 MHz | AD22 | PCI slot |
| 33 MHz | AD23 | Mini PCI |

Source: schematics, revision C2, read from the text of the sheets. The device number that belongs to each line was not found in a source.

## Start-up

The firmware is U-Boot 1.3.1 with changes by ACube. ACube still has updates and the [source code of U-Boot 1.3.1 and 2015](https://www.acube-systems.biz/index.php?page=hardware&pid=1) on its site. The code was not read for this page.

U-Boot cannot read Amiga disks. For AmigaOS it loads a second start program, the SLB, from the disk; the disk needs this program on it. The settings `boot2` and `sii3114ide_conf` tell it where to look. Source: *Installation of AmigaOS 4.1 on Sam440ep*.

The firmware can start from two of the four SATA ports only, J20 and J23. Source: *Sam440ep User Guide*, chapter 6.

## Operating systems

- AmigaOS 4.1, from October 2008 ([supported hardware](https://www.amigaos.net/content/72/supported-hardware)).
- Linux. The standard kernel has a description of the board; ACube has Debian disks for download.
- MorphOS does not list this board ([hardware list](https://morphos-team.net/hardware)).

## In emulators

QEMU has no Sam440ep. No emulator of the board was found.

## Not known

| What | What would settle it |
|---|---|
| What the programmable chip does and its registers | ACube's documents for the chip, or U-Boot source |
| Which NEC chip the flex has | Reading a board |
| Device numbers on both PCI buses | The PCI list U-Boot prints |

## Sources

- ACube, *Sam440ep Schematics*, revision C2, 2007: <https://intuitionbase.com/sites/default/files/2024-08/SAM440EP_schematics_revC2.pdf>. The first sheet, PCI, interrupt and I2C sheets read.
- AMCC, *PPC440EP Data Sheet*, revision 1.30: <https://intuitionbase.com/sites/default/files/2024-08/ppc440ep_ds2002.pdf>. Memory map and feature chapters read.
- ACube, *Sam440ep User Guide*, version 1.1: <https://www.acube-systems.biz/download.php?file=sam_manual_1.1.pdf>. Read.
- ACube, *Sam440ep-flex User Guide*, version 0.2: <https://intuitionbase.com/sites/default/files/2024-08/flex_manual_0.2.pdf>. Read.
- *Installation of AmigaOS 4.1 on Sam440ep*: <https://intuitionbase.com/sites/default/files/2024-08/Installation_AmigaOS_4.1_Sam440EP_English.pdf>. Read in part.
- Linux source at the lines linked above. Read.
- Wikipedia, *Sam440ep*. Used for history and models.
