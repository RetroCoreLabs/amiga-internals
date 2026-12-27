# Mixed sets

A chip set does not have to be all of one kind. Agnus and Denise are separate chips in separate sockets, and each one carries its own part of the newer features. This page says which mixes were sold, which can be built, and what works in each.

The three pure sets are on [OCS](ocs.md), [ECS](ecs.md) and [AGA](aga.md).

## The mixes

| Agnus | Denise | Sold in | Can be built | Name often used |
|---|---|---|---|---|
| OCS (8361, 8367, 8370, 8371) | OCS (8362) | Amiga 1000, early Amiga 500 and 2000 | | OCS |
| ECS (8372A) | OCS (8362) | Amiga 500 board revision 6; Amiga 2000 board revisions 6.1 and 6.2; CDTV | By putting an 8372A into an older Amiga 500 or 2000 | "ECS Agnus" or "1 MB Agnus" machine |
| OCS (8370, 8371) | ECS (8373) | Not sold | See "OCS Agnus with ECS Denise" below | |
| ECS (8372A, 8372B, 8375) | ECS (8373) | Amiga 3000, 500 Plus, 600, Amiga 2000 board revision 6.5 | By swapping both chips in an Amiga 500 or 2000 | ECS, "full ECS" |
| Alice | Lisa | Amiga 1200, 4000, 4000T, CD32 | | AGA |

Sources:

- The Amiga 500 revision 6 board carries the Fat Agnus 8372A, "part of the ECS chip set", with Kickstart 1.3; the ECS Denise comes only with revision 8 (the Amiga 500 Plus). The Amiga 2000 uses the 8372 from revision 6.1 and the full ECS set from revision 6.5. Amiga Hardware Database, pages A500 and A2000.
- The Hardware Reference Manual, chapter 1, "Amiga Memory System", says the ECS Fat Agnus 8372A is what "most A500s and A2000s" have, and that it fits the socket of the 8370 and 8371. Appendix C says both ECS chips "are plug-compatible replacements for the originals in the A500 or A2000".
- CDTV: the Amiga Hardware Database lists Fat Agnus and Denise with 1 MB of chip memory on the board; the Big Book of Amiga Hardware lists the OCS Denise 8362 R8 for the CDTV. 1 MB of chip memory needs an ECS Agnus (see the limits on [ECS](ecs.md)). Which Agnus number the CDTV board carries is not stated on those pages.

## ECS Agnus with OCS Denise

This is the most common Amiga 500. Everything that lives in Agnus is the ECS version; everything that lives in Denise is the OCS version.

Works (Agnus side). The chip column of the Hardware Reference Manual's ECS register list (appendix C, "ECS Registers") says which chip each register is in:

| Feature | Registers |
|---|---|
| 1 MB of chip memory | all pointer registers, 5 high bits |
| Bigger blitter jobs | BLTSIZV, BLTSIZH, BLTCON0L, BLTCON1 bit 7 |
| Copper may write every register with CDANG = 1 | COPCON |
| Programmable sync, blank and line length; PAL and NTSC by software | BEAMCON0, HTOTAL, HSSTOP, HBSTRT, HBSTOP, VTOTAL, VSSTOP, VBSTRT, VBSTOP, HSSTRT, VSSTRT, HCENTER |
| 11-bit line counter, long-line bit, identity `$20` or `$30` | VPOSR |
| Top line bits of the display window | DIWHIGH, the Agnus half |

Does not work (Denise side):

| Feature | Registers |
|---|---|
| SuperHires pixels and the SuperHires colour rule | BPLCON0 bit 6 in Denise |
| Border blank, border not see-through, the genlock key choices | BPLCON3, BPLCON2 bits 14 to 9 |
| Switching half-bright off | BPLCON2 bit 9 |
| Top horizontal bits of the display window | DIWHIGH, the Denise half |
| Finer sprite position | SPRxCTL bit 4 |
| Identity register | DENISEID |

