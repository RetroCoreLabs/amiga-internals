# Floppy drive

How the Amiga reaches its floppy drives. The drive itself is simple: it turns the disk, moves the head and passes raw bits. Everything else is done by two CIA ports and by Paula. Paula does not know about sectors. It moves raw bits between the head and chip memory, and the software packs and unpacks them. What the bits on a normal track look like is on the page [Floppy track](../file-formats/floppy-track.md).

Up to four drives can be connected: drive 0 inside the machine and drives 1 to 3 on the 23-pin plug at the back.

```mermaid
flowchart LR
    CPU["68000"]
    CIAB["CIA-B port B $BFD100<br/>motor, select, side,<br/>direction, step"]
    CIAA["CIA-A port A $BFE001<br/>ready, track 0,<br/>write protect, change"]
    FLAG["CIA-B FLAG pin<br/>index pulse"]
    PAULA["Paula<br/>DSKLEN DSKBYTR DSKSYNC<br/>ADKCON"]
    AGNUS["Agnus<br/>DSKPT, memory access"]
    RAM["Chip memory"]
    DRIVE["Drive 0 to 3"]
    CPU --> CIAB --> DRIVE
    DRIVE --> CIAA --> CPU
    DRIVE --> FLAG --> CPU
    DRIVE -- "read bits" --> PAULA
    PAULA -- "write bits" --> DRIVE
    PAULA <--> AGNUS <--> RAM
    style CPU fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style CIAB fill:#E0F7FA,stroke:#00838F,color:#00838F
    style CIAA fill:#E0F7FA,stroke:#00838F,color:#00838F
    style FLAG fill:#E0F7FA,stroke:#00838F,color:#00838F
    style PAULA fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style AGNUS fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style RAM fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style DRIVE fill:#FFF3E0,stroke:#E65100,color:#E65100
```

## Registers used

| Register | Address | Access | Chip | Use |
|---|---|---|---|---|
| CIAAPRA | $BFE001 | read | CIA-A port A | four input lines from the drive |
| CIABPRB | $BFD100 | write | CIA-B port B | eight output lines to the drive |
| CIABICR | $BFDD00 | read | CIA-B | bit 4 = FLAG pin = index pulse seen |
| DSKDATR | $DFF008 | early read | Paula | disk data read (used by the chips only) |
| ADKCONR | $DFF010 | read | Paula | read back of ADKCON |
| DSKBYTR | $DFF01A | read | Paula | one byte from the disk, and status |
| DSKPTH | $DFF020 | write | Agnus | memory pointer, high bits |
| DSKPTL | $DFF022 | write | Agnus | memory pointer, low 15 bits |
| DSKLEN | $DFF024 | write | Paula | length, direction, enable |
| DSKDAT | $DFF026 | write | Paula | disk data write (used by the chips only) |
| DSKSYNC | $DFF07E | write | Paula | word to look for in the bits read |
| ADKCON | $DFF09E | write | Paula | bit rate, sync mode, precompensation |

Source: Amiga Hardware Reference Manual, chapter 8, "Registers Used by the Disk Subsystem", and appendix B, register summary in address order.

## Output lines: CIA-B port B, $BFD100

All eight bits are outputs. A name ending in `*` is true when the line is low (bit = 0).

| Bit | Name | Meaning |
|---|---|---|
| 7 | DSKMOTOR* | Motor. 0 = on. Each drive takes a copy of this line at the moment its select line goes low, and keeps it until its select line goes low the next time. |
| 6 | DSKSEL3* | Select drive 3. 0 = selected. |
| 5 | DSKSEL2* | Select drive 2. |
| 4 | DSKSEL1* | Select drive 1. |
| 3 | DSKSEL0* | Select drive 0, the drive inside the machine. |
| 2 | DSKSIDE | Head. 0 = upper head = side 1. 1 = lower head = side 0. See the note on side numbers below the table. |
| 1 | DSKDIREC | Step direction. 0 = toward the centre (higher track numbers). 1 = outward, toward track 0. |
| 0 | DSKSTEP* | Step pulse. Normally 1. Written 0 and then 1 again to move the head one track. |

Source: Amiga Hardware Reference Manual, chapter 8, table 8-5, and appendix H "Signals When Driving a Disk".

**Side numbers.** Table 8-5 of the manual only says "zero indicates the upper head". Appendix H says the plug pin SIDEB* is low for side 1 and high for side 0. The port bit drives that pin directly, so bit 2 = 0 is side 1 and bit 2 = 1 is side 0. Both reference implementations compute side = 1 - bit 2, which is the same ([WinUAE, disk.cpp lines 3528 to 3528](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3528-L3528), [FS-UAE, disk.cpp lines 3602 to 3602](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L3602-L3602)). Side 0, the lower head, is the side whose tracks come first in an image file and whose sectors carry even track numbers. The documents do not disagree here; they only use two names for the same head.

