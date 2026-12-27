# Card slot of the Amiga 600 and Amiga 1200 (PCMCIA)

The Amiga 600 and Amiga 1200 have a slot on the left side for 68-pin PCMCIA cards (16-bit cards of the PCMCIA 2.0 kind: memory cards, and I/O cards such as network cards and disk adapters). Commodore's name for it is the "credit card" slot. The slot is run by the [Gayle](../chips/gayle/index.md) chip.

Commodore did not publish the Gayle card registers. The operating system hides them behind `card.resource`. What is known about the registers comes from people who took `card.resource` apart to write the Linux and NetBSD drivers. This page gives the system software's documented rules first, then the registers.

## What the slot gives a card

| Area | Addresses | Size | What is there |
|---|---|---|---|
| Common memory | `$600000` to `$9FFFFF` | 4 MB | The main memory of a memory card. |
| Attribute memory | `$A00000` to `$A1FFFF` | 128 KB | The card's description (the tuples) and its configuration registers. |
| I/O | `$A20000` to `$A3FFFF` | 128 KB | The I/O ports of an I/O card. `$A20000` to `$A2FFFF` for 16-bit ports and for 8-bit ports at even addresses; `$A30000` to `$A3FFFF` for 8-bit ports at odd addresses. |
| Card reset | `$A40000` | | Writing and then reading here resets the card. |

Sources: Linux kernel source, `arch/m68k/include/asm/amigayle.h` (GAYLE_RAM, GAYLE_ATTRIBUTE, GAYLE_IO, GAYLE_IO_8BITODD, GAYLE_RESET); NetBSD source, `sys/arch/amiga/dev/gayle.h` (same ranges).

Common memory lies inside the Zorro II memory area (`$200000` to `$9FFFFF`).

!!! info "Not in the Commodore documents"
    If a board is placed anywhere in `$600000` to `$9FFFFF` by [Autoconfig](autoconfig.md), that board is seen there and the card's common memory is hidden. With no card in the slot, or with the slot switched off, nothing answers in `$A00000` to `$A7FFFF` or in the common memory range.

    Source: [WinUAE, gayle.cpp lines 1901 to 1932](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1901-L1932); [FS-UAE, same file and lines](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L1901-L1932).

## Rules from the system software

From the `card.resource` documentation, for this kind of slot ("CARD_INTERFACE_AMIGA_0"):

- The card description must start with a `CISTPL_DEVICE` tuple at the start of attribute memory. A card with no attribute memory may instead have a `CISTPL_LINKTARGET` tuple at byte 0 of common memory.
- Writes to a card are blocked while its write protect line (WP) is active, unless the driver turns the block off.
- For an I/O card the card's interrupt line is the same pin as the ready/busy line (RDY/BSY) of a memory card.
- Changes of the lines BVD1, WP and RDY/BSY are stored by the gate array and cause an interrupt. BVD2 (which is the digital sound line of an I/O card) is not stored and must be polled.
- An 8-bit I/O card's registers at odd addresses are reached at the even address plus 64 KB.
- After the programming voltage is changed, software must wait at least 1 ms.
- Switching on digital sound from the card also puts the slot in I/O mode.
- `card.resource` gives a driver three pointers: common memory, attribute memory and I/O.