!!! info "Not in the Commodore documents"
    What each chip does with a write it has no use for, in this mix:

    - The OCS Denise ignores BPLCON3 and DIWHIGH whole, bits 15 to 7 of BPLCON2, and bits 7 to 4 and bit 0 of BPLCON0. Nothing else happens.
    - The ECS Agnus takes its own bits of the same writes. So after a write to DIWHIGH the window's start and stop lines come from DIWHIGH (Agnus), while the horizontal start and stop still follow the OCS rule (Denise). The two chips can disagree about the window; each acts on its own half.
    - The same holds for BPLCON0 bit 6 (SHRES): the ECS Agnus sees it and fetches bitplanes for SuperHires, the OCS Denise does not see it and shows the data at the rate its own bits say.
    - A read of `$DFF07C` gives no identity. See [Identifying the chip set](identifying.md).

    Source: [WinUAE, custom.cpp lines 1166 to 1184](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1166-L1184), [WinUAE, custom.cpp lines 3674 to 3682](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L3674-L3682), [WinUAE, drawing.cpp lines 3503 to 3510](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L3503-L3510), [WinUAE, custom.cpp lines 2286 to 2296](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2286-L2296), [WinUAE, drawing.cpp lines 2725 to 2731](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/drawing.cpp#L2725-L2731), [WinUAE, custom.cpp lines 2339 to 2359](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2339-L2359).

The graphics library treats the two chips apart in the same way: it keeps one flag for the ECS Agnus and one for the ECS Denise (Hardware Reference Manual, appendix C, "Determining Chip Revisions").

## OCS Agnus with ECS Denise

Not sold. Whether it works, source by source:

- **The manual.** The Hardware Reference Manual does not rule it out. Appendix C describes each ECS chip as a plug-in replacement for its own older chip in the Amiga 500 and 2000, and the graphics library has one flag for an ECS Agnus and a separate one for an ECS Denise ([appendix C](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html), ["Determining Chip Revisions"](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html)). It never says that one chip needs the other.
- **WinUAE.** It has this mix as one of its chip set choices, next to "ECS Agnus only" and "both": the Denise side is switched to ECS and the Agnus side stays OCS, each from its own setting ([cfgfile.cpp, lines 3548-3557](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L3548-L3557); [custom.cpp, lines 1235-1237](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L1235-L1237)).
- **FS-UAE.** The same ([cfgfile.cpp, lines 3589-3598](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/cfgfile.cpp#L3589-L3598); [custom.cpp, lines 1240-1242](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/custom.cpp#L1240-L1242)).
- **What the search found.** The sources disagree and none shows a test.
    - The Big Book of Amiga Hardware, "Denise", says the Super Denise "may only be paired with the 8372/8375-series" Agnus and "will not work" with the 8370, 8371 or the DIP Agnus ([page](https://bigbookofamigahardware.com/bboah/product.aspx?id=1487)). It gives no reason and no test.
    - Wikipedia says of the Amiga 500 and 2000 that "it is possible to upgrade one or both of them to obtain partial or full ECS functionality" ([Amiga Enhanced Chip Set](https://en.wikipedia.org/wiki/Amiga_Enhanced_Chip_Set)). "One" covers a new Denise beside the old Agnus, but the page does not name that case.
    - A write-up of a Super Denise put into an Amiga 2000 of board revision 4.5 was found, but it does not say which Agnus was in the machine nor show the result ([page](https://www.nightfallcrew.com/27/01/2011/amiga-2000-rev4-5-super-denise-8373r4-upgrade/)).
    - On the wiring side the manual's own pin list shows one difference between the two Denise chips: pin 34 is not connected on the old Denise and is the CDAC clock input on the ECS Denise. Every other pin is the same: data bus, register address bus, the 7 MHz clock, the colour clock, sync, the mouse inputs and the video outputs (Hardware Reference Manual, appendix J, "Denise Pin Assignment", [page](https://amigadev.grimore.org/Hardware_Manual_guide/node023c.html)). None of these pins is something only an ECS Agnus drives. Whether the socket of a given older board has the CDAC clock on pin 34 was not checked.
- **Value used here.** The mix works, as in the two programs. The one source that says it does not work gives no test, and no Commodore document says that the 8373 needs an ECS Agnus. This is not settled by a report from a real machine; the test is at the end of the box below.

!!! info "Not in the Commodore documents"
    In this mix (sources: the WinUAE and FS-UAE links above):

    - Denise is fully ECS: DENISEID reads `$FFFC`, BPLCON3 and the new BPLCON2 bits work, half-bright can be switched off, the horizontal half of DIWHIGH works, colour register bit 15 is kept.
    - Agnus is fully OCS: 512 KB of chip memory, identity `$00` or `$10`, no BEAMCON0, no big blits, a 9-bit line counter, the OCS rule for the window's start and stop lines, the OCS copper range.
    - SuperHires does not give a usable picture: Denise shifts pixels out at the SuperHires rate, but the OCS Agnus ignores BPLCON0 bit 6 and fetches as if the bit were 0.

    A test would settle the disagreement with the Big Book of Amiga Hardware: put an 8373 into an Amiga 500 with an 8371 and see whether it shows a picture, then read `$DFF07C`.

## Alice or Lisa with an older chip

Not known to have been built. The AA specification, section 1, says Alice's clock generator is driven by Lisa's 14 MHz and SCLK outputs, and that the data path between memory and Lisa is 32 bits wide; an Agnus or a Denise has neither. No source read for this page describes Alice beside Denise or Agnus beside Lisa.

!!! info "Not in the Commodore documents"
    Software can still make an AGA machine behave like an older set, without changing chips. After reset every AGA-only bit is 0 (BPLCON4 is `$0011`, BPLCON3 is `$0C00`, FMODE is 0), and in that state Alice and Lisa show an OCS or ECS picture as the old chips do. That is why old programs run. The identity registers still read the AGA values.
    Source: [WinUAE, custom.cpp lines 7028 to 7041](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L7028-L7041), [WinUAE, custom.cpp lines 2339 to 2359](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2339-L2359), [WinUAE, custom.cpp lines 2530 to 2566](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L2530-L2566).

## What the system software does with a mix

The graphics library keeps a set of flags, ChipRevBits0, and uses only the features whose flag is set. A program can ask it to act as a lower set with the function SetChipRev (from Kickstart 3.0): `$00` for the original set, `$03` for ECS, `$0F` for AGA, `$FFFFFFFF` for the best the machine has. Source: "How to code" guide, AGA chapter. More on [Identifying the chip set](identifying.md).

## Sources

- Amiga Hardware Reference Manual, chapter 1, "Amiga Memory System": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node0005.html).
- Amiga Hardware Reference Manual, appendix C: [first page](https://amigadev.grimore.org/Hardware_Manual_guide/node0099.html); "Determining Chip Revisions": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00a2.html); "ECS Registers": [page](https://amigadev.grimore.org/Hardware_Manual_guide/node00ad.html).
- "Specification for the Advanced Amiga (AA) Chip Set", Commodore, as retyped in 1993, section 1: [file](https://ftp.icm.edu.pl/packages/demos/resources/docs/industry_news/c18_aam.doc).
- Big Book of Amiga Hardware, "Denise": [page](https://bigbookofamigahardware.com/bboah/product.aspx?id=1487). "Agnus": [page](https://bigbookofamigahardware.com/bboah/product.aspx?id=1478).
- Amiga Hardware Database: [A500](https://amiga.resource.cx/mod/a500.html), [A2000](https://amiga.resource.cx/mod/a2000.html), [CDTV](https://amiga.resource.cx/mod/cdtv.html).
- "How to code" guide, AGA chapter: [page](https://jvaltane.kapsi.fi/amiga/howtocode/aga.html).
