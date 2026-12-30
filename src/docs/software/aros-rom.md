# AROS ROM

AROS is a free operating system written to work like AmigaOS 3.1. Its build for the 68000 family includes a ROM image that can be put in the place of a [Kickstart](kickstart-versions.md) ROM. With it a real Amiga, or a model of one, can start without a ROM from Commodore.

The ROM can be used with the rest of AROS, or with an existing Workbench disk of AmigaOS 1.3 to 3.1 "to varying degrees of success", in the words of the AROS documentation.

## Licence

The AROS source code is under the **AROS Public License (APL), version 1.1**. Its first line says it is "based on the MPL" (the Mozilla Public License).

Anyone who passes the AROS ROM on must follow that licence. Read its text for the conditions; they are not summed up here.

Source: the file [LICENSE](https://github.com/aros-development-team/AROS/blob/master/LICENSE) in the AROS source code.

## The two ROM parts

The ROM is 1 MB in all, in two files of 512 KB each:

| File in an AROS build | Called | Size | Seen at |
|---|---|---|---|
| `aros-amiga-m68k-rom.bin` | main ROM | 512 KB | `$F80000` to `$FFFFFF`, where a 512 KB Kickstart is |
| `aros-amiga-m68k-ext.bin` | extended ROM | 512 KB | `$E00000` to `$E7FFFF` |

Source for the file names and their two roles: AROS documentation on Wikibooks, [Aros/Platforms/68k support](https://en.wikibooks.org/wiki/Aros/Platforms/68k_support), the names "Main ROM file" and "Extended ROM file".

!!! info "Not in the Commodore documents"
    - The extended part is seen at `$E00000`, the main part at `$F80000`. This is the same place the CD32 has its extended ROM.
    - When both parts are in one 1 MB file, the extended part is the first half of the file and the main part the second half.
    - Both parts are loaded as 512 KB ROM images. The checksum of the main part is tested as for a Kickstart.

So a machine that takes the AROS ROM needs ROM at two places. Where that is not possible, AROS can be loaded from disk instead (next section).

## Loading it from disk instead

AROS has a program called `AROSBootstrap`. It is started from a normal Kickstart, as the first line of the start-up script:

`boot/amiga/AROSBootstrap ROM boot/amiga/aros.hunk.gz`

This starts AROS on a machine that has a genuine Amiga ROM, with no AROS ROM chips. The AROS documentation says this way is meant for easy testing on a real Amiga, with no need to program ROM chips.

Source: AROS documentation on Wikibooks, [Aros/Platforms/68k support](https://en.wikibooks.org/wiki/Aros/Platforms/68k_support), section "Original platforms".

## What it needs

| Need | Value | Source |
|---|---|---|
| Processor | Built for the plain 68000, so it "should run on any Amiga". The documentation advises a 68040 or better for real use. | Wikibooks page, "Original platforms" |
| Memory | About 6 MB as the least for an AROS install on a real Amiga, "subject to change". | the same |
| Hard disk | A partition of at least 100 to 200 MB that can be booted, for the AROS system files. | the same |
| ROM room | 512 KB at `$F80000` and 512 KB at `$E00000`. | box above |
| An example | The documentation's set-up: Amiga 1200 with a full 68020, 2 MB chip memory, 64 MB of Zorro III memory. | Wikibooks page |

**Not known:** the least memory with which the AROS ROM alone starts and reads a floppy (with no AROS system on hard disk), and which Amiga models and chipsets the current ROM supports. The AROS release notes, or a test on each model, would settle it.

## What a model of the machine must do for it

- Map the main part at `$F80000` and the extended part at `$E00000`, both read-only.
- Show the main part at address 0 after reset, as for any Kickstart (see [Reset and overlay](../components/reset-and-overlay.md)).
- Everything else is the same hardware Kickstart uses. AROS is a different program, so it may touch the hardware in another order and can show faults in a model that Kickstart does not.

## Where to get it

Nightly builds are on the AROS project's download pages. The documentation says the whole nightly build holds both the ROMs and the AROS system. This site does not hold a copy.

Source: AROS documentation on Wikibooks (links to the nightly builds and to [the AROS source on GitHub](https://github.com/aros-development-team/AROS/)).

## Sources

- AROS source code, file `LICENSE` (AROS Public License 1.1).
- AROS documentation on Wikibooks, "Aros/Platforms/68k support".
