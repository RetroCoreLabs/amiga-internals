# NE2000-type Ethernet cards in the card slot

Many 16-bit PCMCIA Ethernet cards are built around the National Semiconductor DP8390 network chip (or a copy of it) wired the same way as the Novell NE2000 PC card. Such a card works in the [card slot](../pcmcia.md) of the Amiga 600 and Amiga 1200. Commodore never made or documented one. What is written here comes from the Linux driver for these cards on the Amiga (`apne.c`), from the reference programs and from the card slot rules.

The card used as the example is the CNet CN40BC.

## Summary

| Item | Value |
|---|---|
| Kind of card | I/O card, 16-bit PCMCIA, no common memory |
| Chip | DP8390 or a compatible chip, NE2000 wiring |
| I/O port base on the card | `$300` |
| Registers | 16 chip registers at ports `$300` to `$30F`, data port at `$310`, reset port at `$31F` |
| Amiga addresses | even ports at `$A20000 + port`, odd ports at `$A30000 + port - 1` |
| Configuration register | attribute memory, `$A003F8` |
| Interrupt | the card interrupt bit (bit 2) of [Gayle](../../chips/gayle/index.md); level 2 as set up by the Linux driver |
| Ethernet address | six bytes in a small ROM on the card, read through the data port |

## The card's description (tuples)

The description of the example card, as tuples in attribute memory (even bytes from `$A00000`):

| Tuple | Code | Data bytes | Meaning |
|---|---|---|---|
| `CISTPL_DEVICE` | `$01` | `$00 $00 $FF` | No common memory. |
| `CISTPL_VERS_1` | `$15` | `$04 $01`, then four strings, then `$FF` | Version 4.1. Strings: "CNet", "CN40BC Ethernet", "D", "NE2000". Each string ends with a zero byte. |
| `CISTPL_CONFIG` | `$1A` | `$01 $20 $F8 $03 $03` | Two address bytes; last configuration number `$20`; configuration register at `$03F8`; the last byte says which configuration registers exist. |
| `CISTPL_CFTABLE_ENTRY` | `$1B` | `$E0 $81 $1D $3F $55 $4D $5D $06 $86 $46 $26 $FC $24 $65 $30 $FF $FF` | One configuration. The low 6 bits of the first byte give configuration number `$20`. |
| `CISTPL_FUNCID` | `$21` | `$06 $00` | Kind of card: 6 = network. |
| `CISTPL_END` | `$FF` | | End. |

!!! info "Not in the Commodore documents"
    The bytes above are the description the reference programs give their NE2000 card. A driver that looks for the string "NE2000" or for function code 6 finds it.

    Source: [WinUAE, gayle.cpp lines 1245 to 1263](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1245-L1263); [FS-UAE, same file and lines](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L1245-L1263).

**Not known:** the meaning of each byte after the first in the `CISTPL_CFTABLE_ENTRY` tuple (voltage, timing, I/O range and interrupt description). The PCMCIA 2.0 "Card Metaformat" standard would settle it; it was not opened.

## Switching the card on

The Linux driver does this, in this order:

1. Reset the card through Gayle: write `$00` to `$A40000`, wait 10 ms, read `$A40000`.
2. Set Gayle's configuration register (`$DAB000`) to programming voltage 0 V and access time 250 ns.
3. Allow writes to the card.
4. Read the `CISTPL_CFTABLE_ENTRY` tuple; take the low 6 bits of its first data byte (here `$20`).
5. Read the `CISTPL_CONFIG` tuple; build the register address from its address bytes (here `$3F8`).
6. Write the number from step 4 as a byte to `$A00000 + $3F8` = `$A003F8`.

From now on the chip answers at the I/O ports.

For cards with a broken description the Linux driver has fixed values that can be compiled in: configuration number `$20` at address `$3F8`, the same as the example card.

Source: Linux kernel source, `drivers/net/ethernet/8390/apne.c` (`init_pcmcia`, and the `MANUAL_CONFIG` / `MANUAL_OFFSET` remarks at the top).

!!! info "Not in the Commodore documents"
    - The byte written to `$A003F8` is kept and can be read back there. Its low 6 bits are the configuration number.
    - Before that write, the I/O ports do not answer.
    - A card reset (through `$A40000`, or by writing 1 to both bit 1 and bit 0 of the Gayle interrupt request register) puts the card back in the "not switched on" state.

    Source: [WinUAE, gayle.cpp lines 1137 to 1151](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1137-L1151), [lines 1217 to 1230](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1217-L1230) and [lines 178 to 184](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L178-L184); FS-UAE has the same file: [gayle.cpp lines 1137 to 1230](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L1137-L1230).

## Where the registers are

Port number = `$300` + register number.

