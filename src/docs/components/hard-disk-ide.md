# Hard disk: the IDE port

The Amiga 600, the Amiga 1200 and the Amiga 4000 (desktop and tower) have an IDE port (also called AT bus or ATA) on the board for hard disks. This page gives where the drive's registers are seen, how the interrupt reaches the processor, the connector and the timing.

The port is a plain one: the drive's own registers are put straight into the Amiga's address space. There is no DMA; the processor reads and writes every data word itself.

| Model | Chip that makes the port | Base address | Interrupt status | Connector |
|---|---|---|---|---|
| [Amiga 600](../machines/a600/index.md) | [Gayle](../chips/gayle/index.md) | $DA0000 | Gayle registers at $DA8000-$DAA000 | 44 pins, 2 mm, for a 2.5 inch drive |
| [Amiga 1200](../machines/a1200/index.md) | [Gayle](../chips/gayle/index.md) (AA Gayle) | $DA0000 | Gayle registers at $DA8000-$DAA000 | 44 pins, 2 mm, for a 2.5 inch drive |
| [Amiga 4000](../machines/a4000/index.md) and tower | board logic (see below) | $DD2020 | one flag at $DD3020 | 40 pins, 2.54 mm, for a 3.5 inch drive |

Sources: Linux pata_gayle.c and platform.c (the base addresses and the interrupt registers); A600 System Schematics (Gayle "supports the IDE interface", 2.5 inch drive); Amiga Hardware Database (the connectors).

Not known: which chip makes the IDE chip selects and the interrupt flag on the Amiga 4000. That board has no Gayle; the Amiga Hardware Database lists Fat Gary, RAMSEY and Bridgette ("complex buffer") as its board chips. The A4000 schematic would settle it. For a machine model it does not matter: the behaviour below is all a program can see.

## Drive registers

The drive has eight command registers and two control registers. On the Amiga they are four bytes apart. Source: Linux pata_gayle.c (data register at the base, the others at base + 2 + 4 x n, the control register at base + $101A); NetBSD wdc_amiga.c.

| Register | Read | Write | A600 and A1200 | A4000 |
|---|---|---|---|---|
| 0 | Data, 16 bits | Data, 16 bits | $DA0000 | $DD2020 |
| 1 | Error | Features | $DA0006 | $DD2026 |
| 2 | Sector count | Sector count | $DA000A | $DD202A |
| 3 | Sector number | Sector number | $DA000E | $DD202E |
| 4 | Cylinder low | Cylinder low | $DA0012 | $DD2032 |
| 5 | Cylinder high | Cylinder high | $DA0016 | $DD2036 |
| 6 | Drive and head | Drive and head | $DA001A | $DD203A |
| 7 | Status | Command | $DA001E | $DD203E |
| Control | Alternate status | Device control | $DA101A | $DD303A |

The data register is read and written as a 16-bit word at the base address.

### Byte order of the data register

The board swaps the two bytes of the word: the drive's data lines 7 to 0 are the processor's data lines 15 to 8, and the drive's 15 to 8 are the processor's 7 to 0. What follows from it:

- **Sectors come out right.** The ATA standard sends the first byte of a sector on the drive's lines 7 to 0. After the swap that byte is at the even address, so a program stores the words of a sector as they come and has the bytes in the order they are on the disk. The same holds for writing.
- **The numbers of IDENTIFY DEVICE come out swapped.** Each 16-bit number in the answer (cylinders, heads, capabilities and so on) has its two bytes the wrong way round for the processor and must be swapped by the program. In the text fields (model, serial number) the two characters of each word have changed places: the first character is at the odd address.

Source: the IDE driver in Kickstart 3.1.4 for the Amiga 500 and 600 (46.143), read as machine code. It turns the numbers of IDENTIFY with an 8-bit rotate of each word, takes the text with the odd byte first, and moves the words of a sector to memory unchanged. Tested with that Kickstart in an emulator: with this order it finds the rigid disk block and starts Workbench from the disk.

