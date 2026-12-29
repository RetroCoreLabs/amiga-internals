# AmigaOne SE, XE and Micro-A1

The first AmigaOne machines, sold by Eyetech (England) from 2002 to 2005. They are PC-style boards with a PowerPC processor. There is no Amiga custom chip in them. They run AmigaOS 4 and Linux. The boards are designs by Mai Logic, called Teron, that Eyetech sold with its own firmware.

Later machines also carry the name AmigaOne: [X1000](../amigaone-x1000/index.md), [X5000](../amigaone-x5000/index.md), [A1222](../a1222/index.md), and the AmigaOne 500, which is a [Sam460ex](../sam460ex/index.md).

## Models

| | AmigaOne SE | AmigaOne XE | Micro-A1-C |
|---|---|---|---|
| Mai Logic board | Teron CX | Name not found in a source | Teron Mini |
| Size | ATX | ATX | Mini-ITX, 170 x 170 mm |
| Processor | 750CXe at 600 MHz, soldered | Module in a 300-pin MegArray socket | The same socket, 800 MHz as sold |
| Sold | 2002 to 2004, only to developers and testers | 2003 and 2004 | 2004 and 2005 |
| Memory | Two 168-pin DIMM, PC133, up to 2 GB | The same, with or without ECC | One SODIMM, PC133, up to 2 GB |
| AGP slot | One | One | None: a Radeon 7000 with 32 MB is on the board |
| PCI slots | Three 33 MHz, one 66 MHz | The same | One; four with a riser card |
| Sound | AC97 | AC97; left out on later boards | CMedia CMI8738 |
| Network | 3Com 3C920, 10/100 | The same | The same |
| IDE | Two 40-pin plugs | The same | One 40-pin, one 44-pin |
| Floppy | Yes | Yes | None |

