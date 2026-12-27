# Identifying the chip set

How a program finds out which Agnus and which Denise the machine has. There are two identity registers, one in each chip, and the system software keeps its own flags built from them. Paula has no identity register.

## The two registers

| Register | Address | Chip | Read gives |
|---|---|---|---|
| VPOSR | `$DFF004` | Agnus or Alice | Identity in bits 14 to 8 |
| DENISEID (LISAID on AGA) | `$DFF07C` | Denise or Lisa | Identity in bits 7 to 0. Not present in the OCS Denise |

## Agnus: VPOSR bits 14 to 8

| Bit | 15 | 14 to 8 | 7 | 6 to 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|
| Use | LOF, long picture | I6 to I0, identity | LOL, long line (ECS on) | not used | V10 (ECS on) | V9 (ECS on) | V8 |

| Identity (I6 to I0) | Chip | Source |
|---|---|---|
| `$00` | OCS Agnus, PAL: 8367 or Fat Agnus 8371 | 1, 2 |
| `$10` | OCS Agnus, NTSC: 8361 or Fat Agnus 8370 | 1, 2 |
| `$20` | ECS Agnus, PAL | 1, 2 |
| `$30` | ECS Agnus, NTSC | 1, 2 |
| `$22` | Alice 8374 up to revision 2, PAL. Also given for "8372 rev 5", PAL | 2 |
| `$31` | Given for "8372 rev 5", NTSC | 2 |
| `$32` | Alice 8374 up to revision 2, NTSC | 2 |
| `$23` | Alice 8374 revisions 3 and 4, PAL | 2 |
| `$33` | Alice 8374 revisions 3 and 4, NTSC | 2 |

Sources: 1 = Hardware Reference Manual, appendix C, "Determining Chip Revisions". 2 = the AA specification, entry VPOSR.

How the bits can be read, from the table:

- Bit 12 (`$10`): 1 = NTSC, 0 = PAL.
- Bit 13 (`$20`): 1 = ECS Agnus or Alice. The Hardware Reference Manual puts it this way: "a value of 20 or 30 indicates" the ECS Agnus.
- Bits 9 and 8 (`$03`): not 0 on Alice.

!!! info "Not in the Commodore documents"
    - The values to build are `$00`/`$10` for OCS, `$20`/`$30` for every ECS Agnus, and `$23`/`$33` for Alice. An "8372 rev 5" that reads `$22` or `$31` is not known to exist.
    - Bit 12 shows PAL or NTSC as the machine is built: by the chip type on OCS, by the PAL/NTSC pin on an ECS Fat Agnus. It does not change when a program changes the PAL bit of BEAMCON0.
    - On an OCS Agnus bits 7 and 2 to 1 read 0: there is no long-line bit and the line counter has 9 bits.

    Source: [WinUAE, custom.cpp lines 2530 to 2566](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2530-L2566).

The identity cannot be written. VPOSW (`$DFF02A`) writes only the long-picture bit and the line counter bits.

## Denise: DENISEID, `$DFF07C`

| Chip | Low byte | Source |
|---|---|---|
| OCS Denise 8362 | No register. The read gives what the access before left on the data lines | 1, 2 |
| ECS Denise 8373 | `$FC` | 1, 2 |
| Lisa | `$F8` | 2 |

The bits of the low byte (AA specification, entry LISAID):

| Bit | Meaning |
|---|---|
| 7 to 4 | Revision, counting down from `$F` for the first |
| 3 | 1 |
| 2 | 0 = AGA features (Lisa) |
| 1 | 0 = ECS features (ECS Denise or Lisa) |
| 0 | 1 |

The high byte is "reserved" in the Hardware Reference Manual. On AGA it is loaded from the board's serial mouse stream (AA specification).

!!! info "Not in the Commodore documents"
    The whole word reads `$FFFC` on an ECS Denise, `$00F8` on an Amiga 1200 and `$FCF8` on an Amiga 4000.
    Source: [WinUAE, custom.cpp lines 2339 to 2359](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2339-L2359).

    On an OCS Denise the read is a read of a write-only address, with all that follows from it (see "Things the lists leave open" in the [Register list](../reference/register-list.md)): nothing drives the data lines. A 68000 machine gets `$FFFF`, or the data of a chip memory access if one was in the slot just before.

