# WHDLoad: introduction

WHDLoad lets an Amiga run its old floppy games and demos from the hard disk, and gives Workbench (the desktop of the Amiga) back when the game is over. This page needs no knowledge of programming. It says what WHDLoad does, what is needed, and how a game is started.

Three pages tell the whole story. Read as far as needed:

1. This page: what it is and how it is used.
2. [WHDLoad: how it works](whdload-2-how-it-works.md): what happens inside, in pictures.
3. [WHDLoad: technical deep dive](whdload.md): every field, function, option and file format.

## The problem

Most Amiga games came on floppy disks and started by themselves when the Amiga was switched on with the disk in the drive. Many of them switched the operating system (AmigaOS) off, took the whole computer for themselves, and read the disk with their own program code.

Such a game cannot simply be copied to a hard disk. It does not know what a hard disk is. It only knows how to drive the floppy drive. And it has no way back: AmigaOS is gone, so the Amiga has to be started again after playing.

![Left: a game started from floppy drives the disk drive itself, and AmigaOS is gone. Right: the game asks its Slave, the Slave asks WHDLoad, and WHDLoad takes the data from memory or from the hard disk. One key brings Workbench back.](../assets/whdload/the-idea.svg)

## The answer

WHDLoad puts a helper between the game and the machine. The helper is a small program made for one game. It is called a **Slave**; that is the name WHDLoad uses, so this site uses it too.

- **The Slave** knows one game: where it loads its data, and what must be changed in it.
- **WHDLoad** is the same for all games. It does the common work: it reads the files from the hard disk, switches AmigaOS off, starts the Slave, and brings AmigaOS back at the end.

WHDLoad is not an emulator. The processor and the chips of the Amiga run the game's own program, with some places in it changed in memory by the Slave.

What the player gets:

- The game starts from an icon, with no floppies in the drive.
- One key, the **quit key**, ends the game and brings Workbench back. It is often F10; the read-me of the game says which. On the oldest processor, the 68000, it works only if the Slave looks for the key itself. [Why](whdload-2-how-it-works.md#the-way-back-the-quit-key).
- Many Slaves also put right what made the game fail on newer Amigas.
- High scores and saved games can be kept on the hard disk, when the Slave was written to do so.

Source: whdload.de, [What WHDLoad is for](https://whdload.de/docs/en/whatfor.html), [Features](https://whdload.de/docs/en/feat.html), [Programming WHDLoad](https://whdload.de/docs/en/howto.html) and [Usage and Options](https://whdload.de/docs/en/opt.html) (`QuitKey`).

## What is needed

| What | How much | Remark |
|---|---|---|
| Kickstart (the ROM the Amiga starts from) | 2.0 (version 37) or later | 3.1 is better: WHDLoad handles many files faster with it |
| Processor | Any, from the 68000 up | A 68010 or better is advised, because of the quit key |
| Memory | 1 MB at the least | Many games need more. The read-me of the game says how much |
| A hard disk, or another disk with room | About the size of the game's floppies | One floppy is 880 KB |
| WHDLoad | One download | Free, from [whdload.de](https://whdload.de/). The package also has the tools that copy floppies: DIC, RawDIC and Patcher |
| An "install" for each game | One small download each | The Slave with its icons and read-me |
| The game itself | | The player's own disks, unchanged originals. Copies that were altered (a "cracked" game) usually do not work |
| For some games: a Kickstart image | 256 or 512 KB | A copy of the ROM, from the owner's own Amiga or from the Amiga Forever set, which is sold |
| With each Kickstart image: its relocation file, ending in `.RTB` | Small | Free, in [skick346.lha](https://aminet.net/package/util/boot/skick346) on Aminet. Without it the image is not accepted |

WHDLoad does not make a game for the A1200 run on an A500. What the game needs from the chips and the processor, it still needs.

Source: whdload.de, [front page](https://whdload.de/), [Requirements](https://whdload.de/docs/en/need.html), [Download Installs](https://whdload.de/download.html) and [Autodoc](https://whdload.de/docs/autodoc.html) (flags Req68020 and ReqAGA).

## What an installed game looks like

An installed game is one drawer. It holds everything of that game, so it can be moved or copied as a whole.

![An installed game is a drawer with the Slave, the icon, the data of the game and a read-me. WHDLoad itself, its settings file and the Kickstart images with their relocation files are shared by all games.](../assets/whdload/the-drawer.svg)

There are two ways to get such a drawer:

- **From the original disks.** Four steps: install WHDLoad itself once, with the installer in its package; unpack the install of the game, which comes as an `.lha` archive; start the `Install` icon in it and put in the floppies as it asks; then click the new icon of the game. The game installs on whdload.de hold no games.
- **As a ready-made drawer** in an `.lha` archive, with the game already inside. Such archives are passed on by others and not by whdload.de. See [How installs are passed on](whdload.md#how-installs-are-passed-on).

Source: whdload.de, [Download Installs](https://whdload.de/download.html) and [Installation](https://whdload.de/docs/en/install.html).

## Starting a game

Double-click the icon of the game. This is what happens:

1. A small window of WHDLoad shows the name of the game and stays for some seconds. With some games it has choices, such as "Skip Intro" or "Unlimited Lives".
2. A bar fills up while WHDLoad reads as much of the game into memory as fits. This is called **Preload**.
3. The screen changes and the game starts.
4. The quit key ends it, and Workbench comes back.

!!! warning "Always leave with the quit key"
    WHDLoad tries to hold high scores and saved games in memory while the game runs, and writes them to the disk when the game ends. If the Amiga is reset or switched off before that, they can be lost. After a write WHDLoad waits three seconds, so that the disk can finish.

The settings of a game are the **tooltypes** of its icon: click the icon once and choose Information in the Icons menu of Workbench. These are the ones a player meets:

| Tooltype | What it does |
|---|---|
| `SLAVE=Game.slave` | Which Slave to use. The installer sets it |
| `PRELOAD` | Read as much of the game as fits into memory first. Leave it on |
| `QUITKEY=$59` | The key that ends the game, as a key number. `$59` is F10 |
| `PAL` or `NTSC` | Run the game with a 50 Hz or a 60 Hz picture. The monitor driver for it must be in `DEVS:Monitors/` when it is not the standard of that Amiga |
| `BUTTONWAIT` | Wait for a button at a picture that would be gone too fast, if the Slave can do that |
| `CUSTOM1=1` and so on | Choices of this one game. The read-me tells what they mean |
| `NOCACHE` | For a game that crashes or runs too fast on a fast processor |
| `NOAUTOVEC` | For the message about an interrupt nobody expected |
| `NOVBRMOVE` | For a game that still does not work. The quit key may stop working with it |

Settings for all games go into one text file, `S:WHDLoad.prefs`. A tooltype wins over that file. The [technical deep dive](whdload.md#the-options-that-matter) has the important settings, and whdload.de has them all.

When the Amiga is on a network, WHDLoad asks its web site for newer versions. The setting `NoNetwork` stops that.

Source: whdload.de, [Usage and Options](https://whdload.de/docs/en/opt.html).

## When a game does not start

First, always: get the newest WHDLoad and the newest install of the game, and read the read-me.

| What is seen | What to look at |
|---|---|
| A message about a missing Kickstart image | The game wants a ROM image in `DEVS:Kickstarts/`, and its `.RTB` file beside it. See [Kickstart images](whdload.md#kickstart-images) |
| A message that a newer WHDLoad is needed | Get the latest version from whdload.de |
| A message about damaged files or an unsupported version | The Slave fits another edition of the same game, or the copy of the game was altered. Games were sold in several editions |
| A message about too little memory | Close other programs, or add memory. If it says "chipmem", more fast memory does not help |
| Read errors with large files | The settings MaxTransfer and Mask of the hard disk partition. The site gives safe values for difficult hardware: `0x07FEC` and `0x07FFFFC`. Write down the old ones first |
| The game freezes after a short time | An added card that raises interrupts, such as a network or USB card. Stop its software first |

Source: whdload.de, [FAQ](https://whdload.de/docs/en/faq.html) and [Bugs](https://whdload.de/docs/en/bugs.html).

## Next

- [WHDLoad: how it works](whdload-2-how-it-works.md)
- [WHDLoad in an emulator](whdload-in-an-emulator.md): the ways to run it on an emulated Amiga.