| Register | Port | Amiga address | Size |
|---|---|---|---|
| 0 (even registers 0, 2, ... 14) | `$300` + n | `$A20300` + n | byte |
| 1 (odd registers 1, 3, ... 15) | `$300` + n | `$A30300` + n - 1 | byte |
| Data port | `$310` | `$A20310` | byte, or 16-bit word |
| Reset port | `$31F` | `$A3031E` | byte |

Example: the interrupt status register is register 7, port `$307`, Amiga address `$A30306`.

Sources: Linux kernel source, `drivers/net/ethernet/8390/apne.c` (`IOBASE`, `NE_DATAPORT`, `NE_RESET`) and `arch/m68k/include/asm/io_mm.h` (port to address rule).

!!! info "Not in the Commodore documents"
    - Register number = (port number) - `$300`, where an address in `$A30000` to `$A3FFFF` counts as the odd port one above the even address.
    - A 16-bit read or write of the data port passes through Gayle with its two bytes swapped. The byte the Amiga sees in bits 15 to 8 is the byte the chip has in bits 7 to 0. This makes a stream of bytes read as words land in memory in the right order.

    Source: [WinUAE, gayle.cpp lines 1031 to 1058](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1031-L1058) and [lines 1784 to 1853](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1784-L1853); FS-UAE: [gayle.cpp lines 1031 to 1058](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L1031-L1058).

## The chip registers

The chip has three pages of registers. Bits 7 and 6 of the command register (register 0, the same in every page) pick the page.

### Register 0: command (all pages)

| Bit | Value | Linux name | Meaning |
|---|---|---|---|
| 0 | `$01` | E8390_STOP | Stop and reset the chip. |
| 1 | `$02` | E8390_START | Start the chip. |
| 2 | `$04` | E8390_TRANS | Send a frame. |
| 3 | `$08` | E8390_RREAD | Start a "remote read" (read card memory through the data port). |
| 4 | `$10` | E8390_RWRITE | Start a "remote write" (write card memory through the data port). |
| 5 | `$20` | E8390_NODMA | No remote read or write; ends one. |
| 7, 6 | `$00`, `$40`, `$80` | E8390_PAGE0, PAGE1, PAGE2 | Register page 0, 1 or 2. |

### Page 0

| Reg | Read | Write |
|---|---|---|
| 1 | CLDALO: current local address, low byte | STARTPG: first page of the receive ring |
| 2 | CLDAHI: current local address, high byte | STOPPG: last page of the receive ring, plus 1 |
| 3 | BOUNDARY: boundary page of the ring | BOUNDARY |
| 4 | TSR: transmit status | TPSR: first page of the frame to send |
| 5 | NCR: number of collisions | TCNTLO: length of the frame to send, low byte |
| 6 | FIFO | TCNTHI: length of the frame to send, high byte |
| 7 | ISR: interrupt status | ISR: writing a 1 to a bit clears it |
| 8 | CRDALO: current remote address, low byte | RSARLO: remote start address, low byte |
| 9 | CRDAHI: current remote address, high byte | RSARHI: remote start address, high byte |
| 10 | | RCNTLO: remote byte count, low byte |
| 11 | | RCNTHI: remote byte count, high byte |
| 12 | RSR: receive status | RXCR: receive configuration |
| 13 | COUNTER0: frame alignment errors | TXCR: transmit configuration |
| 14 | COUNTER1: CRC errors | DCFG: data configuration |
| 15 | COUNTER2: missed frames | IMR: interrupt mask (same bits as ISR) |

Interrupt status (register 7) bits:

| Bit | Value | Linux name | Meaning |
|---|---|---|---|
| 0 | `$01` | ENISR_RX | Frame received with no error. |
| 1 | `$02` | ENISR_TX | Frame sent with no error. |
| 2 | `$04` | ENISR_RX_ERR | Frame received with an error. |
| 3 | `$08` | ENISR_TX_ERR | Send failed. |
| 4 | `$10` | ENISR_OVER | The receive ring ran full. |
| 5 | `$20` | ENISR_COUNTERS | An error counter is about to run over. |
| 6 | `$40` | ENISR_RDC | Remote read or write finished. |
| 7 | `$80` | ENISR_RESET | The chip is in reset (stopped). |

Data configuration (register 14) values used by the driver: `$48` for byte-wide data port, `$49` for word-wide data port. Bit 0 (`ENDCFG_WTS`) is the word mode bit; bit 1 (`ENDCFG_BOS`) is byte order.

Receive status (register 12, read) bits: `$01` good frame, `$02` CRC error, `$04` frame alignment error, `$08` FIFO overrun, `$10` missed frame, `$20` multicast or broadcast address, `$40` receiver switched off, `$80` deferring.

Transmit status (register 4, read) bits: `$01` sent with no error, `$02` not deferred, `$04` at least one collision, `$08` gave up after 16 collisions, `$10` carrier lost, `$20` FIFO underrun, `$40` collision detect heartbeat missing, `$80` late collision.

