# Boot sequence

What happens from reset until the Amiga has started from a disk: what the hardware does by itself, what Kickstart does to the hardware, how expansion cards get set up, and how the disk to start from is chosen.

A model of the machine does not carry these steps out itself. The Kickstart ROM does. The steps are listed so that the writer of a model knows what Kickstart will ask of the hardware, in what order, and what a stuck start-up at a given point means.

```mermaid
flowchart TD
    R["Reset: ROM also at address 0"] --> C["Processor reads stack and start address from the ROM"]
    C --> T["Kickstart tests: processor, ROM checksum, chip memory, custom chips"]
    T --> O["Overlay switched off: chip memory at address 0"]
    O --> X["Expansion cards configured through Autoconfig"]
    X --> D["Boot ROMs of cards copied and set up"]
    D --> M["System modules started"]
    M --> F{"Boot disk in DF0?"}
    F -- yes --> B["Boot block of the floppy is run"]
    F -- no --> H{"A card offered a boot device?"}
    H -- yes --> P["Boot routine of that card is run"]
    H -- no --> W["Picture asking for a Workbench disk"]
    style R fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style C fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style T fill:#E0F7FA,stroke:#00838F,color:#00838F
    style O fill:#E0F7FA,stroke:#00838F,color:#00838F
    style X fill:#E0F2F1,stroke:#00695C,color:#00695C
    style D fill:#E0F2F1,stroke:#00695C,color:#00695C
    style M fill:#E0F7FA,stroke:#00838F,color:#00838F
    style F fill:#FFF3E0,stroke:#E65100,color:#E65100
    style H fill:#FFF3E0,stroke:#E65100,color:#E65100
    style B fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style P fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style W fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
```

## 1. What the hardware does at reset

- A copy of the ROM answers from address `$000000` upward. The memory that is normally there cannot be reached. On some models parts of the memory still answer, on others none; software must act as if there were none.
- The processor fetches its first stack pointer and start address from address 0, so it gets them from the ROM.
- The ROM starts with an ID word, then the word `$4EF9` (a jump instruction), then the two words of the address jumped to. The processor uses those same two words as its start address.
- All expansion cards are "not configured" and answer nowhere but at the Autoconfig address.
- The overlay is switched off later by the OVL bit of one of the 8520 chips.

The 68000 instruction RESET does the same to the hardware (all cards vanish from the memory map, the ROM appears at address 0), but the processor then just goes on with the next instruction.

