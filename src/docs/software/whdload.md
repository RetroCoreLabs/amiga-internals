# WHDLoad: technical deep dive

WHDLoad is a program for AmigaOS that runs games and demos from a hard disk when they were written to start from floppy disk and to take over the whole machine. This page says what it needs from the machine, what files an "install" is made of, how it takes the machine away from the operating system and gives it back, and what that asks of an emulator.

It is the third of three pages. [WHDLoad: introduction](whdload-1-introduction.md) says what WHDLoad is for and how it is used; [WHDLoad: how it works](whdload-2-how-it-works.md) explains it in pictures. This page has the exact numbers.

Nearly everything here comes from the WHDLoad site, [whdload.de](https://whdload.de/), written by the author of WHDLoad. Each part names the page of that site it rests on; the full list is under [Sources](#sources). Where this page says **Measured**, the fact was read out of a file downloaded from that site on 26 or 28 December 2026.

How an emulated Amiga can be set up to start an install is on the page [WHDLoad in an emulator](whdload-in-an-emulator.md).

## What it is for

Many Amiga games and demos start from their own boot block, switch the operating system off, and read the floppy with their own code. Such a program cannot be copied to a hard disk and started there.

WHDLoad solves this with a small helper program for each title, called a **Slave**. The Slave knows that one title: it loads the title's main program, changes it so that every floppy read goes to WHDLoad, and gives it a way to quit. WHDLoad itself does the common work: it loads the files from the hard disk, takes the machine over, runs the title, and puts the operating system back afterwards. (whdload.de, "What WHDLoad is for"; "Programming WHDLoad", section "Schematic execution flow".)

Words used on the WHDLoad site and on this page:

| Word | Meaning | Source |
|---|---|---|
| Slave | The file with the code for one title | Autodoc, "Overview" |
| Install | The Slave together with its installer script, icons and read-me | "Download Installs" |
| BaseMem | The memory the title runs in. Always chip memory, always starting at address 0 | Autodoc, "Overview" |
| ExpMem | An extra block of memory a Slave may ask for. Fast memory if there is some, else chip memory | Autodoc, "Overview" |
| resload | The table of WHDLoad functions that a Slave calls | Autodoc, "Overview" |

## What it needs from the machine

To run installed programs (whdload.de, "Requirements"):

| Item | Need |
|---|---|
| Processor | 68000 or better. A 68010 or better is advised, because some installs can only offer "quit by a key" when the vector base register exists |
| Kickstart | 2.0 (version 37) or later |
| Memory | At least 1.0 MiB; more for many titles |
| Optional | Kickstart 3.1 (memory pools make file handling faster); the XPK libraries for XPK-packed data files; `lowlevel.library` for installs that pick a language by themselves; `reqtools.library` for requesters |

Memory in more detail:

- BaseMem is from `$2000` to `$200000` bytes (8 KiB to 2 MiB), in steps of `$1000`, and it is always the chip memory from address 0 up. (Autodoc, `ws_BaseMemSize`; "Features".)
- ExpMem has no upper limit set by WHDLoad. (whdload.de, "Features".)
- WHDLoad needs more than the title does. Whatever the operating system holds in the part of chip memory that becomes BaseMem has to be saved somewhere else while the title runs, and with the Preload option the data files are held in memory too. The site's hint for the CD32 (2 MiB chip memory only) explains this. (whdload.de, "WHDLoadCD32", section "Hints".)

A hard disk as such is not named as a need. WHDLoad reads files through AmigaDOS, so any volume AmigaDOS can read should do (worked out, not stated by the site). The site notes that WHDLoad reads in pieces larger than 1 MiB, which shows up wrong MaxTransfer and Mask settings of a partition as read errors. (whdload.de, "Bugs".)

There is a second build, WHDLoadCD32, for a plain CD32: 68020 only, no memory management unit, no fast memory, nothing is ever written. (whdload.de, "WHDLoadCD32".)

## The files of an install

After installing, a title is one drawer:

| File | What it is | Source |
|---|---|---|
| `<Name>.slave` | The Slave | Autodoc, "WHDLoad.Slave" |
| `<Name>.info` | Project icon. Its default tool is `WHDLoad`; its tooltypes are the options | "Programming WHDLoad"; "Usage and Options" |
| `Disk.1`, `Disk.2` ... | Disk images, when the Slave reads the title as disks | Autodoc, `resload_DiskLoad`; "DIC" |
| a sub drawer, often `data` | The title's own files, when the Slave reads files. The Slave names the drawer in `ws_CurrentDir` | Autodoc, `ws_CurrentDir` |
| `ReadMe` | Says which version of the title is supported, the memory needed, the quit key, and which Kickstart image is wanted | "Requirements"; seen in the Blastar install |

### Disk images

A disk image made by the tool DIC is a plain copy of the sectors of the floppy, in order, named `Disk.` and the disk number. For a normal double density disk that is the same content as an [ADF file](../file-formats/adf.md). The image may be shorter than the disk (DIC can stop early), and a track that could not be read is filled with the text "TDIC" over and over. Disks in a format of the title's own are read with RawDIC, and what RawDIC writes depends on the install. (whdload.de, "DIC"; "RawDIC"; Autodoc, `resload_DiskLoad`: the size of an image is free.)

Data files may be packed with XPK; WHDLoad unpacks them when loading. Files WHDLoad writes are never packed. (whdload.de, "Requirements".)

### The icon

The icon is a normal Workbench project icon. "Programming WHDLoad" gives the rule: default tool `WHDLoad` and a tooltype `SLAVE=` with the name of the Slave. Most options can be tooltypes; the exceptions are named under [The options that matter](#the-options-that-matter).

**Measured**, icon `Blastar.romicon` from the Blastar install: default tool `WHDLoad`; tooltypes `*** Colors = ROMIcon ***`, `SLAVE=Blastar.slave`, `PRELOAD`. The first one is a remark for the user and not an option.

When started from Workbench, WHDLoad writes back into the icon: it adds or updates the `PreloadSize` tooltype and the options changed in its start window, unless `NoWriteInfo` is set. (whdload.de, "Usage and Options".)

## The Slave file

### File form

A Slave is a normal AmigaDOS program file ("hunk" format) with two limits: it has exactly one hunk, and it has no relocation entries (all its code works at any address). Debug and symbol hunks may be there and are ignored. (Autodoc, "WHDLoad.Slave", FORMAT.)

**Measured**, `Blastar.slave` (4,816 bytes): the file starts with the long words `$000003F3`, 0, 1, 0, 0, `$000004AB` (the hunk header: one hunk, `$4AB` long words), then `$000003E9`, `$000004AB` (a code hunk of that size). The Slave structure starts right after, at file offset `$20`. A reader should walk the hunk header and not trust the fixed offset `$20`, but with one hunk and no resident library names it always comes out as `$20`.

### Header structure

![The 54 bytes of the Slave structure in rows of 16, coloured by use: identity, memory sizes, places of code and data, keys, Kickstart image, and texts for the start window.](../assets/whdload/slave-header.svg)

The structure `WHDLoadSlave` is at the very start of the hunk. All numbers are big-endian. "Relative pointer" (RPTR) means a 16-bit number that is the distance in bytes from the start of this structure to the thing named; 0 means "not used". Offsets from the include file `whdload.i` of the developer package (fields in order, sizes added up); meanings from the Autodoc, "WHDLoad.Slave", STRUCTURE.

| Offset | Size | Name | Meaning |
|---|---|---|---|
| 0 | 4 | `ws_Security` | The code `moveq #-1,d0` / `rts`, bytes `70 FF 4E 75`. It makes the file harmless when someone runs it as a program |
| 4 | 8 | `ws_ID` | The text `WHDLOADS` |
| 12 | 2 | `ws_Version` | The lowest WHDLoad version the Slave needs. It also says how long this structure is, see the next table |
| 14 | 2 | `ws_Flags` | Flag bits, see below |
| 16 | 4 | `ws_BaseMemSize` | Size of BaseMem in bytes. A multiple of `$1000`, from `$2000` to `$200000` |
| 20 | 4 | `ws_ExecInstall` | No longer used, must be 0 |
| 24 | 2 | `ws_GameLoader` | Relative pointer to the Slave's code. WHDLoad jumps here |
| 26 | 2 | `ws_CurrentDir` | Relative pointer to the name of the sub drawer with the data files (text ending with a zero byte, no `:` in it). 0 for none |
| 28 | 2 | `ws_DontCache` | Relative pointer to an AmigaDOS name pattern. Files that match are not kept in memory. 0 for none |
| 30 | 1 | `ws_keydebug` | Raw key code for "quit and write a memory dump". Since WHDLoad 17.0 the value is ignored and overwritten |
| 31 | 1 | `ws_keyexit` | Raw key code to quit. WHDLoad overwrites it with the `QuitKey` option when that is given. Advised value `$59` (F10) |
| 32 | 4 | `ws_ExpMem` | Size of ExpMem wanted, a multiple of `$1000`. A Kickstart image goes into ExpMem, so its size must be part of this number. WHDLoad writes the address of the memory back into this field before it starts the Slave. A negative size means "nice to have": if the memory cannot be had, the field is set to 0 |
| 36 | 2 | `ws_name` | Relative pointer to the title's name |
| 38 | 2 | `ws_copy` | Relative pointer to the copyright text: year, then owner |
| 40 | 2 | `ws_info` | Relative pointer to more text (who made the install, version). May hold line feeds (`$0A`); the byte `$FF` is a line feed with half a line of extra space |
| 42 | 2 | `ws_kickname` | Relative pointer to the name of the Kickstart image the Slave wants, such as `34005.a500`. WHDLoad finds the file `DEVS:Kickstarts/kick34005.a500` from it. See [Kickstart images](#kickstart-images) |
| 44 | 4 | `ws_kicksize` | Size of that Kickstart image in bytes |
| 48 | 2 | `ws_kickcrc` | CRC16 of that Kickstart image. `$FFFF` means `ws_kickname` points to a list, see below |
| 50 | 2 | `ws_config` | Relative pointer to a text that describes the buttons of the start window, see below |
| 52 | 2 | `ws_MemConfig` | Relative pointer to a list of other memory sizes the title can run with: pairs of long words (BaseMem size, ExpMem size), ended by one long word 0. The user picks one with the option `MemConfig` |
| 54 | | | End of the structure |

How long the structure is depends on `ws_Version`. A reader must not read fields the Slave does not have:

| `ws_Version` | Last field present | Structure length |
|---|---|---|
| 1 to 3 | `ws_DontCache` | 30 |
| 4 to 7 | `ws_keyexit` | 32 |
| 8 to 9 | `ws_ExpMem` | 36 |
| 10 to 15 | `ws_info` | 42 |
| 16 | `ws_kickcrc` | 50 |
| 17 to 19 | `ws_config` | 52 |
| 20 and up | `ws_MemConfig` | 54 |

The name in `ws_kickname` is stored without the leading word `kick`: the Slave source `kick13.s` in the developer package stores `34005.a500`, the Autodoc example for `resload_LoadKick` has the same name and calls it the "base name", and the WHDInfo example on the site shows `40063.a600`, `40068.a1200`, `40068.a4000`. So WHDLoad must put `DEVS:Kickstarts/kick` in front to get the file name (worked out from these three; no page says it). (The Autodoc words this loosely: it says `DEVS:Kickstarts/` is put in front and gives `kick34005.A500` as the name. The source file is the one to follow.)

Several Kickstart images in one Slave (since WHDLoad 16.1): `ws_kickcrc` is `$FFFF`, and `ws_kickname` points to a table of pairs: a 16-bit CRC16, then a 16-bit relative pointer to a name. A CRC16 of 0 ends the table. WHDLoad takes the first image it finds with the right CRC16 and writes that CRC16 into `ws_kickcrc`.

### Flags (`ws_Flags`)

Bit numbers from `whdload.i`; meanings from the Autodoc. Several flags only work when WHDLoad has moved the vector table (68010 or better, option `NoVBRMove` not set); they are marked "VBR". An exception is passed on only when the title has put an address in that vector.

| Bit | Value | Name | Meaning |
|---|---|---|---|
| 0 | `$0001` | Disk | The Slave uses disk images. No longer looked at |
| 1 | `$0002` | NoError | Any error in a WHDLoad function ends the title with a message, so the Slave need not test results |
| 2 | `$0004` | EmulTrap | VBR. `TRAP #0` to `#15` are passed on to the title's own vectors at `$80` to `$BC` |
| 3 | `$0008` | NoDivZero | VBR. A division by zero is skipped over and the title goes on |
| 4 | `$0010` | Req68020 | The title needs a 68020 or better. WHDLoad checks at start and refuses otherwise |
| 5 | `$0020` | ReqAGA | The title needs the AGA chip set. WHDLoad checks at start and refuses otherwise |
| 6 | `$0040` | NoKbd | WHDLoad must not answer the keyboard itself. For titles that read the keyboard outside the level 2 interrupt |
| 7 | `$0080` | EmulLineA | VBR. Line-A opcodes are passed on to the title's vector at `$28` |
| 8 | `$0100` | EmulTrapV | VBR. `TRAPV` is passed on to the vector at `$1C` |
| 9 | `$0200` | EmulChk | VBR. `CHK` and `CHK2` are passed on to the vector at `$18` |
| 10 | `$0400` | EmulPriv | VBR. A privilege violation is passed on to the vector at `$20` |
| 11 | `$0800` | EmulLineF | VBR. Line-F opcodes are passed on to the vector at `$2C` |
| 12 | `$1000` | ClearMem | BaseMem and ExpMem are cleared to 0 and not filled with the test patterns |
| 13 | `$2000` | Examine | The Slave lists files and drawers; WHDLoad then reads the whole file list at start |
| 14 | `$4000` | EmulDivZero | VBR. A division by zero is passed on to the vector at `$14`. Wins over bit 3 |
| 15 | `$8000` | EmulIllegal | VBR. An illegal opcode is passed on to the vector at `$10` |

### The start window text (`ws_config`)

A text of items split by `;`. Each item is `BW` (the ButtonWait switch) or `C1` to `C5` (the options Custom1 to Custom5) followed by `:type:label` and for some types `:more`. `BW` can stand alone. Types: `B` a yes/no box; `X` a yes/no box for one bit, with the bit number after the label; `L` a list of values split by commas; `M` a list stored in a range of bits, with `:low-high` after the list. (Autodoc, `ws_config`.)

### Worked example

**Measured**, the first bytes of the hunk of `Blastar.slave` (file offset `$20`):

```text
70FF 4E75 5748 444C 4F41 4453 0011 1046 0008 0000 0000 0000 05C2 0165 0000
0058 0008 0000 0106 010E 011F 0000 0000 0000 0000 0034
```

| Field | Bytes | Read as |
|---|---|---|
| `ws_Security` | `70FF 4E75` | moveq #-1,d0 / rts |
| `ws_ID` | `5748444C 4F414453` | "WHDLOADS" |
| `ws_Version` | `0011` | 17: the structure is 52 bytes long |
| `ws_Flags` | `1046` | ClearMem, NoKbd, EmulTrap, NoError |
| `ws_BaseMemSize` | `00080000` | 512 KiB of chip memory |
| `ws_ExecInstall` | `00000000` | |
| `ws_GameLoader` | `05C2` | Code at structure offset `$5C2` |
| `ws_CurrentDir` | `0165` | Text at `$165`: "data" |
| `ws_DontCache` | `0000` | None |
| `ws_keydebug`, `ws_keyexit` | `00`, `58` | Quit key `$58` = F9 |
| `ws_ExpMem` | `00080000` | 512 KiB more |
| `ws_name` | `0106` | "Blastar" |
| `ws_copy` | `010E` | "1993 Core Design" |
| `ws_info` | `011F` | "Installed by ..." |
| `ws_kickname`, `ws_kicksize`, `ws_kickcrc` | `0000`, `00000000`, `0000` | No Kickstart image wanted |
| `ws_config` | `0034` | Text at `$34`: "C1:B:Skip Intro;C2:X:Unlimited Lives:0;..." |

This fits the install's read-me: "requires 512k chip memory and 512k other memory ... can be quit by pressing F9".

### The function table

When WHDLoad calls `ws_GameLoader`, register A0 points to the table of its functions. Each entry is 4 bytes and is called with `JSR offset(An)`. Order from `whdload.i`, structure `ResidentLoader`; the number in brackets is the lowest `ws_Version` that may use the entry. The Autodoc describes each function.

| Offset | Name | Offset | Name | Offset | Name |
|---|---|---|---|---|---|
| 0 | Install (private) | 48 | CRC16 (3) | 96 | SetCPU (10) |
| 4 | Abort | 52 | Control (5) | 100 | Patch (10) |
| 8 | LoadFile | 56 | SaveFileOffset (5) | 104 | LoadKick (11) |
| 12 | SaveFile | 60 | ProtectRead (6) | 108 | Delta (11) |
| 16 | SetCACR | 64 | ProtectReadWrite (6) | 112 | GetFileSizeDec (11) |
| 20 | ListFiles | 68 | ProtectWrite (6) | 116 | PatchSeg (15) |
| 24 | Decrunch | 72 | ProtectRemove (6) | 120 | Examine (15) |
| 28 | LoadFileDecrunch | 76 | LoadFileOffset (6) | 124 | ExNext (15) |
| 32 | FlushCache | 80 | Relocate (8) | 128 | GetCustom (15) |
| 36 | GetFileSize | 84 | Delay (8) | 132 | VSNPrintF (18) |
| 40 | DiskLoad | 88 | DeleteFile (8) | 136 | Log (18) |
| 44 | DiskLoadDev (2) | 92 | ProtectSMC (10) | 140 | ReadJoyPort (19) |
| | | | | 144 | Audio (21) |

The functions a Slave meets first, with their registers (Autodoc; `whdload.i`):

| Function | In | Out |
|---|---|---|
| LoadFile | A0 name, A1 address | D0 size of the file, D1 AmigaDOS error |
| SaveFile | D0 size, A0 name, A1 address | D0 success, D1 AmigaDOS error |
| DiskLoad | D0 offset in bytes, D1 size in bytes, D2 disk number, A0 address | D0 success, D1 AmigaDOS error |
| Patch | A0 patch list, A1 address of the program to change | Comes back only on success |
| CRC16 | D0 size, A0 address | D0 the checksum. Used to tell the editions of a title apart |
| Abort | On the stack: the reason code, then up to two more numbers | Never comes back. Called with `JMP`, not `JSR` |

DiskLoad reads from the file `Disk.<number>`. An example from the Autodoc: offset 880 × 512, size 2 × 512, disk 1, address `$80000` loads blocks 880 and 881. A read beyond the end of the image gives an error. DiskLoad, LoadFile and Patch empty the processor caches before they return.

![A floppy becomes the file Disk.1. Block 880 begins at byte 450,560, and DiskLoad copies two blocks from there to address $80000.](../assets/whdload/disk-image.svg)

`resload_Audio` (since version 21) plays the music tracks of a CD title from packed sound files (`track01.<ending>` to `track99.<ending>`) on an added sound card that decodes them. Command in D0: 1 play, 2 stop, 3 status, 4 volume, 5 set a routine to call at the end. The files are found with the option `Audio`. Without that option, without such a card, or when the vector table cannot be moved (so on a 68000), the calls do nothing and return 0.

Rules for all functions (Autodoc, "Overview"):

- File names are relative to the data drawer: no `:`, and no `/` at the start, at the end or twice in a row.
- D0, D1, A0 and A1 are destroyed, all other registers are kept. (The functions that keep more say so.)
- Interrupts stay on while a function works.

The CRC16 uses the polynomial `$8005` with the bits reversed (`$A001`) and starts from 0. **Measured** on three Kickstart images: it gives the values in the [table below](#kickstart-images).

A Slave ends the title by calling Abort with a reason code. The codes, from `whdload.i`: −1 normal end, 1 read error, 2 write error, 5 debug (write a dump and quit), 6 list error, 7 disk image read error, 8 device read error, 9 wrong version of the title, 10 error in the operating system stand-in, 11 needs a 68020, 12 needs AGA, 13 needs NTSC, 14 needs PAL, 15 WHDLoad must be registered, 27 delete error, 43 fail with the Slave's own text. Started from the Shell, WHDLoad returns 0 for a good run, 5 when Preload was stopped with Esc, 10 when the Slave could not be started, 20 when memory ran out, and 100 plus the reason code when the Slave ended the title. (whdload.de, "Usage and Options", section "Usage".)

## Patch lists

A Slave changes its title with `resload_Patch`. A0 points to a patch list and A1 to the program in memory. The offsets in the list count from A1. `resload_PatchSeg` does the same for a program that AmigaDOS loaded in several pieces; there A1 holds the segment list as a BCPL pointer (the address divided by 4). (Autodoc, `resload_Patch`, `resload_PatchSeg`.)

![The six bytes jsr $1A400 at $10560 are overwritten with jsr _load by the list entry PL_PS $560,_load. The code at _load in the Slave then calls resload_DiskLoad.](../assets/whdload/patching.svg)

### How an entry is stored

From the macros at the end of `whdload.i`. Every entry starts with a 16-bit command word:

| Bits of the command word | Meaning |
|---|---|
| 15 | Set: the offset follows as 16 bits. Clear: it follows as 32 bits |
| 14 | Set for the commands that have no offset at all: the conditions, ELSE and ENDIF |
| 0 to 13 | The command number |

Then come the offset and the data of the command. Where the data names a place in the Slave, it is a 16-bit distance from the start of the patch list. The word 0 ends the list.

**Example.** `PL_PS $560,_load` is stored as `8003 0560 dddd`: command 3 with bit 15 set, the offset `$560`, and the distance from the start of the list to `_load`.

### The commands

The number is the place in the list of commands in `whdload.i`; "since" is the WHDLoad version named there. The first group has existed since version 10.

| Number | Macro | What it writes at the offset | Since |
|---|---|---|---|
| 0 | `PL_END` | Nothing, ends the list | 10 |
| 1 | `PL_R` | `RTS` (`$4E75`): the routine returns at once | 10 |
| 2 | `PL_P` | `JMP` (`$4EF9`) to a place in the Slave | 10 |
| 3 | `PL_PS` | `JSR` (`$4EB9`) to a place in the Slave | 10 |
| 4 | `PL_S` | `BRA` (`$6000`): skip a number of bytes | 10 |
| 5 | `PL_I` | `ILLEGAL` (`$4AFC`): stops if it is ever reached | 10 |
| 6, 7, 8 | `PL_B`, `PL_W`, `PL_L` | A byte, word or long word | 10 |
| 9 | `PL_A` | The address of another place in the same program | 11 |
| 10 | `PL_PA` | The address of a place in the Slave | 14 |
| 11 | `PL_NOP`, `PL_NOPS` | `NOP` (`$4E71`) over a number of bytes, or a number of `NOP`s | 14 |
| 12 to 15 | `PL_C`, `PL_CB`, `PL_CW`, `PL_CL` | Zeros: a number of bytes, one byte, one word, one long word | 15 |
| 16 | `PL_PSS` | `JSR` to the Slave, then `NOP`s | 16 |
| 17 | `PL_NEXT` | Nothing. Goes on with another list | 16 |
| 18, 19, 20 | `PL_AB`, `PL_AW`, `PL_AL` | Adds to a byte, word or long word | 16 |
| 21 | `PL_DATA`, `PL_STR`, `PL_STR0` | A run of bytes or a text | 16 |
| 22, 23, 24 | `PL_ORB`, `PL_ORW`, `PL_ORL` | Sets bits | 16.5 |
| 25 | `PL_GA` | Nothing. Stores the address of the place in the Slave | 16.6 |
| 26 | `PL_BKPT` | A stop that enters the monitor program | 16.9 |
| 27 | `PL_BELL` | A stop that shows changing colours for a time | 16.9 |
| 28 to 38 | `PL_IFBW`, `PL_IFC1` to `5`, `PL_IFC1X` to `5X` | The next entries only if `ButtonWait` or `Custom1` to `5` is set, or one bit of `Custom1` to `5` | 17.2 |
| 39, 40 | `PL_ELSE`, `PL_ENDIF` | The other case, and the end of the condition | 17.2 |
| 41, 42, 43 | `PL_VB`, `PL_VW`, `PL_VL` | A value read out of the Slave | 20 |
| 44, 45, 46 | `PL_ANDB`, `PL_ANDW`, `PL_ANDL` | Clears bits | 20 |
| 47 to 56 | `PL_IFC1EQ` to `5EQ`, `PL_IFC1RG` to `5RG` | Only if `Custom1` to `5` has one value, or lies in a range | 20 |
| 57 to 62 | `PL_IFVB`, `PL_IFVW`, `PL_IFVL`, `PL_IFVBEQ`, `PL_IFVWEQ`, `PL_IFVLEQ` | Only if a value in the Slave is not 0, or has one value | 20 |

The `EQ` and `RG` conditions look at the low word of the option only, and `RG` compares it as a signed number. Conditions can stand inside each other up to 31 deep. An unknown command makes WHDLoad show a message.

## How a Slave is made

"Programming WHDLoad" describes the simplest case, a title on one normal floppy with its own loader:

1. Make the disk image with DIC and an icon with the tooltype `SLAVE=`.
2. Read the boot block to find where on the disk the main program is and where in memory it goes.
3. Write a Slave that loads that part with DiskLoad and starts it.
4. Find the disk loader in the main program. A quick way is to look for the long word `$AAAAAAAA`, which loaders use when they decode the raw data of a floppy track.
5. Work out which registers carry the track, the length and the address. Patch the loader so that it calls the Slave, and turn those numbers into an offset, a size and an address for DiskLoad.

What usually comes on top (same page):

| Matter | What is done |
|---|---|
| Several disks | The Slave keeps the disk number and changes it when the title looks for the next disk |
| A disk format of its own | RawDIC with a small module made for the title |
| High scores and saves | SaveFile into a file of their own. Writing into the disk image is advised against |
| A few calls to AmigaOS | Replaced by `NOP`, or answered by the Slave |
| Many calls to AmigaOS | A [Kickstart image](#kickstart-images) |
| Addresses with something in the top 8 bits | Patched. They work only on a processor with 24 address lines |
| `RTE` used as a jump with a self-made 6-byte frame | Patched. From the 68010 on the smallest frame has 8 bytes |

### A real Slave, step by step

`wildwestworld.asm` in the developer package is the source of the Slave for "Wild West World" (1990). It is marked as public domain; its author signs as Wepl. What it does:

1. It asks for 1 MB BaseMem, quit key F10, data drawer `data`, and a Kickstart 1.3 in ExpMem with the drawer as DH0: (by including `kick13.s`).
2. When that Kickstart has started, the code at `_bootdos` runs as if it were a program in the startup-sequence. It points the name `df0:` at the drawer.
3. It reads the first 300 bytes of the file `wildwestworld`, the second of the two programs, and takes their CRC16. `$4299`, `$6687`, `$7303` and `$DD8E` are the four editions it knows, 1.0, 1.3, 2.0 and 2.1. Any other value ends the run with the reason "wrong version". For edition 2.0 it also sets the German keyboard.
4. It loads the first program, `www_start`, with LoadSeg, changes it with PatchSeg and calls it. Then it does the same with the second one, and ends with Abort.

One of its patches shows a cure for a waiting loop that is too short on a fast processor. The loop is replaced by a call into the Slave and a number:

```text
PL_PS  $bfc,_dbffix      ; jsr to the Slave, 6 bytes
PL_W   $bfc+6,$32c       ; the number of turns, in the 2 bytes after it
```

`_dbffix` reads the number behind the call, divides it by 34, and waits for that many changes of the picture line plus one, by watching the beam position at `$DFF006`. Here that is 24 changes. Then it moves the return address on by 2, over the number. The wait now takes nearly the same time on every processor.

## Kickstart images

![A Kickstart image and its relocation file are read, checked and placed in ExpMem with corrected addresses. The Slave patches the copy and starts it. It finds the drawer of the title as a disk and starts the title.](../assets/whdload/kickstart.svg)

Some Slaves do not replace the operating system calls of their title one by one. They load a real Kickstart image into ExpMem and start it there, so the title finds a whole AmigaOS inside the memory WHDLoad has fenced off. The site calls this "kickemu". Such an install needs two files for each Kickstart version: the image itself, and a relocation file with the same name plus `.RTB`, which lets WHDLoad move the ROM code to another address. (whdload.de, "Requirements", section "Kickstart Emulation"; "FAQ".)

Rules from the same page:

- Both files must be in `DEVS:Kickstarts/` with exactly the names below. Since WHDLoad 17.0 they may be in `WHDCOMMON:` instead.
- The image must be an unchanged copy of the ROM. WHDLoad checks it (size and CRC16 from the Slave) and stops with a message if it is missing, of the wrong version, or changed.
- The relocation files are in the archive `util/boot/skick346.lha` on Aminet. The archive may be passed on freely, but only whole and unchanged (`SKick.doc` in the archive).
- The image has to be taken from a real machine by its owner, or come from a bought Amiga Forever set. Since WHDLoad 16.5 the Amiga Forever files work when renamed to the names below; the older coded ones also need the file `rom.key` in the same drawer.

| Kickstart | Image file | Relocation file | Taken from |
|---|---|---|---|
| 1.2 (33.180) | `DEVS:Kickstarts/kick33180.A500` | `DEVS:Kickstarts/kick33180.A500.RTB` | A500 |
| 1.3 (34.005) | `DEVS:Kickstarts/kick34005.A500` | `DEVS:Kickstarts/kick34005.A500.RTB` | A500 |
| 3.1 (40.063) | `DEVS:Kickstarts/kick40063.A600` | `DEVS:Kickstarts/kick40063.A600.RTB` | A500, A600 or A2000 with a 3.1 ROM |
| 3.1 (40.068) | `DEVS:Kickstarts/kick40068.A1200` | `DEVS:Kickstarts/kick40068.A1200.RTB` | A1200 |
| 3.1 (40.068) | `DEVS:Kickstarts/kick40068.A4000` | `DEVS:Kickstarts/kick40068.A4000.RTB` | A4000 |

Sizes and checksums of the plain images, from the file `kick.txt` on the site (the CRC16 is the value a Slave carries in `ws_kickcrc`):

| File | Size in bytes | CRC16 |
|---|---|---|
| `kick33180.A500` | 262,144 | `$E9C6` |
| `kick34005.A500` | 262,144 | `$F9E3` |
| `kick40063.A600` | 524,288 | `$970C` |
| `kick40068.A1200` | 524,288 | `$9FF5` |
| `kick40068.A4000` | 524,288 | `$75D3` |

The same file lists more images: `kick10.A1000` (`$FD2D`), `kick11.A1000` (`$6490`), `kick33166.A1000` (`$97CF`), `kick37201.CDTV` (`$9612`), all 262,144 bytes; and `kick37175.A500` (`$BA69`), `kick39106.A1200` (`$EB1E`), `kick39106.A4000` (`$59F4`), `kick40060.CD32` (`$399B`), `kick40060.CD32.Extended` (`$B0DC`), all 524,288 bytes. The "Requirements" page names relocation files only for the five in the table above.

The Kickstart inside ExpMem is the title's own copy. It is a different thing from the Kickstart the machine itself started with, which only has to be 2.0 or later.

### How the copy is started

From `kick13.s` and `kick.readme` in the developer package:

1. Since WHDLoad 16 the image is named in the Slave structure, and WHDLoad loads it before it calls the Slave. Older Slaves call `resload_LoadKick`. That is now advised against, because it needs a switch to AmigaOS.
2. The Slave sets the caches and patches the Kickstart with `resload_Patch`. ExpMem starts with the Kickstart; the fast memory for the title comes after it.
3. It jumps to the start of the image plus 2, the entry the ROM has always had.

What the patches of `kick13.s` change, by group:

| Part of Kickstart | Change |
|---|---|
| Start-up | Writes only the vectors it needs (privilege violation, interrupt levels 1 to 6, the traps) and leaves the rest of the table alone. Does not search for a ROM at `$F00000`, and does not search for cards at `$E80000` |
| Memory | Finds just the BaseMem and ExpMem it was given |
| Processor | Finds the real processor. A floating point unit is hidden unless the Slave asks for it (`NEEDFPU`). The caches are emptied after a program is loaded or a library is changed |
| Keyboard | Looks for the quit key itself, so it also works on a 68000 |
| Graphics | Corrects places that did not wait for the Blitter; finds PAL or NTSC as set in WHDLoad |
| Reset | Starts this copy again, and not the Amiga |
| Floppy driver (trackdisk.device) | Reads and writes go to the disk images through WHDLoad. Writes only if the Slave allows them for that drive (`WPDRIVES`) |
| Start of AmigaDOS | Adds the drive DH0:, when the Slave asks for it |

The drive DH0: has the volume name `WHDLoad` and shows the title's data drawer. A Slave turns it on with the symbol `HDINIT`, and must then have the flag Examine. The flag EmulPriv is always needed, because exec's function `Supervisor` works through a privilege violation. Other symbols put disks in the drives at the start (`DISKSONBOOT`), set the number of drives (`NUMDRIVES`), or keep pieces of open files in memory so that there are fewer switches to AmigaOS (`IOCACHE`).

A Slave can step in at these labels:

| Label | When |
|---|---|
| `_bootearly` | Before anything is read from a disk |
| `_bootblock` | When the boot block of the disk in DF0: has been read |
| `_bootdos` | As a program in the startup-sequence. Only with DH0:, not when starting from a disk image |
| `_cb_dosLoadSeg` | After each program AmigaDOS has loaded. The usual place to patch programs |
| `_cb_dosRead` | After each read from a file on DH0: |
| `_cb_keyboard` | At each key |

There are such files for 1.2 (`kick12.s`), 1.3 (`kick13.s`) and 3.1 (`kick31.s`). The 3.1 images for the A1200 and A4000 hold 68020 code in `utility.library`; the one for the A600 runs on a 68000.

### The relocation file (`.RTB`)

![The first bytes of kick34005.A500.RTB: a checksum, then the distances from one address in the ROM to the next. Below, one address before and after correction.](../assets/whdload/relocation.svg)

The files come from the program SKick, which starts another Kickstart from memory. Its document (`SKick.doc`, section 8.1) says that a file has two parts: the relocation offsets, packed in a way of the author's own, and then a "BCPL relocation table". It does not give the layout of the bytes.

**Measured** on 28 December 2026: the files for 33.180 (A500), 34.005 (A500) and 40.068 (A1200) from `skick346.lha` were read together with the ROM images they belong to. All numbers are big-endian.

| Part | Content |
|---|---|
| First 4 bytes | The checksum that also stands in the ROM itself, 24 bytes before its end |
| List of distances | Each entry is the distance in bytes from the last place to the next. The first counts from the start of the ROM |
| ... a byte that is not 0 | The distance itself, 1 to 255 |
| ... a byte 0 | Go on to the next even place in the file. The 16-bit word there is the distance |
| ... that word is 0 | End of the list |
| 4 bytes | `$FFFFFFFF` |
| Second list | Places in the ROM as 32-bit offsets, ended by two long words 0 |

What the ROM holds at the places of the first list:

| File | Checksum | Places | An address inside the ROM | The end of the ROM, `$01000000` | The end plus 12, `$0100000C` | Places in the second list |
|---|---|---|---|---|---|---|
| `kick33180.A500.RTB` | `$56F2E2A6` | 3,419 | 3,416 | 2 | 1 | 19 |
| `kick34005.A500.RTB` | `$15267DB3` | 3,604 | 3,601 | 2 | 1 | 19 |
| `kick40068.A1200.RTB` | `$87BA7A3E` | 4,223 | 4,222 | 1 | 0 | 0 |

- **First list.** To move the ROM, the difference between the new and the old start is added at each place. For Kickstart 1.2 and 1.3 the old start is `$FC0000`. The end of the ROM moves with it, so those places belong in the list too. The value `$0100000C` (at `$2F87C` in 1.2 and `$2F536` in 1.3) is part of two instructions that subtract the size of the ROM, read from `$FFFFEC`. The result is the start plus 12, where the version number of the Kickstart stands.
- **Second list.** At each of the 19 places the ROM holds an address divided by 4. Example: Kickstart 1.3 has `$003FD2A2` at offset `$33E18`, and 4 × `$003FD2A2` = `$FF4A88`, inside the ROM. This is how the language BCPL writes addresses, and dos.library is written in it. So a quarter of the difference has to be added here (worked out, not stated in the document). `SKick.doc` says this list is needed for 1.3 only, but the file for 1.2 has one too.

## How WHDLoad takes the machine and gives it back

The order of events, from "Programming WHDLoad", section "Schematic execution flow":

![Five lanes for the user, AmigaOS, WHDLoad, the Slave and the title, with fourteen numbered steps from the click on the icon to the return of Workbench. AmigaOS is off from step 4 to step 13, apart from short moments to read the disk.](../assets/whdload/one-run.svg)

### The state of the machine when the Slave starts

From the Autodoc, "WHDLoad.Slave", section "CONVENTIONS for ws_GameLoader".

Processor:

| Register | Value |
|---|---|
| SR | `$2000`: supervisor mode, all interrupt levels let through |
| SSP | The end of BaseMem (`ws_BaseMemSize`) |
| USP | SSP − `$400` |
| A0 | Address of the function table |
| D0 to D7, A1 to A6 | Fill values (D0 = `$D0D0D0D0` and so on) |
| VBR, CACR, the memory management registers and all other special registers | Belong to WHDLoad. The Slave and the title must not change them |
| Floating point unit | Not set up |

Memory:

| Address | Content |
|---|---|
| `$0` | 0 |
| `$4` | `$F0000001`. An odd number on purpose: a title that tries to use it as the address of exec.library gets an address error or an access fault |
| `$8` to `$3FF` | If WHDLoad moved the vector table: `$CCCCCCCC`. If not: each vector points to an exception handler inside WHDLoad |
| `$400` to the end of BaseMem | `$CCCCCCCC`, so that changed memory is easy to see. 0 with the ClearMem flag |
| `$1000` | `$FFFFFFFE`, the Copper instruction that ends a Copper list |
| ExpMem | `$DDDDDDDD`. 0 with the ClearMem flag |

Custom chips: DMACON = 0 (all DMA off), INTENA = 0 (all interrupts off), COP1LC = COP2LC = `$1000`. A machine with AGA is switched to OCS behaviour.

The two CIA chips:

| Register | CIA A | CIA B |
|---|---|---|
| Port A, output bits | `%111111?0` (the `?` is the sound filter bit, set by the option NoFilter) | `%11111000` |
| Port A direction | `%00000011` | `%11000000` |
| Port B, output bits | `%00000000` | `%11111111` |
| Port B direction | `%00000000` | `%11111111` |
| Timer A | `$21FF` | `$FFFF` |
| Timer B | `$21FF` | `$FFFF` |
| Event counter | `$000000` | `$000000` |
| Serial data register | `$00` | `$00` |
| Interrupt flags | `%00000000` | `%00000000` |
| Interrupt mask | `%00001000` (keyboard) | `%00000000` |
| Control registers A and B | `%00000000` | `%00000000` |

The interrupt masks were not set before WHDLoad 19.0; the masks AmigaOS had set stayed in force.

### Interrupt vectors and the vector base register

By default WHDLoad moves the processor's vector table away from address 0 by loading the vector base register (VBR) with another address. The title can then write what it likes to `$8` to `$3FF` without touching the vectors that are really in use: every exception first reaches WHDLoad. (whdload.de, "Usage and Options", `NoVBRMove`.)

![An interrupt goes to WHDLoad's own table first, which looks for the quit key and then goes on to the address the title wrote in the table at 0.](../assets/whdload/vectors.svg)

What follows from that:

- The title still sees a vector table at 0. WHDLoad's handlers pass the autovector interrupts on to the title's vectors there, and with the "Emul" flags of the Slave also traps and other exceptions. ("Programming WHDLoad", "General guidelines"; Autodoc, flags.)
- At every autovector interrupt WHDLoad looks at the keyboard. That is how the quit key works without help from the title. (`NoVBRMove`; Autodoc, flag NoKbd.)
- It needs a 68010 or better. On a 68000 there is no VBR, the table is always at 0, and the quit key only works when the Slave itself looks for it. The exception is the ACA500 board, which can move the interrupt vectors itself. (`NoVBRMove`; `QuitKey`.)
- `MOVE SR,<ea>` is a privileged instruction from the 68010 on. WHDLoad carries it out for titles that use it in user mode. On a 68060 it also carries out the integer instructions that processor lacks. (whdload.de, "Features".)
- An autovector interrupt or NMI (vectors 25 to 31, `$64` to `$7C`) that nobody expected ends the title with a message, unless the option `NoAutoVec` is set.

Some titles do not work with a moved vector table. For them the option `NoVBRMove` leaves the VBR alone, and the quit key then depends on the Slave again.

### The quit key and the other keys

Keys are given as raw key codes, the numbers AmigaOS uses for the keys. The keyboard sends them turned by one bit and inverted; the [keyboard page](../components/keyboard.md) has the details. (whdload.de, "The keyboard RAWKEY codes".)

| Option | Default | What the key does |
|---|---|---|
| `QuitKey` | `$59` (F10), or what the Slave has in `ws_keyexit` | Ends the title and goes back to AmigaOS |
| `DebugKey` | `$78` (the reset keys) | Ends the title and writes dump files. Only in expert mode |
| `RestartKey` | `$78` | Starts the title again |
| `FreezeKey` | `$78` | Enters a monitor program, if one is loaded |

Since WHDLoad 16.8 `QuitKey` can also name a button: `$100` to `$10A` for the port the mouse is usually in (left, right, middle button, then CD32 pad buttons) and `$110` to `$11A` for the other port. That needs the moved vector table, a 68010 or better, and a title that leaves the vertical blank interrupt on.

### The memory management unit

WHDLoad uses the memory management unit (MMU) of the 68030, 68040 and 68060. The 68851 of a 68020 is not supported. It does not map addresses to other addresses; it uses the MMU to fence memory in and to set, page by page (4,096 bytes), what may be cached. (whdload.de, "WHDLoad and the MMU".)

![The open address ranges with their default cache setting; everything else is closed.](../assets/whdload/fences.svg)

With the MMU in use, the processor can touch only these ranges: `$0` to the end of BaseMem; ExpMem; `$DFF000` to `$DFF200` (the custom chip registers); `$BFD000` to `$BFF000` (the CIA registers); the memory of the Slave and of WHDLoad; and a monitor program if one is in memory. A read or a write anywhere else is an access fault, and WHDLoad ends the title with a message. The MMU page does not name ExpMem; the page on [monitor programs](https://whdload.de/docs/en/freezer.html) does.

The MMU sees only the processor. The Blitter and the disk DMA can still write anywhere in chip memory. The option `FullChip` saves all of it for that reason. The option `NoMMU` is called "critical and dangerous" by the site: from version 41.1 the 68060.library puts the first 4 KB in fast memory with the MMU, and then the processor and the chips see two different memories at `$0` to `$1000`.

| Processor | What WHDLoad does by default | Options |
|---|---|---|
| 68030 | Switches the MMU off | `MMU` makes WHDLoad use it; `NoMMU` makes WHDLoad leave it as it is |
| 68040, 68060 | Uses the MMU | `NoMMU` makes WHDLoad leave it as it is |

WHDLoad cannot find out by itself whether a processor is a full one or an "EC" one with no working MMU; the user has to set the option. With the MMU in use, interrupts are off for a short time during each load, which can be seen or heard. (Same page; "FAQ".)

### The caches

The Slave, and the user through options, decide which processor caches are on. By default, with the MMU in use, WHDLoad's own memory, the Slave and ExpMem are cached and BaseMem is not: the title runs without caches. Without the MMU the caches can only be on or off for all memory at once, so the same default switches both caches off. (whdload.de, "CPU Cache Handling".)

In detail, for the 68040 and 68060: WHDLoad, the Slave and ExpMem are set to CopyBack (written data stays in the cache until its place is needed), BaseMem to not cached. The Slave changes this with `resload_SetCPU`; the user with the options below. Chip memory and the chip registers are never held in the data cache of a 68030 or better, because the Amiga itself forbids it with a signal on the bus. On a 68040 a refused write is started again without the cache, which makes it about 5 times slower; reads are not affected. On a 68060 both are started again, reads about 3 times and writes about 5 times slower. The option `ChipNoCache` avoids that. (Same page. It says "as far as I know" about all Amigas doing this.)

### What WHDLoad keeps in memory

- **Reads.** With `Preload` the files and disk images are read at the start, as far as memory goes. Files read later are kept too, and when memory runs short the ones not used for longest go first. (whdload.de, "Features".) `PreloadSmart` notes in the file `.load-sequence` which files a title really used, in what order, and reads just those the next time.
- **Files that must not be kept** are named by the Slave in `ws_DontCache`.
- **Writes** are held in memory as far as possible and written when the title ends, unless `NoWriteCache` is set. A reset before that loses them. For new and growing files this needs Preload and enough memory to have read all files. (Also the history, version 18.7.) With several data drawers, writes go to the first one. `SavePath` gives each title a drawer of its own under one place.
- **Archives.** `Data=` may name a file in place of a drawer. WHDLoad then loads the add-on `WHDLoad.VFS` from its own drawer. An example add-on in the package, WHDLoadArchiveFS, reads `.lha` and `.zip` archives. It cannot write, so `SavePath` should be set as well.

(whdload.de, "Usage and Options".)

![If the data is in memory it is copied and AmigaOS stays off. If not, AmigaOS is brought partly back, reads the file, and is switched off again.](../assets/whdload/loading.svg)

### Going back to the operating system

When the title needs data that is not in memory, WHDLoad switches AmigaOS partly back on, reads from the disk, and switches it off again. The site warns that this switch is not perfect: most custom chip registers and some CIA registers cannot be read, so they cannot be saved. AmigaOS is known to change at least COP2LC, BLTAFWM and BLTALWM in between. (whdload.de, "Bugs", section "Developer related".) A Slave can name a routine that runs after each switch and puts such registers right (`WHDLTAG_CBSWITCH_SET` with `resload_Control`). With Preload and enough memory for everything, loads need no switch.

At the end WHDLoad puts back the hardware registers, the display and the memory it took, and frees everything. With the option `FullChip` it saves and restores all chip memory, not just BaseMem. ("Programming WHDLoad"; "Usage and Options".)

## The options that matter

Options are given as tooltypes in the icon, as words on the command line, or one to a line in the file `S:WHDLoad.prefs` for all titles; `;` starts a remark there. Not every option may stand in every place. Only in the file: `CoreDumpPath`, `Expert`, `NoMemReverse`, `Proxy`, `ReadDelay` and `ShowRegs`. Never in the file: among others `Slave`, `Data`, `SaveDir`, `Custom` to `Custom5`, `MemConfig`, `NoCache`, `DCache`, `NoVBRMove`, `NoFileCache`, `NoResInt`, `TimeOut`, `Audio` and the Snoop options. A tooltype or command word wins over the file. Numbers on the command line are decimal; in a tooltype a leading `$` means hexadecimal. Command line example from the site: `WHDLoad SuperGame.Slave Preload NTSC QuitKey=69 Custom1=1`. (whdload.de, "Usage and Options".)

| Option | Kind | What it does |
|---|---|---|
| `Slave=` | text | Name of the Slave. `*` takes the first file matching `#?.slave` in the current drawer |
| `Preload` | switch | Read as many data files and disk images into memory at the start as fit. "Should be enabled always" |
| `PreloadSize=` | number | Written by WHDLoad itself, for its progress bar |
| `NoFileCache` | switch | Keep nothing in memory; go back to AmigaOS for every load. Turns Preload off |
| `NoWriteCache` | switch | Write saves at once and not at the end |
| `QuitKey=` | number | Raw key code to quit, see above |
| `NTSC` | switch | Run the title on an NTSC display (60 Hz). On a PAL machine the NTSC monitor driver must be in `DEVS:Monitors/` |
| `PAL` | switch | Run the title on a PAL display (50 Hz). On an NTSC machine the PAL monitor driver must be in `DEVS:Monitors/` |
| `DblPAL`, `DblNTSC` | switch | Open a screen of that double-scan mode before the title starts. Most titles set up their own display afterwards |
| `NoCache` | switch | All caches off. Wins over the five options below |
| `Cache` | switch | Instruction cache on, data cache off, for the title |
| `DCache` | switch | Instruction and data cache on |
| `BranchCache`, `StoreBuffer`, `SuperScalar` | switch | 68060 only: branch cache, store buffer, two instructions at once |
| `ChipNoCache` | switch | Mark chip memory as never cached. For boards that do not allow caching of chip memory |
| `MMU`, `NoMMU` | switch | See the MMU section |
| `NoVBRMove` | switch | Do not move the vector table |
| `NoAutoVec` | switch | Do not stop on an interrupt nobody expected |
| `NoResInt` | switch | Interrupts off while a WHDLoad function runs. For testing |
| `NoFilter` | switch | Sound filter off at the start |
| `ExpChip`, `ExpLocal`, `Exp24Bit` | switch | Take ExpMem from chip memory, from memory on the main board, or from memory in the 24-bit address range. Meant to slow a title down on a fast machine |
| `AddChipMem=`, `AddExpMem=` | number | Give the title more memory than the Slave asks for, in KiB. Of use only when the Slave looks at the new size |
| `MemConfig=` | number | Pick one of the other memory sizes the Slave lists |
| `FullChip` | switch | Save and restore all chip memory |
| `Custom=`, `Custom1=` to `Custom5=` | text, numbers | Not used by WHDLoad. The Slave reads them: trainers, level choice and the like. The install's read-me says what they mean |
| `ButtonWait` | switch | Not used by WHDLoad. Tells the Slave to wait for a button where the title shows a picture for a moment |
| `Data=` | text | Drawer, or several split by commas, to read the title's files from. Used in place of `ws_CurrentDir`. May also be an archive file, read through the add-on `WHDLoad.VFS` |
| `SavePath=`, `SaveDir=` | text | Write saves to another place |
| `SplashDelay=`, `ConfigDelay=` | number | How long the start window stays, in 1/50 second. Default 200 and 400. `SplashDelay=0` shows no window; −1 waits for a Start button |
| `ReadDelay=`, `WriteDelay=` | number | Wait after a disk read or write, in 1/50 second. `WriteDelay` is 150 by default: 3 seconds after every write |
| `ExecuteStartup=`, `ExecuteCleanup=` | text | A command WHDLoad runs when it starts and when it ends |
| `TimeOut=` | number | End the title after this many 1/50 seconds. Counted with the clock pulse of CIA A, so at 60 Hz mains the number must be larger. Needs the moved vector table |
| `NoReq` | switch | Print messages in the Shell window and open no requester. Only when started from the Shell |
| `NoNetwork` | switch | Do not ask the site for newer versions |
| `CoreDump`, `Expert`, `Snoop`, `SnoopOCS`, `SnoopECS`, `SnoopAGA`, `FileLog`, `Chk...` | switch | For people who write Slaves: dumps, logs, and checks of what the title writes to the chips. The Snoop options need the MMU |

## How installs are passed on

**From whdload.de.** The site holds one page and one `.lha` archive for each install: 2,722 games, 884 demos, 104 magazines, 37 cracktros and 4 applications on the day it was read, with weekly archives of all of them. The page for a title names the author, the version of the title it fits and the date. An install from the site holds the Slave, an installer script, icons in several styles and the read-me. A game or demo install does not hold the title's data (the cracktro packages do, and start as they are): the installer script reads the user's own original disks with DIC or RawDIC and writes the disk images or files into the new drawer. The tools DIC, RawDIC and Patcher must be on the machine for that. (whdload.de, "Download Installs"; "Installation"; the page for Blastar.)

**Measured**, the archive `Blastar.lha` (53,844 bytes, 13 December 2026):

```text
BlastarHD.info
BlastarHD/Blastar.slave
BlastarHD/Blastar.islave
BlastarHD/Blastar.colicon   .colexotic   .newicon   .newexot   .romicon
BlastarHD/data/disk2_065b
BlastarHD/Install
BlastarHD/Install.info
BlastarHD/ReadMe
BlastarHD/ReadMe.info
```

The one file under `data/` is a repaired sound file that the read-me says comes with the install. `Blastar.islave` is the part RawDIC uses to read the title's disks.

**WHDLoad itself** comes as `WHDLoad_usr.lha` (the program, the tools, the documents), `WHDLoad_usr_small.lha` (fewer languages) and `WHDLoad_dev.lha` (the same plus include files, sources and example Slaves), the first and the last also as `.lzx`. The program goes into `C:` or into the title's own drawer; the icons call it as plain `WHDLoad` without a path. Version 21.0 was made on 27 December 2026. (whdload.de, front page; "Installation".)

**Ready-made archives from other places.** Archives that already hold the title's data beside the Slave are passed around outside whdload.de. They are not described on that site.

!!! info "Not in the Commodore documents"
    Such an archive is an `.lha` file with the Slave and the data in it. The archive name carries the title, then marks split by `_`: a version such as `v1.3`, and words such as `AGA`, `CD32`, `NTSC`, `MT32`. An archive is taken to be a WHDLoad title when it holds at least one file ending in `.slave` and no `S/Startup-Sequence` at its top level.
    Source: [FS-UAE, od-fs/Python/fsgameutil/whdload.py lines 99 to 133](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsgameutil/whdload.py#L99-L133) and [od-fs/Python/fsuae/whdload/runpreparation.py lines 538 to 551](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/od-fs/Python/fsuae/whdload/runpreparation.py#L538-L551).

## Known limits

From the page "Bugs" on whdload.de:

| Limit | What to do |
|---|---|
| Cards that raise interrupts by themselves (network, USB) freeze titles: the title cannot answer them | Stop the software of the card first |
| Reads larger than 1 MiB can fail when the partition has wrong settings | MaxTransfer `0x07FEC` and Mask `0x07FFFFC` are safe values |
| Some memory cards in the PCMCIA slot of the A1200 give memory that is not there | The option `NoMemReverse` stops WHDLoad from taking memory from the top |
| The option `MMU` freezes some 68030 boards: Apollo A630, Apollo 1230, Elbox 1230, Magnum MK2 | Leave the option off |
| Registers that can only be written are lost in a switch to AmigaOS | Preload, or a routine in the Slave |

## What it asks of an emulator

WHDLoad runs on the emulated Amiga like any other program, so it asks for nothing special. But it uses parts of the processor that floppy titles on a plain A500 never touch. Each point below follows from a fact above.

| What must work | Why | Source |
|---|---|---|
| The vector base register on 68010 and better: every exception and interrupt fetches its vector from VBR + 4 × number | WHDLoad moves the table | "Usage and Options", `NoVBRMove` |
| The exception stack frames of each processor: 6 bytes on the 68000 (more for bus and address errors), at least 8 bytes with a format word from the 68010 on, and `RTE` reading the format | WHDLoad's handlers pass exceptions on to the title; the site lists this as a common reason for a title failing on a faster processor | "Programming WHDLoad", "Different stackframes" |
| The privilege violation exception for `MOVE SR,<ea>` in user mode on 68010 and better | WHDLoad carries the instruction out for the title | "Features" |
| The address error: on the 68000 and 68010 for a word or long word access at an odd address, on all processors for a jump to an odd address. And access faults where an MMU is used | The value `$F0000001` at address 4 is there to trap titles that call AmigaOS | Autodoc, CONVENTIONS |
| 24-bit addressing on 68000, 68010 and 68EC020: the top 8 address bits are ignored | Some titles keep data in those bits and break on a processor with 32 address lines | "Programming WHDLoad", "Limited address space" |
| `MOVEM` to `-(An)` with An in the list: the 68000 and 68010 store the starting value, the 68020 and better store the value already lowered | Listed by the site as a difference between processors. It adds that no title is known to depend on it | "Programming WHDLoad" |
| A real MMU for an emulated 68040 or 68060, or the option `NoMMU`; a real MMU for an emulated 68030 if the option `MMU` is set | WHDLoad uses the MMU on 68040 and 68060 without asking, and cannot tell a processor without one | "WHDLoad and the MMU" |
| The cache control register (CACR) on 68020 and better | WHDLoad writes it to switch the caches as the Slave and the options ask | "CPU Cache Handling" |
| Level 2 interrupts from CIA A with the keyboard, and the keyboard answer pulse | The quit key is read at every autovector interrupt | Autodoc, flag NoKbd |
| No interrupts that nobody asked for | WHDLoad stops on an unexpected autovector interrupt unless `NoAutoVec` is set. A host clock or host file helper that raises interrupts while the title runs is such a case | "Usage and Options", `NoAutoVec`; "Bugs" |
| An AGA chip set that can be switched to OCS behaviour by a program | WHDLoad does that before the Slave starts | Autodoc, CONVENTIONS |
| Enough memory beside the title's own | The saved chip memory and the preloaded files | "WHDLoadCD32", "Hints" |

!!! info "Not in the Commodore documents"
    Two of these points as met by one emulator. Its helper that sets the Amiga clock from the host clock waits before raising its level 2 interrupt, because WHDLoad may have replaced the interrupt handlers of AmigaOS at that moment and could not answer it. Its change log notes a correction to the timing of the 68020 in its exact mode for one Slave (Lionheart), and corrections to its 68030 MMU found with WHDLoad's own test programs.
    Source: [WinUAE, filesys.cpp lines 1984 to 1991](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/filesys.cpp#L1984-L1991); [od-win32/winuaechangelog.txt line 2146](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L2146-L2146) and [line 3252](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L3252-L3252).

Which chip set and processor a single title needs is told by its Slave: the flags Req68020 and ReqAGA, `ws_BaseMemSize` and `ws_ExpMem`, and the Kickstart image name. The install's read-me says the same in words, and names the title's display (the options `PAL` and `NTSC`). A table of all titles with their needs is not on whdload.de as one list; each title's page and read-me carries its own.

## Not found

- A document that describes the `.RTB` relocation files byte by byte. The layout above was worked out from three of them, and how WHDLoad itself reads them was not seen.
- The layout of the files RawDIC writes; it differs from install to install.
- The layout of the `.info` icon file is not given here; it belongs on a page about Workbench icons, which is not written.

## Sources

Pages of whdload.de that were opened and used, with what each backs:

- [Front page](https://whdload.de/): what WHDLoad is, the packages and their names, the current version.
- [What WHDLoad is for](https://whdload.de/docs/en/whatfor.html) and [Features](https://whdload.de/docs/en/feat.html): the purpose, memory limits, `MOVE SR` and 68060 handling.
- [Requirements](https://whdload.de/docs/en/need.html): processor, Kickstart, memory, the Kickstart image and relocation file names, Amiga Forever, XPK.
- [Installation](https://whdload.de/docs/en/install.html): where WHDLoad and its tools go.
- [Usage and Options](https://whdload.de/docs/en/opt.html): every option, the prefs file, the return codes.
- [Programming WHDLoad](https://whdload.de/docs/en/howto.html): the order of events, the icon rule, the differences between processors.
- [Autodoc](https://whdload.de/docs/autodoc.html): the Slave structure and its flags, the machine state at start, the functions.
- [WHDLoad and the MMU](https://whdload.de/docs/en/mmu.html) and [CPU Cache Handling](https://whdload.de/docs/en/cache.html).
- [The keyboard RAWKEY codes](https://whdload.de/docs/en/rawkey.html): key and button codes.
- [WHDLoadCD32](https://whdload.de/docs/en/cd32.html), [Bugs](https://whdload.de/docs/en/bugs.html), [FAQ](https://whdload.de/docs/en/faq.html), [DIC](https://whdload.de/docs/en/dic.html), [RawDIC](https://whdload.de/docs/en/rawdic.html), [WHDInfo](https://whdload.de/docs/en/whdinfo.html), [Copyright](https://whdload.de/docs/en/copy.html).
- [Download Installs](https://whdload.de/download.html) and the page for one install, [Blastar](https://whdload.de/games/Blastar.html), with its archive `Blastar.lha`: how installs are passed on, the measured Slave and icon.
- [kick.txt](https://whdload.de/whdload/kick.txt): sizes and CRC16 of the Kickstart images.
- The developer package [WHDLoad_dev.lha](https://whdload.de/whdload/WHDLoad_dev.lha), files `Include/whdload.i` (structure offsets, flag bits, function order, reason codes), `Src/sources/whdload/kick.readme` and `kick13.s` (how a Slave uses a Kickstart image, the stored image name), `Src/sources/whdload/wildwestworld.asm` (the Slave described above) and `S/WHDLoad.prefs` (example prefs file).

Other sources:

- [skick346.lha](https://aminet.net/package/util/boot/skick346) on Aminet: the relocation files that were measured, and `SKick.doc`.
- FS-UAE and WinUAE source, linked in the two boxes above.
