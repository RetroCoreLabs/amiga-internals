# AmigaOne A1222 and A1222+

A smaller, cheaper board for AmigaOS 4, ordered by A-EON and designed by Varisys. It is called "Tabor". The final version, A1222+, was made by ACube and has been on sale since March 2024. Source: [amiga-news.de, March 2024](https://amiga-news.de/en/news/AN-2024-03-00023-EN.html).

It has nothing to do with the Amiga 1200, and it cannot run its software without an emulator.

The *Technical Reference Manual* of the board is public. It is one of the best sources for any PowerPC Amiga.

## The processor and its floating point unit

The processor is a Freescale P1022: two e500v2 cores at 1.2 GHz, 32-bit, with 256 KB of second level cache. The rest of the computer is inside the same chip.

The e500v2 has **no normal PowerPC floating point unit**. It calculates in the ordinary registers with instructions of its own, called SPE. Programs made for other PowerPC Amigas use the normal instructions, so the operating system must do them step by step in software, or the program must be made again. Source for the processor: [Wikipedia, PowerPC e500](https://en.wikipedia.org/wiki/PowerPC_e500).

## What is on the board

| Part | Detail |
|---|---|
| Memory | One DDR3 SO-DIMM socket, 1.5 V, up to DDR3-800 speed. Tested by the maker with 2 GB |
| Slot | One long PCI Express slot with 4 lanes |
| Disk | Two SATA |
| Network | Two gigabit ports, Micrel KSZ9021RN |
| Sound | Wolfson WM8776, line in, line out, microphone |
| Graphics | Display part in the P1022, through a TI TFP410 to a DVI-D plug |
| Programmable chips | "Main CPLD" with fixed content; "GPIO CPLD", a Lattice LCMXO2-640 that the owner may program, with two plugs of 17 pins each |
| Helper processor | A small one for power, fans, voltages and temperature |
| Serial | RS-232 plug |
| Clock | MCP7941x type, with memory |
| Firmware | U-Boot on a microSD card |

Source: *Tabor Technical Reference Manual*, version 1.0.3, chapters 3 to 8. The type of the clock is from [U-Boot for the A1222, hardware.md lines 130 to 140](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L130-L140).

## Block diagram

```mermaid
flowchart LR
    CPU["P1022, two e500v2 cores<br/>memory control, SATA<br/>USB, network, display"]
    RAM["DDR3 SO-DIMM"]
    SD["microSD card<br/>U-Boot"]
    PCIE["PCI Express slot<br/>4 lanes"]
    DVI["TFP410<br/>DVI-D plug"]
    SND["WM8776<br/>sound"]
    PHY["Two KSZ9021RN<br/>gigabit network"]
    MCU["Helper processor<br/>power, fans, heat"]
    MAIN["Main CPLD<br/>local bus"]
    GPIO["GPIO CPLD<br/>two plugs"]
    CPU <--> RAM
    SD --> CPU
    CPU <--> PCIE
    CPU --> DVI
    CPU <--> SND
    CPU <--> PHY
    CPU <-- "serial port 1" --> MCU
    CPU <--> MAIN
    MAIN <--> GPIO
    CPU -- "SPI" --> GPIO

    classDef cpu fill:#1565C0,stroke:#90CAF9,stroke-width:2px,color:#fff
    classDef mem fill:#2E7D32,stroke:#A5D6A7,stroke-width:2px,color:#fff
    classDef disk fill:#7B1FA2,stroke:#CE93D8,stroke-width:2px,color:#fff
    classDef bus fill:#455A64,stroke:#B0BEC5,stroke-width:2px,color:#fff
    classDef out fill:#AD1457,stroke:#F48FB1,stroke-width:2px,color:#fff
    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    class CPU cpu
    class RAM mem
    class SD disk
    class PCIE bus
    class DVI,SND,PHY out
    class MCU,MAIN,GPIO chip
```

## Memory map

The processor has 36 address lines. This is the map that U-Boot makes.

!!! info "Not in the Commodore documents"
    | Program address | Real address | Size | What it is |
    |---|---|---|---|
    | $00000000 | $0_00000000 | 2 GB at most for the firmware | Memory |
    | $80000000 | $C_00000000 | 512 MB | PCI Express 3, turned off |
    | $A0000000 | $C_20000000 | 512 MB | PCI Express 2, turned off |
    | $C0000000 | $C_40000000 | 512 MB | PCI Express 1: the slot. The card sees $E0000000 |
    | $E0000000 | $F_E0000000 | 64 KB | Main CPLD |
    | $FFC00000 | $F_FFC00000 | 3 x 64 KB | PCI Express I/O. Port 1 is at $20000 from the start |
    | $FFE00000 | $F_FFE00000 | 1 MB | Registers of the chip. After reset they are at $FF700000 |

    Source: [U-Boot for the A1222, hardware.md lines 50 to 86](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L50-L86).

Parts inside the chip registers:

!!! info "Not in the Commodore documents"
    | Offset | Part |
    |---|---|
    | $2000 | Memory control |
    | $3000, $3100 | I2C. The devices are on the second one |
    | $4500 | Serial port 0: the plug, 115200 baud |
    | $4600 | Serial port 1: the helper processor, 38400 baud |
    | $7000 | SPI |
    | $9000, $A000, $B000 | PCI Express 2, 1 and 3 |
    | $F000, $F100, $F200 | General pins, banks 1 to 3 |
    | $10000 | Display |
    | $15000 | Sound |
    | $18000, $19000 | SATA |
    | $22000 | USB |
    | $2E000 | SD card |
    | $40000 | Interrupt controller |
    | $B0000, $B1000 | Network ports |
    | $E0000 | System settings |

    Source: [U-Boot for the A1222, hardware.md line 44](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L44), [U-Boot for the A1222, hardware.md lines 76 to 83](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L76-L83), [U-Boot for the A1222, hardware.md line 95](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L95), [U-Boot for the A1222, hardware.md lines 108 to 110](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L108-L110), [U-Boot for the A1222, hardware.md lines 125 to 128](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L125-L128), [U-Boot for the A1222, hardware.md lines 155 to 161](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L155-L161), [U-Boot for the A1222, hardware.md lines 189 to 201](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L189-L201).

## Interrupts from the board

| Line | Used by |
|---|---|
| IRQ0 | Nothing |
| IRQ1 | Main CPLD |
| IRQ2 | Network cable chip 1 |
| IRQ3 | Network cable chip 2 |
| IRQ4 | "GPIO" |
| IRQ5 | Helper processor |

All are level triggered and active low. Source: *Technical Reference Manual*, table 5. The U-Boot notes add that the power button gives a short low pulse on IRQ4: [U-Boot for the A1222, hardware.md line 170](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L170).

## I2C devices

| Address | Device |
|---|---|
| $1A | Sound chip |
| $38 | DVI chip |
| $50 | Memory with network address 2 |
| $51 | Data of the memory module |
| $53 | Memory with the system settings |
| $57 | Memory with network address 1 |
| $5B | Unique number |
| $6E | Clock maker for PCI Express |
| $6F | Clock and its memory |

Source: *Technical Reference Manual*, table 6.

## Main CPLD

It has two ports, 8 bits wide. First write the number of a register, then read or write the data.

| Address from the start | What it is |
|---|---|
| $00 | Number of the register, high byte |
| $01 | Number of the register, low byte |
| $80 | Data |

If bit 7 of the high byte is 0, the high byte alone chooses a register. If it is 1, both bytes give a place in 8 KB of memory, which goes up by one after each access.

| High byte | Name | What it is | Access |
|---|---|---|---|
| $00 | SIG1 | Always $DE | Read |
| $01 | SIG2 | Always $AD | Read |
| $02 | HWREV | Board revision | Read |
| $03 | CPLDREV | Chip revision | Read |
| $04 | MBC2X | Mailbox to the GPIO CPLD | Both |
| $05 | MBX2C | Mailbox from the GPIO CPLD | Both |
| $06 | INT_STATUS | Mailbox interrupts, two bits | Read |
| $07, $08 | | The two mailboxes, reading only | Read |
| $09 | GPIO_OUT | One test pin to the GPIO CPLD | Both |
| $0A | GPIO_IN | One test pin back | Read |
| $10, $11 | FAN_TACHO | Processor fan, turns per second, high and low byte | Read |
| $12 to $15 | FAN1, FAN2 | Case fans, the same way | Read |
| $18 | ETH2STATE | 1 = two network ports fitted, 0 = one | Read |
| $20 to $23 | DATE | Date of the chip content, decimal digits, year first | Read |
| $24 to $27 | TIME | Time of the chip content | Read |
| $5C, $6A | SCR1, SCR2 | Free for any use | Both |

Source: *Technical Reference Manual*, chapter 6. The GPIO CPLD sees the same memory and mailboxes from its side, with interrupts in both directions (chapter 7).

## Helper processor

It listens on serial port 1, at 38400 baud. A command is `#`, a letter and a new line. The answer starts with `$` and the letter.

| Letter | Answer |
|---|---|
| `t` | Three temperatures, in hexadecimal: board, processor, board |
| `v` | Eleven voltages, each two bytes for volts and two for hundredths |
| `f` | Fan drive, 0 to 254, and turns per minute |

Source: *Technical Reference Manual*, chapter 8. The U-Boot notes add `s` for power off: [U-Boot for the A1222, hardware.md lines 163 to 171](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L163-L171).

Two pins of the P1022 also go to it, both active low: GPIO3_15 restarts the board and GPIO3_16 turns it off.

## Clocks

A 66.66 MHz clock drives the main part and the memory part of the P1022. All others are multiples of it. The multiples on the real board are not known. [U-Boot for the A1222, hardware.md lines 13 to 22](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L13-L22), [U-Boot for the A1222, hardware.md lines 219 to 222](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L219-L222).

## Start-up

The P1022 loads a first program from the microSD card. That one starts the memory and loads U-Boot.

| Blocks on the card, 512 bytes each | What it is |
|---|---|
| $0000, 256 blocks | First program |
| $0100, 1792 blocks | U-Boot |
| $0800, 10240 blocks | Pictures |
| $3000, 16 blocks | Settings |
| $4000, 4096 blocks | Program that loads AmigaOS |

Source: *Technical Reference Manual*, table 20. The table gives $4FFFF as the last block of the last part. With 4096 blocks it must be $4FFF (worked out).

## Operating systems

- AmigaOS 4.1.
- Linux. A kernel for the board exists: [U-Boot for the A1222, hardware.md lines 3 to 7](https://github.com/derfsss/u-boot_A1222/blob/9bfbc801b8ebec66bb4860fe0e8d15db9d786626/docs/hardware.md#L3-L7).
- MorphOS does not list it ([hardware list](https://morphos-team.net/hardware)).

## In emulators

No emulator of the board was found.

## Not known

| What | What would settle it |
|---|---|
| Processor, memory and bus clock on real boards | The clock settings read from a board |
| What differs between the A1222 and the A1222+ in detail | A manual for the A1222+ |
| How AmigaOS does the missing floating point instructions | Its documents for developers |

## Sources

- A-EON, *Tabor Technical Reference Manual*, version 1.0.3, 18 February 2020: <https://intuitionbase.com/sites/default/files/2024-09/trm_tabor_1.0.3.pdf>. Read.
- U-Boot for the A1222, hardware notes at the lines linked above. Read.
- amiga-news.de, *A1222-Plus boards can be ordered*, March 2024: <https://amiga-news.de/en/news/AN-2024-03-00023-EN.html>. Read.
- Wikipedia, *PowerPC e500*. Used for the floating point part.