Values the driver writes: receive configuration `$20` = receiver off (monitor mode); transmit configuration `$02` = transmitter off (loopback), `$00` = normal.

### Page 1

| Reg | Read and write |
|---|---|
| 1 to 6 | PHYS: the six bytes of the Ethernet address the chip listens for |
| 7 | CURPAG: the page the chip will store the next received frame in |
| 8 to 15 | MULT: the eight bytes of the multicast filter |

Source for all register tables: Linux kernel source, `drivers/net/ethernet/8390/8390.h`.

**Not known:** the full bit lists of the receive configuration, transmit configuration and data configuration registers, and the page 2 registers. The National Semiconductor DP8390 data sheet would give them; it was not opened.

## Card memory and the data port

The card has its own buffer memory, which the Amiga cannot see directly. It is read and written through the data port:

1. Write the start address to RSARLO and RSARHI and the byte count to RCNTLO and RCNTHI.
2. Write the command register with the remote read bit (`$08`) or remote write bit (`$10`) plus start (`$02`).
3. Read or write the data port the given number of bytes (or half that number of words in word mode).
4. The chip sets ISR bit 6 when the count is used up.

Memory is counted in pages of 256 bytes:

| Card type | First page of transmit buffer | Last page of receive ring, plus 1 |
|---|---|---|
| Word-wide (NE2000) | `$40` | `$80` |
| Byte-wide (NE1000) | `$20` | `$40` |

The driver keeps 12 pages for sending; the receive ring starts 12 pages after the first page.

Each received frame in the ring starts with four bytes: status (the receive status byte), number of the page where the next frame starts, and the length (low byte first) counting these four bytes.

Source: Linux kernel source, `drivers/net/ethernet/8390/apne.c` (page numbers, block input and output) and `8390.h` (`TX_PAGES`, frame header).

## Finding the card and its Ethernet address

1. Read the reset port and write the value back to it. Wait until ISR bit 7 is 1 (up to 20 ms). Write `$FF` to ISR.
2. Write: command `$21` (stop, page 0, no remote access); DCFG `$48`; RCNTLO `$00`; RCNTHI `$00`; IMR `$00`; ISR `$FF`; RXCR `$20`; TXCR `$02`; RCNTLO 32; RCNTHI 0; RSARLO 0; RSARHI 0; command `$0A` (start, remote read).
3. Read 32 bytes from the data port. On a word-wide card every byte of the address ROM comes twice, so bytes 0 and 1 are equal, 2 and 3 are equal, and so on. If all pairs are equal, keep every second byte: 16 ROM bytes.
4. ROM bytes 0 to 5 are the Ethernet address. ROM bytes 14 and 15 are both `$57` on an NE2000-type card.
5. On a word-wide card write `$49` to DCFG.

Source: Linux kernel source, `drivers/net/ethernet/8390/apne.c` (`apne_probe1`).

## Interrupt

- The chip's interrupt line is the card interrupt line. Gayle shows it as bit 2 of its status and interrupt request registers.
- The Linux driver uses the level 2 interrupt (the shared "ports" interrupt). In its handler it reads the Gayle request register; if bit 2 is not set, the interrupt is not from the card.
- It then handles the chip's ISR bits, and at the end clears the Gayle request bits by writing `$F8` to `$DA9000`.

Source: Linux kernel source, `drivers/net/ethernet/8390/apne.c` (`apne_interrupt`) and `arch/m68k/include/asm/amipcmcia.h`.

!!! info "Not in the Commodore documents"
    While the chip's interrupt line is active, Gayle's request bit 2 is set again each time the interrupts are worked out. It only stays cleared once the chip's own ISR bits have been cleared.

    Source: [WinUAE, gayle.cpp lines 186 to 191](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L186-L191) and [lines 246 to 251](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L246-L251); FS-UAE has the same lines: [gayle.cpp lines 186 to 251](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L186-L251).

## What a model in software needs

- The tuple bytes above at even addresses of attribute memory.
- The configuration register at `$A003F8`.
- The 16 chip registers with three pages, the data port, the reset port, at the Amiga addresses above, with the byte swap on word access.
- 16 KB of card memory from page `$40` to page `$80`, and a 16-byte address ROM (address in bytes 0 to 5, `$57` in bytes 14 and 15) readable through the data port at card memory address 0, each byte twice.
- The interrupt line into Gayle bit 2.

## Sources

- Linux kernel source: `drivers/net/ethernet/8390/apne.c` (written by Alain Malek, 1998), `drivers/net/ethernet/8390/8390.h`, `arch/m68k/include/asm/amipcmcia.h`, `arch/m68k/include/asm/io_mm.h`, `arch/m68k/amiga/pcmcia.c`.
- WinUAE and FS-UAE source code, file `gayle.cpp`, linked in the boxes above.
- [Card slot of the Amiga 600 and Amiga 1200](../pcmcia.md) for the Gayle side.
