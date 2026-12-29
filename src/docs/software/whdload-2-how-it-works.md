# WHDLoad: how it works

This page explains what goes on inside [WHDLoad](whdload-1-introduction.md), step by step. It uses technical words, and says what each one means the first time. The exact numbers are on the third page, the [technical deep dive](whdload.md).

## One run from beginning to end

![Five lanes, for the user, AmigaOS, WHDLoad, the Slave and the game. The user clicks the icon, AmigaOS starts WHDLoad, WHDLoad checks the machine, loads the Slave and the data and switches AmigaOS off. The Slave loads and changes the game and starts it. Loads go from the game to the Slave to WHDLoad and back the same way, again and again. The quit key makes WHDLoad put everything back.](../assets/whdload/one-run.svg)

Steps 6 to 10 repeat for every load. Step 12 is drawn for a 68010 or better. On a 68000 the Slave has to look for the quit key itself, and then calls WHDLoad to end the game. A game can also end by itself, through its Slave.

Three programs share the work, and each has its own part:

| Who | Knows | Does |
|---|---|---|
| WHDLoad | The machine and AmigaOS | Takes the machine, reads and writes files, gives the machine back |
| The Slave | One game | Loads the main program of the game, changes it, and answers when the game wants data |
| The game | Only itself | Plays, as it did from floppy |

