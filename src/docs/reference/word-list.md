# Word list

The terms used on this site, explained plainly. The explanations are short. Where a term has its own page, the link goes there, and that page holds the facts with their sources.

## Machine and memory

| Term | Meaning |
|---|---|
| Address | The number of a byte in memory. Written in hex with a `$` in front, such as `$DFF000`. |
| Hex | Numbers in base 16, digits 0 to 9 and A to F. `$10` is 16. |
| Byte, word, long word | 8 bits, 16 bits, 32 bits. |
| Half-byte (nibble) | 4 bits. Autoconfig stores each byte as two half-bytes. |
| Bit n | Bits are counted from 0 at the low end. Bit 0 has the value 1, bit 7 the value 128 (`$80`). |
| Big-endian | The high byte of a number is stored first. The 68000 and all Amiga formats work this way. |
| Register | A place in a chip that software reads or writes at a fixed address, to steer the chip or see its state. |
| Memory map | Which addresses reach which memory or chip. See [Memory map](../components/memory-map.md). |
| Chip memory | Memory the custom chips can reach, for pictures, sound and disk data. The processor shares it with them. |
| Fast memory | Memory only the processor can reach. Never slowed by the custom chips. |
| Slow memory | Memory at `$C00000` (the [A501](../expansion/cards/a501.md)). Only the processor uses it, but it is timed like chip memory. |
| ROM | Memory that cannot be written. Holds Kickstart. |
| Overlay (OVL) | After reset the ROM is also seen at address 0. A bit in an 8520 chip switches that off. See [Reset and overlay](../components/reset-and-overlay.md). |
| Mirror, repeat | The same memory or register answering at more than one address, because not all address lines are looked at. |
| Active low | A signal that means "yes" when its voltage is low. Written with a `/` in front, such as `/INT2`. |

## Chips

| Term | Meaning |
|---|---|
| Custom chips | The chips Commodore designed for the Amiga: Agnus, Denise, Paula and their later forms. See [Chips](../chips/index.md). |
| Chipset | A matching set of custom chips: OCS (first), ECS (improved), AGA (last). See [Chipsets](../chipsets/index.md). |
| Agnus | Custom chip for memory timing, the beam counters, the copper and the blitter. |
| Denise | Custom chip that makes the picture. |
| Paula | Custom chip for sound, floppy data, the serial port and interrupts. |
| CIA, 8520 | Two chips with timers and input/output pins: keyboard, parallel port, floppy control lines, and more. |
| Gary | Chip on the Amiga 500 and 2000 that decodes addresses and handles bus timing. |
| Gayle | Chip on the Amiga 600 and 1200 that decodes addresses and runs the hard disk port and the card slot. See [PCMCIA card slot](../expansion/pcmcia.md). |
| Buster | Chip that runs the Zorro bus on the Amiga 2000, 3000 and 4000. |
| DMA | "Direct memory access": a chip or card reads or writes memory by itself, without the processor doing the copy. |
| Copper | Part of Agnus that changes registers at chosen places on the screen. |
| Blitter | Part of Agnus that copies and combines blocks of picture memory. |
| Processor, 68000 | The Motorola 68000 family: 68000, 68010, 68020, 68030, 68040, 68060. |
| MMU | Memory management unit: the part of a processor that lets an operating system give each program its own view of memory. [Amiga Unix](../software/amiga-unix.md) needs it. |
| FPU | Floating point unit: a chip (68881, 68882) or processor part for arithmetic with fractions. |
| E clock | A slow clock from the 68000, one tenth of the processor clock, used by the 8520 chips and some cards. See [Zorro II](../expansion/zorro-ii.md). |

## Interrupts and bus

| Term | Meaning |
|---|---|
| Interrupt | A signal that makes the processor stop what it does and run a handler. The Amiga has levels 1 to 7; a higher level wins. See [Interrupts](../components/interrupts.md). |
| `/INT2`, `/INT6` | The two interrupt lines an expansion card can pull: level 2 and level 6. |
| `INTREQ`, `INTENA` | Paula's registers that show which interrupts are asked for, and which are allowed. |
| Bus | The set of address, data and control lines that cards and chips share. |
| Bus cycle | One read or write on the bus. |
| Bus master | The device that starts bus cycles. Normally the processor. A card can ask to be bus master to do DMA. |
| Bus error | The signal that tells the processor a bus cycle failed. |
| Slot | A plug on the main board for a card. |
| Strobe | A register or address where the access itself is the signal; the value written or read does not matter. |

