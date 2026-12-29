# VIA VT82C686B and VT8231

These are two "south bridges" by VIA Technologies. Each puts the parts of a normal PC on one chip: timer, interrupt controllers, disk ports, USB, sound, serial, parallel and floppy ports, keyboard and clock.

| Chip | Machine | PCI device number there |
|---|---|---|
| VT82C686B | [AmigaOne SE, XE and Micro-A1](../../machines/amigaone/index.md) | 7 |
| VT8231 | [Pegasos I and II](../../machines/pegasos/index.md) | 7 on the I, 12 on the second bus of the II |

Source for the device numbers: [U-Boot 2010.06, articiaS_pci.c lines 124 to 137](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/articiaS_pci.c#L124-L137), [QEMU, pegasos.c lines 242 to 244](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/ppc/pegasos.c#L242-L244).

Data sheets:

- VT8231, revision 2.32, 2004: [bitsavers.org](https://www.bitsavers.org/components/viaTechnologies/VT8231_South_Bridge_rev_2.32_20040510.pdf). Read for this page.
- VT82C686A, revision 1.1, April 1999: [bitsavers.org](https://www.bitsavers.org/components/viaTechnologies/VT82C686A_Super_South_Bridge_V1.1_199904.pdf). The older version of the 686B. Read for this page.
- VT82C686B, revision 1.71, June 2000: seen only as single web pages, not read.

## Parts, seen as PCI functions

| Function | What it is | Device number 686 | Device number 8231 |
|---|---|---|---|
| 0 | PCI to ISA bridge, with the PC parts below | $0686 | $8231 |
| 1 | IDE disk ports, two channels | $0571 | $0571 |
| 2 | USB ports 0 and 1, UHCI type | $3038 | $3038 |
| 3 | USB ports 2 and 3, UHCI type | $3038 | $3038 |
| 4 | Power control and SMBus | $3057 | $8235 |
| 5 | Sound, AC97 | $3058 | $3058 |
| 6 | Modem, MC97 | $3068 | $3068 |

The maker number is $1106 for all. The VT8231 also has a network controller (device $3065) that shows up as a PCI device of its own. Source: the two data sheets. The table of functions in the VT8231 data sheet gives $3058 for the modem; its register pages give $3068.

## PC parts behind function 0

All are at their usual PC addresses in PCI I/O space:

| Ports | Part |
|---|---|
| $000-$00F, $080-$08F, $0C0-$0DF | Two DMA controllers, 8237 type, with page registers |
| $020-$021, $0A0-$0A1 | Two interrupt controllers, 8259 type |
| $040-$043 | Timer, 8254 type |
| $060, $064 | Keyboard and mouse controller |
| $061 | Speaker and timer 2 gate |
| $070-$071 | Clock with battery memory |
| $1F0-$1F7, $170-$177 | IDE, when set to the old PC addresses |
| $378-$37F | Parallel port |
| $3F0-$3F7 | Floppy controller; also the way in to the set-up registers of the super I/O part |
| $3F8-$3FF, $2F8-$2FF | Serial ports 1 and 2. The VT8231 has only one |
| $4D0, $4D1 | Edge or level for each interrupt input |

Source: the data sheets, table "System I/O Map" ($1F0, $170, $4D0 and $4D1 stand elsewhere in them); the AmigaOne's own list is [Linux, amigaone.dts lines 76 to 162](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/boot/dts/amigaone.dts#L76-L162).

## Set-up registers that matter

In the configuration space of function 0:

| Offset 686 | Offset 8231 | What it does |
|---|---|---|
| $54 | $54 | Edge (1) or level (0) for the PCI interrupts A to D (bits 3 to 0); 0 after reset. See the note below |
| $55 bits 7-4 | the same | Interrupt number for PCI interrupt A |
| $56 bits 3-0 | the same | For B |
| $56 bits 7-4 | the same | For C |
| $57 bits 7-4 | the same | For D |
| $85 bit 1 | $50 bit 2 | 1 = the super I/O registers can be reached through ports $3F0 and $3F1 |

The first U-Boot for the AmigaOne has the order in $54 the other way round, bit 0 for A and bit 3 for D (the link below). Which is right is not known; a test on a board would settle it. As long as all four are set alike it makes no difference.

The super I/O part itself must also be turned on: $85 bit 0 on the 686, $50 bit 1 on the 8231. The ports $4D0 and $4D1 are off on the 686 until $47 bit 5 is set.

An interrupt number of 0 means "off". Not allowed are 2, 8 and 13. Source: VT8231 data sheet, offsets 54 to 57; VT82C686A data sheet, offset 85; use on the AmigaOne: [U-Boot 2010.06, via686.c lines 104 to 149](https://github.com/u-boot/u-boot/blob/a59e27997637a2395ae2cc7f809127f24119a167/board/MAI/AmigaOneG3SE/via686.c#L104-L149).

Super I/O registers: write the register number to $3F0, then read or write $3F1. The base address registers hold the port number divided by 4.

| Register 686 | Register 8231 | What it does | Value after reset |
|---|---|---|---|
| $E2 | $F2 | Which ports are on: bits 1-0 = 3 turn the parallel port off, bit 2 = serial 1, bit 3 = serial 2 (686 only), bit 4 = floppy | $00 on the 686A, $03 on the 8231 |
| $E3 | $F7 | Floppy base | $FC, port $3F0 |
| $E6 | $F6 | Parallel base | $DE, port $378 |
| $E7 | $F4 | Serial 1 base | $FE, port $3F8 |
| $E8 | none | Serial 2 base | $BE, port $2F8 |

The base values are those of the overview table. The longer descriptions in the same data sheets say 0, so the sheets disagree with themselves.

Source: data sheets, "Super-I/O Configuration Registers"; the port bits: [QEMU, vt82c686.c lines 331 to 340](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/isa/vt82c686.c#L331-L340).

!!! info "Not in the Commodore documents"
    QEMU starts the 686B with $0F in register $E2, not the $00 of the data sheet, because a board's firmware was seen to use the serial port without turning it on.
    Source: [QEMU, vt82c686.c lines 424 to 454](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/isa/vt82c686.c#L424-L454).

In the configuration space of function 4:

| Offset | What it does |
|---|---|
| $48 | Base of the power control ports; turned on by bit 7 of $41 |
| $90 | Base of the 16 SMBus ports; turned on by bit 0 of $D2 |

Source: VT8231 data sheet, function 4; [QEMU, vt82c686.c lines 55 to 73](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/isa/vt82c686.c#L55-L73). The power control ports hold a timer at offset 8, which some systems use to measure time.

## Interrupts

- Every part of the chip and all four PCI interrupts end at the two 8259 controllers. Their one output goes to the processor, or on the Pegasos II to the [MV64361](../mv64361/index.md).
- IDE uses interrupts 14 and 15 when set to the old PC way.
- USB and sound use the number that is written in their own "interrupt line" register (offset $3C). On most PCI chips that register is only a note. Here it does the routing. The value 15 means "off", not interrupt 15.

!!! info "Not in the Commodore documents"
    Several sources may share one number; the input stays active as long as one of them is.
    Source: [QEMU, vt82c686.c lines 645 to 715](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/isa/vt82c686.c#L645-L715), [QEMU, vt82c686.c lines 758 to 792](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/isa/vt82c686.c#L758-L792).

The [Pegasos II](../../machines/pegasos/index.md) has a trap here. Its firmware of August 2004 sets the disk port to the old PC way, but its registers say otherwise. The port works only the old way: [Linux, pci.c lines 360 to 387](https://github.com/torvalds/linux/blob/ec4bfec84a86f7dc056c3d44d7bf27e394e2c2d7/arch/powerpc/platforms/chrp/pci.c#L360-L387).

## Sound

Function 5 plays sound from memory without the processor. Its ports are at base address 0:

| Offset | What it is |
|---|---|
| $00 | State of the play channel: bit 7 = active, bit 6 = paused, bit 3 = trigger waiting, bit 2 = stopped, bit 1 = end reached, bit 0 = mark reached |
| $01 | Bit 7 = start, bit 6 = stop, bit 3 = pause |
| $02 | Format: bit 7 = start again at the end, bit 5 = 16 bits, bit 4 = stereo, bit 1 and bit 0 = interrupt at the end and at a mark |
| $04 | Address of the block list; reads give the place now playing |
| $0C | How much is left of the block |
| $10-$1F | The same for recording |
| $20-$2F | The same for FM sound |
| $80 | Reads and writes the registers of the sound chip (AC97 codec) |
| $84 | State of all channels in one word |

The block list has 8 bytes for each block: a 32-bit address and a 32-bit word with the length in bits 23 to 0, bit 31 = last block, bit 30 = mark, bit 29 = stop. Source: VT8231 data sheet, function 5.

QEMU emulates only the play channel: [QEMU, via-ac97.c lines 9 to 30](https://github.com/qemu/qemu/blob/a8576ec53c3204c6335270e7b71270da272bf56a/hw/audio/via-ac97.c#L9-L30).

## Known fault

On the AmigaOne XE, using the disk ports with fast DMA together with the network chip can stop the machine. The cause given by the maker is a wrong signal from the VT82C686B on the PCI bus. See [AmigaOne](../../machines/amigaone/index.md#known-faults-of-the-boards).

## Sources

- The two data sheets named at the top. Register overview and the named registers read, not every page.
- U-Boot 2010.06, Linux and QEMU source at the lines linked above. Read.