Source: IntuitionBase, [AmigaOne SE](https://intuitionbase.com/system/amigaone-g3se); *AmigaOne-XE Motherboard User Manual*; *The Unofficial uA1-C Handbook*; the names SE to CX, the years and the missing sound chip from [Wikipedia, AmigaOne](https://en.wikipedia.org/wiki/AmigaOne).

Processor modules for the XE:

| Module | Source |
|---|---|
| One or two 750FX | XE manual |
| One MPC7441 or MPC7451 | XE manual |
| One or two MPC7410 | XE manual |
| G3 up to 800 MHz, G4 up to 933 MHz; 7451, later 7455; often set to 800 MHz because of heat | Wikipedia |
| 7457 at 1.267 GHz, by ACube, 2007 | Wikipedia |

The socket looks like that of the Power Macintosh G4 but is wired differently (Wikipedia). A Micro-A1-I ("Industrial") was announced as well, but never made (Wikipedia).

## Block diagram

```mermaid
flowchart LR
    CPU["PowerPC G3 or G4<br/>100 or 133 MHz bus"]
    NB["Articia S<br/>memory, PCI, AGP"]
    RAM["SDRAM<br/>up to 2 GB"]
    ROM["Boot ROM<br/>512 KB, $FFF00000"]
    AGP["AGP and 66 MHz PCI slot<br/>PCI bus 1"]
    PCI["Three 33 MHz PCI slots<br/>PCI bus 0"]
    NET["3Com 3C920<br/>network"]
    SB["VIA VT82C686B<br/>PCI device 7"]
    PC["IDE, USB, sound, floppy<br/>serial, parallel, clock<br/>keyboard, mouse"]
    CPU <--> NB
    NB <--> RAM
    NB --> ROM
    NB <--> AGP
    NB <--> PCI
    NB <--> NET
    NB <--> SB
    SB <--> PC
    SB -- "interrupt" --> CPU

    classDef cpu fill:#1565C0,stroke:#90CAF9,stroke-width:2px,color:#fff
    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    classDef mem fill:#2E7D32,stroke:#A5D6A7,stroke-width:2px,color:#fff
    classDef disk fill:#7B1FA2,stroke:#CE93D8,stroke-width:2px,color:#fff
    classDef bus fill:#455A64,stroke:#B0BEC5,stroke-width:2px,color:#fff
    classDef out fill:#AD1457,stroke:#F48FB1,stroke-width:2px,color:#fff
    class CPU cpu
    class NB,SB chip
    class RAM mem
    class ROM disk
    class AGP,PCI bus
    class NET,PC out
```

Not certain in the drawing: which chip the boot ROM is wired to. The first firmware has a name, XDPROM, for a bit in the Articia S that would put it on that chip's own 8-bit bus: [U-Boot 2010.06, articiaS.h lines 99 to 110](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/articiaS.h#L99-L110). A schematic would settle it.

## Chips

| Part | What it is |
|---|---|
| [Articia S](../../chips/articia-s/index.md) by Mai Logic | Memory, PCI and AGP. PCI number $10CC, $0660 |
| [VT82C686B](../../chips/vt82c686b/index.md) by VIA | All the PC parts. PCI number $1106, $0686 |
| 3C920 (also written 920C) by 3Com | Network. PCI number $10B7, $9200, as the 3C905C |
| Radeon 7000 by ATI | Graphics, Micro-A1 only |
| CMI8738 by CMedia | Sound, Micro-A1 only |

The network chip's PCI number is from the first firmware: [U-Boot 2010.06, enet.c lines 38 to 41](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/enet.c#L38-L41).

## Memory map

!!! info "Not in the Commodore documents"
    | Address | Size | What it is |
    |---|---|---|
    | $00000000 | up to 2 GB | Memory |
    | $80000000-$FCFFFFFF | 2,000 MB | PCI memory |
    | $FD000000 | 16 MB | The lowest 16 MB of PCI memory |
    | $FD0E0000 | 32 KB | Settings memory with battery (NVRAM) |
    | $FE000000 | 12 MB | PCI I/O. The PC ports sit at $FE000000 plus the port number |
    | $FEC00CF8 | 4 bytes | PCI configuration address |
    | $FEE00CFC | 4 bytes | PCI configuration data |
    | $FEF00000 | 1 byte | Interrupt acknowledge |
    | $FFF00000 | 512 KB | Boot ROM. The processor starts at $FFF00100 |

    Source: [Linux, amigaone.dts lines 40 to 51](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/boot/dts/amigaone.dts#L40-L51); [U-Boot 2010.06, AmigaOneG3SE.h lines 126 to 138](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/include/configs/AmigaOneG3SE.h#L126-L138), [U-Boot 2010.06, AmigaOneG3SE.h lines 243 to 248](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/include/configs/AmigaOneG3SE.h#L243-L248).

QEMU gives the settings memory 4 KB, enough for the firmware it runs: [QEMU, amigaone.c lines 64 to 65](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/amigaone.c#L64-L65).

## Clocks

The board makes all clocks from 14.318 MHz. Jumpers JP11 to JP13 choose a processor bus of 100 or 133 MHz. AGP runs at 66.67 MHz, PCI at 33.33 MHz, USB at 48 MHz. Source: XE manual, section 4.3.1.

The processor's time base and decrementer count at a quarter of the bus clock, as on all processors of this kind: 25 or 33.3 MHz. [Linux, amigaone.dts lines 22 to 32](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/boot/dts/amigaone.dts#L22-L32); [QEMU, amigaone.c line 289](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/amigaone.c#L289).

!!! info "Not in the Commodore documents"
    The firmware finds out the bus clock by itself. It lets timer 2 of the south bridge run down from 28,636 (24 ms at 1.193 MHz, worked out) and looks how far the time base got. 700,000 counts or more mean 133 MHz, fewer mean 100 MHz.
    Source: [U-Boot 2010.06, via686.c lines 214 to 257](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/via686.c#L214-L257).

## PCI devices and interrupts

!!! info "Not in the Commodore documents"
    | Device | Bus, number | Interrupt lines A, B, C, D of the device go to |
    |---|---|---|
    | Slot 1 | 0, 8 | A, B, C, D |
    | Slot 2 | 0, 9 | B, C, D, A |
    | Slot 3 | 0, 10 | C, D, A, B |
    | Network chip | 0, 6 | D |
    | South bridge | 0, 7 | A, B, C, D |
    | AGP slot | 1, 0 | B, A, C, D |
    | 66 MHz PCI slot | 1, 1 | B, C, D, A |

    Source: [U-Boot 2010.06, articiaS_pci.c lines 146 to 171](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/articiaS_pci.c#L146-L171).

The four lines go to the south bridge, which turns each into one of 16 PC interrupts. The firmware reads the numbers from its settings `pci_irqa` to `pci_irqd`. QEMU's settings use 9, 10, 11 and 7, all by level: [QEMU, amigaone.c lines 67 to 87](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/amigaone.c#L67-L87).

| Number | Used by |
|---|---|
| 0 | Timer |
| 1, 12 | Keyboard, mouse |
| 3, 4 | Serial port 2, serial port 1 |
| 5 | USB |
| 6 | Floppy |
| 7 | Parallel port; PCI line D |
| 8 | Clock |
| 9, 10, 11 | PCI lines A, B, C |
| 14, 15 | IDE |

Source: [Linux, amigaone.dts lines 83 to 162](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/boot/dts/amigaone.dts#L83-L162); [U-Boot 2010.06, articiaS_pci.c lines 87 to 105](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/articiaS_pci.c#L87-L105). For USB, [BBoot](https://github.com/derfsss/bboot) uses 5 too: [BBoot, brd_amigaone.c lines 107 to 130](https://github.com/derfsss/bboot/blob/2450f44d9df965df55119ae9200546b872f0d31c/brd_amigaone.c#L107-L130).

The processor has one interrupt input. When it is taken, a read of $FEF00000 gives the number.

## Start-up

1. The processor starts at $FFF00100 in the boot ROM.
2. The firmware uses its data cache as memory, at $40000000, 32 KB, because no memory works yet.
3. It turns on the settings memory and sets up the PC parts of the south bridge.
4. It reads size and speed of the memory modules over the two-wire bus and sets the memory controller.
5. It copies itself to memory, gives each PCI card its addresses and interrupt number, and runs the graphics card's own ROM. For that it has a small PC processor emulator.
6. It starts the operating system.

Source: [U-Boot 2010.06, AmigaOneG3SE.h lines 150 to 163](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/include/configs/AmigaOneG3SE.h#L150-L163), [U-Boot 2010.06, board_asm_init.S lines 40 to 145](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/board_asm_init.S#L40-L145), [U-Boot 2010.06, articiaS.c lines 396 to 645](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/articiaS.c#L396-L645). The PC emulator: [QEMU documentation](https://www.qemu.org/docs/master/system/ppc/amigang.html).

A restart works by jumping back to $FFF00100 with the exception vectors set to the top of memory (MSR[IP] = 1): [Linux, setup.c lines 126 to 142](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/amigaone/setup.c#L126-L142).

### Firmware

U-Boot, called PPCBoot on the first boards. Eyetech's version can start AmigaOS from its settings menu.

- The source of an early version is in the U-Boot project up to 2010: [U-Boot 2010.06, AmigaOneG3SE.c](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/AmigaOneG3SE.c).
- The source of the version sold later is lost, says the [QEMU documentation](https://www.qemu.org/docs/master/system/ppc/amigang.html). The program itself is a free download from [Hyperion](https://www.hyperion-entertainment.com/index.php/downloads?view=files&parent=28), dated 5 March 2005. The ROM contents are the last 512 KB of the file `updater.image` in it.

!!! info "Not in the Commodore documents"
    AmigaOS 4 calls one routine inside the boot ROM, at $FFF7FF80. It gets a number in r3, shifts it right by 8 bits, inverts all bits and gives it back in r3. A machine that starts AmigaOS without the firmware must supply it.
    Source: [QEMU, amigaone.c lines 57 to 62](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/amigaone.c#L57-L62), [QEMU, amigaone.c lines 319 to 321](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/amigaone.c#L319-L321).

How AmigaOS 4 is loaded and what it expects to find is on the page [Software for PowerPC Amigas](../powerpc/software.md#starting-amigaos-4).

## Known faults of the boards

| Fault | Cause | Way round it |
|---|---|---|
| Cards that write to memory leave old data in the processor's caches; a "coherent" access stops the machine | Articia S, see [its page](../../chips/articia-s/index.md#known-faults) | Drivers clean the caches themselves |
| The XE stops when on-board IDE with fast DMA and the network run together | The south bridge puts a wrong signal on the PCI bus. Eyetech did not know why | A PCI disk card (Silicon Image 0680). Or a board change: the south bridge's bus request and grant move from PREQ4 and PGNT4 to ISAREQ and ISAGNT of the Articia |
| Unplugging a USB device is not noticed | Eight 15 kilo-ohm resistors to ground are missing on the USB data lines | A USB hub, or soldering the resistors |

Source for the last two: Eyetech, two papers of 1 February 2005, in one [zip file at IntuitionBase](https://intuitionbase.com/sites/default/files/2024-08/a1xe_hardware_fixes.zip).

The Micro-A1 does not start without its battery (handbook).

## Operating systems

| System | Remark |
|---|---|
| AmigaOS 4 | Pre-release for developers from April 2004; 4.0 in December 2006; 4.1 in September 2008 (Wikipedia). Must be bought |
| Linux | Sold with the first boards. Support is still in the Linux kernel |
| MorphOS | Not for this machine: it is not in the [list of the makers](https://morphos-team.net/hardware) |

## In emulators

QEMU has a machine `amigaone`, an AmigaOne XE. Its manual names the parts it has: a 7457 processor (others can be chosen), Articia S, VT82C686B, settings memory and a PCI graphics card. It has no 3Com network chip and no AGP bus of its own. Linux and AmigaOS 4 start on it. Source: [QEMU, amigang.rst lines 9 to 65](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/docs/system/ppc/amigang.rst#L9-L65).

## Not known

| What | What would settle it |
|---|---|
| Meaning of most Articia S registers | The Articia S Data Book |
| Which AC97 codec chip is used | A readable photo of an SE or an early XE |
| Board revisions and how many were made | Notes from Eyetech or a dealer |
| Wiring of the MegArray socket | A schematic |
| What the later firmware does differently from the early source | Reading the program |

## Sources

- Mai Logic and Eyetech, *AmigaOne-XE Motherboard User Manual*, revision 1.1, April 2003: <https://intuitionbase.com/sites/default/files/2024-08/AmigaOne-XE_Motherboard_UserManual.pdf>. Read.
- Jonathan Haddock, *The Unofficial uA1-C Handbook*, version 1.13: <https://intuitionbase.com/sites/default/files/2024-08/en_uA1-C_Handbook.pdf>. Read.
- Eyetech, papers on the UDMA and USB faults, 1 February 2005. Read.
- U-Boot, Linux, QEMU and BBoot source at the lines linked above. Read.
- Wikipedia, *AmigaOne*: used where nothing better was found.
