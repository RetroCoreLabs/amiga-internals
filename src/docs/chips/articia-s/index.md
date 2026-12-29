# Articia S

The Articia S by Mai Logic is the chip between processor, memory and PCI (the "north bridge") on the [AmigaOne SE, XE and Micro-A1](../../machines/amigaone/index.md) and on the [Pegasos I](../../machines/pegasos/index.md). It holds the memory controller, a PCI bus and an AGP port, which counts as a second PCI bus.

**There is no public data sheet.** The AmigaOne XE manual refers to an "Articia S Data Book version 1.0.5". No copy was found. What stands here is read from programs that use the chip: the first U-Boot of the AmigaOne, Linux, and QEMU.

## Address map

!!! info "Not in the Commodore documents"
    | Address | Size | What it is |
    |---|---|---|
    | $00000000 | up to 2 GB | Memory |
    | $80000000-$FCFFFFFF | 2,000 MB | PCI memory; the same address is used on the PCI bus |
    | $FD000000-$FDFFFFFF | 16 MB | The lowest 16 MB of PCI memory (the old PC cards' address space) |
    | $FE000000-$FEBFFFFF | 12 MB | PCI I/O, starting at port 0 |
    | $FEC00CF8 | 4 bytes | PCI configuration address |
    | $FEE00CFC | 4 bytes | PCI configuration data |
    | $FEF00000 | 1 byte | PCI interrupt acknowledge: a read gives the vector of the 8259 pair in the south bridge |
    | $FFF00000 | 512 KB | Boot ROM |

    Source: [Linux, amigaone.dts lines 40 to 51](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/boot/dts/amigaone.dts#L40-L51); [U-Boot 2010.06, articiaS.h lines 116 to 134](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/articiaS.h#L116-L134); [QEMU, articia.c lines 90 to 130](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/articia.c#L90-L130); ROM: [U-Boot 2010.06, AmigaOneG3SE.h lines 126 to 133](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/include/configs/AmigaOneG3SE.h#L126-L133).

QEMU maps only the first $E0000 bytes at $FD000000 on the AmigaOne, because the settings memory sits at $FD0E0000: [QEMU, amigaone.c lines 38 to 43](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/amigaone.c#L38-L43). For the Pegasos I it maps all 16 MB: [QEMU, pegasos.c lines 220 to 231](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L220-L231).

The configuration registers work as on a PC: write bus, device, function and register number to the address register with bit 31 set, then read or write the data register. Both are little-endian: [QEMU, articia.c lines 90 to 138](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/articia.c#L90-L138).

## As seen on the PCI bus

| Device, function | Maker and device number | What it is |
|---|---|---|
| 0, 0 | $10CC, $0660 | Host bridge |
| 1, 0 (U-Boot); 0, 1 (QEMU) | $10CC, $0661 | AGP bridge |

Sources disagree on where the AGP bridge sits. The first U-Boot for the board lists it as device 1, function 0: [U-Boot 2010.06, articiaS_pci.c lines 124 to 137](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/articiaS_pci.c#L124-L137). QEMU puts it at device 0, function 1: [QEMU, articia.c lines 184 to 191](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/articia.c#L184-L191). A list of PCI devices from a real board would settle it.

## Registers in its configuration space

!!! info "Not in the Commodore documents"
    The names are those of the U-Boot source. What a register does is given only where the program shows it.

    | Offset | Name | What is known |
    |---|---|---|
    | $40 | | Base address of the general purpose pins, read by QEMU |
    | $44 | | Writing $11 turns the pins on in QEMU |
    | $50-$53 | GLOBALINFO | $52 bit 6: the arbiter of PCI bus 1 is inside the chip (worked out from the name B1ARBITER) |
    | $54-$55 | GLOBALCTL | |
    | $56 | NVRAMCTL | $0B turns the settings memory on |
    | $58-$5B | PCI1ACR | Access to PCI bus 1 |
    | $5C-$5F | HBUSACR | Processor bus: pipelining, number of open requests (2 to 4), burst, merging of writes to memory and PCI |
    | $68-$6B | HOSTINT | |
    | $70 | HOSTRBCR | Bit 4: read ahead from memory (worked out from the name PREFETCH) |
    | $74 | XDBCR | Which old PC parts sit on the 8-bit bus |
    | $90, $94 | DIMM 0, side 0 and 1 | Size and layout of the memory |
    | $98, $9C | DIMM 1, side 0 and 1 | The same |
    | $A0-$AC | DIMM 2 and 3 | Not used on the AmigaOne; set to 0 |
    | $B0, $B2, $B4, $B6 | Timing of DIMM 0 to 3 | |
    | $B8 | Refresh | Clocks between two refreshes, bits 15 and 16 set, bit 12 = automatic |
    | $C0 | DRAM_GCR | Buffered memory modules |
    | $C4 | ECC | $2020 = error correction off |
    | $C6 | DRAM_PCR | Sends the mode word to a side of a DIMM; bits 12 and 13 choose the side |
    | $C8 | SRAM_CR | |
    | $CC, $CD | RAS control | |
    | $D2 | | U-Boot sets bit 2, on device 1, function 0. Meaning not known |

    Source: [U-Boot 2010.06, articiaS.h lines 9 to 113](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/articiaS.h#L9-L113), [U-Boot 2010.06, articiaS.c lines 396 to 645](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/articiaS.c#L396-L645), [U-Boot 2010.06, board_asm_init.S lines 40 to 85](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/board_asm_init.S#L40-L85); for $40 and $44 [QEMU, articia.c lines 207 to 228](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/articia.c#L207-L228).

    A program that skips the memory set-up, as an emulator may, needs none of the registers from $90 on to do anything. That is worked out.

## General purpose pins

!!! info "Not in the Commodore documents"
    Four bytes of PCI I/O, at the base in register $40 plus $38:

    | Offset | Use |
    |---|---|
    | 0 | State of the pins (read) |
    | 1 | Value to put out |
    | 2 | Direction: 0 = in, 1 = out |

    Pin 0 is the data line and pin 1 the clock line of a two-wire bus to the memory modules. The modules answer with their size and speed at addresses $51 and $52.
    Source: [QEMU, articia.c lines 44 to 88](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/articia.c#L44-L88), [QEMU, articia.c lines 207 to 228](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/articia.c#L207-L228); [QEMU, amigaone.c lines 335 to 345](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/amigaone.c#L335-L345).

## Interrupts

The chip has no interrupt controller that the known software uses. PCI interrupts go to the south bridge, whose pair of 8259 controllers drives the processor's interrupt input: [QEMU, amigaone.c lines 358 to 370](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/amigaone.c#L358-L370). A read of $FEF00000 gives the vector: [Linux, setup.c lines 86 to 113](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/amigaone/setup.c#L86-L113).

## Known faults

**Memory coherence.** When PCI cards write to memory, the processor's caches must be told. This does not work right on this chip.

!!! info "Not in the Commodore documents"
    A memory access marked "coherent" (the M bit in the PowerPC's page tables or BAT registers) stops the whole AmigaOne. Linux therefore never sets that bit there, even for processors that need it. The first U-Boot does set it for memory in its own address translation ([U-Boot 2010.06, AmigaOneG3SE.h lines 180 to 199](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/include/configs/AmigaOneG3SE.h#L180-L199)). Why that works there is not known.
    Source: [Linux, setup.c lines 144 to 156](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/amigaone/setup.c#L144-L156).

So drivers must write back and drop the cache lines themselves. What people said about it in 2003 differs. Genesi, seller of the Pegasos, said the chip misses answers from the processor's caches, and that data gets lost. Hyperion, maker of AmigaOS 4, said it was a matter of writing the drivers to suit. Source: [amiga-news.de, November 2003](https://amiga-news.de/en/news/AN-2003-11-00027-EN.html). Later Pegasos I boards got a hardware fix called "April", and then "April 2": [Wikipedia, Genesi Pegasos](https://en.wikipedia.org/wiki/Genesi_Pegasos).

The AmigaOne SE handbook text speaks of an "Articia S with fix". What was fixed is not known.

**Disk and network at once.** The AmigaOne XE can lock up when the disk port of the south bridge and the network chip work at the same time. That was traced to the south bridge: see [AmigaOne](../../machines/amigaone/index.md#known-faults-of-the-boards).

## Not known

| What | What would settle it |
|---|---|
| Full meaning of the registers | The data book |
| Differences between Articia S and Articia Sa | Mai Logic named the Sa in [August 2003](https://amiga-news.de/en/news/AN-2003-08-00067-EN.html) with its own interrupt controller, clock generator and timers. No board with it was found |
| How $44 is built up | The data book. QEMU's own source marks it as unknown |

## Sources

- U-Boot 2010.06, Linux and QEMU source at the lines linked above. Read.
- *AmigaOne XE Motherboard User Manual*: <https://intuitionbase.com/sites/default/files/2024-08/AmigaOne-XE_Motherboard_UserManual.pdf>. Read.
- Not found: the Articia S Data Book.
