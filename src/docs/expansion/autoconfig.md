# Autoconfig

Autoconfig is how an expansion card tells the computer what it is and how the computer gives the card its address. No card has address switches. After every reset each card shows a small block of read-only registers at one fixed address, one card at a time. Kickstart reads the block, picks an address and writes it to the card. The card then moves to that address and lets the next card show its block.

This page gives every byte of that block, the two write registers, the order of the cards and where Kickstart puts them.

## The two configuration areas

| Area | Address | Size | Bus cycle used | Who shows up there |
|---|---|---|---|---|
| Zorro II | `$00E80000` | 64 KB | 16-bit Zorro II cycle | every Zorro II card, and a Zorro III card that was built to configure here |
| Zorro III | `$FF000000` | 64 KB | 32-bit Zorro III cycle | a Zorro III card that was built to configure here |

A Zorro III card uses one of the two areas, never both. In the Zorro III area a card only has to compare address lines A31 to A24.

Source: Amiga Hardware Reference Manual, 3rd edition, appendix K "Zorro Expansion Bus", [The Autoconfig Mechanism](https://amigadev.grimore.org/Hardware_Manual_guide/node02c7.html).

## The chain: one card at a time

Each slot has its own input `/CFGINn` and its own output `/CFGOUTn`. The output of one slot is the input of the next.

- At reset every card goes back to "not configured" and drives its `/CFGOUT` high (not active).
- A card whose `/CFGIN` is high stays silent on the bus.
- The first slot has `/CFGIN` held low by the main board. So the card in the first slot is the first to answer in the configuration area.
- When the card has been given its address, or has been told to shut up, it pulls `/CFGOUT` low. That makes the next card's `/CFGIN` low, and the next card answers in the configuration area.
- An empty slot passes `/CFGIN` straight on to `/CFGOUT` (done by the backplane), so slots can be filled in any order.
- All cards must reset their Autoconfig logic when the buffered reset line (`/BUSRST` on Zorro II, `/IORST` on Zorro III) is low. The 68000 RESET instruction also makes all cards disappear and start again.

So the order of configuration is the slot order, starting at the slot nearest the start of the chain.

```mermaid
flowchart TD
    R["Reset: every card not configured"] --> A["Card with /CFGIN low answers at $E80000"]
    A --> B["Kickstart reads registers 00 to 3C"]
    B --> C{"Room for the card?"}
    C -- yes --> D["Kickstart writes the address to 4A, then 48"]
    C -- no --> E["Kickstart writes any value to 4C (shut up)"]
    D --> F["Card answers at its new address and pulls /CFGOUT low"]
    E --> G["Card answers nowhere and pulls /CFGOUT low"]
    F --> H["Next card in the chain answers at $E80000"]
    G --> H
    style R fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style A fill:#E0F7FA,stroke:#00838F,color:#00838F
    style B fill:#E0F7FA,stroke:#00838F,color:#00838F
    style C fill:#FFF3E0,stroke:#E65100,color:#E65100
    style D fill:#E0F7FA,stroke:#00838F,color:#00838F
    style E fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style F fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style G fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style H fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
```

Sources: Amiga Hardware Reference Manual, appendix K, [The Autoconfig Mechanism](https://amigadev.grimore.org/Hardware_Manual_guide/node02c7.html), [Zorro II Slot Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02a0.html), [Reset and Early Startup Operation](https://amigadev.grimore.org/Hardware_Manual_guide/node0171.html).

On the Amiga 2000 (the later "B2000" board) the processor slot is in the chain before the first Zorro II slot. On the first German A2000 board the processor slot is not in the chain. See [Processor slot](cpu-slot.md).

## How one register is stored: two half-bytes

Every register is 8 bits wide, but a card only drives the top four data lines when it is read. So one register is read as two half-bytes from two addresses.

| | First half (bits 7 to 4 of the register) | Second half (bits 3 to 0 of the register) | Data lines that carry the half-byte |
|---|---|---|---|
| Zorro II area | offset `nn` | offset `nn + $02` | D15 to D12 of the 16-bit bus (bits 7 to 4 of the byte read at an even address) |
| Zorro III area | offset `nn` | offset `nn + $100` | D31 to D28 |

A register is named by the offset of its first half. Register `04` is read at `$E80004` and `$E80006` on Zorro II, and at `$FF000004` and `$FF000104` on Zorro III.

To build the register value from two byte reads on Zorro II:

```text
value = (byte_at[nn] AND $F0) OR (byte_at[nn+2] >> 4)
```

The lower four bits of each byte read are not driven by the card and must be thrown away.

**Inverted storage.** All read registers except register `00` are stored inverted: the card gives a 0 where the value has a 1. The reader inverts all eight bits after putting the two halves together. Register `00` is stored as it is. So a register whose value is 0 reads as `$F` in both halves; for example the reserved register `3C` reads `$F` at `$E8003C` and `$E8003E`.

Sources: Amiga Hardware Reference Manual, appendix K, [The Autoconfig Mechanism](https://amigadev.grimore.org/Hardware_Manual_guide/node02c7.html) (figure K-17 and the text below it); Amiga ROM Kernel Reference Manual: Libraries, 3rd edition, chapter 32, [The Expansion Sequence](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node0416.html).

### Which registers are inverted: the sources do not agree

| Source | What it says |
|---|---|
| Amiga Hardware Reference Manual, appendix K | All read registers except `00` are inverted. Taken by the letter this includes register `40`. |
| Amiga ROM Kernel Reference Manual: Libraries, chapter 32 | Only offsets `$00`/`$02` are not inverted. |
| Commodore include file `libraries/configregs.i` | The first 16 bytes (registers `00` to `3C`) are inverted by the system when read in, except `er_Type`. The second 16 bytes (from register `40`) are the control part with the read/write registers; nothing is said about inverting them. |
| WinUAE | Registers `00` and `40` are stored as they are. All others are inverted. |
| FS-UAE | The same as WinUAE (the file is the same). |

A web search for card designs and bus notes found no page that tests register `40` on a real card. The pages found repeat the manuals: [Expansion Library on the AmigaOS wiki](https://wiki.amigaos.net/wiki/Expansion_Library), [configregs.i from the Developer CD](https://discmaster.textfiles.com/file/18/Amiga%20Developer%20CD%20v2.1.iso/Reference/HTML/Includes_and_Autodocs_2._guide/node00F9.html?html=true).

**This site uses:** registers `00` and `40` are not inverted, all other read registers are. Reason: the include file limits the inverting to the first 16 bytes, and both reference programs do the same. Register `40` is reserved and is 0 on normal cards, so on a real card the question only decides whether it reads as `$0` or `$F` half-bytes.

!!! info "Not in the Commodore documents"
    A card's register `40` reads back as stored (not inverted), like register `00`.

    Source: [WinUAE, expansion.cpp lines 432 to 451](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L432-L451); [FS-UAE, expansion.cpp lines 432 to 451](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/expansion.cpp#L432-L451).

## The read registers, byte by byte

Offsets are from the start of the configuration area. "ZII" and "ZIII" give the offset of the second half-byte. Values are the values after the two halves are joined and (except for `00`) inverted.

| Reg | ZII | ZIII | Name in the system software | Meaning |
|---|---|---|---|---|
| `00` | `02` | `100` | `er_Type` | Card type, flags and size. Bits below. |
| `04` | `06` | `104` | `er_Product` | Product number, chosen by the maker. |
| `08` | `0A` | `108` | `er_Flags` | Flags and sub-size. Bits below. |
| `0C` | `0E` | `10C` | `er_Reserved03` | Reserved, must be 0. |
| `10` | `12` | `110` | `er_Manufacturer` high byte | Maker number, high byte. |
| `14` | `16` | `114` | `er_Manufacturer` low byte | Maker number, low byte. Maker numbers were given out by Commodore. |
| `18` | `1A` | `118` | `er_SerialNumber` byte 0 | Serial number, highest byte. Free for the maker to use. |
| `1C` | `1E` | `11C` | byte 1 | Serial number. |
| `20` | `22` | `120` | byte 2 | Serial number. |
| `24` | `26` | `124` | byte 3 | Serial number, lowest byte. |
| `28` | `2A` | `128` | `er_InitDiagVec` high byte | ROM vector, high byte. |
| `2C` | `2E` | `12C` | `er_InitDiagVec` low byte | ROM vector, low byte. A 16-bit offset from the card's base address to its boot ROM header. Used only when bit 4 of register `00` is 1. |
| `30` | `32` | `130` | `er_Reserved0c` | Reserved, must be 0. |
| `34` | `36` | `134` | `er_Reserved0d` | Reserved, must be 0. |
| `38` | `3A` | `138` | `er_Reserved0e` | Reserved, must be 0. |
| `3C` | `3E` | `13C` | `er_Reserved0f` | Reserved, must be 0. |
| `40` | `42` | `140` | `ec_Interrupt` | Reserved, must be 0. In the first Zorro design this was a control and status register; the system software never used it. |

Read as a block of 16 bytes (registers `00` to `3C`, one byte each) this is the `ExpansionRom` structure that Kickstart keeps for each card:

| Byte | Size | Field |
|---|---|---|
| 0 | 1 | `er_Type` |
| 1 | 1 | `er_Product` |
| 2 | 1 | `er_Flags` |
| 3 | 1 | `er_Reserved03` |
| 4 | 2, high byte first | `er_Manufacturer` |
| 6 | 4, high byte first | `er_SerialNumber` |
| 10 | 2, high byte first | `er_InitDiagVec` |
| 12 | 1 | `er_Reserved0c` |
| 13 | 1 | `er_Reserved0d` |
| 14 | 1 | `er_Reserved0e` |
| 15 | 1 | `er_Reserved0f` |

Sources: Amiga Hardware Reference Manual, appendix K, [Register Bit Assignments](https://amigadev.grimore.org/Hardware_Manual_guide/node02c8.html); Amiga ROM Kernel Reference Manual: Libraries, chapter 32, [The Expansion Sequence](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node0416.html).

### Register 00: type

| Bits | Meaning |
|---|---|
| 7, 6 | Card type. `11` = Zorro II. `10` = Zorro III. `00` and `01` are reserved. |
| 5 | 1 = the card is memory and Kickstart adds it to the free memory list. |
| 4 | 1 = the ROM vector in registers `28` and `2C` is valid; Kickstart reads the boot ROM. |
| 3 | 1 = the next card in the chain belongs to the same board (one board with two logical cards). |
| 2 to 0 | Size code. See the table. |

Size codes:

| Bits 2-0 | Size (Zorro II, and Zorro III when register `08` bit 5 is 0) | Size (Zorro III when register `08` bit 5 is 1) |
|---|---|---|
| `000` | 8 MB | 16 MB |
| `001` | 64 KB | 32 MB |
| `010` | 128 KB | 64 MB |
| `011` | 256 KB | 128 MB |
| `100` | 512 KB | 256 MB |
| `101` | 1 MB | 512 MB |
| `110` | 2 MB | 1 GB |
| `111` | 4 MB | reserved |

For codes `001` to `111` in the first column the size is 32 KB shifted left by the code (64 KB times 2 to the power of code minus 1).

### Register 08: flags

| Bits | Meaning |
|---|---|
| 7 | Zorro II (first meaning): 1 = the card wants to be placed in the 8 MB memory area, 0 = anywhere it fits. Zorro III: 1 = the card is mainly memory, 0 = the card is mainly I/O. |
| 6 | 1 = the card cannot be shut up by software. 0 = it can. |
| 5 | Size extension (Zorro III). 0 = size codes mean the same as on Zorro II. 1 = use the second column of the size table. |
| 4 | Reserved. Must be 1 on every Zorro III card. |
| 3 to 0 | Sub-size: how much of the card's address space is really used. See the table. Zorro III. |

Sub-size codes:

| Bits 3-0 | Meaning |
|---|---|
| `0000` | Used size is the same as the size in register `00`. |
| `0001` | Kickstart measures the memory itself. |
| `0010` | 64 KB |
| `0011` | 128 KB |
| `0100` | 256 KB |
| `0101` | 512 KB |
| `0110` | 1 MB |
| `0111` | 2 MB |
| `1000` | 4 MB |
| `1001` | 6 MB |
| `1010` | 8 MB |
| `1011` | 10 MB |
| `1100` | 12 MB |
| `1101` | 14 MB |
| `1110`, `1111` | Reserved. |

When the code is `0001` Kickstart sizes the memory in steps of 512 KB, upward from the base address, and notices when the memory repeats. The card must not let its data lines float at addresses where it has no memory.

Source for both tables: Amiga Hardware Reference Manual, appendix K, [Register Bit Assignments](https://amigadev.grimore.org/Hardware_Manual_guide/node02c8.html).

### A worked example from the manual

The Libraries manual shows the first bytes of a made-up Zorro II card as a hex dump of 16-bit words at offsets `$00`, `$02`, `$04` and so on:

```text
0000: D000 3000 F000 E000 3000 F000 F000 F000
0010: F000 8000 2000 4000 F000 F000 D000 A000
0020: F000 F000 F000 E000 F000 F000 7000 F000
```

| Offsets | Half-bytes read | Joined | After inverting | Field |
|---|---|---|---|---|
| `00`/`02` | D, 3 | `$D3` | not inverted: `$D3` | type: Zorro II, ROM vector valid, 256 KB |
| `04`/`06` | F, E | `$FE` | `$01` | product 1 |
| `08`/`0A` | 3, F | `$3F` | `$C0` | flags |
| `10`/`12`, `14`/`16` | F, 8, 2, 4 | `$F824` | `$07DB` | maker 2011 |
| `18` to `26` | F,F,D,A,F,F,F,E | `$FFDAFFFE` | `$00250001` | serial number |
| `28`/`2A`, `2C`/`2E` | F, F, 7, F | `$FF7F` | `$0080` | ROM vector: boot ROM header at base + `$80` |

Source: Amiga ROM Kernel Reference Manual: Libraries, chapter 32, [Events At DIAG Time](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node041C.html), table 32-1.

## The write registers

| Reg | ZII | ZIII | Name | Meaning |
|---|---|---|---|---|
| `44` | `46` | `144` | `ec_Z3_HighByte` | Base address, high part (A31 to A24). Write only. Zorro III. |
| `48` | `4A` | `148` | `ec_BaseAddress` | Base address, low part (A23 to A16). Write only. |
| `4C` | `4E` | `14C` | `ec_Shutup` | Shut up. Write only. Any value written makes a card that allows it (register `08` bit 6 = 0) disappear until the next reset. |
| `50` to `7C` | | | | Reserved, must be 0. |

The write registers are not inverted. A card may build each address register as a half-byte, a byte or a word register; Kickstart writes in an order that works for all of them.

**Zorro II card in the Zorro II area** (the normal case):

| Step | Write to | Value | What the card keeps |
|---|---|---|---|
| 1 | offset `4A` | half-byte with A19 to A16 on D15 to D12 | A19 to A16 |
| 2 | offset `48` | byte with A23 to A16 (a half-byte register keeps the top half, A23 to A20) | A23 to A20, or the whole A23 to A16 |

The write to `48` is the one that configures the card: at that moment the card leaves `$E80000`, starts to answer at the new address and pulls `/CFGOUT` low.

**Zorro III card in the Zorro II area:**

| Reg | Half-byte write | Byte write |
|---|---|---|
| `46` | A27 to A24 | not used |
| `44` | A31 to A28 | A31 to A24 |
| `4A` | A19 to A16 | not used |
| `48` | A23 to A20 | A23 to A16 |

The write to `48` configures the card, as for a Zorro II card.

**Zorro III card in the Zorro III area:**

| Reg | Byte write | Word write |
|---|---|---|
| `48` | A23 to A16 | not used |
| `44` | A31 to A24 | A31 to A16 |

Here the write to `44` configures the card.

Source: Amiga Hardware Reference Manual, appendix K, [Register Bit Assignments](https://amigadev.grimore.org/Hardware_Manual_guide/node02c8.html) and [The Autoconfig Mechanism](https://amigadev.grimore.org/Hardware_Manual_guide/node02c7.html).

!!! info "Not in the Commodore documents"
    - The half-byte written to `4A` sits in bits 7 to 4 of the byte written (data lines D15 to D12 on a write to the even address). The card's address is `(byte written to 48) OR (byte written to 4A >> 4)`, shifted left 16 bits.
    - The boot ROM of the A2630 processor card writes register `48` of Zorro II cards as a 16-bit word. The address byte (A23 to A16) is then the high byte of the word, and the low half-byte from `4A` counts as 0.
    - A write to `4C` moves on to the next card whether or not the card says it can be shut up. The card then answers nowhere.
    - After the last card has been configured, a machine with a 68000 or 68010 has nothing answering at `$E80000`: reads give whatever an address with no device gives. On a machine with a 68020 or later the area still answers, and reads look like an empty card that gives no valid type.

    Source: [WinUAE, expansion.cpp lines 772 to 843](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L772-L843) (word writes), [lines 845 to 933](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L845-L933) (byte writes) and [lines 397 to 410](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L397-L410) (after the last card). FS-UAE has the same file: [expansion.cpp lines 772 to 933](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/expansion.cpp#L772-L933).

**Not known:** the exact test Kickstart uses to decide that no card is left in the chain. It would be settled by reading the `expansion.library` code of a Kickstart ROM, or by a test with an empty machine.

## Where Kickstart puts the cards

The address areas, from the manual:

| Area | Addresses | Size | Used for |
|---|---|---|---|
| Zorro II memory | `$00200000` to `$009FFFFF` | 8 MB | Zorro II memory cards and other large cards |
| Zorro II I/O | `$00E80000` to `$00EFFFFF` | 512 KB | Small Zorro II cards. `$00E80000` itself is the configuration area. |
| Zorro II I/O, second part (Amiga 3000 and later) | `$00A00000` to `$00B7FFFF` | 1.5 MB | More room for Zorro II I/O cards. On earlier machines this area belongs to the main board. |
| Zorro III | `$10000000` to `$7FFFFFFF` | | Zorro III cards |

A bus master on a Zorro III machine that reads Zorro II memory space always gets a full 16-bit read and the cache is allowed; a read of Zorro II I/O space is never cached. That is why memory cards and I/O cards go to different areas.

Sources: Amiga Hardware Reference Manual, appendix K, [The Zorro III Rationale](https://amigadev.grimore.org/Hardware_Manual_guide/node028f.html) (figure K-1) and [Bus Memory Mapping and Cache Support](https://amigadev.grimore.org/Hardware_Manual_guide/node0293.html).

!!! info "Not in the Commodore documents"
    The manuals do not give the rule Kickstart uses to pick an address. WinUAE works out ahead of time which address Kickstart will give each card, with this rule:

    - Zorro II space is handled as slots of 64 KB. A card always gets a place whose address is a multiple of its own size.
    - A Zorro II card of 512 KB or more goes to the lowest free place in `$200000` to `$9FFFFF`.
    - A Zorro II card smaller than 512 KB goes to the lowest free place in `$E90000` to `$EFFFFF`. The first slot, `$E80000`, is never given out. If no place is free there, the card goes to the lowest free place in `$200000` to `$9FFFFF`.
    - A very old kind of card with type bits `01` (from before the final Autoconfig rules) gets its address through a byte write to offset `22` and is placed as a 64 KB card.
    - A Zorro III card goes to the lowest free address from `$40000000` upward that is a multiple of its size. A Zorro III card that does not use the extended size table takes a 16 MB place, whatever its size code says.

    The manual gives `$10000000` to `$7FFFFFFF` as the Zorro III area. WinUAE and FS-UAE both start real Zorro III cards at `$40000000` and keep `$10000000` for a memory layout of their own, which is left out here.

    Source: [WinUAE, expansion.cpp lines 2635 to 2713](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L2635-L2713) (the rule), [lines 2734 to 2736](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/expansion.cpp#L2734-L2736) (first slot kept back) and [include/memory.h lines 36 to 41](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/include/memory.h#L36-L41) (start addresses). FS-UAE: [expansion.cpp lines 2635 to 2713](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/expansion.cpp#L2635-L2713).

## What Kickstart does with a card after it is placed

- Kickstart keeps a record for each card (`ConfigDev`) with the 16 bytes above, the address and the size.
- If register `00` bit 5 is 1, the card's memory is added to the free memory list.
- If register `00` bit 4 is 1, Kickstart looks at `base address + ROM vector` for a boot ROM header and may copy and run code from it. See [Boot sequence](../software/boot-sequence.md).
- A driver on disk finds its card by maker number and product number.

Source: Amiga ROM Kernel Reference Manual: Libraries, chapter 32, [The Expansion Sequence](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node0416.html) and [ROM Based and Autoboot Drivers](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node041B.html).

## Differences for Zorro III, in short

- Type bits `10` in register `00`.
- May configure at `$FF000000` with 32-bit cycles, second half-bytes at `+$100` instead of `+$02`.
- Register `08` gets new meanings: bit 7 memory or I/O, bit 5 size extension, bit 4 always 1, bits 3 to 0 sub-size.
- Sizes from 16 MB to 1 GB with the extension bit.
- Two address registers, `44` (A31 to A24) and `48` (A23 to A16). In the Zorro III area the write to `44` configures the card.
- A Zorro III card must look at the `SenseZ3` pin. In a Zorro II backplane it must at least stay off the bus and pass `/CFGIN` on to `/CFGOUT`.

Source: Amiga Hardware Reference Manual, appendix K, [Register Bit Assignments](https://amigadev.grimore.org/Hardware_Manual_guide/node02c8.html) and [Zorro III Slot Control Signals](https://amigadev.grimore.org/Hardware_Manual_guide/node02b2.html).

## Known cards

Identity bytes of Commodore cards are on the card pages: [A2065](cards/a2065.md), [A2091 and A590](cards/a2091-a590.md), [A2090](cards/a2090.md), [memory cards](cards/memory-cards.md), [A2410](cards/a2410.md), [A2232](cards/a2232.md).

## Sources

- Amiga Hardware Reference Manual, 3rd edition (Addison-Wesley, 1991), appendix K "Zorro Expansion Bus". The links above go to the web pages that were read (a web copy of the manual from the Amiga Developer CD).
- Amiga ROM Kernel Reference Manual: Libraries, 3rd edition, chapter 32 "Expansion Library". Read as web pages at amigadev.elowar.com, a web copy of the Amiga Developer CD 2.1.