Source: Amiga ROM Kernel Reference Manual: Includes and Autodocs, 3rd edition, [card.resource](http://amigadev.elowar.com/read/ADCD_2.1/Includes_and_Autodocs_3._guide/node008E.html) and the function pages after it (CardMemoryMap, CardMiscControl, CardInterface and others).

## Gayle card registers

Four registers, each one byte. They sit `$1000` apart.

| Address | Name used in the Linux source | Name used here | Read / write |
|---|---|---|---|
| `$DA8000` | `cardstatus` | Card status | read and write |
| `$DA9000` | `intreq` | Interrupt request | read and write |
| `$DAA000` | `inten` | Interrupt enable | read and write |
| `$DAB000` | `config` | Configuration | read and write |

Source: Linux kernel source, `arch/m68k/include/asm/amigayle.h` (structure `GAYLE`, base `$DA8000`); NetBSD source, `sys/arch/amiga/dev/gayle.h`.

### `$DA8000` Card status

| Bit | Value | Linux name | Meaning |
|---|---|---|---|
| 7 | `$80` | (IDE) | State of the interrupt line of the built-in hard disk port. |
| 6 | `$40` | CCDET | 1 = a card is in the slot. |
| 5 | `$20` | BVD1 / SC | Memory card: battery voltage line 1. I/O card: "status changed". |
| 4 | `$10` | BVD2 / DA | Memory card: battery voltage line 2. I/O card: digital sound. |
| 3 | `$08` | WR | Write enable: 1 = writing allowed. |
| 2 | `$04` | BSY / IRQ | Memory card: busy. I/O card: the card's interrupt line. |
| 1 | `$02` | | Written by software: 1 = digital sound from the card switched on. |
| 0 | `$01` | | Written by software: 1 = card slot switched off. |

Sources: Linux `amigayle.h` (GAYLE_CS_ names, bits 6 to 2); NetBSD `gayle.h` (GAYLE_CCMEM_ and GAYLE_CCIO_ names).

!!! info "Not in the Commodore documents"
    - Bits 1 and 0 are kept as written and read back.
    - When bit 0 changes, the chip looks at the card again: switching the slot back on with a card inside is seen as a card being put in.
    - Bit 7 follows the interrupt line of the hard disk port at the moment of reading.

    Source: [WinUAE, gayle.cpp lines 357 to 380](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L357-L380); [FS-UAE, same file and lines](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L357-L380).

The Linux driver reads this register and keeps only bits 6 to 2 (mask `$7C`) (Linux `arch/m68k/amiga/pcmcia.c`).

### `$DA9000` Interrupt request

One bit for each cause. A bit is set when the matching line changes.

| Bit | Value | Linux name | Set when |
|---|---|---|---|
| 7 | `$80` | IDE | The built-in hard disk port asks for an interrupt. |
| 6 | `$40` | CCDET | A card was put in or taken out. |
| 5 | `$20` | BVD1 / SC | BVD1 changed (I/O card: status change). |
| 4 | `$10` | BVD2 / DA | BVD2 changed. |
| 3 | `$08` | WR | The write protect line changed. |
| 2 | `$04` | BSY / IRQ | The busy line changed (I/O card: the card asked for an interrupt). |
| 1 | `$02` | see below | Control bit. |
| 0 | `$01` | see below | Control bit. |

Bits 1 and 0: the sources do not agree.

| Source | Bit 1 (`$02`) | Bit 0 (`$01`) |
|---|---|---|
| Commodore documents | not described | not described |
| Linux `amigayle.h` | `IDEACK1` | `IDEACK0` |
| NetBSD `gayle.h` | `IDEACK0` | `IDEACK1` |
| WinUAE | reset the machine when card detect changes | bus error when card detect changes |
| FS-UAE | the same as WinUAE | the same as WinUAE |

**This site uses** the meanings in WinUAE and FS-UAE, because they are the only ones tied to something the chip does; the two driver sources only give names, and those names do not agree with each other.

!!! info "Not in the Commodore documents"
    - **Writing:** bits 7 to 2 are ANDed with the value written. Writing a 0 to a bit clears it; writing a 1 leaves it as it is. Bits 1 and 0 take the value written.
    - Bit 1 means "reset the machine when the card detect line changes". Bit 0 means "give a bus error when the card detect line changes". These are the meanings this site uses for the two bits the drivers name differently.
    - When both bit 1 and bit 0 are written as 1, the card is reset.
    - A status line that changes sets the request bit with the same bit number.

    Source: [WinUAE, gayle.cpp lines 285 to 310](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L285-L310); [FS-UAE, same file and lines](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L285-L310) and [WinUAE, gayle.cpp lines 339 to 348](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L339-L348); [FS-UAE, same file and lines](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L339-L348).

The Linux driver clears the card causes by writing `$F8` to this register (Linux `arch/m68k/include/asm/amipcmcia.h`, `pcmcia_ack_int`). NetBSD writes `(value read XOR $2C) OR $C0` (NetBSD `gayle_pcmcia.c`).

Sources for names and bits 7 to 2: Linux `amigayle.h` (GAYLE_IRQ_ names); NetBSD `gayle.h` (GAYLE_INT_ names).

### `$DAA000` Interrupt enable

Bits 7 to 2 have the same order as in the request register. A 1 lets that cause interrupt the processor.

| Bit | Value | Meaning |
|---|---|---|
| 7 | `$80` | Enable the hard disk port interrupt. |
| 6 | `$40` | Enable the card detect interrupt. |
| 5 | `$20` | Enable BVD1 / status change. |
| 4 | `$10` | Enable BVD2 / digital sound. |
| 3 | `$08` | Enable write protect change. |
| 2 | `$04` | Enable busy / card interrupt. |
| 1 | `$02` | Level for the BVD causes: 0 = level 2, 1 = level 6. |
| 0 | `$01` | Level for busy / card interrupt: 0 = level 2, 1 = level 6. |

!!! info "Not in the Commodore documents"
    Which interrupt level each cause uses:

    | Cause | Level | Seen in `INTREQ` as |
    |---|---|---|
    | Hard disk port (bit 7) | 2 | bit 3, PORTS |
    | Write protect change (bit 3) | 2 | bit 3, PORTS |
    | Card detect (bit 6) | 6 | bit 13, EXTER |
    | BVD1, BVD2 (bits 5, 4) | 2, or 6 when enable bit 1 is 1 | PORTS or EXTER |
    | Busy / card interrupt (bit 2) | 2, or 6 when enable bit 0 is 1 | PORTS or EXTER |

    The interrupt line stays active for as long as a request bit and its enable bit are both 1.

    Source: [WinUAE, gayle.cpp lines 233 to 272](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L233-L272); [FS-UAE, same file and lines](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L233-L272).

NetBSD's driver handles card detect on level 6 and the card's own interrupt on level 2, which fits this table (source: NetBSD `sys/arch/amiga/dev/gayle_pcmcia.c`).

### `$DAB000` Configuration

Only the low four bits are used.

| Bits | Linux name | Value | Meaning |
|---|---|---|---|
| 1, 0 | GAYLE_CFG_0V | `$00` | Programming voltage 0 V |
| | GAYLE_CFG_5V | `$01` | Programming voltage 5 V |
| | GAYLE_CFG_12V | `$02` | Programming voltage 12 V |
| 3, 2 | GAYLE_CFG_250NS | `$00` | Memory access time 250 ns |
| | GAYLE_CFG_150NS | `$04` | 150 ns |
| | GAYLE_CFG_100NS | `$08` | 100 ns |
| | GAYLE_CFG_720NS | `$0C` | 720 ns |

Source: Linux `amigayle.h`.

## Card detect and card reset

- **Is a card in?** Bit 6 of the card status register.
- **Put in or taken out:** bit 6 of the request register is set. With enable bit 6 set this is a level 6 interrupt.
- **Reset a card:** write `$00` to `$A40000`, wait at least 10 ms, then read `$A40000`. The write starts the reset and the read ends it.

Sources: Linux `amigayle.h` (comment at GAYLE_RESET) and `arch/m68k/amiga/pcmcia.c` (`pcmcia_reset`).

## Attribute memory and tuples

The card's description (the "CIS") is a list of tuples in attribute memory.

- Only the bytes at **even** addresses of attribute memory count. Byte n of the description is at `$A00000 + 2 × n`.
- A tuple is: one byte code, one byte "link" (the number of data bytes that follow), then the data bytes.
- The list ends with code `$FF`, or with a link value of `$FF`.

Tuple codes:

| Code | Name | What it holds |
|---|---|---|
| `$00` | CISTPL_NULL | Nothing; skip. |
| `$01` | CISTPL_DEVICE | Kind, speed and size of the common memory. |
| `$10` | CISTPL_CHECKSUM | Checksum. |
| `$11` | CISTPL_LONGLINK_A | Go on reading in attribute memory at an address. |
| `$12` | CISTPL_LONGLINK_C | Go on reading in common memory at an address. |
| `$13` | CISTPL_LINKTARGET | Mark for the target of a long link (the letters "CIS"). |
| `$14` | CISTPL_NO_LINK | No link. |
| `$15` | CISTPL_VERS_1 | Version and the card's name strings. |
| `$16` | CISTPL_ALTSTR | Strings in another language. |
| `$17` | CISTPL_DEVICE_A | Kind, speed and size of the attribute memory. |
| `$18` | CISTPL_JEDEC_C | Chip maker codes, common memory. |
| `$19` | CISTPL_JEDEC_A | Chip maker codes, attribute memory. |
| `$1A` | CISTPL_CONFIG | Where the card's configuration registers are. |
| `$1B` | CISTPL_CFTABLE_ENTRY | One possible configuration of an I/O card. |
| `$1C` | CISTPL_DEVICE_OC | Device information for other conditions, common memory. |
| `$1D` | CISTPL_DEVICE_OA | The same for attribute memory. |
| `$1E` | CISTPL_DEVICE_GEO | Geometry of the memory. |
| `$1F` | CISTPL_DEVICE_GEO_A | The same for attribute memory. |
| `$20` | CISTPL_MANFID | Maker and product numbers. |
| `$21` | CISTPL_FUNCID | Kind of card. First data byte: 0 several functions, 1 memory, 2 serial, 3 parallel, 4 disk, 5 video, 6 network, 7 AIMS, 8 SCSI. |
| `$22` | CISTPL_FUNCE | More about the function. |
| `$23` | CISTPL_SWIL | Software interleave. |
| `$FF` | CISTPL_END | End of the list. |

Sources: Linux kernel source, `arch/m68k/include/asm/amipcmcia.h` (codes) and `arch/m68k/amiga/pcmcia.c` (`pcmcia_copy_tuple`: reads every second byte, tuple = code, link, data).

### Switching an I/O card on

An I/O card does nothing at its I/O ports until its configuration register is written.

1. Find the `CISTPL_CONFIG` tuple. Its first data byte, low 2 bits, plus 1, is the number of address bytes. The address bytes start at the third data byte, lowest byte first. They give the place of the card's configuration register inside attribute memory.
2. Find a `CISTPL_CFTABLE_ENTRY` tuple. The low 6 bits of its first data byte are the configuration number.
3. Write that number as one byte to `$A00000 + address`. The address is used as it stands; it is not doubled the way tuple byte numbers are.
4. Set the Gayle configuration register for the voltage and speed wanted.

Example: a `CISTPL_CONFIG` tuple with the bytes `$1A $05 $01 $20 $F8 $03 $03` gives two address bytes, `$F8 $03`, so the register is at `$A003F8`.

Source: Linux kernel source, `drivers/net/ethernet/8390/apne.c` (`init_pcmcia`) and `arch/m68k/amiga/pcmcia.c` (`pcmcia_write_enable`, `pcmcia_program_voltage`, `pcmcia_access_speed`).

**Not known:** the full layout of the other data bytes inside `CISTPL_DEVICE`, `CISTPL_CONFIG` and `CISTPL_CFTABLE_ENTRY`. It is laid down in the PCMCIA 2.0 "Card Metaformat" standard, which was not opened for this page.

## I/O ports and byte order

| Access | Address |
|---|---|
| 8-bit port at even port number p | `$A20000 + p` |
| 8-bit port at odd port number p | `$A30000 + p - 1` (the even address plus 64 KB) |
| 16-bit port at even port number p | `$A20000 + p`, read or written as one 16-bit word |

A PC card puts the low byte of a 16-bit port at the lower port number. The 68000 puts the high byte at the lower address. Gayle swaps the two bytes of a 16-bit I/O access. So a program on the Amiga reads a 16-bit data port as a plain word and gets the two bytes in the order the card sent them in the data stream.

Sources: Linux kernel source, `arch/m68k/include/asm/io_mm.h` (the `gayle` port macros: address = `$A20000 + port + (port AND 1) × ($10000 - 1)`); `card.resource` documentation (odd registers at plus 64 KB).

!!! info "Not in the Commodore documents"
    A 16-bit access to the I/O area of a network card reaches the card with its two bytes swapped: the byte the processor has in bits 15 to 8 is the card's low byte.

    Source: [WinUAE, gayle.cpp lines 1784 to 1853](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L1784-L1853); [FS-UAE, same file and lines](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/gayle.cpp#L1784-L1853).

## Interrupt handling, step by step

1. The card pulls its interrupt line. Gayle sets request bit 2.
2. If enable bit 2 is 1, the processor gets a level 2 interrupt (or level 6 if enable bit 0 is 1).
3. The handler reads `$DA9000` to see the cause.
4. The handler clears the cause in the card itself (for example the interrupt status register of a network chip).
5. The handler clears the Gayle request bit by writing a 0 to it at `$DA9000`, with 1 in the other request bits.

## What a model in software needs

- The four registers with the write rules above.
- Card in / card out as a change of status bit 6 and request bit 6.
- For a memory card: the memory at `$600000`, and a small description in attribute memory (even bytes).
- For an I/O card: the description, the configuration register, and the I/O ports with the even/odd and byte swap rules.
- Reset through `$A40000`.

For one I/O card worked through, see [NE2000-type Ethernet cards](cards/pcmcia-ne2000.md).

## Sources

- Amiga ROM Kernel Reference Manual: Includes and Autodocs, 3rd edition, `card.resource` documentation. Read as web pages at amigadev.elowar.com.
- Linux kernel source: `arch/m68k/include/asm/amigayle.h`, `arch/m68k/include/asm/amipcmcia.h`, `arch/m68k/amiga/pcmcia.c`, `arch/m68k/include/asm/io_mm.h`, `drivers/net/ethernet/8390/apne.c`. The header says the register layout was found by taking `card.resource` apart.
- NetBSD source: `sys/arch/amiga/dev/gayle.h`, `gayle.c`, `gayle_pcmcia.c`.
- WinUAE and FS-UAE source code, file `gayle.cpp`, linked in the boxes above.
