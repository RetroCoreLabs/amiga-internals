# Battery clock

Some Amigas have a clock chip with a battery that keeps the date and time while the power is off. The system reads it once at start-up and after that keeps time by itself. Two different chips were used. Both are 4-bit chips with 16 registers, and both sit at the same place in memory, but their registers differ.

The chips have their own pages: [MSM6242B](../chips/msm6242b/index.md) and [RP5C01A](../chips/rp5c01a/index.md).

## Which model has which chip

| Model | Chip | Where |
|---|---|---|
| A1000 | none on the main board | Only on an add-on board |
| A500 | OKI MSM6242B | Not on the main board. On the A501 memory board in the trapdoor |
| A2000 | OKI MSM6242B | On the main board |
| A500 Plus | OKI MSM6242B | On the main board |
| CDTV | OKI MSM6242B | On the main board |
| A600 | none on the main board | Only on an add-on board that carries one (MSM6242B type) |
| A1200 | none on the main board | Only on an add-on board that carries one (MSM6242B type) |
| A3000, A3000T | Ricoh RP5C01A | On the main board |
| A4000, A4000T | Ricoh RP5C01A | On the main board |

Source for the A500 and A2000 rows: Commodore Amiga A500/A2000 Technical Reference Manual, chapter 1 (clock standard on the A2000, optional on the A500 with the A501). The Amiga Hardware Reference Manual names the clock only in its memory maps and never names the chip.

Source for the two chip types by model: the Amiga platform code of the Linux kernel ([arch/m68k/amiga/config.c][linux-config], [platform.c][linux-platform]) picks the MSM6242 driver for the A500, A500 Plus, A600, A1000, A1200, A2000, A2500, CDTV and CD32 and the RP5C01 driver for the A3000, A3000T, A4000 and A4000T. Its own comment asks whether the first list is right for all those models. The NetBSD Amiga drivers ([a2kbbc.c][nb-a2k], [a34kbbc.c][nb-a34k]) make the same split: one driver for the A2000-type clock, one for the A3000 and A4000 clock.

