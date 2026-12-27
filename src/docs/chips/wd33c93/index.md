# WD33C93, DMAC and SDMAC

The Western Digital WD33C93 is the SCSI chip of the Amiga 3000 and of Commodore's A590 and A2091 hard disk controllers. It runs the SCSI bus: selection, the command, data, status and message phases. It moves one byte at a time.

Beside it sits a Commodore chip that moves the bytes between the WD33C93 and memory without the processor (DMA) and that also puts the WD33C93's two byte ports into the Amiga's address space:

- **DMAC** on the A590 and A2091 cards (16-bit data, 24-bit addresses, Zorro II).
- **SDMAC** ("Super DMAC") on the Amiga 3000 board (32-bit data and addresses). Commodore calls it an improved version of the 4701 series of disk and SCSI DMA controllers. Source: A3000 System Schematics, April 1990, "Custom chips".

Where the registers sit in each machine is also on the [SCSI page](../../components/hard-disk-scsi.md).

## Versions

| Chip | Commodore part number | Used in | Notes | Source |
|---|---|---|---|---|
| WD33C93 | | A590, A2091, A3000 | SCSI-1 | A3000 System Schematics, parts list; Amiga Hardware Database |
| WD33C93A | | drop-in for the above | adds the "advanced features" | Western Digital data sheet |
| WD33C93B | | planned for the A3000+ | | A3000+ specification, section 2.4.1 |
| DMAC -01 | 390563-01 | A590, A2091 | seen mostly on early A590 units | Big Book of Amiga Hardware |
| DMAC -02 | 390563-02 | A590, A2091 | | Big Book of Amiga Hardware |
| Super DMAC -02 | 390537-02 | A3000, A3000 tower | meant to work with RAMSEY -04 | Big Book of Amiga Hardware |
| Super DMAC -04 | 390537-04 | A3000 tower | meant to work with RAMSEY -07 | Big Book of Amiga Hardware |

The newer SDMAC has a buffer of eight longwords, runs at the full speed of the 68030 against 32-bit memory, and can start a transfer on an even address that is not a multiple of four. The older one needs the buffer address to be a multiple of four. Source: The A3000+ System Specification, section 2.4.

How a program tells the two SDMAC chips apart: write a longword with bit 2 set to the WTC register and read it back. On the older chip bit 2 can be written and read. On the newer chip it always reads 0. Source: A3000+ specification, section 2.4.1.

The sources do not agree on what the newer chip gives when WTC is read:

| Where | Older chip (-02) | Newer chip (-04) |
|---|---|---|
| Commodore, A3000+ System Specification, section 2.4.1 | WTC can be written and read | Bit 2 always reads 0 |
| One reference implementation, WinUAE: [WinUAE, a2091.cpp lines 3734 to 3747](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L3734-L3747) (read), [WinUAE, a2091.cpp lines 3628 to 3636](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L3628-L3636) (write) | The written value is read back; of the upper word only the low 12 bits are kept | Both words read $FFFF, so bit 2 reads 1 |
| A second reference implementation, FS-UAE: [FS-UAE, a2091.cpp lines 3738 to 3751](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/a2091.cpp#L3738-L3751) | The same as the first | The same as the first |
| Search: [amiga_sdmac_test](https://github.com/cdhooper/amiga_sdmac_test), a test program run on real Amiga 3000 boards (file sdmac.c, the version test) | Bits 0 to 23 can be written and read back | Bit 2 always reads 0; a 1 in bit 2 is reported as a fault |
| Search: [notes of the ReSDMAC project](https://github.com/mbtaylor1982/ReSDMAC/blob/main/Docs/SDMAC.md), which rebuilt the chip | A 24-bit counter, read and write | Read only; bit 2 always 0 |

**What this page uses:** bit 2 of WTC always reads 0 on the newer chip, and the low 24 bits can be written and read on the older chip. Here the Commodore text, a test program run on real chips and the notes of a rebuild all agree, and only the two reference implementations differ, so the house rule of following the reference code is not applied to this one value.

## WD33C93: how it is reached

The chip has one address pin, A0. Source: Western Digital WD33C93A data sheet, sections 4.1 and 6.2.2.

| A0 | Write | Read |
|---|---|---|
| 0 | Address register: the number of the register to use next | Auxiliary status |
| 1 | The register picked by the address register | The register picked by the address register |

After every access with A0 = 1 the address register goes up by one, so that registers that follow each other can be written in a row. It does not go up when it points at the auxiliary status register ($1F), the data register ($19) or the command register ($18).

In the Amiga the port with A0 = 0 is called SASR and the port with A0 = 1 is called SCMD.

Reading a register that does not exist gives $FF.

## WD33C93: registers

Source: WD33C93A data sheet, section 6. Bits not listed read 0 and must be written 0.

| Number | Name | Read/write | Second use (during the combined commands) |
|---|---|---|---|
| $00 | Own ID | read/write | Length of the command block |
| $01 | Control | read/write | |
| $02 | Timeout period | read/write | |
| $03 | Total sectors | read/write | Command block byte 1 |
| $04 | Total heads | read/write | Command block byte 2 |
| $05 | Total cylinders, high | read/write | Command block byte 3 |
| $06 | Total cylinders, low | read/write | Command block byte 4 |
| $07 | Logical address, highest byte | read/write | Command block byte 5 |
| $08 | Logical address, second byte | read/write | Command block byte 6 |
| $09 | Logical address, third byte | read/write | Command block byte 7 |
| $0A | Logical address, lowest byte | read/write | Command block byte 8 |
| $0B | Sector number | read/write | Command block byte 9 |
| $0C | Head number | read/write | Command block byte 10 |
| $0D | Cylinder number, high | read/write | Command block byte 11 |
| $0E | Cylinder number, low | read/write | Command block byte 12 |
| $0F | Target LUN | read/write | |
| $10 | Command phase | read/write | |
| $11 | Synchronous transfer | read/write | |
| $12 | Transfer count, high | read/write | |
| $13 | Transfer count, middle | read/write | |
| $14 | Transfer count, low | read/write | |
| $15 | Destination ID | read/write | |
| $16 | Source ID | read/write | |
| $17 | SCSI status | read | |
| $18 | Command | read/write | |
| $19 | Data | read/write | |
| $1F | Auxiliary status | read | |

The Linux driver header also names a register $1A, "queue tag"; it is not in the WD33C93A data sheet.

### Auxiliary status (read with A0 = 0, or register $1F)

| Bit | Name | Meaning |
|---|---|---|
| 7 | INT | The interrupt pin is high. Reading the SCSI status register clears it |
| 6 | LCI | Last command ignored: a command was written just before or together with an interrupt |
| 5 | BSY | A level II command is running. Only the command, data and auxiliary status registers can be used |
| 4 | CIP | Command in progress: the chip is still taking in the last command; the command register cannot be written |
| 3-2 | | 0 |
| 1 | PE | Parity error on a received byte. Cleared when a new command is written |
| 0 | DBR | Data buffer ready: the data register can be read (receiving) or written (sending) |

### $00 Own ID

| Bit | Name | Meaning |
|---|---|---|
| 7-6 | FS1-FS0 | Divider for the input clock: 00 = divide by 2 (clock 8 to 10 MHz), 01 = by 3 (12 to 15 MHz), 10 = by 4 (16 MHz) |
| 5 | | 0 |
| 4 | EHP | Check parity on the host side |
| 3 | EAF | Turn on the advanced features |
| 2-0 | ID2-ID0 | The chip's own SCSI address |

The register takes effect only when a Reset command is given after it has been written. Highest SCSI transfer rate = input clock / divider, in megabytes a second.

### $01 Control

| Bit | Name | Meaning |
|---|---|---|
| 7-5 | DM2-DM0 | How the data register is served: 000 = by the processor, polling DBR. 001 = burst DMA (the request line stays up while there is data or room). 010 = WD bus mode. 100 = single-byte DMA (one request for each byte) |
| 4 | HHP | Stop on a parity error from the host |
| 3 | EDI | Hold back the "command complete" interrupt ($16) until the target has left the bus |
| 2 | IDI | Give interrupt $85 when the target disconnects in the middle of a combined command |
| 1 | HA | Stop on attention (target role only) |
| 0 | HSP | Stop on a SCSI parity error |

### $02 Timeout period

Register value = time in milliseconds x input clock in MHz / 80, rounded up. It sets how long the chip waits for an answer to a selection. Zero turns the timeout off.

### $0F Target LUN

| Bit | Name | Meaning |
|---|---|---|
| 7 | TLV | A valid Identify message was received |
| 6 | DOK | Disconnect allowed |
| 2-0 | TL2-TL0 | Logical unit number |

After a Select-and-Transfer command ends, this register holds the status byte the target sent.

### $10 Command phase

Shows how far a combined command got, and is written to say where a command that stopped should go on. Values for Select-and-Transfer, from the data sheet, section 7.5:

| Value | Meaning |
|---|---|
| $00 | Not selected yet |
| $10 | Selected |
| $20 | Identify message sent |
| $30 | Command phase begun, no byte sent |
| $3x | x bytes of the command sent ($3C after all 12 bytes of a 12-byte command) |
| $41 | First of the disconnect steps. The text names the range $41 to $45 for the steps; it does not spell out $41, which by the order of events is the Save Data Pointer message |
| $42 | Disconnect message received |
| $43 | The target has left the bus |
| $44 | The same target has reselected the chip |
| $45 | Correct Identify message received after the reselection |
| $46 | Data transfer done (the counter reached zero) |
| $47 | Status phase begun |
| $50 | Status byte received; it is stored in the target LUN register |
| $60 | Command Complete message received |

### $11 Synchronous transfer

| Bit | Name | Meaning |
|---|---|---|
| 6-4 | TP2-TP0 | Transfer period in cycles: 00x = 8, 010 = 2, 011 = 3, 100 = 4, 101 = 5, 110 = 6, 111 = 7 |
| 3-0 | OF3-OF0 | Offset: 0 = asynchronous transfer, 1 to 12 = that many bytes; values above 12 count as 12 |

One cycle = divider / (2 x input clock in MHz) microseconds.

### $12 to $14 Transfer count

24 bits, highest byte first. The number of bytes to move in a data phase. It counts down as bytes move.

### $15 Destination ID

| Bit | Name | Meaning |
|---|---|---|
| 7 | SCC | Select command chain |
| 6 | DPD | Data phase direction expected: 1 = in (from the target). Used with the advanced features |
| 2-0 | DI2-DI0 | SCSI address of the device to select |

### $16 Source ID

| Bit | Name | Meaning |
|---|---|---|
| 7 | ER | Allow reselection of the chip |
| 6 | ES | Allow selection of the chip |
| 5 | DSP | Disable select parity |
| 3 | SIV | Source ID valid |
| 2-0 | SI2-SI0 | SCSI address of the device that selected or reselected the chip |

### $17 SCSI status

Read only. It says why the interrupt came. Reading it clears the interrupt. The upper four bits give the group, the lower four the reason. Where the lower four bits are written 1MCI, the three bits M, C, I are the SCSI lines MSG, C/D and I/O, which name the phase:

| MCI | Phase |
|---|---|
| 000 | Data out |
| 001 | Data in |
| 010 | Command |
| 011 | Status |
| 110 | Message out |
| 111 | Message in |

| Value | Meaning |
|---|---|
| $00 | Reset done |
| $01 | Reset done, advanced features on |
| $10 | Reselect command done |
| $11 | Select command done |
| $13, $14 | Receive, send or a combined target command done ($14: with attention seen) |
| $15 | Translate address done |
| $16 | Select-and-Transfer done |
| $18 + MCI | Transfer command done; MCI is the phase the target asks for next |
| $20 | Transfer command paused with a message-in byte in the data register; the acknowledge line is still held |
| $21 | Save Data Pointer message received during Select-and-Transfer |
| $22 | Select or Reselect aborted |
| $23, $24 | Receive or send stopped by an error ($24: or by attention) |
| $25 | Abort given while the chip was not connected |
| $27 | The chip was reselected during a Select-and-Transfer |
| $28 + MCI | Transfer command aborted; MCI is the new phase |
| $40 | Invalid command |
| $41 | The target left the bus when it should not have |
| $42 | Timeout during Select or Reselect |
| $43, $44 | Parity error ended the command ($44: with attention) |
| $45 | Logical address outside the disk |
| $46 | The wrong target reselected the chip |
| $47 | Status byte with a parity error |
| $48 + MCI | A phase came that the command did not expect; MCI is that phase |
| $80 | The chip was reselected |
| $81 | The chip was reselected, advanced features on; the Identify message is in the data register |
| $82 | The chip was selected, without attention |
| $83 | The chip was selected, with attention |
| $84 | Attention was raised (target role) |
| $85 | The target has left the bus |
| $87 | Wait-for-Select-and-Receive paused |
| $88 + MCI | The target raised the request line; MCI is the phase |

### $18 Command

Bit 7 is SBT, "single byte transfer": with it set, a transfer command moves one byte and ignores the transfer count. Bits 6-0 are the command.

| Code | Command | Level |
|---|---|---|
| $00 | Reset | I |
| $01 | Abort | I |
| $02 | Assert ATN | I |
| $03 | Negate ACK | I |
| $04 | Disconnect | I |
| $05 | Reselect | II |
| $06 | Select with ATN | II |
| $07 | Select without ATN | II |
| $08 | Select with ATN and Transfer | II |
| $09 | Select without ATN and Transfer | II |
| $0A | Reselect and Receive Data | II |
| $0B | Reselect and Send Data | II |
| $0C | Wait for Select and Receive | II |
| $0D | Send Status and Command Complete | II |
| $0E | Send Disconnect Message | II |
| $0F | Set IDI | I |
| $10 | Receive Command | II |
| $11 | Receive Data | II |
| $12 | Receive Message Out | II |
| $13 | Receive Unspecified Info Out | II |
| $14 | Send Status | II |
| $15 | Send Data | II |
| $16 | Send Message In | II |
| $17 | Send Unspecified Info In | II |
| $18 | Translate Address | II |
| $20 | Transfer Info | II |

A level I command may be given while a level II command runs. In the scan of the data sheet the level column of the command list can be read only on a few lines. The split above is the one in the NetBSD header sbicreg.h, with one change: that header marks $0D as level I, and here it is given as level II because the data sheet describes it among the combined commands. Not known for certain: the level of $0D. The printed data sheet, section 7.1, settles it.

Rules for writing a command (data sheet, section 6.2.20): not while INT or CIP is set; a level II command not while BSY is set; and not within 7 microseconds after reading the SCSI status register, or the command is ignored and LCI is set.

### $19 Data

The port into the chip's 12-byte buffer. All bytes of every phase go through it. With the DMA mode bits 000 the processor reads or writes it whenever DBR is 1. With a DMA mode set, the DMA chip reads or writes it on the chip's request line instead. That is so in the two data phases only: command, status and message bytes always go through DBR (data sheet, section 7.5.6).

### Transfer Info: the order of byte and interrupt

A driver that does not use the combined commands runs each phase with Transfer Info ($20, or $A0 for one byte). For a phase that brings bytes in, the order is:

1. The byte arrives: DBR goes to 1. There is no interrupt yet, also when it was the last byte.
2. The host reads the data register: DBR goes to 0.
3. Only then does the interrupt come: $18 + MCI when the target asks for the next phase, $48 + MCI when the target changed phase before the count was used up, $20 after a message byte.

The data sheet says this for the data phase (the buffer must be emptied before the command ends). Boot ROM 6.0 of the A590 depends on it for the status and the message byte too. It waits for DBR and for the interrupt at the same time, and gives up the command when it sees the interrupt first. A model that gives the interrupt as soon as the byte is on the bus works with ROM 6.6 and 7.0, but with ROM 6.0 no disk is found and Kickstart shows the hand with the floppy.

After a message byte the chip holds ACK. The target stays on the bus until the host gives Negate ACK ($03); then interrupt $85 follows when the target has left.

Sources: data sheet, sections 6.2.21 and 7.5.6; the code of boot ROM 6.0 at card offsets $3FE6 to $4032, read as a listing and run with Kickstart 1.3 in an emulator.

### Reset

- Hardware reset: own ID register to 0, advanced features off, clock divider 2, SCSI status to 0. Registers $01 to $15 and the command register are not changed. INT is set when the reset is done.
- Reset command: registers $01 to $16 and the command register go to 0, the own ID register is taken into use, and INT is set with SCSI status $00, or $01 when EAF was set.

Source: data sheet, section 6.3.

!!! info "Not in the Commodore documents"
    The auxiliary status as working reference code gives it: bit 7 while an interrupt waits, bit 5 while a command runs, bit 0 while a data byte waits or is wanted. Reading the SCSI status register clears bit 7 and takes the interrupt away from the DMA chip's status register as well. Reading a register that cannot be read gives $FF.

    Source: [WinUAE, a2091.cpp lines 1694 to 1697](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L1694-L1697) (auxiliary status); [WinUAE, a2091.cpp line 1706](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L1706) (a register that cannot be read gives $FF); [WinUAE, a2091.cpp lines 1737 to 1738](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L1737-L1738) (reading the status clears the interrupt); [WinUAE, a2091.cpp lines 527 to 536](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L527-L536) (when the register number goes up).

## DMAC and SDMAC: registers

The same register names are used in both chips; the addresses and the bit positions in the control register differ.

| Name | What it is | A3000 SDMAC | A590 and A2091 DMAC (offset from the card's base) |
|---|---|---|---|
| DAWR | Width of the acknowledge pulse to the SCSI chip: bits 1-0 = 0 to 3 for 1 to 4 clock periods. Write only; 0 after reset; the Amiga 3000 uses 3. Not present in the newer SDMAC (ReSDMAC notes; Linux writes 3) | $DD0002, word | $8E, word |
| WTC | Word transfer count, 32 bits | $DD0004, long | $80, long |
| CNTR | Control | $DD000A, word (the low word of the longword at $DD0008) | $42, word |
| ACR | Address of the next byte to move, 32 bits | $DD000C, long | $84, long |
| ST_DMA | Strobe: start DMA | $DD0012 (longword at $DD0010) | $E0 |
| FLUSH | Strobe: empty the buffer into memory | $DD0016 (longword at $DD0014) | $E8 |
| CINT | Strobe: clear interrupts | $DD001A (longword at $DD0018) | $E4 |
| ISTR | Interrupt status, read only | $DD001E (longword at $DD001C) | $40, word |
| SP_DMA | Strobe: stop DMA | $DD003E (longword at $DD003C) | $E2 |
| SASR | WD33C93 address register (write) and auxiliary status (read) | $DD0041, byte | $91, byte |
| SCMD | WD33C93 register picked by SASR | $DD0043, byte | $93, byte |

Sources: The A3000+ System Specification, table 2-5 (the longword addresses of the Amiga 3000); the Linux drivers a3000.h and a2091.h (the word and byte addresses of both).

A strobe acts when its address is read or written; the value does not matter.

On the Amiga 3000 the registers are 32 bits wide as the chip sees them. A byte or word access still reads or writes the whole register, so a program must write all bits that matter in one go. Source: A3000+ specification, section 2.4.

The newer SDMAC also has the WD33C93 ports at $DD0049 (SASR, byte) and $DD0047 (SCMD, byte), and takes a longword write at $DD0040 as a write to SASR. These were added so that a 68040 can reach them. Source: A3000+ specification, table 2-5.

### CNTR, control

| Name | Bit in the A3000 SDMAC | Bit in the DMAC | Meaning |
|---|---|---|---|
| TCEN | 5 | 7 | Terminal count on: when WTC reaches zero the chip stops, lets go of the bus and sets E_INT (ReSDMAC notes) |
| PREST | 4 | 6 | 1 = hold the WD33C93 (and the other device on the DMAC) in reset |
| PDMD | 3 | 5 | Kind of device: 1 = SCSI chip, 0 = XT or AT disk port (ReSDMAC notes). The Linux drivers always set it |
| INTEN | 2 | 4 | Let the chip raise the interrupt |
| DDIR | 1 | 3 | Direction: 1 = from memory to SCSI, 0 = from SCSI to memory |
| IO_DX | 0 | | Turns round the sense of two pins used with the XT or AT disk port (ReSDMAC notes). Not used for SCSI |

Source: Linux a3000.h and a2091.h. The A3000+ specification names bit 4 PREST, bit 2 INTENA, bit 1 DMADIR and, for the newer chip, bit 8 DMAENA, which reads 1 while DMA is switched on (after ST_DMA) and 0 after reset or SP_DMA.

### ISTR, interrupt status

| Bit | Name | Meaning |
|---|---|---|
| 8 | INTX | Interrupt from the XT or AT disk port (ReSDMAC notes) |
| 7 | INT_F | Interrupt follow: the state of the WD33C93 interrupt line right now |
| 6 | INTS | Interrupt from the SCSI chip (or the XT drive port on the A590 and A2091) |
| 5 | E_INT | End of process: the terminal count was reached or a FLUSH is done (ReSDMAC notes) |
| 4 | INT_P | Interrupt pending: the chip is asking the processor for an interrupt |
| 3 | UE_INT | Buffer under-run error |
| 2 | OE_INT | Buffer over-run error |
| 1 | FF_FLG | Buffer full |
| 0 | FE_FLG | Buffer empty (on the newer SDMAC: less than one longword in it) |

Source: the bit positions and names are from Linux a3000.h and a2091.h; the A3000+ specification, table 2-6, gives the meaning of bits 7 to 4, 1 and 0. INT_P is 0 while INTEN is 0. CINT clears the recorded interrupts and takes the interrupt line away.

### How a DMA transfer is run

From the A3000+ specification, section 2.4.1:

1. Strobe SP_DMA. This stops any transfer and resets the chip's DMA state. It must be done before each new transfer.
2. Write the buffer address to ACR. ACR must be written for every transfer. It is rounded down to an even address.
3. Write CNTR with the direction, the DMA mode bit and INTEN.
4. Strobe ST_DMA.
5. Give the WD33C93 its command (usually Select-and-Transfer with the DMA mode bits of its control register set).
6. When the WD33C93 raises its interrupt, strobe FLUSH if the direction was SCSI to memory. If the last buffer entry holds one or two bytes a word is written, with three or four bytes a longword.
7. Strobe SP_DMA and CINT.

!!! info "Not in the Commodore documents"
    Details as WinUAE has them.

    - The meanings given above for E_INT (end of process), UE_INT (under-run) and OE_INT (over-run) are the names these bits carry in WinUAE. It never sets UE_INT, OE_INT or FF_FLG.
    - TCEN: on the older DMAC of the A590 and A2091, with TCEN set, the E_INT flag is set when the word transfer count runs out.

    **A3000 SDMAC**

    - The register number is the low 7 bits of the address, so the block repeats every $80 bytes through $DD0000-$DD3FFF. Above that the SCSI chip does not answer.
    - $DD0004 holds the upper word of WTC and $DD0006 the lower; $DD000C the upper word of ACR and $DD000E the lower. The lower word of ACR loses its lowest two bits on the older chip and its lowest bit on the newer chip.
    - Writing CNTR with PREST set resets the WD33C93.
    - ST_DMA at $DD0012 acts on read and on write. CINT at $DD001A and SP_DMA at $DD003E also act on read and on write. FLUSH at $DD0016 acts on write only.
    - A read of ISTR gives INT_P whenever INTS is set, gives FE_FLG whenever DMA is not running, and then clears bits 3 to 0.
    - The interrupt to the processor is up while INTEN is 1 and INTS or E_INT is set. INTS and INT_F are set while the WD33C93 holds its interrupt line; INT_F goes away when the line drops.
    - FLUSH while DMA is on sets FE_FLG and switches DMA off. SP_DMA switches DMA off and clears E_INT. CINT clears the whole of ISTR.
    - The WD33C93 ports answer at $DD0041 and $DD0049 (SASR) and at $DD0043 and $DD0047 (SCMD), and as the low byte of the words at $DD0040, $DD0048, $DD0042 and $DD0046.
    - After reset: DMA off, ISTR 0, CNTR 0.

    **A590 and A2091 DMAC**

    - Offsets $00-$3F hold the Autoconfig description of the card. The card's ROM is seen from offset $2000.
    - A read of ISTR at $40 gives INT_P when INTEN is 1 and INTS or E_INT is set, and then clears bits 3 to 0.
    - WTC at $80 and $82 can be read back only on the older chip.
    - The lower word of ACR at $86 loses its lowest bit, and its lowest two bits on the older chip.
    - Offset $C0 reads $F8 plus the three option switches in bits 2 to 0. Offsets $C2, $C4 and $C6 read $FFFF.
    - Offsets $A1, $A3, $A5 and $A7 are the four registers of the XT drive port of the A590.
    - ST_DMA at $E0, SP_DMA at $E2 and CINT at $E4 act on read and on write. FLUSH at $E8 sets FE_FLG.
    - The interrupt goes to level 2 (the PORTS interrupt, INTREQ bit 3).

    Source: [WinUAE, a2091.cpp lines 3608 to 3616](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L3608-L3616) (address decode); [WinUAE, a2091.cpp lines 3618 to 3687](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L3618-L3687) and [WinUAE, a2091.cpp lines 3689 to 3720](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L3689-L3720) (A3000 writes); [WinUAE, a2091.cpp lines 3722 to 3803](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L3722-L3803) and [WinUAE, a2091.cpp lines 3805 to 3842](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L3805-L3842) (A3000 reads); [WinUAE, a2091.cpp lines 382 to 425](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L382-L425) (interrupt); [WinUAE, a2091.cpp lines 518 to 542](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L518-L542) (reset and clearing); [WinUAE, a2091.cpp lines 666 to 670](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L666-L670) (TCEN); [WinUAE, a2091.cpp lines 2186 to 2306](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L2186-L2306) and [WinUAE, a2091.cpp lines 2308 to 2396](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L2308-L2396) (A590 and A2091 reads); [WinUAE, a2091.cpp lines 2398 to 2513](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L2398-L2513) and [WinUAE, a2091.cpp lines 2515 to 2600](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/a2091.cpp#L2515-L2600) (A590 and A2091 writes).

## Interrupt

On the Amiga 3000 the SDMAC's interrupt goes to level 2, the PORTS interrupt shared with CIA-A. Source: Linux a3000.c (it asks for the PORTS interrupt). The handler reads ISTR; if INT_P is not set the interrupt came from something else.

## Clock

The WD33C93 needs a square clock of 8 to 16 MHz on its CLK pin (data sheet, pin list). On the Amiga 3000 it gets about 14.2 MHz, so the clock divider bits of the own ID register are set to 01 (divide by 3): the test program amiga_sdmac_test measures the clock on real boards and prints 14.3 MHz for one of them. No document read for this page gives the clock on the A590 and A2091, but the boot ROM points to the 7 MHz clock of the expansion bus:

- ROMs 6.0 and 7.0 write $07 to the own ID register: divide by 2, the setting for the slowest clocks.
- ROM 7.0 writes $17 (23) to the timeout register. With the formula of the data sheet, 23 is the value for 250 ms, the usual SCSI selection time, when the clock is between 7.04 and 7.36 MHz. An 8 MHz clock would need 25.

That is below the 8 MHz of the pin list. The writes were watched with Kickstart 1.3 in an emulator. That the ROM means 250 ms is a conclusion, not something it says. The clock net on the schematic sheets would settle it.

## Machines

- [Amiga 3000](../../machines/a3000/index.md), with the tower and the Unix models
- A590 (for the Amiga 500) and A2091 (Zorro II card), named on the [SCSI page](../../components/hard-disk-scsi.md)

## Sources

- WD33C93A SCSI Bus Interface Controller, Western Digital data sheet, pages dated 12-12-90, in the 1991 data book scan: <https://bitsavers.trailing-edge.com/components/westernDigital/WD33C93A_SCSI_Bus_Controller_1991.pdf>. Sections 4, 6 and 7.1 read. Backs every WD33C93 register, bit, status code and command code.
- The A3000+ System Specification, document revision 0.6, Dave Haynie, Commodore-Amiga, 17 July 1991: <https://www.devili.iki.fi/mirrors/haynie/research/a3000p/docs/a3000p.pdf>. Section 2.4 read. Backs the SDMAC register addresses, the control and status bits and the transfer steps.
- A3000 System Schematics, Commodore part number 314677-02, April 1990: <https://archive.org/details/a-3000-system-schematics-pn-314677-02-1990-apr>. Text pages and parts lists read.
- Linux, drivers/scsi/a3000.h, a3000.c, a2091.h, a2091.c and wd33c93.h: <https://github.com/torvalds/linux/tree/master/drivers/scsi>. Read. Back the register layouts and bit positions of both DMA chips.
- NetBSD, sys/arch/amiga/dev/sbicreg.h (read; backs the command levels), ahscreg.h and atzscreg.h (fetched, not read through): <https://github.com/NetBSD/src/tree/trunk/sys/arch/amiga/dev>.
- Big Book of Amiga Hardware, page "DMAC": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1488>. Read. Backs the part numbers.
- Notes on the SDMAC from the ReSDMAC project (a rebuild of the chip in programmable logic) by Mike Taylor: <https://github.com/mbtaylor1982/ReSDMAC/blob/main/Docs/SDMAC.md>. The register part read. Backs the meaning of DAWR, TCEN, PDMD, IO_DX, INTX and E_INT, and the address decode ($DD0000-$DD007F, repeated every $80 up to $DD3FFF).
- amiga_sdmac_test by Chris Hooper, a test program for the SDMAC, WD33C93 and RAMSEY of real Amiga 3000 boards: <https://github.com/cdhooper/amiga_sdmac_test>. The file sdmac.c read in part. Backs the WTC test and the clock.
