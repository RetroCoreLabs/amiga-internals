# Sam460ex and its family

A board from ACube Systems (Italy) with the PowerPC 460EX, shown in April 2010. The 460EX is one chip with a processor of the 440 type, memory control, PCI, PCI Express, USB, SATA and network. The board was sold on its own and in complete machines, one of them called **AmigaOne 500**. AmigaOS 4.1 came for it in January 2011.

The AmigaOne 500 is not an Amiga 500. The two have only the number in common.

## Models

| Model | Year | Difference |
|---|---|---|
| Sam460ex | 2010 | The first board, described below |
| AmigaOne 500 | 2011 | A complete machine with a Sam460ex and a SATA card in the PCI slot |
| Sam460cr | 2014 or 2015 | No SM502 graphics and sound chip. From January 2015 the AmigaOne 500 had this board, at 1.10 GHz, with a SiI3114 SATA card and an Envy24HT sound card |
| Sam460LE | Not checked | Micro-ATX size, microSD card |

Source: [Wikipedia, Sam460ex](https://en.wikipedia.org/wiki/Sam460ex); [IntuitionBase, Sam460LE](https://intuitionbase.com/system/sam-460le).

## What is on the board

| Part | Detail |
|---|---|
| Size | Flex-ATX, 216 x 170 mm |
| Processor | AMCC 460EX, up to 1.15 GHz |
| Memory | One DDR2 socket for a 200-pin module, 2 GB at most |
| Graphics and sound | Silicon Motion SM502 with up to 64 MB, Realtek ALC655 sound codec |
| PCI Express | One long slot with 4 lanes, one slot with 1 lane |
| PCI | One slot, 32 bits, 33 or 66 MHz, 3.3 V |
| SATA | One port. It shares its wires with the 1-lane slot. Jumper J16 and a firmware setting choose which one works |
| USB | Six USB 2.0 ports and one USB 1.1 port |
| Network | One gigabit port, a second as an option |
| Programmable chip | Lattice XP2, 80 pins to an expansion plug |
| Other | SD card reader, serial port, two I2C plugs, clock chip |
| Firmware | U-Boot 2010.06 |

Source: *Sam460ex User Guide*, version 1.3, December 2012.

## Block diagram

```mermaid
flowchart LR
    CPU["AMCC 460EX<br/>processor, memory control<br/>UART, I2C, interrupts"]
    RAM["DDR2 memory<br/>up to 2 GB"]
    ROM["Flash ROM<br/>U-Boot"]
    FPGA["Lattice XP2<br/>programmable chip"]
    SM["SM502<br/>graphics and sound<br/>PCI device 6"]
    PCI["PCI slot"]
    PCIE["PCI Express<br/>4 lanes and 1 lane"]
    IO["USB, SATA, network<br/>inside the 460EX"]
    I2C["Clock M41T62<br/>settings memories"]
    CPU <--> RAM
    CPU <--> ROM
    CPU <--> FPGA
    CPU <--> SM
    CPU <--> PCI
    CPU <--> PCIE
    CPU <--> IO
    CPU <--> I2C

    classDef cpu fill:#1565C0,stroke:#90CAF9,stroke-width:2px,color:#fff
    classDef mem fill:#2E7D32,stroke:#A5D6A7,stroke-width:2px,color:#fff
    classDef disk fill:#7B1FA2,stroke:#CE93D8,stroke-width:2px,color:#fff
    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    classDef out fill:#AD1457,stroke:#F48FB1,stroke-width:2px,color:#fff
    classDef bus fill:#455A64,stroke:#B0BEC5,stroke-width:2px,color:#fff
    class CPU cpu
    class RAM mem
    class ROM disk
    class FPGA,I2C chip
    class SM,IO out
    class PCI,PCIE bus
```

## Memory map

The 460EX has 36 address lines inside. A program uses 32-bit addresses, and the memory unit adds the top four bits. The table gives both: where U-Boot makes a part visible, and where it really is.

!!! info "Not in the Commodore documents"
    | Program address | Real address | Size | What it is |
    |---|---|---|---|
    | $00000000 | $0_00000000 | up to 2 GB | Memory |
    | $80000000 | $C_80000000 | 512 MB | PCI memory |
    | $A0000000 | $D_A0000000 | 768 MB | PCI Express memory |
    | $D0000000 | $C_00000000 | 256 MB | PCI I/O, configuration and bridge registers |
    | $E0000000 | $D_00000000 | 16 MB | PCI Express 0 configuration of cards |
    | $E1000000 | $D_20000000 | 16 MB | PCI Express 1 configuration of cards |
    | $E2000000 | $4_BFF00000 | 1 MB | USB and SATA registers |
    | $E3000000 | $D_10000000 | 1 KB | PCI Express 0, its own configuration |
    | $E3001000 | $D_30000000 | 1 KB | PCI Express 1, its own configuration |
    | $E4000000 | $C_08010000 | 16 KB | PCI Express link registers |
    | $E5000000 | $4_00000000 | 1 MB window | Memory inside the chip |
    | $EF000000 | $4_EF000000 | 16 MB | Chip registers. Serial, I2C, network from $EF600000 |
    | $F0000000 | $4_F0000000 | 256 MB | Local bus |
    | $FF000000 | $4_FF000000 | 2 MB | Programmable chip, 16 bits wide |
    | $FFF00000 | $4_FFF00000 | 1 MB | Flash ROM. The processor starts at $FFFFFFFC |

    Source: [U-Boot for the Sam460ex, init.S lines 41 to 89](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/board/ACube/Sam460ex/init.S#L41-L89), [U-Boot for the Sam460ex, Sam460ex.h lines 40 to 101](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/include/configs/Sam460ex.h#L40-L101), [U-Boot for the Sam460ex, Sam460ex.h lines 440 to 451](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/include/configs/Sam460ex.h#L440-L451); start address [QEMU, sam460ex.c lines 51 to 57](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/sam460ex.c#L51-L57).

    The size of the flash is not certain. U-Boot sets 1 MB. A note in QEMU says that the real board seems to have 512 KB: [QEMU, sam460ex.c lines 88 to 104](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/sam460ex.c#L88-L104).

Parts inside the chip, at their real addresses:

!!! info "Not in the Commodore documents"
    | Real address | Part | Interrupt |
    |---|---|---|
    | $4_BFFD0000 | USB 1.1, OHCI | Controller 2, input 30 |
    | $4_BFFD0400 | USB 2.0, EHCI | Controller 2, input 29 |
    | $4_EF600300 | Serial port 0 | Controller 1, input 1 |
    | $4_EF600400 | Serial port 1 | Controller 0, input 1 |
    | $4_EF600700 | I2C bus 0 | Controller 0, input 2 |
    | $4_EF600800 | I2C bus 1 | Controller 0, input 3 |
    | $C_08000000 | PCI I/O | |
    | $C_0EC00000 | PCI registers | Controller 1, input 0, for all four PCI lines |

    Source: [QEMU, sam460ex.c lines 338 to 458](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/sam460ex.c#L338-L458).

## Interrupts

The chip has four interrupt controllers with 32 inputs each. Controllers 1, 2 and 3 report to controller 0, on inputs 30, 10 and 16. Their critical output goes to the input one higher.

!!! info "Not in the Commodore documents"
    | External line | Used by |
    |---|---|
    | 0 | Network cable chip |
    | 1 and 3 | Programmable chip |
    | 2 | PCI, all four lines together |
    | 11 | Clock chip |
    | 12 | SM502 |

    Source: [U-Boot for the Sam460ex, Sam460ex.c lines 105 to 111](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/board/ACube/Sam460ex/Sam460ex.c#L105-L111); the way they are joined: [QEMU, sam460ex.c lines 282 to 311](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/sam460ex.c#L282-L311).

    The firmware writes a number in each PCI device: 116 for the SM502, 32 for everything in the PCI slot. The number is the controller times 32 plus the input, so 116 is input 20 of controller 3.
    Source: [U-Boot for the Sam460ex, Sam460ex.c lines 566 to 619](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/board/ACube/Sam460ex/Sam460ex.c#L566-L619).

    The sources disagree on polarity. The comments in U-Boot call lines 2 (PCI) and 12 (SM502) active low: [U-Boot for the Sam460ex, Sam460ex.c lines 121 to 143](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/board/ACube/Sam460ex/Sam460ex.c#L121-L143). The notes of a start program for the emulated board say that all lines, PCI too, are active high there: [BBoot, README-sam460.rst lines 117 to 121](https://github.com/derfsss/bboot/blob/2450f44d9df965df55119ae9200546b872f0d31c/README-sam460.rst#L117-L121).

## Clocks

!!! info "Not in the Commodore documents"
    | Clock | Value |
    |---|---|
    | Board clock into the 460EX | 50 MHz |
    | Serial port clock | 11.0592 MHz, from outside |
    | Processor | 1150 MHz in QEMU |
    | Main bus inside the chip | 230 MHz in QEMU |
    | Bus of the simple parts, local bus | 115 MHz in QEMU |

    Source: [U-Boot for the Sam460ex, Sam460ex.h line 40](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/include/configs/Sam460ex.h#L40), [U-Boot for the Sam460ex, Sam460ex.h line 115](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/include/configs/Sam460ex.h#L115), [QEMU, sam460ex.c lines 74 to 78](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/sam460ex.c#L74-L78).

## I2C devices

!!! info "Not in the Commodore documents"
    | Address | Device |
    |---|---|
    | $50 | Data of the memory module |
    | $54 | Memory with the U-Boot settings |
    | $68 | Clock chip, M41T62 |

    Source: [U-Boot for the Sam460ex, Sam460ex.h line 235](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/include/configs/Sam460ex.h#L235), [U-Boot for the Sam460ex, Sam460ex.h lines 246 to 247](https://github.com/qemu/u-boot-sam460ex/blob/60b3916f33e617a815973c5a6df77055b2e3a588/include/configs/Sam460ex.h#L246-L247), [QEMU, sam460ex.c lines 342 to 348](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/sam460ex.c#L342-L348). QEMU has the similar M41T80 in place of the M41T62.

## Start-up

The board starts with U-Boot. ACube's source for the 2010 version is [kept by the QEMU project](https://github.com/qemu/u-boot-sam460ex), and QEMU ships the built ROM. This makes the Sam460ex one of the few boards here whose firmware can be read and used freely.

U-Boot starts from SATA disks, USB sticks, SD cards and the network. For AmigaOS it reads a second start program from the disk first. Source: *Sam460ex User Guide*, chapter Boot; [QEMU, amigang.rst lines 133 to 139](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/docs/system/ppc/amigang.rst#L133-L139).

What AmigaOS expects to find set up already:

!!! info "Not in the Commodore documents"
    - The table of address translations, with all memory in it.
    - The interrupt controllers with the right polarity.
    - The decrementer running with a tick of 1 ms. AmigaOS does not start it itself.
    - The PCI windows, and every PCI device with its addresses and interrupt number.

    Source: [BBoot, README-sam460.rst lines 93 to 137](https://github.com/derfsss/bboot/blob/2450f44d9df965df55119ae9200546b872f0d31c/README-sam460.rst#L93-L137).

## Operating systems

- AmigaOS 4.1 ([supported hardware](https://www.amigaos.net/content/72/supported-hardware)).
- MorphOS from version 3.8 ([hardware list](https://morphos-team.net/hardware)).
- Linux. ACube has a kernel; the CRUX PPC 2 distribution ran without changes.

## In emulators

QEMU has `sam460ex`. It adds a SiI3112 SATA controller, which the real board does not have, because the SATA port of the 460EX is not emulated: [QEMU, sam460ex.c lines 424 to 444](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/sam460ex.c#L424-L444). AmigaOS runs on it. MorphOS stopped working in version 8.2 of QEMU ([QEMU for Amiga systems](https://qmiga.codeberg.page/)).

## Not known

| What | What would settle it |
|---|---|
| Registers of the programmable chip | ACube's documents for the chip |
| Board schematics | None found |
| The differences of the Sam460cr and LE in detail | Their user guides |
| Whether PCI Express cards interrupt on their own lines | The rest of the U-Boot board file |

## Sources

- ACube, *Sam460ex User Guide*, version 1.3, 8 December 2012: <https://www.acube-systems.biz/download.php?file=Sam460ex_EndUserManual_v1.3.pdf>. Read.
- ACube's U-Boot source, QEMU and BBoot at the lines linked above. Read.
- Wikipedia, *Sam460ex*. Used for history and models.