!!! info "Not in the Commodore documents"
    The rows for the A500 Plus, CDTV, A600, A1200, A1000, A3000T, A4000 and A4000T. The chip is fitted on the main board of the A2000, A500 Plus and CDTV (MSM6242B) and of the A3000, A3000T, A4000 and A4000T (RP5C01A). The A500, A600, A1000 and A1200 have a clock only when an add-on memory board brings one; such a clock is of the MSM6242B type at the same address. The CD32 has no clock chip of its own.

    Source: [WinUAE, cfgfile.cpp lines 9937 to 10087](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cfgfile.cpp#L9937-L10087).

## Where it sits in memory

| | |
|---|---|
| Address area | `$DC0000`-`$DCFFFF` |
| Register n (0-15) | at `$DC0001 + 4 * n`: `$DC0001`, `$DC0005`, `$DC0009` ... `$DC003D` |
| Data | The low 4 bits of the byte. The upper 4 bits are not driven by the chip and must be masked off |
| Repeats | The 16 registers repeat every 64 bytes (`$40`) through the area |

Register addresses:

| Register | Address | Register | Address | Register | Address | Register | Address |
|---|---|---|---|---|---|---|---|
| 0 | `$DC0001` | 4 | `$DC0011` | 8 | `$DC0021` | C | `$DC0031` |
| 1 | `$DC0005` | 5 | `$DC0015` | 9 | `$DC0025` | D | `$DC0035` |
| 2 | `$DC0009` | 6 | `$DC0019` | A | `$DC0029` | E | `$DC0039` |
| 3 | `$DC000D` | 7 | `$DC001D` | B | `$DC002D` | F | `$DC003D` |

Sources: the memory maps in the Amiga Hardware Reference Manual ([A1000/A500/A2000 map][hrm-map], [A3000 map][hrm-map3000]) give `$DC0000`-`$DCFFFF` as the real-time clock on the A500 and A2000 and "`$00DC0000` memory mapped clock" on the A3000. The TRM gives `$DC0000` too. The NetBSD driver for the A2000 clock uses base `$DC0001` and a step of 4 between registers. The NetBSD register list for the A3000 clock ([rtc.h][nb-rtc]) puts the registers at offsets `$03`, `$07`, `$0B` ... `$3F` from `$DC0000`, and the Linux drivers read 32-bit words at `$DC0000 + 4 * n` and keep the low 4 bits, which is the byte at offset 3 of each group of four.

Offsets 1 and 3 of each group of four both work:

!!! info "Not in the Commodore documents"
    - Address lines A2 to A5 pick the register: register = (address AND `$3F`) / 4.
    - The chip answers a read on both odd bytes of each group of four (offsets 1 and 3) and a write on both odd bytes. The even bytes are not the chip: a read there gives what an unmapped address gives.
    - Only the low 4 bits written are kept.
    - On machines with the Gary chip of the A3000 and A4000 family, only the lower half of the area, `$DC0000`-`$DC7FFF`, is the clock. The upper half is unmapped.
    - On the CDTV the upper half, `$DC8000`-`$DCFFFF`, is the battery-backed memory, not the clock.
    - One A2000-type clock variant answers at `$D80000`-`$DBFFFF` instead of `$DC0000`.

    Source: [WinUAE, cia.cpp lines 3075 to 3172](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L3075-L3172), [WinUAE, memory.cpp lines 3271 to 3282](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/memory.cpp#L3271-L3282).

Not known: which A2000 board has its clock at `$D80000`. A comment in the NetBSD driver asks the same question about the first A2000 ("A2000 A") board. That board's schematic settles it.

## When no clock is fitted

On an A500 without an A501, nothing answers in the clock area. The TRM says the area then shows the custom chip registers. Software finds out whether a clock is there by writing a digit register and reading it back, or by looking for sensible digits.

Not known: exactly what a read of `$DC0001` gives on each model without a clock (custom register copy, or the last value on the data bus). A test on the real machines settles it.

## How the system uses it

- The chips count two-digit years. Software must add the century. The Linux drivers take years 00-69 as 2000-2069 and 70-99 as 1970-1999.
- The exact register steps for reading and setting are on the two chip pages.

Source: the Linux drivers ([rtc-msm6242.c][linux-msm], [rtc-rp5c01.c][linux-rp]).

Not known: the steps the Amiga system ROM itself uses (which registers it writes at start-up, how it tells the two chips apart, and whether it uses the alarm or interrupt outputs). Reading the battery clock code in the system ROM settles it.

## Sources

- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, chapter 1. [Text of the scan on archive.org][trm].
- Amiga Hardware Reference Manual, appendix D "System Memory Maps": [A1000, A500 and A2000 memory map][hrm-map], [A3000 memory map][hrm-map3000].
- Linux kernel: [arch/m68k/amiga/config.c][linux-config], [arch/m68k/amiga/platform.c][linux-platform], [drivers/rtc/rtc-msm6242.c][linux-msm], [drivers/rtc/rtc-rp5c01.c][linux-rp].
- NetBSD: [sys/arch/amiga/dev/a2kbbc.c][nb-a2k], [a34kbbc.c][nb-a34k], [rtc.h][nb-rtc].

[trm]: https://archive.org/download/CommodoreAmigaA500A2000TechnicalReferenceManual/Commodore%20Amiga%20A500-A2000%20Technical%20Reference%20Manual_text.pdf
[hrm-map]: https://amigadev.grimore.org/Hardware_Manual_guide/node00d3.html
[hrm-map3000]: https://amigadev.grimore.org/Hardware_Manual_guide/node00d4.html
[linux-config]: https://github.com/torvalds/linux/blob/master/arch/m68k/amiga/config.c
[linux-platform]: https://github.com/torvalds/linux/blob/master/arch/m68k/amiga/platform.c
[linux-msm]: https://github.com/torvalds/linux/blob/master/drivers/rtc/rtc-msm6242.c
[linux-rp]: https://github.com/torvalds/linux/blob/master/drivers/rtc/rtc-rp5c01.c
[nb-a2k]: https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/dev/a2kbbc.c
[nb-a34k]: https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/dev/a34kbbc.c
[nb-rtc]: https://github.com/NetBSD/src/blob/trunk/sys/arch/amiga/dev/rtc.h