## Expansion

| Term | Meaning |
|---|---|
| Zorro II | The 16-bit expansion bus of the Amiga 2000, with 100-pin slots and 24-bit addresses. See [Zorro II](../expansion/zorro-ii.md). |
| Zorro III | The 32-bit expansion bus of the Amiga 3000 and 4000, on the same plug. See [Zorro III](../expansion/zorro-iii.md). |
| Autoconfig | The way a card tells the system what it is and gets its address, with no jumpers. See [Autoconfig](../expansion/autoconfig.md). |
| Maker number, product number | Two numbers in a card's Autoconfig bytes that say who made it and what it is. Commodore's maker number is 514 (`$0202`). |
| Shut up | Telling a card to stop answering until the next reset, when there is no room for it. |
| `/CFGIN`, `/CFGOUT` | The lines that pass the turn to be configured from one slot to the next. |
| Processor slot (86-pin) | The slot for a processor card on the Amiga 2000, and the side connector of the Amiga 500 and 1000. See [Processor slot](../expansion/cpu-slot.md). |
| Trapdoor slot | The slot under the Amiga 500 for memory. See [Trapdoor slot](../expansion/trapdoor-slot.md). |
| Video slot | The slot of the Amiga 2000 that carries the picture signals. See [Video slot](../expansion/video-slot.md). |
| PCMCIA, card slot | The slot for credit-card-size cards on the Amiga 600 and 1200. See [PCMCIA card slot](../expansion/pcmcia.md). |
| Attribute memory | The small memory on a PCMCIA card that describes the card. |
| Tuple | One entry of that description: a type byte, a length byte and data. |
| Common memory | The main memory area of a PCMCIA card. |
| SCSI | A bus for hard disks, tape drives and CD drives. Each device has an ID number from 0 to 7. |
| ST-506 | The older PC hard disk connection, used by the [A2090](../expansion/cards/a2090.md). |
| Ethernet address | The 6-byte number that names a network card. Also called MAC address. |
| Boot ROM | A ROM on a card with a driver, so that the machine can start from that card's device. |

## Software

| Term | Meaning |
|---|---|
| Kickstart | The part of the operating system in ROM. See [Kickstart versions](../software/kickstart-versions.md). |
| Workbench | The part of the operating system on disk; also the name of its desktop. |
| AmigaDOS | The disk and file part of the operating system. |
| Boot, start-up | Getting from reset to a running system. See [Boot sequence](../software/boot-sequence.md). |
| Autoboot | Starting from a hard disk on a card, with no floppy. From Kickstart 1.3. |
| Boot block | The first two blocks of a disk, which can hold start-up code. See [Boot block](../file-formats/boot-block.md). |
| Library | A set of routines that programs share, such as the expansion library. |
| Device, driver | Software that talks to a piece of hardware for the rest of the system. |
| Checksum | A number made from all bytes of a block, used to tell a good copy from a damaged one. |
| AROS | A free operating system that works like AmigaOS. See [AROS ROM](../software/aros-rom.md). |
| Amiga Unix (Amix) | Commodore's Unix for the Amiga. See [Amiga Unix](../software/amiga-unix.md). |
| WinUAE, FS-UAE | Two programs that act as an Amiga on another computer. This site uses their source code as a reference for details no manual gives; see [Sourcing](../about/sourcing.md). |

## Picture and disk

| Term | Meaning |
|---|---|
| PAL, NTSC | The two television standards: 50 pictures a second (Europe) and 60 (North America, Japan). |
| Vertical blank | The pause between two pictures. The system does regular work then. |
| Interlace | Showing the odd and the even lines in turn, to get twice as many lines. |
| Sync | Signals that tell a monitor where a line and a picture start. |
| Palette | The table that turns a colour number into red, green and blue. |
| Floppy, DF0 | The 3.5 inch disk drive; DF0 is the built-in one. See [Floppy drive](../components/floppy-drive.md). |
| ADF | A file that holds the contents of an Amiga floppy. See [ADF](../file-formats/adf.md). |

## On this site

| Term | Meaning |
|---|---|
| HRM | Amiga Hardware Reference Manual. See [Manuals](manuals.md). |
| RKM | Amiga ROM Kernel Reference Manual. |
| "Not in the Commodore documents" | A box that holds a detail taken from the WinUAE and FS-UAE source code, with a link to the lines. |
| "Not known" | A detail nobody has found a source for yet, with a note on what would settle it. |