!!! info "Not in the Commodore documents"
    The reference code has the same order: the byte at the lower place in the sector goes to bits 15 to 8 of the word.

    Source: [WinUAE, ide.cpp lines 1314 to 1318](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ide.cpp#L1314-L1318).

Which pin of the connector goes to which data line of the board was not read from a schematic; the order above is what a program sees.

The meaning of each register, the commands and the status bits are those of the ATA standard and are not repeated here. The two that matter for the interrupt:

- Status (register 7): bit 7 BSY, bit 6 DRDY, bit 3 DRQ, bit 0 ERR.
- Device control: bit 1 nIEN (1 = the drive does not raise its interrupt line).

A read of the status register (register 7) also makes the drive let go of its interrupt line; a read of the alternate status does not. Source: ATA standard.

Two drives can be on the cable (notes on the A4000 by Dave Haynie: two units, picked by the board). Register 6 picks which one answers.

!!! info "Not in the Commodore documents"
    How the address is decoded, as WinUAE has it.

    - Take the address inside the 64 KB block ($DAxxxx or $DDxxxx), clear bits 13 and 5 (the value $2020), and divide by 4. The result is the register number. So all four byte addresses of a group reach the same register: $DA0004-$DA0007 are all register 1, and so on. Because bits 13 and 5 are left out, the same registers are reached with or without the $2020 in the address.
    - Register number $406 is the control register (alternate status on read, device control on write): $DA1018-$DA101B on the Amiga 600 and 1200, $DD3038-$DD303B on the Amiga 4000. Register number $407, at $DA101C or $DD303C, is the drive address register.
    - The data register is 16 bits. A word read at the base gives one data word. A longword read at the base gives two data words, one after the other.
    - The drive address register gives, each bit 0 when true: bit 0 drive 0 chosen, bit 1 drive 1 chosen, bits 2 to 5 the head number. Bits 6 and 7 are 1. With drive 0 and head 5 it reads $EA.
    - Register numbers $400 to $405 read $FF.
    - While the drive is busy (BSY = 1), a read of any drive register gives the status.
    - The status bits it uses: bit 7 BSY, bit 6 DRDY, bit 4 DSC, bit 3 DRQ, bit 1 IDX, bit 0 ERR.

    Source: [WinUAE, gayle.cpp lines 382 to 406](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L382-L406) (the decode); [WinUAE, include/ide.h lines 8 to 19](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/include/ide.h#L8-L19) (the register numbers); [WinUAE, gayle.cpp lines 663 to 697](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L663-L697) (the longword read); [WinUAE, ide.cpp lines 1412 to 1512](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ide.cpp#L1412-L1512) (what each register reads); [WinUAE, ide.cpp lines 31 to 36](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ide.cpp#L31-L36) (the status bits).

## Interrupt: Amiga 600 and 1200

The drive's interrupt line goes into Gayle. Source: Linux pata_gayle.c and amigayle.h; NetBSD gayle.h and wdc_amiga.c.

| Address | Register | Bit 7 |
|---|---|---|
| $DA8000 | Card status | 1 = the drive's line is up right now |
| $DA9000 | Interrupt request | 1 = the drive has raised its line since the flag was last cleared |
| $DAA000 | Interrupt enable | 1 = let the flag raise a level 2 interrupt |

Steps for a driver:

1. Set bit 7 of $DAA000 once, to turn the interrupt on.
2. In the level 2 handler (the PORTS interrupt, INTREQ bit 3), read $DA9000. If bit 7 is 0, the interrupt came from somewhere else.
3. Read the drive's status register.
4. Write $7C to $DA9000 (Linux), or $7C plus the two low bits as they were read (NetBSD). A 0 in bit 7 clears the flag; ones in bits 6 to 2 leave the card flags alone. Linux does this on the Amiga 1200 base address only.

All bits of these registers are described on the [Gayle page](../chips/gayle/index.md).

## Interrupt: Amiga 4000

The interrupt handler of the Amiga 4000 ROM reads the word at $DD3020, tests bit 15, reads the drive's status, and writes nothing (Kickstart 3.1.4 for the Amiga 4000, $F87194).

!!! info "Not in the Commodore documents"
    - There is one flag and no enable register. The flag is bit 7 of the byte at $DD3020 (so bit 15 of the word read there). It is set when the drive raises its interrupt line with nIEN at 0.
    - Reading $DD3020 gives the flag and clears it.
    - While the flag is set, a level 2 interrupt (PORTS, INTREQ bit 3) is asked for.
    - The address plan of the block: $DD0000-$DD1FFF is kept for the SCSI DMA chip (used on the tower for the [NCR 53C710](../chips/ncr53c710/index.md)), $DD2000-$DDFFFF is the IDE port.

    The addresses agree with the Linux driver, which names $DD3020 as the interrupt register of the Amiga 4000 and tests bit 7 of the byte.

    Source: [WinUAE, gayle.cpp lines 87 to 93](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L87-L93) (the addresses); [WinUAE, gayle.cpp lines 421 to 425](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L421-L425) (read and clear); [WinUAE, gayle.cpp lines 232 to 241](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L232-L241) (the interrupt); [WinUAE, gayle.cpp lines 206 to 225](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L206-L225) (the drive's interrupt-off bit); [WinUAE, gayle.cpp lines 45 to 63](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L45-L63) (the address plan).

## How Kickstart finds and uses the port

This section is about the driver in the ROM. It was read as machine code in Kickstart 3.1.4 for the Amiga 500 and 600 (46.143, driver text `IDE_scsidisk 45.7 (16.5.2018)`; the addresses in brackets are in that ROM), and watched while that Kickstart ran in an emulator with the port fitted. The device is called `scsi.device`, as on a machine with SCSI.

### Which ROMs have the driver

Found by searching each ROM for the address the driver loads as its base.

| Kickstart | Base in the ROM | Driver text |
|---|---|---|
| 1.0 to 1.3, 2.04 for the A500 Plus | none | no IDE driver |
| 2.05 (37.299), A600 | $DA2000 | scsidisk 37.34 (4.11.91), but switched off: see below |
| 2.05 (37.300), A600 | $DA2000 | scsidisk 37.34 (4.11.91) |
| 2.05 (37.350), A600 | $DA2000 | scsidisk 37.55 (22.4.92) |
| 3.0 (39.106), A1200 | $DA2000 | scsidisk 37.64 (13.8.92) |
| 3.0 (39.106), A4000 | $DD2020 | scsidisk 37.64 (13.8.92) |
| 3.1 (40.60), CD32 | $DA2000 | scsidisk 40.4 (14.5.93) |
| 3.1 (40.63), A500, A600, A2000 | $DA2000 | scsidisk 40.5 (13.9.93) |
| 3.1 (40.68), A1200 | $DA2000 | scsidisk 40.12 (21.12.93) |
| 3.1 (40.68), A4000 | $DD2020 | scsidisk 40.12 (21.12.93) |
| 3.1 (40.70), A4000 and A4000T | $DD2020 | scsidisk 40.20 (18.2.94) |
| 3.1.4 (46.143), A500 and A600, A1200 | $DA2000 | IDE_scsidisk 45.7 (16.5.2018) |
| 3.1.4 (46.143), A4000 and A4000T | $DD2020 | IDE_scsidisk 45.7 (16.5.2018) |
| 3.1.4 (46.143), A2000 | none | no IDE driver |

The base $DA2000 is the same port as $DA0000, because address bit 13 is not looked at. The driver also uses offsets four apart from 0 ($DA2004 for register 1), not the "+ 2" of the table above; both reach the same register.

**Kickstart 37.299 holds the whole driver but never starts it.** Its ROM and that of 37.300 differ in 6 bytes only: the version number at $F8000F, 2 bytes at $F86264, and 3 bytes near the end of the ROM. At $F86264 is the start word of the driver's resident tag. In 37.300 it is $4AFC, the word the system looks for; in 37.299 it is 0, so the tag is not found. That is why 37.299 has no hard disk support.

### Is there a port at all

A ROM for the Amiga 500 and the Amiga 600 must find out which board it is on. It does so in two steps ($FB7626; the driver of 3.1, 40.63, starts with the same first step at $FB78AA).

1. **Do the custom chip registers repeat at $DE1000?** On an Amiga 500 or 2000 the custom chip registers are also seen at $DE1000, so $DE109A is INTENA. On an Amiga 600 Gayle is there instead. With interrupts off, the ROM saves INTENAR ($DFF01C), writes $BFFF to $DE109A, and compares INTENAR with $3FFF. If they are equal, it writes $3FFF to $DE109A and looks whether INTENAR is now 0. If both are so, $DE109A is INTENA: there is no Gayle, and the driver ends. INTENA is then put back through $DFF09A.
2. **Is it a Gayle?** It writes to $DE1000, which starts the [identity code](../chips/gayle/index.md#identity-register) again, and reads four bits. They must be $D. If not, the driver ends.

So a board that adds this port to an Amiga 500 must do two things: stop the custom chip registers from answering at $DE1000, and give the identity code there. No other part of an Amiga 600 is asked for by the driver. Tested in an emulator: an Amiga 500 with the first chip set and only these two changes starts Workbench 3.1.4 from an IDE disk. Without them Kickstart 3.1.4 does not touch $DA2000 at all.

The driver of the Amiga 4000 (3.1.4) goes straight to the drives at $DD2020, with neither test ($F85A14, $F87D2E).

### Is there a drive

The driver first writes the drive and head register ($A0 for drive 0, $B0 for drive 1), reading CIA-A ($BFE001) between the accesses as a short wait. Then it asks these questions:

- **Is the cable empty?** It reads status, drive and head, error, and cylinder low. If all four give $FF, nothing is there. Some other values are taken as $FF as well, because they are what is left on an open data bus: $71 and $F1 at an odd address, $4E and $CE at an even one ($FB724E, $FB72BE).
- **Does the drive and head register hold a value?** It writes a changed head number. If status, error, drive and head, and cylinder low then all read back that number, the bus is only repeating what was written, and nothing is there ($FB72E2).
- **Is the drive ready?** While BSY is 1 it waits a quarter of a second and looks again. Drive 0 gets up to 128 such waits, 32 seconds; drive 1 gets up to 4, one second. A drive 0 that answers but never gets ready therefore holds up the start by half a minute.
- **Is it a packet drive?** Cylinder high and low of $EB14 mean ATAPI (a CD-ROM drive).

A second pair of drives, at offsets $1000 higher, is looked for only when the ROM or a loaded module has a resident with the name `ATAPIismagik` ($FB73A8). An unchanged ROM does not have it.

### What is read, in order

Commands seen on the port, Kickstart 3.1.4, one disk of 902 KB as drive 0:

| Step | Command | For |
|---|---|---|
| 1 | $EC twice | IDENTIFY DEVICE |
| 2 | $C6 | SET MULTIPLE MODE, up to 16 blocks |
| 3 | $EC twice | IDENTIFY DEVICE again |
| 4 | $20, block 0, 1 block | Looks for the [rigid disk block](../file-formats/rigid-disk-block.md) |
| 5 | $20, the block that rdb_PartitionList names | The partition block |
| 6 | $EC | IDENTIFY DEVICE once more |
| 7 | $20, first block of the partition | Boot block |
| 8 | $20, root block of the partition | The file system starts |

- **No rigid disk block in block 0:** the driver reads blocks 1, 2 and so on, one block for each command, up to and including block 15. It does not go further. That is the limit of 16 that `devices/hardblocks.h` gives.
- **Read commands:** single blocks are read with $20 (READ SECTORS), runs of blocks with $C4 (READ MULTIPLE). In one start of Workbench 3.1.4 there were 143 of the first and 42 of the second.
- **Block numbers:** when bit 9 of IDENTIFY word 49 is set, the driver gives 28-bit block numbers (LBA). If not, it sends $91 (INITIALIZE DEVICE PARAMETERS) and uses cylinder, head and sector.
- **Kickstart 3.1 for the A1200 (40.68)** uses cylinder, head and sector also when the drive offers block numbers. It takes the size from the whole cylinders that IDENTIFY gives. With 16 heads of 63 sectors a disk image that is not a multiple of 1,008 blocks loses its end: AmigaDOS then reports "has a read error on disk block". Seen with a disk of 1,804 blocks; the same disk filled up to 2,016 blocks starts Workbench 3.1.
- **Drive 1** is looked for after drive 0. With no drive 1 on the cable, one command $A1 (IDENTIFY PACKET DEVICE) to it was seen: right after the search when drive 0 had no rigid disk block, and some seconds later, in the middle of the start, when the system started from drive 0.

### Interrupt

Before the first command the driver sets bit 7 of $DAA000 (it ORs $80 into what is there). The handler does this ($FB6A54):

1. Read $DA9000. Bit 7 at 0: not ours.
2. Read the drive's status register, which makes the drive let go of its line.
3. With all interrupts off, read $DA9000 again, keep the two low bits, OR $7C, and write it back.

The order matters: the flag in $DA9000 cannot be cleared while the drive still holds its line. On the Amiga 4000 the handler ($F87194) reads the word at $DD3020, looks at bit 15, then reads the drive's status. It writes nothing. This fits the rule in the box above that reading the flag clears it.

## Connector

Amiga 600, 44-pin header for a 2.5 inch drive. Pins 1 to 40 are the standard ATA signals. Source: A600 System Schematics, IDE signal list. The names are as the document gives them; a minus sign means true when low.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | -Host reset | 2 | Ground |
| 3 | Host data 7 | 4 | Host data 8 |
| 5 | Host data 6 | 6 | Host data 9 |
| 7 | Host data 5 | 8 | Host data 10 |
| 9 | Host data 4 | 10 | Host data 11 |
| 11 | Host data 3 | 12 | Host data 12 |
| 13 | Host data 2 | 14 | Host data 13 |
| 15 | Host data 1 | 16 | Host data 14 |
| 17 | Host data 0 | 18 | Host data 15 |
| 19 | Ground | 20 | Key (no pin) |
| 21 | Reserved | 22 | Ground |
| 23 | -Host IOW (write strobe) | 24 | Ground |
| 25 | -Host IOR (read strobe) | 26 | Ground |
| 27 | Reserved | 28 | +Host ALE |
| 29 | Reserved | 30 | Ground |
| 31 | +Host IRQ 14 (interrupt) | 32 | -Host IO16 |
| 33 | +Host address 1 | 34 | -Host PDIAG |
| 35 | +Host address 0 | 36 | +Host address 2 |
| 37 | -Host CS0 (command registers) | 38 | -Host CS1 (control registers) |
| 39 | -Host SLV/ACT (drive light) | 40 | Ground |

Pins 41 to 44 of the 44-pin header carry power to the drive. Not known from a document that was read: which of the four is +5 V for the logic, +5 V for the motor and ground. The A600 schematic sheet with the connector, or the ATA standard's annex on the 44-pin connector, would settle it.

The Amiga 4000 has the 40-pin header only; the drive takes its power from a separate plug. Its port is buffered; the port of the Amiga 1200 is not. Source: Amiga Hardware Database, A1200 and A4000.

From the register table above it follows that the drive's three address pins are fed from the Amiga's address lines A2, A3 and A4 (the registers are 4 bytes apart), that -CS0 is used for offsets below $1000 and -CS1 for the control register at offset $1018. This is worked out from the addresses, not read from a schematic.

## Timing

- Only the slowest standard timing, PIO mode 0, is used on all three models. Source: Amiga Hardware Database, A600, A1200 and A4000.
- Not known: the exact length of the read and write strobes that Gayle makes, and how many processor clocks an access to $DA0000 takes on each model. A logic analyser on -IOR and -IOW, or a Gayle data sheet, would settle it.
- The IDE driver of AmigaOS is named scsi.device on the Amiga 4000. Source: notes on the A4000 by Dave Haynie. The ROMs of the Amiga 600 and 1200 use the same name.

## Kickstart and disk size

On the Amiga 600, Kickstart 2.05 version 37.299 has no hard disk support (the driver is in the ROM but switched off, see [above](#which-roms-have-the-driver)), version 37.300 handles drives up to 40 MB, and version 37.350 has no such limit. Source: Amiga Hardware Database, A600 (one sentence there prints the last version as 37.500; its own list of board revisions prints 37.350).

## Not known

| What | What was seen or assumed | What would settle it |
|---|---|---|
| What the registers read with no drive on the cable | The driver takes $FF, and some open-bus values, as "nothing there". One reference implementation gives $7F for the status and $FF for the rest. | Reading $DA0004 to $DA001C on an Amiga 600 and an Amiga 1200 with nothing plugged in |
| What a byte read or write of the data register does | The Kickstart driver uses words only | A byte read at $DA0000 and at $DA0001 on a real machine while DRQ is 1 |
| How many clocks an access takes | See "Timing" | A logic analyser on -IOR and -IOW |
| Whether the interrupt flag of the Amiga 4000 is cleared by a byte read of $DD3021 as well | The reference code clears it on both addresses; the driver reads the whole word | A test on an Amiga 4000 |
| Which chip makes the port on the Amiga 4000 | See the top of this page | The A4000 schematic |

Source for the $7F: [WinUAE, gayle.cpp lines 436 to 442](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L436-L442).

## Sources

- Kickstart ROMs from 1.0 to 3.1.4, searched and read as machine code for this page. Not kept here.
- ATA-3 standard (X3T10/2008D), working draft: the interrupt-off bit (nIEN) and the interrupt line.
- A600 System Schematics, Commodore, April 1992: <https://archive.org/details/A600_System_Schematics_1992-04_Commodore>. Text pages read. Backs the connector table.
- Linux, drivers/ata/pata_gayle.c, arch/m68k/amiga/platform.c and arch/m68k/include/asm/amigayle.h: <https://github.com/torvalds/linux/blob/master/drivers/ata/pata_gayle.c>. Read in full. Back the addresses and the interrupt steps.
- NetBSD, sys/arch/amiga/dev/wdc_amiga.c and sys/arch/amiga/amiga/gayle.h: <https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/dev/wdc_amiga.c>. Read. Back the same.
- Notes on the A4000 by Dave Haynie: <https://www.devili.iki.fi/mirrors/haynie/systems/amiga4k/docs/a4000.not.txt>. Read in full.
- Amiga Hardware Database, pages A600, A1200, A4000 and A4000T: <https://amiga.resource.cx/mod/a600.html>, <https://amiga.resource.cx/mod/a1200.html>, <https://amiga.resource.cx/mod/a4000.html>, <https://amiga.resource.cx/mod/a4000t.html>. Read.