Source: whdload.de, [Programming WHDLoad](https://whdload.de/docs/en/howto.html), section "Schematic execution flow".

## The memory

A floppy game expects to own the memory from address 0 up. That is just where AmigaOS keeps things of its own. So WHDLoad saves what AmigaOS has there, and hands the space to the game.

![Before: AmigaOS and its programs use fast and chip memory. While the game runs: chip memory from address 0 up is BaseMem and belongs to the game. What was there is kept safe elsewhere, beside WHDLoad, the Slave, the extra memory ExpMem and the data read ahead. The picture shows an Amiga with fast memory.](../assets/whdload/memory.svg)

- **BaseMem** is the memory of the game. It is always chip memory (the memory that the sound and graphics chips can reach), and it always begins at address 0. The Slave says how much: from 8 KB to 2 MB.
- **ExpMem** is more memory, if the Slave asks for it. It is fast memory when there is enough, else chip memory.
- The rest holds WHDLoad, the Slave, the saved part of AmigaOS and the data read ahead. Without fast memory all of that lies in the chip memory above BaseMem.

This is why a game that needed 512 KB on an A500 needs more under WHDLoad.

Source: whdload.de, [Autodoc](https://whdload.de/docs/autodoc.html), "Overview", `ws_BaseMemSize` and `ws_ExpMem`; [Usage and Options](https://whdload.de/docs/en/opt.html), `FullChip`.

## A floppy becomes a file

The game thinks in floppy tracks. On the hard disk the floppy is one file, called `Disk.1`. The tool DIC makes it: it reads the floppy from the first sector to the last and writes the same bytes into the file.

![A floppy of 80 cylinders, 2 sides and 11 sectors of 512 bytes becomes the file Disk.1 of 901,120 bytes. Block 880 begins at byte 450,560. The function resload_DiskLoad copies two blocks from there to address $80000.](../assets/whdload/disk-image.svg)

Any place on the floppy is now a number: the block number times 512. To load something, the Slave gives WHDLoad four numbers: where in the file, how many bytes, which disk, and where to put it in memory.

Not all games are kept this way. Other Slaves work with the separate files of the game, in a drawer often called `data`. And a floppy written in a format of the game's own cannot be read by DIC. For those there is a second tool, RawDIC.

Source: whdload.de, [DIC](https://whdload.de/docs/en/dic.html), [RawDIC](https://whdload.de/docs/en/rawdic.html), [Autodoc](https://whdload.de/docs/autodoc.html), `resload_DiskLoad` with this very example.

## How the game is made to ask

The game was not written to ask anybody. It calls its own disk loader. So the Slave changes the game in memory, after loading it and before starting it. Such a change is called a **patch**. The files on the disk stay as they were.

![Before: at address $10560 the game has the six bytes of the instruction jsr $1A400, which calls its own loader. The patch list of the Slave has the line PL_PS $560,_load. After: the six bytes are jsr _load, which calls the Slave. The Slave calls resload_DiskLoad in WHDLoad.](../assets/whdload/patching.svg)

The changes stand in a **patch list** inside the Slave: at this place write a call, at that place skip eight bytes, there write this number. WHDLoad has a function that works through the list.

The same means is used for everything else that must be changed:

- **Copy protection** that looks for a special mark on the original floppy. That floppy is not there any more, so the check is skipped.
- **Programming that only works on an A500**, such as an empty loop used as a short wait. On a faster processor the wait gets too short. A common cure is to count lines of the picture instead: one line takes nearly the same time on every Amiga, whatever the processor.
- **Calls to AmigaOS**, which is not there while the game runs.
- **Writing high scores**, sent to a file.
- **Extras**: unlimited lives, or a second fire button.

Source: whdload.de, [Autodoc](https://whdload.de/docs/autodoc.html), `resload_Patch`; [Programming WHDLoad](https://whdload.de/docs/en/howto.html); for the wait loop the example Slave `wildwestworld.asm` in the [developer package](https://whdload.de/whdload/WHDLoad_dev.lha).

## Two ways to load

AmigaOS is off while the game runs, but only AmigaOS can read the hard disk. WHDLoad has two answers.

![If the data is already in memory, WHDLoad copies it to the game and AmigaOS stays off. If not, WHDLoad brings AmigaOS partly back, lets it read the file and switches it off again. Some chip registers cannot be read and so cannot be put back.](../assets/whdload/loading.svg)

**The fast way.** With Preload on, WHDLoad reads as much as fits into memory before the game starts. Loads of what did fit are then only copies from one place in memory to another. Files that are read later are kept as well, as long as there is room.

**The long way.** If the data is not in memory, WHDLoad brings AmigaOS partly back for a moment. This works, but not perfectly. Many chip registers can be written and not read, so WHDLoad cannot find out what the game had put there, and AmigaOS changes some of them. The Slave can help by putting them right after each switch.

WHDLoad also tries to keep saves in memory, and writes them when the game ends. That avoids the long way, but it means the game must be left with the quit key: after a reset such a save is gone. If there is too little memory, a save goes the long way at once.

Source: whdload.de, [Features](https://whdload.de/docs/en/feat.html); [Usage and Options](https://whdload.de/docs/en/opt.html), `Preload` and `NoWriteCache`; [Bugs](https://whdload.de/docs/en/bugs.html), "Developer related".

## The way back: the quit key

The game owns the keyboard. How does WHDLoad see that somebody wants to stop?

Many times a second a chip taps the processor on the shoulder: the picture is done, a key was pressed, a timer ran out. This is an **interrupt**. The processor leaves its work, looks up an address in a table, and goes there. On the first Amigas that table is always at the bottom of memory, where the game has put its own addresses.

From the 68010 on, the processor has a register that says where the table is: the vector base register, **VBR**. WHDLoad sets it to a table of its own.

![An interrupt makes the processor fetch an address from its table. WHDLoad has moved the table with the VBR, so its own routine runs first. It looks for the quit key. If it was pressed the game ends. If not, the routine goes on to the address the game wrote in its own table at the bottom of memory.](../assets/whdload/vectors.svg)

So WHDLoad comes first at every interrupt, looks at the keyboard, and then lets the routine of the game run. Most games do not notice. For those that do there is the option `NoVBRMove`, and then the quit key works only if the Slave looks for it.

A plain 68000 has no VBR. There, the Slave has to add the look at the keyboard to the game itself. (The ACA500 board is an exception that WHDLoad knows.) That is why whdload.de advises a 68010 or better.

Source: whdload.de, [Usage and Options](https://whdload.de/docs/en/opt.html), `NoVBRMove` and `QuitKey`; [Autodoc](https://whdload.de/docs/autodoc.html), `ws_keyexit`.

## Fences and speed

Some processors have a memory management unit, **MMU**: a part every address passes through, and which can forbid some of them. WHDLoad uses it as a fence. The game may touch its own memory and the chips. If the processor touches anything else, WHDLoad stops the game with a message.

![Open while a game runs: BaseMem, ExpMem, the Slave and WHDLoad, the CIA chips and the custom chips. Everything else is closed. By default the processor cache is off for BaseMem and on for ExpMem, the Slave and WHDLoad.](../assets/whdload/fences.svg)

WHDLoad uses the fence by itself on a 68040 or 68060. A 68030 needs the option `MMU` for it, and a 68000, 68010 or 68020 has no fence. The fence only sees the processor. The Blitter and the disk hardware also write to chip memory, and can still write over AmigaOS there. The option `FullChip` saves all chip memory and puts it back, to be safe from that.

The MMU has a second use. Faster processors keep copies of memory in a small fast store, the **cache**. Old games can fail with it. With the MMU, WHDLoad can switch the cache off for the memory of the game (BaseMem) and leave it on for itself, the Slave and ExpMem. Without it, the cache is on or off for everything, and WHDLoad starts with it off. The Slave, or the user, can switch it on.

Source: whdload.de, [WHDLoad and the MMU](https://whdload.de/docs/en/mmu.html), [CPU Cache Handling](https://whdload.de/docs/en/cache.html); [Usage and Options](https://whdload.de/docs/en/opt.html), `FullChip`; for ExpMem inside the fence [System Monitors / Freezer](https://whdload.de/docs/en/freezer.html).

## Games that need AmigaOS

Not every game throws AmigaOS out. Some use it to open files, draw windows or play sound. While WHDLoad runs a game, the real AmigaOS cannot be called. If a game makes just a few such calls, the Slave answers them itself. If it makes many, the Slave gives it an AmigaOS of its own.

![A Kickstart image and its relocation file are read by WHDLoad. WHDLoad checks the image, puts it into ExpMem and corrects the addresses in it for the new place. The Slave changes many places and starts it. The Kickstart starts as after power-on, finds the drawer of the game as a disk, and starts the game.](../assets/whdload/kickstart.svg)

This is called **kickemu**. A copy of a Kickstart ROM is put into memory and started, as if the Amiga had just been switched on. The Slave names the version the game was written for, often 1.3. It changes the parts of it that would touch the real hardware, such as the floppy driver: a read from drive DF0: becomes a WHDLoad call. It can also show the drawer of the game as a hard disk, DH0:.

Two files are needed for it. The **Kickstart image** is a copy of the ROM. It is under copyright and must come from the owner's own Amiga or from a bought set. The **relocation file**, with the ending `.RTB`, is free. It is needed because the ROM is full of addresses that are only right at the place where the ROM normally is. The file lists them, so that WHDLoad can correct them. The [deep dive](whdload.md#the-relocation-file-rtb) shows one byte by byte.

Source: whdload.de, [Requirements](https://whdload.de/docs/en/need.html), "Kickstart Emulation"; [FAQ](https://whdload.de/docs/en/faq.html); `kick.readme` and `kick13.s` in the [developer package](https://whdload.de/whdload/WHDLoad_dev.lha).

## Next

[WHDLoad: technical deep dive](whdload.md): the Slave file, all functions, patch lists, options, the state of the machine, and what an emulator has to get right.
