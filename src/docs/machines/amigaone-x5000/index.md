# AmigaOne X5000 and X3500

The machine after the [X1000](../amigaone-x1000/index.md), again ordered by A-EON and designed by Varisys. The board is called "Cyrus". It has a QorIQ processor from Freescale (now NXP): one chip with the cores, memory control, PCI Express, SATA, USB and network inside. There are no north and south bridge chips.

## Models

| Name | Processor | Cores | Clock | Sold |
|---|---|---|---|---|
| X5000/20 | P5020 | Two e5500, 64-bit | 2.0 GHz | From October 2016 |
| X5000/40 | P5040, revision C | Four e5500, 64-bit | 2.2 GHz | Later |
| X3500 | P3041 | Four e500mc, 32-bit | up to 1.5 GHz | No proof found that it was sold |

Source: [wiki.amiga.org, X5000](http://wiki.amiga.org/index.php?title=X5000); [press release of 18 October 2013](https://intuitionbase.com/sites/default/files/2024-08/18-10-2013-3.pdf) for the P3041; [Wikipedia, AmigaOne](https://en.wikipedia.org/wiki/AmigaOne) for the names, given in January 2014, and the date.

Board revisions, from wiki.amiga.org:

| Revision | Size | When |
|---|---|---|
| 1.0 | Micro-ATX | Early 2012 |
| 2.0 | ATX | Early 2013 |
| 2.1 | ATX | 2014 to 2015, for testers |
| 2.2 | ATX | 2015, the one sold |

## What is on the board

| Part | Detail |
|---|---|
| Memory | Two DDR3 sockets, 1.5 V |
| PCI Express | One long slot with 16 lanes, one with 4 lanes, two or three with 1 lane |
| Xorro | One slot, with an XMOS XS1-L2 chip ("Xena") at 500 MHz |
| PCI | Two slots, 32 bits, 33 MHz, 5 V |
| Disk | Two SATA |
| USB | Six USB 2.0 ports at the back, two inside |
| Network | Gigabit. One port at the back |
| Serial | RS-232 |
| Clock chip | MCP79411, with a CR2032 battery |
| Firmware | U-Boot on a microSD card inside the case |

Source: wiki.amiga.org; IntuitionBase, [X5000](https://intuitionbase.com/system/x5000). They differ on the one-lane slots: the first counts three, one of them shared with Xorro, the second counts two and a Xorro slot.

## Memory map

The processor has 36 address lines. U-Boot places the parts of the chip high up, so that memory can start at 0 and be large.

!!! info "Not in the Commodore documents"
    | Real address | Size | What it is |
    |---|---|---|
    | $0_00000000 | | Memory |
    | $C_00000000 | 512 MB | PCI Express 1, memory. Cards see it at $E0000000 |
    | $C_20000000 | 512 MB | PCI Express 2, memory. The same |
    | $C_40000000 | 512 MB | PCI Express 3, memory. The same |
    | $C_60000000 | 512 MB | PCI Express 4, memory. The same |
    | $F_00000000 | 32 MB | Registers for testing |
    | $F_E0000000 | 64 KB | Local bus, select 0, 16 bits wide |
    | $F_E1000000 | 4 KB | Local bus, select 1, 16 bits wide |
    | $F_F4000000 | 2 MB | Buffer manager |
    | $F_F4200000 | 2 MB | Queue manager |
    | $F_F8000000 | 64 KB each | PCI Express I/O. The four ports follow each other in steps of $10000 |
    | $F_FE000000 | | Registers of the chip (CCSR) |

    Source: [U-Boot for the X5000, cyrus.h lines 167 to 216](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/include/configs/cyrus.h#L167-L216), [U-Boot for the X5000, cyrus.h lines 336 to 426](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/include/configs/cyrus.h#L336-L426), [U-Boot for the X5000, law.c lines 11 to 24](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/board/varisys/cyrus/law.c#L11-L24).

    What is on the two local bus selects is not said there.

Inside the chip registers:

!!! info "Not in the Commodore documents"
    | Offset | Part |
    |---|---|
    | $118000, $118100 | I2C buses 0 and 1 |
    | $119000, $119100 | I2C buses 2 and 3 |
    | $11C500, $11C600 | Serial ports 0 and 1. The clock is half the main bus clock of the chip |
    | $11D500, $11D600 | Serial ports 2 and 3 |

    Source: [U-Boot for the X5000, cyrus.h lines 267 to 295](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/include/configs/cyrus.h#L267-L295).

All other offsets are the same on every board with the chip. They are in the reference manuals by NXP (*P5020 QorIQ Integrated Processor Reference Manual* and the one for the P5040). They were not read for this page.

## Other hardware facts

!!! info "Not in the Commodore documents"
    | What | Value |
    |---|---|
    | Board clock, P5020 | 133 MHz |
    | Board clock, P5040 | 100 MHz |
    | Data of the memory modules | I2C bus 1, $51 and $52 |
    | Clock chip | I2C bus 3, $6F |
    | First network address | I2C bus 3, chip $57, from byte $F2 |
    | Second network address | I2C bus 0, chip $50, from byte $FA |
    | Network cable chips | Addresses 3 and 7 on their control bus |

    Source: [U-Boot for the X5000, cyrus.h lines 56 to 62](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/include/configs/cyrus.h#L56-L62), [U-Boot for the X5000, cyrus.h lines 182 to 187](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/include/configs/cyrus.h#L182-L187), [U-Boot for the X5000, cyrus.h lines 297 to 313](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/include/configs/cyrus.h#L297-L313), [U-Boot for the X5000, eth.c lines 19 to 30](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/board/varisys/cyrus/eth.c#L19-L30).

## Start-up

1. The processor reads the microSD card. The card has no file system. A block at byte $1000 holds the clock settings of the chip and the first small program.
2. The first program sets up memory and loads U-Boot from byte $200000 of the card.
3. U-Boot runs the ROM of the Radeon card in a small x86 emulator to get a picture.
4. It loads the AmigaOS kernel files from a disk and jumps to the first one.

Source: [U-Boot for the X5000, sd-card-layout.md](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/docs/sd-card-layout.md), [U-Boot for the X5000, graphics.md](https://github.com/derfsss/u-boot_X5000/blob/2db6d09b1e765a4a0b8999d7ce27726ff5943759/docs/graphics.md). This is a newer U-Boot by an owner of the machine, made to work the same way as the one by A-EON, with a card layout of its own. A-EON's own sources were not found.

What AmigaOS gets at the jump is described in [Software for the PowerPC Amigas](../powerpc/software.md#starting-amigaos-4).

## Operating systems

- AmigaOS 4.1 ([supported hardware](https://www.amigaos.net/content/72/supported-hardware)).
- MorphOS from version 3.10 ([Wikipedia, AmigaOne](https://en.wikipedia.org/wiki/AmigaOne)).
- Linux. The press release of 2013 names it as a goal.

## In emulators

No emulator of the board was found. QEMU has e500 processors and a general e500 board, but not the Cyrus board.

## Not known

| What | What would settle it |
|---|---|
| Registers of the programmable chip on the local bus | The board's *Technical Reference Manual* 1.1.1, which needs an account at A-EON |
| Interrupt lines from slots and chips | The same, or the device tree of the board |
| Whether any X3500 was sold | A sales record or an owner |

## Sources

- *X5000*, wiki.amiga.org: <http://wiki.amiga.org/index.php?title=X5000>. Read.
- A-EON, news release of 18 October 2013: <https://intuitionbase.com/sites/default/files/2024-08/18-10-2013-3.pdf>. Read.
- U-Boot for the X5000 at the lines linked above. Read.
- Wikipedia, *AmigaOne*. Used for history.
