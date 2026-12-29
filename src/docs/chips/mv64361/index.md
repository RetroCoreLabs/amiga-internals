# Marvell MV64361

The MV64361 "Discovery II" by Marvell is the chip between processor, memory and PCI on the [Pegasos II](../../machines/pegasos/index.md). It took the place of the [Articia S](../articia-s/index.md) of the Pegasos I.

Marvell's short description lists: a 64-bit processor bus at 133 MHz (60x or MPX), DDR memory with 72 data bits at up to 183 MHz, 2 megabits (256 KB) of memory inside the chip, two 32-bit PCI buses, two gigabit network ports, two serial controllers, a two-wire bus and an interrupt controller. Source: [Marvell, MV64360/61/62 page](https://tvsat.com.pl/PDF/M/MV64360_marv.pdf). Its sisters are the MV64360 (three network ports, 64-bit PCI) and the MV64362 (one network port, one PCI bus).

The full manual was given only to customers of Marvell and was not found. The rest of this page is from programs that use the chip.

## Address windows

The processor sees PCI and the other parts through windows. Each window has a base and a size, and one enable bit in register $278. **A 0 turns a window on, a 1 turns it off.**

!!! info "Not in the Commodore documents"
    | Bit in $278 | Window | Base register | Size register |
    |---|---|---|---|
    | 0 to 3 | Memory, chip select 0 to 3 | $008, $208, $018, $218 | $010, $210, $020, $220 |
    | 4 to 7 | Device select 0 to 3 | $028, $228, $248, $038 | $030, $230, $250, $040 |
    | 8 | Boot ROM | $238 | $240 |
    | 9 | PCI 0, I/O | $048 | $050 |
    | 10 | PCI 0, memory 0 | $058 | $060 |
    | 11 | PCI 0, memory 1 | $080 | $088 |
    | 12 | PCI 0, memory 2 | $258 | $260 |
    | 13 | PCI 0, memory 3 | $280 | $288 |
    | 14 | PCI 1, I/O | $090 | $098 |
    | 15 | PCI 1, memory 0 | $0A0 | $0A8 |
    | 16 | PCI 1, memory 1 | $0B0 | $0B8 |
    | 17 | PCI 1, memory 2 | $2A0 | $2A8 |
    | 18 | PCI 1, memory 3 | $2B0 | $2B8 |
    | 19 | Memory inside the chip | $268 | none, 256 KB |
    | 20 | The registers themselves | $068 | none, 64 KB |

    A base register holds the address divided by 64 KB. For addresses of 32 bits that is the top 16 bits; QEMU keeps 20 bits, for an address of 36 bits. A size register holds the number of 64 KB steps, minus one. The PCI windows also have "remap" registers that give the address on the PCI bus; writing the base sets the remap to the same address unless bit 27 of register $000 is set.
    
    | PCI window | Remap register, bus 0 | Remap register, bus 1 |
    |---|---|---|
    | I/O | $0F0 | $108 |
    | Memory 0 | $0F8, upper half $320 | $110, upper half $340 |
    | Memory 1 | $100, upper half $328 | $118, upper half $348 |
    | Memory 2 | $2F8, upper half $330 | $310, upper half $350 |
    | Memory 3 | $300, upper half $338 | $318, upper half $358 |

    Source: [QEMU, mv643xx.h lines 22 to 101](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv643xx.h#L22-L101), [QEMU, mv64361.c lines 234 to 352](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L234-L352), [QEMU, mv64361.c lines 696 to 757](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L696-L757).

The registers are little-endian: [QEMU, mv64361.c lines 829 to 835](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L829-L835).

## PCI configuration

!!! info "Not in the Commodore documents"
    | Bus | Address register | Data register | Interrupt acknowledge |
    |---|---|---|---|
    | PCI 0 | $CF8 | $CFC | $C34 |
    | PCI 1 | $C78 | $C7C | $CB4 |

    The chip itself is device 0 on both buses, maker $11AB, device $6460. QEMU answers interrupt acknowledge only on PCI 1.
    Source: [QEMU, mv643xx.h lines 451 to 456](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv643xx.h#L451-L456), [QEMU, mv64361.c lines 80 to 99](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L80-L99).

## Interrupts

!!! info "Not in the Commodore documents"
    | Register | What it is |
    |---|---|
    | $004, $00C | Which sources are active, number 0 to 31 and 32 to 63 |
    | $014, $01C | Which of them reach the processor (1 = yes) |
    | $024 | The active half of the sources; bit 30 set = the upper half, bit 31 set = both halves have one |

    | Source | Number |
    |---|---|
    | Errors of device bus, DMA, processor bus | 1, 2, 3 |
    | DMA channel 0 to 3 | 4 to 7 |
    | Timer 0 to 3 | 8 to 11 |
    | PCI 0, PCI 1 | 12, 16 |
    | Errors of the inner memory, network, crossbar, memory | 13, 14, 15, 17 |
    | Watchdog | 18, 19 |
    | Mailboxes of PCI 0 and PCI 1 | 20 to 23 |
    | Pins 0-7, 8-15, 16-23, 24-31 (for processor 1) | 24 to 27 |
    | Network port 0, 1, 2 | 32, 33, 34 |
    | Serial DMA 0, 1 | 36, 38 |
    | Two-wire bus | 37 |
    | Serial controller 0, 1 | 40, 41 |
    | Pins 0-7, 8-15, 16-23, 24-31 (for processor 0) | 56 to 59 |

    Numbers that are not in the table (28, 39, 42 to 50, 60) are left out here; the first link below has the names of all.

    Source: [QEMU, mv64361.c lines 153 to 209](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L153-L209), [QEMU, mv64361.c lines 521 to 542](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L521-L542), [QEMU, mv643xx.h lines 889 to 896](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv643xx.h#L889-L896).

## General purpose pins

There are 32. On the Pegasos II they carry the PCI interrupts and the output of the south bridge.

!!! info "Not in the Commodore documents"
    | Register | What it is |
    |---|---|
    | $F100 | Direction, 1 = out |
    | $F104 | Value |
    | $F108 | Which pins asked for an interrupt |
    | $F10C, $F114 | Which pins may do so, for processor 0 and 1 |
    | $F110 | 1 = the pin is active when low |
    | $F118, $F11C | Set pins, clear pins |
    | $F300 bit 10 | 1 = pin interrupts follow the level, 0 = the edge |

    Source: [QEMU, mv643xx.h lines 872 to 879](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv643xx.h#L872-L879), [QEMU, mv64361.c lines 785 to 826](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L785-L826), [QEMU, mv64361.c lines 837 to 860](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L837-L860).

## Network ports and timers

Linux has a driver for the network ports, `mv643xx_eth`, also used for later Marvell chips. The Pegasos II uses port 1 with its cable chip at address 7, and keeps the lists of packets in the memory inside the chip: [Linux, pegasos_eth.c lines 20 to 110](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/chrp/pegasos_eth.c#L20-L110). QEMU does not emulate the network ports, the timers, the serial controllers, DMA or the inner memory. It answers two network registers with fixed values: [QEMU, mv64361.c lines 543 to 548](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L543-L548).

The four timers have their counters at $850 to $85C and their control at $864: [QEMU, mv643xx.h lines 846 to 852](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv643xx.h#L846-L852).

## Values after reset

The chip can load its registers from a small memory on the board. What the Pegasos II loads is not known. The values QEMU starts with are on the [Pegasos page](../../machines/pegasos/index.md#memory-map-of-the-pegasos-ii).

## Not known

| What | What would settle it |
|---|---|
| Bits of most registers | Marvell's full manual. The names of all registers are in the file linked above |
| What the board's start-up memory holds | A dump from a board |

## Sources

- Marvell, *Discovery II MV64360, MV64361 and MV64362 System Controllers*: <https://tvsat.com.pl/PDF/M/MV64360_marv.pdf>. Read.
- QEMU and Linux source at the lines linked above. Read.