Rules the manual gives for these lines:

- The motor bit must be set up before the select bit is written, with a separate write. The line is stable at least 1.4 microseconds before and after select changes.
- After the motor is turned on the software waits 500 milliseconds, or until the ready line goes low.
- All motors are off after a reset.
- The direction bit is set up with its own write before the step pulse.
- At least 3 milliseconds between step pulses. At least 18 milliseconds after the last step before stepping the other way. 15 milliseconds settle time before reading or writing after a step.
- The side bit must be stable 100 microseconds before writing. After writing ends, at least 1.3 milliseconds must pass before the side bit changes.
- The software must not step outward when the track 0 line is true.
- Track 0 is at the outer edge of the disk.

!!! info "Not in the Commodore documents"
    Exact behaviour of the lines, as the working reference code does it:

    - **Step.** The head moves at the moment bit 0 goes from 0 to 1. Every drive whose select line was low just before that write moves. The direction is the direction bit as it was before the write. The head does not go below cylinder 0. Inward it stops at cylinder 83, three past the last one of a normal disk.
    - **Motor.** The drive looks at the motor line only at the moment its select line goes from high to low. If the motor bit is 0 in that write, or was 0 just before that write, the motor turns on. If it was 1 before and is 1 in the write, the motor turns off.
    - **Drive light.** The light of the inside drive follows its motor. An outside drive also lights while it is selected.
    - **Two drives at once.** Lines and steps work on every drive that is selected, so one step pulse can move several heads.

    Source: [WinUAE, disk.cpp lines 1903 to 1907](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L1903-L1907) (cylinder 83), [WinUAE, disk.cpp lines 3613 to 3627](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3613-L3627) (step), [WinUAE, disk.cpp lines 1861 to 1862](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L1861-L1862) and [WinUAE, disk.cpp lines 3644 to 3665](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3644-L3665) (motor), [WinUAE, disk.cpp lines 3687 to 3689](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3687-L3689) (light).

## Input lines: CIA-A port A, $BFE001

Bits 5 to 2 are inputs from the drive that is selected. All are true when low (bit = 0). Bits 7, 6, 1 and 0 of the same port belong to the fire buttons, the power light and the memory overlay.

| Bit | Name | Meaning |
|---|---|---|
| 5 | DSKRDY* | Motor on: 0 = the disk turns at full speed. Motor off: the line carries the drive identity bits (see below). |
| 4 | DSKTRACK0* | 0 = the head is over track 0. |
| 3 | DSKPROT* | 0 = the disk is write protected. |
| 2 | DSKCHANGE* | 0 = a disk was taken out. Stays 0 until a disk is in the drive and a step pulse has been given. Also 0 after the drive is powered on. |

Source: Amiga Hardware Reference Manual, chapter 8, table 8-5, and appendix E "External Disk Interface Specification".

!!! info "Not in the Commodore documents"
    - With no drive selected, bits 5 to 2 all read 1.
    - With several drives selected at once, each selected drive can pull a line low, so a bit reads 0 if it is true for any of them.
    - **Ready.** The line goes true about 18 pictures of 312 lines (0.36 seconds on a PAL machine) after the motor is turned on, and only if a disk is in the drive. It goes false when the motor is turned off: at once on an outside drive, about 30 colour clocks (8.5 microseconds) later on the inside drive of an A500 or A2000.
    - **Disk change.** The line goes true the moment the disk is taken out. A step pulse clears it only if a disk is in the drive at that moment. The pulse counts even when the head cannot move, for example outward at cylinder 0.
    - **No disk.** An empty drive reads as write protected (bit 3 = 0).

    Source: [WinUAE, disk.cpp lines 3743 to 3783](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3743-L3783) (the four lines), [WinUAE, disk.cpp lines 120 to 120](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L120-L120) and [WinUAE, disk.cpp lines 2003 to 2004](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2003-L2004) (ready delay; the code adds a small random time of its own, left out here), [WinUAE, disk.cpp lines 2035 to 2038](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2035-L2038) (ready off), [WinUAE, disk.cpp lines 2025 to 2033](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2025-L2033) and [WinUAE, disk.cpp lines 3764 to 3766](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3764-L3766) (the 30 colour clocks), [WinUAE, disk.cpp lines 1861 to 1862](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L1861-L1862) and [WinUAE, disk.cpp lines 1939 to 1942](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L1939-L1942) (disk change), [WinUAE, disk.cpp lines 835 to 847](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L835-L847) (write protect).

