# Pegasos I and II

The Pegasos boards were designed by bplan (Germany) and sold by Genesi. They were made for [MorphOS](../powerpc/software.md#morphos), and AmigaOS 4 came to the Pegasos II in January 2009. They are PC-style boards with a PowerPC processor on a card. There is no Amiga custom chip in them.

The Pegasos II is the best documented of all PowerPC boards for Amiga systems: its makers put the full schematics on the web. They are at [powerdeveloper.org](https://www.powerdeveloper.org/platforms/pegasos/schematics), 32 sheets, board revision 2B5, March 2004.

## Models

| | Pegasos I | Pegasos II |
|---|---|---|
| Chip between processor and PCI | [Articia S](../../chips/articia-s/index.md) | [Marvell MV64361](../../chips/mv64361/index.md) |
| South bridge | [VT8231](../../chips/vt82c686b/index.md) | The same |
| Processor card | 750CXe | 750CXe at 600 MHz or MPC7447 at 1 GHz |
| Memory | 168-pin PC133, registered | Two sockets for 184-pin DDR, 266 MHz, up to 2 GB. Two modules at once only on revision 2B5 |
| Network | 100 Mbit | One gigabit, one 100 Mbit |
| End of sale | Withdrawn because of faults in the Articia S; later boards had a fix called "April", then "April 2" | 2006, because of the new rules on lead in solder |

Source: [Wikipedia, Genesi Pegasos](https://en.wikipedia.org/wiki/Genesi_Pegasos); IntuitionBase, [Pegasos II](https://intuitionbase.com/system/pegasos2); *Pegasos II Instruction Manual*.

The Pegasos II was also sold as the Open Desktop Workstation (ODW). Both have the MicroATX format, 236 x 172 mm. Both have an AGP slot (1X speed, 3.3 V cards only), three PCI slots, FireWire, USB 1.1, sound, two IDE plugs, floppy, serial, parallel, PS/2, game port and infrared.

The rest of this page is about the Pegasos II unless it says otherwise.

## Block diagram

```mermaid
flowchart LR
    CPU["Processor card<br/>750CXe or MPC7447"]
    NB["Marvell MV64361<br/>memory, two PCI buses<br/>interrupts, network"]
    RAM["DDR memory<br/>up to 2 GB"]
    ROM["Boot ROM 512 KB<br/>Open Firmware"]
    AGP["AGP slot<br/>PCI bus 0"]
    GBE["88E1111<br/>gigabit network"]
    PCI["Three PCI slots<br/>PCI bus 1"]
    FW["VT6306<br/>FireWire"]
    SB["VIA VT8231<br/>PCI bus 1, device 12"]
    IO["IDE, USB, sound<br/>second network, floppy<br/>serial, parallel, clock"]
    CPU <--> NB
    NB <--> RAM
    NB <--> AGP
    NB <--> GBE
    NB <--> PCI
    NB <--> FW
    NB <--> SB
    SB --> ROM
    SB <--> IO
    SB -- "interrupt, pin 31" --> NB
    NB -- "interrupt" --> CPU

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
    class GBE,FW,IO out
```

## Chips on the Pegasos II

| Part | What it is |
|---|---|
| Marvell MV64361 | Memory, PCI, interrupts, gigabit network |
| VIA VT8231 | PC parts, sound, second network port, bus to the boot ROM |
| Flash ROM | The board can be fitted with one of several types |
| VIA VT6306 | FireWire, three ports |
| Marvell 88E1111 | Cable side of the gigabit port |
| Realtek RTL8201 | Cable side of the 100 Mbit port |
| STAC9766 | Sound codec, AC97 |
| Si3014, Si3025, Si3048 | Modem parts |
| ICS9248-151 | Clock maker, from a 14.318 MHz crystal |
| 93C46 | Small settings memory |
| CR2032 | Battery for the clock in the VT8231 |

Source: schematics, revision 2B5.

## Memory map of the Pegasos II

The MV64361 can put everything anywhere. This is the map that the firmware leaves, as far as it could be read from other programs.

!!! info "Not in the Commodore documents"
    | Address | Size | What it is |
    |---|---|---|
    | $00000000 | up to 2 GB | Memory |
    | $80000000-$BFFFFFFF | 1 GB | Memory of PCI bus 1: slots, FireWire, south bridge |
    | $C0000000-$DFFFFFFF | 512 MB | Memory of PCI bus 0: AGP |
    | $F1000000 | 64 KB | Registers of the MV64361 |
    | $F2000000 | 256 KB | Memory inside the MV64361, turned on by Linux |
    | $F8000000 | 16 MB | I/O of PCI bus 0 |
    | $F9000000 | 16 MB | The lowest 16 MB of PCI bus 0 memory |
    | $FD000000 | 16 MB | The lowest 16 MB of PCI bus 1 memory |
    | $FE000000 | 16 MB | I/O of PCI bus 1. The PC ports sit here |
    | $FF800000-$FFFFFFFF | 8 MB | The top of PCI bus 1. The boot ROM shows up here at $FFF00000, 512 KB |

    Source: [QEMU, mv64361.c lines 883 to 923](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/pci-host/mv64361.c#L883-L923), [QEMU, pegasos.c lines 435 to 446](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L435-L446), [QEMU, pegasos.c lines 47 to 50](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L47-L50); [Linux, pegasos_eth.c lines 20 to 35](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/chrp/pegasos_eth.c#L20-L35). Addresses and sizes are worked out from the register values given there. QEMU's own note says that the real chip may load them from a small memory on the board.

The boot ROM hangs on the 8-bit bus of the VT8231, not on the MV64361 (schematics, sheets 25 and 26). So a read of the ROM goes through the top window of PCI bus 1. The MV64361's own boot ROM window is off in the values QEMU uses. That is worked out from both.

PCI configuration goes through the registers of the MV64361: $F1000CF8 and $F1000CFC for bus 0, $F1000C78 and $F1000C7C for bus 1. See the [chip page](../../chips/mv64361/index.md#pci-configuration).

The Pegasos I has the map of the [Articia S](../../chips/articia-s/index.md#address-map) with one difference: the boot ROM is at $FFF80000, and the processor starts at $FFFC0100. [QEMU, pegasos.c lines 92 to 106](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L92-L106), [QEMU, pegasos.c lines 193 to 198](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L193-L198).

## PCI devices and interrupts

PCI bus 1 on the Pegasos II:

| Device | Select line | Number | Its lines A, B, C, D go to board lines |
|---|---|---|---|
| FireWire | AD17 | 1 | A to D |
| Slot 4 | AD21 | 5 | D, A, B, C |
| Slot 3 | AD22 | 6 | C, D, A, B |
| Slot 2 | AD23 | 7 | B, C, D, A |
| South bridge | AD28 | 12 | Its own |

The AGP slot is on bus 0 and uses line A. Source: schematics, revision 2B5. The device numbers are worked out from the select lines by the common rule that device n is selected by AD(16+n). The 12 of the south bridge agrees with Linux and QEMU.

The four board lines go to two places at once: to pins 12 to 15 of the MV64361, and to the interrupt inputs of the VT8231. The VT8231's own output goes to pin 31 of the MV64361. From there one line goes to the processor. Source: schematics (pins MPP12 to 15 and MPP31); [QEMU, pegasos.c lines 108 to 147](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L108-L147).

!!! info "Not in the Commodore documents"
    - The firmware sends all four PCI lines to PC interrupt 9.
      Source: [QEMU, pegasos.c lines 447 to 462](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L447-L462).
    - Linux asks only the south bridge's 8259 for the interrupt number.
      Source: [Linux, setup.c lines 509 to 518](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/chrp/setup.c#L509-L518).
    - The gigabit network also uses interrupt 9. It is port 1 of the MV64361, with its cable chip at address 7.
      Source: [Linux, pegasos_eth.c lines 73 to 94](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/chrp/pegasos_eth.c#L73-L94).

## Set-up of the PC parts

!!! info "Not in the Commodore documents"
    | Part | Setting |
    |---|---|
    | Serial port | Port $2F8, not the usual $3F8 |
    | Parallel port | Port $3BC |
    | Floppy | Port $3F0 |
    | IDE | Interrupt 14 and 15, old PC addresses |
    | Power control ports | $0F00 |
    | SMBus ports | $0D00. The memory module answers at $57 |

    Source: [QEMU, pegasos.c lines 435 to 499](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L435-L499), [QEMU, pegasos.c lines 261 to 264](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L261-L264). The port numbers are worked out from the register values.

    The disk port has registers that say it runs in the newer PCI way, while it only works the old way. A driver that believes the registers fails.
    Source: [Linux, pci.c lines 360 to 387](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/chrp/pci.c#L360-L387).

## Clocks

| Clock | Value |
|---|---|
| Processor bus | 133 MHz: QEMU's value for the Pegasos II, [QEMU, pegasos.c lines 774 to 780](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L774-L780). The highest the MV64361 allows |
| Time base and decrementer | A quarter of the bus clock |
| Crystal of the clock chip | 14.318 MHz |

Source: [QEMU, pegasos.c lines 173 to 175](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L173-L175); schematics.

The second level cache of the processor may be off when the firmware hands over. Linux turns it on: [Linux, setup.c lines 217 to 240](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/chrp/setup.c#L217-L240).

## Firmware

The boards start with SmartFirmware, an Open Firmware (IEEE 1275). It has a command line, reads several disk formats and gives the operating system a tree that describes all parts of the machine. The Pegasos version was never opened.

- Its manual is at [IntuitionBase](https://intuitionbase.com/sites/default/files/2024-08/Manual_SmartFirmware.pdf).
- An updater of April 2004 is in the [Internet Archive](http://web.archive.org/web/20071021223056/http://www.bplan-gmbh.de/up050404/up050404). The ROM contents are inside: [QEMU, amigang.rst lines 91 to 100](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/docs/system/ppc/amigang.rst#L91-L100).
- It starts from a disk with an Amiga partition table (RDB) whose start partition is in AFFS or ext2 format (Wikipedia).

Commands to start a system:

| System | Command | Source |
|---|---|---|
| MorphOS from CD | `boot /pci/ide/cd boot.img` | *Pegasos II Instruction Manual* |
| AmigaOS 4.1 from CD | `boot cd amigaboot.of` | *Installation of AmigaOS 4.1 on Pegasos II* |
| AmigaOS 4.1 from disk | `boot hd:0 amigaboot.of bootdevice=DHY`, with DHY the name of the system partition | The same |

The operating system also calls the firmware while it runs, for PCI configuration, restart and power off. This part is called RTAS.

!!! info "Not in the Commodore documents"
    The numbers of the RTAS calls: 0 restart itself, 1 read and 2 write settings, 3 read and 4 set the time, 6 look for events, 7 check exception, 8 read and 9 write PCI configuration, 10 show a character, 11 set indicator, 17 power off, 18 suspend, 19 hibernate, 20 restart.
    Source: [QEMU, pegasos.c lines 577 to 593](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L577-L593).

    Linux reaches PCI configuration only this way: [Linux, pci.c lines 188 to 204](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/chrp/pci.c#L188-L204).

QEMU can also start a system without the ROM. It then plays the part of the Open Firmware itself: [QEMU, pegasos.c lines 501 to 575](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L501-L575).

## Operating systems

| System | Pegasos I | Pegasos II |
|---|---|---|
| MorphOS | Yes | Yes |
| AmigaOS 4 | No | From 4.1, January 2009 |
| Linux | Yes | Yes, up to Debian 8 without extra work |

Source: [MorphOS hardware list](https://morphos-team.net/hardware); [AmigaOS supported hardware](https://www.amigaos.net/content/72/supported-hardware); QEMU documentation.

The AmigaOS kernel for the Pegasos II cannot handle PCI cards with 64-bit addresses. A start program can change them to 32 bits first: [BBoot, README.rst lines 29 to 36](https://github.com/derfsss/bboot/blob/2450f44d9df965df55119ae9200546b872f0d31c/README.rst#L29-L36).

## In emulators

QEMU has `pegasos1` and `pegasos2`. The second runs MorphOS and AmigaOS 4. Not emulated are the gigabit network, FireWire and the memory inside the MV64361: [QEMU, amigang.rst lines 67 to 100](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/docs/system/ppc/amigang.rst#L67-L100).

## Not known

| What | What would settle it |
|---|---|
| Bus clock of each processor card. For the Pegasos I QEMU uses 33 MHz, which is hard to believe: [QEMU, pegasos.c lines 758 to 764](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L758-L764) | The jumper table or a card |
| The real values the board loads into the MV64361 | Reading register $278 and the windows on a board |
| What "April" and "April 2" change | A photo and notes from bplan |
| Boards before revision 2B5 | Older schematics |

## Sources

- bplan and Genesi, *Pegasos II Schematics*, revision 2B5: <https://www.powerdeveloper.org/platforms/pegasos/schematics>. Read by eye on the sheets for PCI, interrupts, network and clocks.
- bplan, *Pegasos II Instruction Manual*, revision 1.02, 2004: <https://intuitionbase.com/sites/default/files/2024-08/Pegasos%20II%20Instruction%20Manual.pdf>. Read.
- *Installation of AmigaOS 4.1 on Pegasos II* by Amedia Computers: <https://intuitionbase.com/sites/default/files/2024-08/Installation_AmigaOS_4.1_Pegasos2_English.pdf>. Read.
- VIA, *VT8231 South Bridge*, revision 2.32: <https://www.bitsavers.org/components/viaTechnologies/VT8231_South_Bridge_rev_2.32_20040510.pdf>. Register overview read.
- QEMU, Linux and BBoot source at the lines linked above. Read.
- Wikipedia, *Genesi Pegasos*. Used for history.