### Reading it safely

Because an OCS Denise gives leftover data, one read proves nothing: the leftover can look like `$FC` or `$F8` by chance. The "How to code" guide reports that an early AGA test which read the register once gave false "AGA" answers on OCS machines for this reason.

A sound test reads the register many times. If the low byte is not the same every time, it is an OCS Denise. If it is always `$FC`, it is an ECS Denise; always `$F8`, Lisa. The system software's own test is not described in the sources read for this page; what would show it is a listing of the graphics library's start-up code.

## The result for each set

| Set | VPOSR identity | DENISEID low byte |
|---|---|---|
| [OCS](ocs.md) | `$00` PAL, `$10` NTSC | no register |
| ECS Agnus with OCS Denise ([Mixed sets](mixed-sets.md)) | `$20` PAL, `$30` NTSC | no register |
| OCS Agnus with ECS Denise ([Mixed sets](mixed-sets.md)) | `$00` PAL, `$10` NTSC | `$FC` |
| [ECS](ecs.md) | `$20` PAL, `$30` NTSC | `$FC` |
| [AGA](aga.md) | `$23` PAL, `$33` NTSC (`$22`, `$32` on early Alice) | `$F8` |

## Other ways

- **Chip memory size.** An OCS Agnus reaches 512 KB, an 8372A 1 MB, the others 2 MB (see [ECS](ecs.md)). Finding more than 512 KB of chip memory shows an ECS Agnus or Alice, but less does not show an OCS Agnus.
- **PAL or NTSC.** Bit 12 of VPOSR, as above. More on [PAL and NTSC](pal-and-ntsc.md).

## What the system software keeps

The graphics library tests the chips at start-up and keeps the answer in the byte ChipRevBits0 of its base (GfxBase). Programs that go through the system should test these flags and not the registers.

| Flag | Meaning | Made from | Source |
|---|---|---|---|
| GFXF_HR_AGNUS | ECS Agnus present | VPOSR identity | Hardware Reference Manual, appendix C, "Determining Chip Revisions" |
| GFXF_HR_DENISE | ECS Denise present | DENISEID | the same |
| GFXB_AA_ALICE (bit number 2) | Alice present | | "How to code" guide, AGA chapter |
| GFXB_BIG_BLITS | The blitter takes the big sizes | | Hardware Reference Manual, appendix C, "Big Blits" |

From the "How to code" guide, AGA chapter:

- ChipRevBits0 is at offset `$EC` from the library base.
- The function SetChipRev (Kickstart 3.0 on) sets which chip features the library uses: `$00` original, `$03` ECS, `$0F` AGA, `$FFFFFFFF` the best the machine has. These are the flag bits themselves, so the two ECS flags are bits 0 and 1 and the two AGA flags are bits 2 and 3.
- On Kickstart 3.0 the AGA flags are set only after SetPatch has run (it calls SetChipRev). A program started straight from a boot block sees them clear on an AGA machine.

Not known from the sources read: which of bits 0 and 1 is the Agnus flag and which the Denise flag, the name of the flag in bit 3, and the bit number of GFXB_BIG_BLITS. The include file graphics/gfxbase.h of the system's developer kit settles all three.

## Sources

- Amiga Hardware Reference Manual, appendix C, "Determining Chip Revisions": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html). "Big Blits": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00aa.html).
- Amiga Hardware Reference Manual, appendix A, VPOSR and VPOSW: [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0045.html). Appendix J, "Fat Agnus Pin Assignment" (pin 41, NTSC/PAL on the ECS Fat Agnus): [page](https://amigadev.grimore.org/Hardware_Manual_guide/node023e.html).
- "Specification for the Advanced Amiga (AA) Chip Set", Commodore, as retyped in 1993, entries VPOSR and LISAID: [file](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc).
- "How to code" guide, AGA chapter, "How do I tell what chipset I am using?": [page](https://jvaltane.kapsi.fi/amiga/howtocode/aga.html).