The manual says to wait 500 milliseconds or for the ready line. The 0.36 seconds above is inside that, so the two do not disagree.

## Index pulse

The drive gives one pulse for each turn of the disk. The pulse goes to the FLAG pin of CIA-B. It sets bit 4 of the CIA-B interrupt register ($BFDD00). If that bit is enabled in the CIA-B interrupt mask, CIA-B asks for interrupt level 6 (INTREQ bit 13, EXTER).

Source: Amiga Hardware Reference Manual, chapter 8, table 8-5 and "Disk Interrupts"; appendix F, "Port Signal Assignments".

The AmigaDOS track format does not use the index pulse. A track may start anywhere on the turn.

## Drive identity

A drive can tell the computer what kind it is. It sends 32 bits, one at a time, on the ready line while its motor is off.

The steps, with x the drive number:

1. Motor line low, select x low, select x high. This turns the motor on.
2. Motor line high, select x low, select x high. This turns the motor off and sets the drive's bit counter back to the start.
3. Select x low. Read bit 5 of $BFE001. Select x high.
4. Repeat step 3 for 32 bits in all. The first bit read is the most significant bit.

Source: Amiga Hardware Reference Manual, appendix H "Device I.D." and appendix E "Identification Mode".

### The identity values: where the documents disagree

The line is true when low. A value can be written as the bits are read from the CIA (line high = 1, "as read"), or with every bit turned over (line low = 1, "turned over"). The documents do not all say which they use, and for two of the four values they disagree.

**What the documents say**

| Drive | Hardware Reference Manual, appendix E and H (says: turn the bits over) | Include file `resources/disk.h` (says nothing about turning over) |
|---|---|---|
| Amiga 3.5 inch | $FFFFFFFF | DRT_AMIGA = $00000000 |
| No drive | $00000000 | DRT_EMPTY = $FFFFFFFF |
| 5.25 inch, 40 tracks | $55555555 | DRT_37422D2S = $55555555 |
| 3.5 inch high density with a high density disk | $AAAAAAAA is listed as "reserved" | DRT_150RPM = $AAAAAAAA |

For the first two rows the two documents agree once one of them is turned over. For the last two rows they print the same number, so one of the two must be wrong about which form it is in.

Other values in the manual: $80008000, $7FFF7FFF, $33333333 and $CCCCCCCC are reserved, $0Fxx0Fxx is free for users, $F0xxF0xx is kept for a longer identity.

**What the two reference implementations do**

Both work the same way. The identity is kept in the manual's turned-over form ($FFFFFFFF for a 3.5 inch drive, $55555555 for 5.25 inch, $AAAAAAAA for high density). A 1 bit pulls the ready line low. The bit counter is moved one place **before** each bit is given out, so the first bit read after the motor-off reset is the second bit of the pattern, and the first bit of the pattern comes last. For the two patterns that go 0101..., this one-place shift turns every bit over again. The result as read from the CIA is $55555555 for 5.25 inch and $AAAAAAAA for high density: the `resources/disk.h` values.