Source: Amiga Hardware Reference Manual, chapter 7, [Reset and Early Startup Operation](https://amigadev.grimore.org/Hardware_Manual_guide/node0171.html). See also [Reset and overlay](../components/reset-and-overlay.md) and [Kickstart ROM file](../file-formats/kickstart-rom.md).

## 2. What Kickstart does first

The list below is from a text passed around on Amiga bulletin boards, which names the magazine "The Transactor for the Amiga" as its source. It describes Kickstart 1.x. It is not a Commodore document.

1. Clear the chips of old data.
2. Switch off DMA and interrupts.
3. Clear the screen.
4. Check that the processor works.
5. Change the screen colour.
6. Do a checksum test of the ROM.
7. Change the screen colour.
8. Start of system start-up.
9. Look for memory at `$C00000` and put the system's base data there if found.
10. Test all chip memory.
11. Change the screen colour.
12. Check that the software is running correctly.
13. Change the screen colour.
14. Set up chip memory for use.
15. Link the libraries.
16. Look for more memory and link it.
17. Switch DMA and interrupts on again.
18. Start a first task.
19. Look for a 68010, 68020 or 68881.
20. Look for a processor exception; if there was one, reset the system.

(The text prints the address in step 9 as "$C0000". The slow memory of the Amiga 500 is at `$C00000`; see [A501](../expansion/cards/a501.md).)

### Screen colours during start-up

| Colour | Meaning |
|---|---|
| Dark grey | The first hardware test passed. The processor runs and the registers can be read. |
| Light grey | The software is running and seems fine. |
| White | The start-up tests passed. |
| Red | Error in the ROM (checksum). |
| Green | Error in chip memory. |
| Blue | Error in the custom chips. |
| Yellow | The processor hit an exception before the system's error handling was running. |

So in a model of the machine: green points at chip memory, red at the ROM image or where it is mapped, blue at the custom chip registers, yellow at the processor.

### The keyboard's own test

The keyboard has its own processor. At power-on it tests its ROM checksum, 64 bytes of memory and its timer, and then reports to the computer. On a fault it blinks the Caps Lock light: one blink ROM, two blinks memory, three blinks watchdog timer, four blinks a short between two row lines or the special keys. See [Keyboard](../components/keyboard.md).

Source for this section: "Amiga system routine" by Roy Frisque, [text file amigaboot.txt](https://discmaster.textfiles.com/view/18219/World_Of_A1200.iso/datafiles/text/misc/amigaboot.txt).

The text above gives no colour values and no register writes. The next part does, for three versions.

### Measured: Kickstart 1.3, 2.04 and 3.1.4

Two things were done with each ROM. It was run in an emulator of a PAL Amiga 500 with no disk in the drive, and every processor access to a custom chip register was written down with its time and the place in the ROM. The start of 1.3 (34.5) and of 3.1.4 (46.143, Amiga 500 and 600) was also read as machine code. The addresses in brackets are in those ROMs. Times are emulated time from power-on; how exact they are depends on the emulator, so use them for the order and the rough length of a step.

**The screen colours, as written to COLOR00**

| Kickstart 1.3, 512 KB slow memory | Kickstart 2.04, 1.5 MB slow memory | Kickstart 3.1.4, 1.5 MB slow memory |
|---|---|---|
| `$0444` at 333 ms | `$0444` at 661 ms | `$0111` at 665 ms, and no other grey |
| `$0888` at 1,149 ms | `$0888` at 664 ms | |
| | `$0AAA` at 1,473 ms | |
| | `$0CCC` at 2,292 ms | |
| `$0FFF` at 2,121 ms | `$0FFF` at 2,714 ms | |

So a start of 3.1.4 looks almost black where the older ones step through greys. That is no fault.

**The error colours, read in the machine code**

| Colour | Kickstart 1.3 | Kickstart 3.1.4 |
|---|---|---|
| Red | not seen in the part that was read | `$0F00`: the ROM checksum is wrong ($F801A4) |
| Green | `$00C0`: less than 256 KB of chip memory answered ($FC021A, $FC0238) | `$00F0`: the exception vectors did not read back as written ($F801C0) |
| Yellow | `$0CC0`: a processor exception ($FC05B4) | `$0FE5`: a processor exception ($F80460) |

After writing the colour both versions blink the power light with CIA-A port A bit 1, 11 times, then start again. A model that shows one of these colours and a blinking light has reached this routine.

**Kickstart 1.3, step by step**

| Time | What it does | Place in the ROM |
|---|---|---|
| 0 | Sets the stack pointer to `$040000` and counts down from 131,072. Nothing else happens in this third of a second. | $FC00D2 |
| 333 ms | Looks for the word `$1111` at `$F00000`. If it is there, jumps to `$F00002`: a ROM on a card can take over here. | $FC00E6 |
| 333 ms | CIA-A: `$03` to the direction register `$BFE201`, `$02` to port A `$BFE001`. This clears OVL, and chip memory appears at address 0. | $FC00FE |
| 333 ms | `$7FFF` to INTENA, INTREQ and DMACON, `$0200` to BPLCON0, 0 to BPL1DAT, `$0444` to COLOR00 | $FC0118 |
| 333 ms | Points the 46 exception vectors from address 8 on to the yellow screen routine | $FC0136 |
| 333 ms | Checks whether the system from before the reset is still whole: the pointer at address 4, its check value and a checksum over 25 words. If so, it calls the program that may have been left there to run at reset, and keeps the memory sizes. | $FC014C |
| 333 ms | Looks for slow memory, see below | $FC061A |
| 333 to 1,149 ms | Clears the slow memory it found, then tests chip memory every 4 KB with the value `$F2D4B698`, and clears it. The test stops at `$200000`, or where the value does not read back, or where writing it changes address 0 (memory that repeats) | $FC0602, $FC0592 |
| 1,149 ms | The same register writes again, COLOR00 `$0888` | $FC0246 |
| 1,152 ms | DMACON `$8200`, INTENA `$C000`, SERPER `$0174` | |
| 1,153 to 2,091 ms | Reads two address ranges word by word for `$4AFC`, the mark of a system module: the ROM itself (`$FC0000` to `$FFFFFF`) and then `$F00000` to `$F7FFFF`, where a ROM on a card may be | $FC0984, ranges at $FC04EC |
| 2,092 ms | DSKLEN `$4000` (disk DMA off), DMACON `$8010` | |
| 2,098 ms | Copper list address `$000420`, the eight sprites moved out of the picture (POS `$FE00`, CTL `$FF00`), a first blit, then the vertical blank interrupt on | |
| 2,121 ms | First picture: BPLCON0 `$1302`, DMACON `$81A0`, COLOR00 `$0FFF` | $FCAF42 |
| 2,165 ms | The four sound channels switched off one after the other | $FC3690 |
| 3,315 ms | ADKCON `$0600`, then `$9100`: the first disk read | |

Without slow memory the steps are the same, but `$0888` comes at 741 ms and `$0FFF` at 1,700 ms: about 0.4 seconds is the clearing of 512 KB.

**How slow memory is found, and what a model must do for it.** 1.3 goes through `$C00000` to `$DBFFFF` in steps of 256 KB, 3.1.4 in steps of 128 KB. At the end of each step it first asks whether the custom chip registers answer there instead of memory:

1. It switches interrupt bits off and reads the place where INTENAR would be if the registers repeated here (`$xxF01C`). If that is not 0, it is no copy of the registers.
2. It switches some bits on and reads the same place again. If the bits show, the registers answer here and the search ends. 1.3 writes to the possible copy of INTENA (`$xxF09A`): `$3FFF`, then `$BFFF`, and expects `$3FFF`. 3.1.4 writes to the real one at `$DFF09A`: `$7FFF`, then `$8040`, and expects `$0040`.
3. Otherwise it writes `$F2D4`, then `$B698` to memory at `$xxF09A` and reads each back. It also looks at the same place in the first step, to notice memory that repeats.

On the emulated Amiga 500 with 512 KB of slow memory the third step of 1.3 (`$C80000` to `$CBFFFF`) met the registers, and that ended the search. With 1.5 MB, 3.1.4 found twelve steps of 128 KB and stopped at the thirteenth, `$D80000`, where nothing answered.

**What 3.1.4 does differently at the start**

- It adds up the whole 512 KB of the ROM before it touches any chip. This takes the first 0.66 seconds.
- It writes `$00` and later `$01` to `$DA8000`, a register of the Gayle chip on an Amiga 600. An Amiga 500 must take the write without a bus error.
- It looks at `$A00000` for the bytes `$91`, `$05`, `$23`, and if they are there jumps into a memory card at `$600000` plus an offset it reads from the card.
- It clears CIA-A's port A and `$BFA001` and `$BFA201` before it sets the direction register.
- The search for `$4AFC` takes longer, about 1.5 seconds: the ROM is 512 KB, and `$F00000` to `$F7FFFF` comes after it as in 1.3 (ranges at $F8039A).
- To find out which Denise is fitted it reads DENISEID (`$DFF07C`) 17 times more after the first, with a read of INTENAR between each, and only uses the value if it was the same every time and its low four bits are not 9 ($F9484C). The [first Denise](../chips/denise/index.md) has no such register. So a model of it must not answer with a steady made-up value there (a conclusion from the code; it was not tried).

**Still not known:** which system module makes the first picture in each version, and the start of 2.04 as machine code; only its register writes were logged.

## 3. Expansion cards are set up

The expansion library configures the cards one after the other:

1. It reads the identity of the card that answers at the Autoconfig address (`$E80000`).
2. It picks an address range of the size the card asks for and writes it to the card. The card moves there and passes the turn to the next card.
3. A memory card is added to the system's list of free memory.
4. A record (ConfigDev) of each card is kept: the identity bytes, the address, the size.
5. This goes on until no card answers.

The details are on the [Autoconfig](../expansion/autoconfig.md) page.

Source: Amiga ROM Kernel Reference Manual: Libraries, chapter 32, [The Expansion Sequence](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node0416.html).

## 4. Boot ROMs on cards (Kickstart 1.3 and later)

A card with its own ROM (a hard disk controller, for example) is handled in three stages.

### Stage "DIAG": right after the card is configured

1. If bit 4 of the card's type byte ("ROM vector valid") is set, the 16-bit ROM vector from the identity bytes is added to the card's address. There the card's ROM header (DiagArea) starts.
2. The header:

    | Offset | Size | Name | Meaning |
    |---|---|---|---|
    | 0 | 1 | da_Config | Bits 7 and 6: how the ROM is read: `$00` a half-byte at a time, `$40` a byte at a time, `$80` a word at a time. Bits 5 and 4: when to use it: `$00` never, `$10` at configuration time, `$20` when drivers are bound later. |
    | 1 | 1 | da_Flags | |
    | 2 | 2 | da_Size | Number of bytes to copy |
    | 4 | 2 | da_DiagPoint | Offset of the set-up routine, from the start of the header |
    | 6 | 2 | da_BootPoint | Offset of the boot routine |
    | 8 | 2 | da_Name | Offset of a name |
    | 10 | 2 | reserved | |
    | 12 | 2 | reserved | |

3. If "at configuration time" is set and da_BootPoint is not 0, `da_Size` bytes are copied from the card into memory, starting with the header itself. The copy is made a half-byte or a word at a time as da_Config says. (Under 1.3 the byte-wide way does not work.)
4. The address of the copy is stored in the four reserved bytes at the end of the card's identity record.
5. The routine at da_DiagPoint in the copy is called. Its job is to fix up the addresses inside the copy, now that the place of the copy and of the card are known.

### Stage "ROMTAG INIT": when the system modules are started

For each card that still needs a driver and has a valid ROM header, the system looks in the copy for a resident module header (a "romtag") and starts it. That is the card's device driver. A driver that can boot adds a boot node to the expansion library's mount list. The list is sorted by priority, highest first.

### Stage "BOOT": see the next section

Source: Amiga ROM Kernel Reference Manual: Libraries, chapter 32, [ROM Based and Autoboot Drivers](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node041B.html), [Events At DIAG Time](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node041C.html), [Events At ROMTAG INIT Time](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node041D.html).

Cards on this site with a boot ROM: [A2091 and A590](../expansion/cards/a2091-a590.md) (ROM vector `$2000`), [A2090A](../expansion/cards/a2090.md) (ROM vector `$8000`).

## 5. Choosing what to start from

The module called "strap" does this:

- **A boot disk is in the built-in floppy drive (DF0).** Strap puts a boot node for DF0 on the mount list and starts AmigaDOS, which starts from the highest node on the list. Normally that is DF0, so a floppy wins over a hard disk. That is how games on floppy still start on a machine with a hard disk.
- **No boot disk in DF0, but a card has put a boot node on the list.** Strap takes the highest node, finds the card it belongs to, and calls the boot routine (da_BootPoint) in the copy of that card's ROM. That routine normally finds the DOS library and jumps to its start. It does not come back.
- **Neither.** The system shows the picture that asks for a Workbench disk and waits.

Source: Amiga ROM Kernel Reference Manual: Libraries, chapter 32, [Events At BOOT Time](http://amigadev.elowar.com/read/ADCD_2.1/Libraries_Manual_guide/node041E.html).

## 6. Starting from a floppy

The first two blocks of the floppy (1,024 bytes) are the boot block. If it starts with `DOS` and its checksum is right, the code in it is run. On a normal AmigaDOS disk that code finds the DOS library and starts it, as a card's boot routine does. A game can put its own loader there instead.

Source: the [Boot block](../file-formats/boot-block.md) page and its sources.

The layout and checksum are on that page. How the bytes get off the disk is on the [Floppy drive](../components/floppy-drive.md) page.

## What the hardware must do right for start-up to pass

| Step | Needs |
|---|---|
| Reset | ROM seen at address 0 until OVL is cleared ([Reset and overlay](../components/reset-and-overlay.md)) |
| ROM test | ROM image whole and mapped at the right place ([Kickstart versions](kickstart-versions.md)) |
| Memory test | Chip memory that keeps what is written, of the right size, with no false copies |
| Custom chip test | Registers that read back as on the real chips ([Register list](../reference/register-list.md)) |
| Card set-up | [Autoconfig](../expansion/autoconfig.md) for each card; nothing answering at `$E80000` when there is no card left |
| Floppy start | Disk change and motor lines, DMA disk read, sync word ([Floppy drive](../components/floppy-drive.md)) |
| Keyboard | The keyboard's power-on codes and handshake ([Keyboard](../components/keyboard.md)) |

## Sources

- Amiga Hardware Reference Manual, 3rd edition, chapter 7, "Reset and Early Startup Operation".
- Amiga ROM Kernel Reference Manual: Libraries, 3rd edition, chapter 32 "Expansion Library".
- "Amiga system routine", text file `amigaboot.txt` (not a Commodore document).
- Kickstart 1.3 (34.5), 2.04 and 3.1.4 (46.143, Amiga 500 and 600): run in an emulator with the register accesses logged; the start of 1.3 and 3.1.4 read as machine code.