- One reference implementation: [WinUAE, disk.cpp lines 160 to 174](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L160-L174) (values and which drive gives which), [WinUAE, disk.cpp lines 704 to 760](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L704-L760) (choice by drive type and disk), [WinUAE, disk.cpp lines 3648 to 3668](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3648-L3668) (counter and bit), [WinUAE, disk.cpp lines 3754 to 3761](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3754-L3761) (bit on the ready line), [WinUAE, disk.cpp lines 2013 to 2014](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2013-L2014) (reset at motor off).
- A second reference implementation: [FS-UAE, disk.cpp lines 163 to 177](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L163-L177), [FS-UAE, disk.cpp lines 707 to 763](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L707-L763), [FS-UAE, disk.cpp lines 3722 to 3742](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L3722-L3742), [FS-UAE, disk.cpp lines 3828 to 3835](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L3828-L3835), [FS-UAE, disk.cpp lines 2040 to 2041](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/disk.cpp#L2040-L2041). It does the same.

**What real machines do**

- A report on the NetBSD Amiga developer list (April 1994) from someone who ran a test program on every kind of drive: Amiga 3.5 inch gives $00000000, 5.25 inch gives $55555555, a high density drive gives $00000000 with a double density disk and $AAAAAAAA with a high density disk, and no drive gives $FFFFFFFF. The same thread notes that the hardware manual has these turned over, and that an empty high density drive reports what the last disk gave. See [the post](https://mail-index.netbsd.org/amiga-dev/1994/04/11/0018.html).
- The Linux floppy driver for the Amiga, which runs on real machines, turns the bits over as it reads them (line low = 1) and then expects $FFFFFFFF for 3.5 inch double density, $55555555 for 3.5 inch high density and $AAAAAAAA for 5.25 inch. Turned back, that is $00000000, $AAAAAAAA and $55555555 as read. It also says that drive 0 of an A500 and A2000 does not identify itself. See [amiflop.c in the Linux kernel](https://github.com/torvalds/linux/blob/master/drivers/block/amiflop.c), the drive type table near the top and the routine `fd_get_drive_id`.

**What this page uses**

The values as read from bit 5 of $BFE001, first bit as the top bit:

| Drive | As read |
|---|---|
| Amiga 3.5 inch double density; high density drive that is empty or holds a double density disk | $00000000 |
| High density drive holding a high density disk | $AAAAAAAA |
| 5.25 inch, 40 tracks | $55555555 |
| No drive; the inside drive of an A500 or A2000 | $FFFFFFFF |

Why: the include file, both reference implementations, the test report and the Linux driver all give these. Only the manual's table differs, and only in the two 0101 patterns, where it prints the as-read value under a heading that says turned over.

!!! info "Not in the Commodore documents"
    - The drive's bit counter goes back to the start when its motor goes from on to off. It moves one place each time the select line goes from high to low. After 32 bits it starts over.
    - A high density drive reports as a double density drive when it is empty or holds a double density disk, and as high density only while a high density disk is in it. The software must read the identity again after each disk change. (The test report above says a real empty drive keeps the answer of the last disk. The software reads the identity after a disk goes in, so the two give the same result in use.)
    - The drive inside an A500 or A2000 has no identity circuit. With the motor off its ready line simply shows "not ready" (high), which reads as $FFFFFFFF, "no drive". The operating system takes drive 0 as always present.
    - The drive inside an A1200 does give an identity: its ready line is low for all 32 bits, as a 3.5 inch drive on the plug. Kickstart 3.0 and 3.1 for the A1200 ask drive 0 for it. The loop that reads the 32 bits is at $FC0462 in 3.1 (40.68) and $F952E6 in 3.0 (39.106). When the answer is "no drive", Kickstart 3.1 stays at the insert-disk picture with a disk in the drive (seen in an emulator).

    Source: [WinUAE, cfgfile.cpp line 9922](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9922) (all models) and [WinUAE, cfgfile.cpp line 9990](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9990) (the A500 is the exception), [WinUAE, disk.cpp lines 160 to 174](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L160-L174), [WinUAE, disk.cpp lines 3648 to 3668](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3648-L3668), [WinUAE, disk.cpp lines 3754 to 3761](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3754-L3761).

Sources for the documents: Amiga Hardware Reference Manual, appendix H "Device I.D." and appendix E "Identification Mode"; include file `resources/disk.h` (release 44.1); include file `devices/trackdisk.h`, which names the three drive kinds DRIVE3_5 = 1, DRIVE5_25 = 2 and DRIVE3_5_150RPM = 3.

## Paula: the memory pointer, DSKPTH and DSKPTL

The pointer says where in chip memory the next word is read from or written to. It is written as one 32-bit value to $DFF020. The lowest bit must be 0. The pointer has 18 bits on the first chip set (3 bits in DSKPTH, 15 in DSKPTL) and 5 bits in DSKPTH on the Enhanced Chip Set. It goes up by 2 after each word.

Source: Amiga Hardware Reference Manual, chapter 8 "DSKPTH - Pointer to Data" and appendix A "DSKPTH, DSKPTL".

## Paula: DSKLEN, $DFF024, write only

| Bit | Name | Meaning |
|---|---|---|
| 15 | DMAEN | Disk transfer enable |
| 14 | WRITE | 1 = write from memory to disk, 0 = read from disk to memory |
| 13-0 | LENGTH | Number of 16-bit words to move |

The transfer starts only when bit 15 has been written as 1 two times in a row. This guards against writing to a disk by accident. The sequence in the manual:

1. Turn on disk DMA in DMACON (bits DSKEN, bit 4, and DMAEN, bit 9).
2. Write $4000 to DSKLEN. This turns the transfer off.
3. Write the wanted value to DSKLEN.
4. Write the same value again. The transfer starts.
5. When it is done, write $4000 to DSKLEN again.

The length counts down by one for each word. At zero the transfer stops and the disk block interrupt is asked for.

The manual lists two faults of the hardware: the last three bits written to the disk are lost, and on a read the last word may not arrive, so one word fewer than asked for may be stored.

Source: Amiga Hardware Reference Manual, chapter 8 "DSKLEN - Length, Direction, DMA Enable"; `resources/disk.h` names the value $4000 DSKDMAOFF.

!!! info "Not in the Commodore documents"
    - A read starts when bit 15 is 1 in two writes in a row. A write starts only when bit 14 is also 1 in both of those writes.
    - Writing a value with bit 15 = 0 stops a running transfer at once. No interrupt is asked for.
    - While a read is running, another write with bit 15 = 1 and bit 14 = 0 only changes the length that is left.
    - Paula holds up to three words between the head and memory.

    Why the length must be written twice, why the last word is lost and how the three words work: [Paula, the disk part](../chips/paula/index.md#the-disk-part).

    Source: [WinUAE, disk.cpp lines 4886 to 4945](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4886-L4945) (DSKLEN), [WinUAE, disk.cpp lines 132 to 134](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L132-L134) and [WinUAE, disk.cpp lines 3949 to 3961](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3949-L3961) (the three words).

## Paula: DSKBYTR, $DFF01A, read only

| Bit | Name | Meaning |
|---|---|---|
| 15 | DSKBYT | 1 = a new byte is in bits 7-0. Goes back to 0 when the register is read. |
| 14 | DMAON | 1 = the transfer is truly on: DSKLEN bit 15 and both DMACON bits (DSKEN and DMAEN) are set. |
| 13 | DISKWRITE | Copy of DSKLEN bit 14. |
| 12 | WORDEQUAL | 1 only while the last 16 bits from the disk are the same as DSKSYNC. This can be as short as two microseconds. |
| 11-8 | | Not used. Do not rely on the value. |
| 7-0 | DATA | The byte from the disk. |

Every time 8 more bits have come from the disk, they are put in bits 7-0 and bit 15 is set. This works without DMA, so a program can read the disk one byte at a time.

Bits 14 and 13 read 0 again when a transfer has come to its end by itself. With $4000 in DSKLEN no new bytes come.

Source: Amiga Hardware Reference Manual, chapter 8 "DSKBYTR" and appendix A "DSKBYTR".

## Paula: DSKSYNC, $DFF07E, write only

A 16-bit word that Paula compares with the last 16 bits read from the disk, at every bit. For the Amiga format it holds $4489.

- With ADKCON bit 10 (WORDSYNC) set, a read transfer stores nothing until the word is seen. Storing starts with the word that follows the match.
- During a read transfer, every later match lines the words up again.
- Every match sets the DSKSYN interrupt bit (INTREQ bit 12), whether WORDSYNC is set or not.

Source: Amiga Hardware Reference Manual, chapter 8 "DSKSYNC - Disk Input Synchronizer".

!!! info "Not in the Commodore documents"
    - The sync interrupt is asked for once when a match starts, not again while the same match lasts.
    - It is not asked for while a write transfer is running.
    - Writing a new value to DSKSYNC that is equal to the 16 bits Paula holds right now asks for the interrupt at once.

    Source: [WinUAE, disk.cpp lines 4328 to 4337](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4328-L4337) and [WinUAE, disk.cpp lines 5191 to 5201](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L5191-L5201).

## Paula: DSKDATR ($DFF008) and DSKDAT ($DFF026)

These are the two ends of Paula's 16-bit disk data buffer. Agnus uses them when it moves a word between Paula and memory. DSKDATR is an "early read" address and DSKDAT is the write address. The processor does not use them.

Source: Amiga Hardware Reference Manual, appendix A "DSKDAT, DSKDATR".

## Paula: disk bits of ADKCON, $DFF09E (write) and $DFF010 (read)

Bit 15 of a write says what to do with the other bits: 1 = set every bit written as 1, 0 = clear every bit written as 1. Bits written as 0 do not change.

| Bit | Name | Meaning |
|---|---|---|
| 14-13 | PRECOMP1-0 | Write precompensation: 00 = none, 01 = 140 ns, 10 = 280 ns, 11 = 560 ns |
| 12 | MFMPREC | 1 = precompensation for MFM, 0 = for GCR |
| 11 | UARTBRK | Not a disk bit: forces a break on the serial output |
| 10 | WORDSYNC | 1 = a read waits for the DSKSYNC word |
| 9 | MSBSYNC | 1 = line bytes up on a top bit of 1, for GCR disks |
| 8 | FAST | 1 = 2 microseconds for each bit (MFM), 0 = 4 microseconds for each bit (GCR) |
| 7-0 | | Sound: one channel changes the volume or period of the next |

For the Amiga format: FAST = 1, MFMPREC = 1, MSBSYNC = 0. WORDSYNC = 1 is a choice: Kickstart 3.1.4 sets it, Kickstart 1.3 does not (watched on the registers in an emulator).

Source: Amiga Hardware Reference Manual, chapter 8 table 8-8 and appendix A "ADKCON, ADKCONR".

Precompensation moves a written bit slightly earlier or later so that it is read back in the right place. It only matters to a real drive. Which tracks get which value is kept by the disk driver in the fields `tdu_Comp01Track`, `tdu_Comp10Track` and `tdu_Comp11Track` (include file `devices/trackdisk.h`). The track numbers the driver puts there: Not known. Reading those fields on a running machine would settle it.

## The disk interrupts

| Interrupt | INTREQ and INTENA bit | Level | When |
|---|---|---|---|
| DSKBLK, disk block done | 1 | 1 | The length in DSKLEN has counted down to zero. |
| DSKSYN, sync found | 12 | 5 | The bits read match DSKSYNC. |
| Index | CIA-B FLAG, then bit 13 (EXTER) | 6 | The index pulse came. |

Source: Amiga Hardware Reference Manual, chapter 8 "Disk Interrupts".

!!! info "Not in the Commodore documents"
    If DSKLEN is written with a length of 0 while the transfer is enabled, the disk block interrupt is asked for at once and the transfer is off again.

    Source: [WinUAE, disk.cpp lines 4933 to 4936](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4933-L4936) and [WinUAE, disk.cpp lines 3881 to 3886](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L3881-L3886).

## Bit rate and track length

| | Value | Source |
|---|---|---|
| Time for one bit on the disk, FAST = 1 | 2 microseconds | Manual, chapter 8 table 8-8 |
| Time for one bit, FAST = 0 | 4 microseconds | Manual, chapter 8 table 8-8 |
| Coding | MFM. One data bit is two bits on the disk, so 4 microseconds for a data bit. | Manual, chapter 8 |
| Words read for one track by the disk driver | Kickstart 1.3: $1CBE = 7,358 words. Kickstart 3.1.4: $1A9E = 6,814 words. | Watched on the registers in an emulator |
| The same in the ADF FAQ | $1900 = 6,400 words = 12,800 bytes | ADF FAQ, section 2; not what these two Kickstarts ask for |

!!! info "Not in the Commodore documents"
    - Paula makes its bit clock from the colour clock. One bit is 7 colour clocks: 1.974 microseconds on a PAL machine (3,546,895 Hz), 1.956 microseconds on an NTSC machine (3,579,545 Hz). The manual rounds this to 2.
    - The disk turns 5 times a second (300 turns a minute). One turn therefore holds colour clock / (7 x 5) bits: 101,340 bits = 12,668 bytes on PAL and 102,272 bits = 12,784 bytes on NTSC. This is the longest track that can be written without running over its own start.
    - The manual and these numbers do not disagree; the manual gives the rounded bit time and no track length.

    Source: [WinUAE, disk.cpp lines 79 to 84](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L79-L84).

## Double density and high density

| | Double density (DD) | High density (HD) |
|---|---|---|
| Sectors on a track | 11 | 22 |
| Bytes on a disk | 901,120 | 1,802,240 |
| Bits on one track | about 101,340 | about 202,680 |
| Time for one bit at Paula | 2 microseconds | 2 microseconds |
| Turns a second | 5 | 2.5 |

Paula cannot take bits faster than one every 2 microseconds. The high density drive therefore turns a high density disk at half speed, 150 turns a minute, so the bits arrive at the normal rate and the track holds twice as many. The name DRT_150RPM in `resources/disk.h` and DRIVE3_5_150RPM in `devices/trackdisk.h` say the same.

!!! info "Not in the Commodore documents"
    The half speed applies only while a high density disk is in the drive: only then does the drive report as high density and only then is the track twice as long. With a double density disk the drive is a normal drive.

    Source: [WinUAE, disk.cpp lines 734 to 739](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L734-L739) and [WinUAE, disk.cpp lines 2199 to 2211](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L2199-L2211).

Sector count and disk size: ADF FAQ, section 3.

### How many words go by in one line

One line of the picture is 227 colour clocks on a PAL machine, and one bit is 7. So 32.43 bits, or 2.03 words, go under the head in each line. Agnus has three memory slots for the disk in each line, which is enough. The numbers are close all the same:

| In one PAL line | Words |
|---|---|
| Taken or given by the disk | 2.03 |
| Slots Agnus has for the disk | 3 |
| Words Paula can hold waiting | 3, beside the word that is moving under the head |

The word being written has left the three waiting places. That matters: if it kept its place until its last bit was out, the waiting words would run out about once every 4 to 6 words, one old bit would stay on the disk each time, and everything after it would lie one bit late. Such a track looks right at a glance and holds not one good sector. This was measured in an emulator that had that fault.

Source: 227 colour clocks in a line: [Beam and memory slots](../chips/agnus/beam-and-dma.md); three words waiting, and the word leaving them when it starts to go out: [WinUAE, disk.cpp lines 4066 to 4082](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/disk.cpp#L4066-L4082). The rest is worked out from the 7 colour clocks above.

## Reading a track, step by step

This is what the disk driver does for a normal read. Each step uses only what is described above.

1. Write the motor bit as 0 to $BFD100, then select the drive. Wait for ready or 500 milliseconds.
2. Step to the wanted cylinder. Check track 0 when going outward. Set the side bit.
3. Write ADKCON with $8000 + $1000 + $0100 = $9100 (set MFMPREC and FAST). A driver that waits for the sync word also writes $4489 to DSKSYNC and sets WORDSYNC ($8400). MSBSYNC must be off: with it on, the sync word is never matched. Kickstart 1.3 does not use the sync word at all and looks for the sectors with the processor; Kickstart 3.1.4 does use it.
4. Write the buffer address to DSKPTH.
5. Write $4000 to DSKLEN. Write $8000 + number of words, two times.
6. Wait for the disk block interrupt. Write $4000 to DSKLEN.
7. Find the sectors in the buffer and decode them, as on the page [Floppy track](../file-formats/floppy-track.md).

Writing is the same with bit 14 set in DSKLEN ($C000 + number of words), after the whole track has been coded into the buffer.

A write starts wherever the disk happens to be and ends somewhere else, so there is a seam. The last three bits are never written. When the write is shorter than one turn, old bits stay between its end and its start; when it is longer, it runs over its own start. The gap of the track is there to take the seam, see [Floppy track](../file-formats/floppy-track.md).

Tested in an emulator with Kickstart 1.3: the command `echo >df0:written "text"` on a started Workbench 1.3 disk leaves the file on the disk, and another program reads it from the disk image.

## Traps

Things that go wrong when a program, or a copy of the hardware, takes the drive for simpler than it is.

| Trap | What happens |
|---|---|
| Changing the motor bit while the drive stays selected | Nothing. The drive looks at the motor line only when its select line goes low. |
| Writing motor on and select low, then motor off with select still low | The motor keeps turning until the next time the drive is selected. |
| Waiting for ready with no disk in the drive | Ready never comes. Always stop waiting after 500 milliseconds. |
| Reading "disk change" after a disk was put in | It still says "taken out" until a step pulse is given. |
| Looking for a new disk by stepping, with no disk in | "Disk change" stays true, which is how a program sees that the drive is still empty. |
| Stepping with a new direction bit in the same write as the end of the step pulse | The head goes the old way: the direction before the write counts. |
| Taking "write protected" to mean that a disk is there | An empty drive says write protected too. |
| Reading the identity of drive 0 on an A500 or A2000 | It reads as "no drive". Drive 0 must be taken as there. |
| Waiting for the index pulse with the motor off or no drive selected | No pulse comes. |
| Counting on one turn being exactly 0.2 seconds | A whole number of bits must fit in the turn, so 10 turns take slightly more or less than 2 seconds. Measure from pulse to pulse. |

Source: the boxes above for the lines and the manual, table 8-5, for the rules. The last row was seen in an emulator with 101,344 bits in a turn: the tenth pulse came just after 2 seconds.

## What a start from floppy looks like

Seen in an emulator of a PAL Amiga 500, one look at the drive each second. Useful to tell a normal start from a stuck one.

| Kickstart and disk | Motor first seen on in second | Motor last seen on in second | Cylinder at rest |
|---|---|---|---|
| 1.0 with Workbench 1.0 | 8 | 25 | 77 |
| 1.1 with Workbench 1.1 | 5 | 24 | 49 |
| 3.1 with Workbench 3.1 | 3 | 47 | 2 |

The head goes back and forth over the disk many times during a start.

## Timing figures in the manual

The manual shows the timing of a Chinon drive in figures 8-7 to 8-9 and warns that other drives differ.

| What | Value |
|---|---|
| Motor on until writing may start | 500 ms at least |
| After a step until writing or reading | 18 ms at least |
| After writing ends until select may go off or the side may change | 1.2 to 1.3 ms at least |
| Side select stable before writing or valid read data | 100 microseconds (table 8-5); the figures say 1000 microseconds and refer to the text |
| Step pulse width | 1 microsecond at least |
| Between step pulses, same direction | 3 ms at least |
| Between step pulses when the direction changes | 18 ms at least |
| Track 0 line valid after a step | 4 ms at most |

Source: Amiga Hardware Reference Manual, chapter 8 "Disk Subsystem Timing", figures 8-7, 8-8 and 8-9.

## The plug for outside drives

23-pin D plug at the back. The select lines move one place in each drive of the chain, so every drive answers to its own "select 1" pin.

| Pin | Name | Direction | Meaning |
|---|---|---|---|
| 1 | RDY* | in | Ready, or identity bit when the motor is off |
| 2 | DKRD* | in | Read data |
| 3-7 | GND | | Ground |
| 8 | MTRXD* | out | Motor line, taken by a drive when its select goes low |
| 9 | SEL2B* | out | Select drive 2 |
| 10 | DRESB* | out | Reset. Drives turn their motor off and protect against writing. |
| 11 | CHNG* | in | Disk change |
| 12 | +5 V | | Power. Below 3.75 V drives turn their motor off and protect against writing. |
| 13 | SIDEB* | out | Low = side 1, high = side 0 |
| 14 | WPRO* | in | Write protected |
| 15 | TK0* | in | Track 0 |
| 16 | DKWEB* | out | Write gate |
| 17 | DKWDB* | out | Write data |
| 18 | STEPB* | out | Step |
| 19 | DIRB | out | Direction. Low = inward, high = outward. |
| 20 | SEL3B* | out | Select drive 3 |
| 21 | SEL1B* | out | Select drive 1 |
| 22 | INDEX* | in | Index pulse |
| 23 | +12 V | | Power |

The reset line is low for about one second at power on, for about 17 microseconds when the processor runs a RESET instruction, and for as long as the keyboard reset is held.

Source: Amiga Hardware Reference Manual, appendix E "Pin Assignment (J7)" and appendix H "Summary Table" and "Signals When Driving a Disk". The two appendices give different current limits for pins 12 and 23 (appendix E: 270 mA and 160 mA at most; appendix H: 540 mA and 120 mA average).

## Sources

- [Amiga Hardware Reference Manual, chapter 8, Floppy Disk Controller](https://amigadev.grimore.org/Hardware_Manual_guide/node018c.html) and the pages that follow it: [registers used](https://amigadev.grimore.org/Hardware_Manual_guide/node018d.html), [timing figures](https://amigadev.grimore.org/Hardware_Manual_guide/node018e.html), [table 8-5, the CIA lines](https://amigadev.grimore.org/Hardware_Manual_guide/node018f.html), [DSKPTH](https://amigadev.grimore.org/Hardware_Manual_guide/node0191.html), [DSKLEN](https://amigadev.grimore.org/Hardware_Manual_guide/node0192.html), [DSKBYTR](https://amigadev.grimore.org/Hardware_Manual_guide/node0193.html), [ADKCON](https://amigadev.grimore.org/Hardware_Manual_guide/node0194.html), [DSKSYNC](https://amigadev.grimore.org/Hardware_Manual_guide/node0195.html), [disk interrupts](https://amigadev.grimore.org/Hardware_Manual_guide/node0196.html).
- Amiga Hardware Reference Manual, appendix A: [ADKCON](https://amigadev.grimore.org/Hardware_Manual_guide/node0012.html), [DSKBYTR](https://amigadev.grimore.org/Hardware_Manual_guide/node0030.html), [DSKDAT](https://amigadev.grimore.org/Hardware_Manual_guide/node0031.html), [DSKLEN](https://amigadev.grimore.org/Hardware_Manual_guide/node0032.html), [DSKPTH](https://amigadev.grimore.org/Hardware_Manual_guide/node0033.html), [DSKSYNC](https://amigadev.grimore.org/Hardware_Manual_guide/node0034.html). Appendix B: [register summary in address order](https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html).
- Amiga Hardware Reference Manual, appendix E: [pin assignment of the disk plug](https://amigadev.grimore.org/Hardware_Manual_guide/node0110.html), [identification mode](https://amigadev.grimore.org/Hardware_Manual_guide/node0111.html), [limits](https://amigadev.grimore.org/Hardware_Manual_guide/node0112.html), [plug of the inside drive](https://amigadev.grimore.org/Hardware_Manual_guide/node0114.html).
- Amiga Hardware Reference Manual, appendix F: [port signal assignments of the two CIA chips](https://amigadev.grimore.org/Hardware_Manual_guide/node014a.html).
- Amiga Hardware Reference Manual, appendix H: [summary table](https://amigadev.grimore.org/Hardware_Manual_guide/node01a9.html), [signals when driving a disk](https://amigadev.grimore.org/Hardware_Manual_guide/node01aa.html), [device I.D.](https://amigadev.grimore.org/Hardware_Manual_guide/node01ab.html).
- Include files of release 44.1: [resources/disk.h](http://amigadev.elowar.com/read/ADCD_2.1/Includes_and_Autodocs_3._guide/node0600.html) and [devices/trackdisk.h](http://amigadev.elowar.com/read/ADCD_2.1/Includes_and_Autodocs_3._guide/node0604.html).
- [The .ADF format FAQ by Laurent Clevy](https://github.com/adflib/ADFlib/blob/master/doc/FAQ/adf_info.txt), version 1.14, sections 2 and 3.
