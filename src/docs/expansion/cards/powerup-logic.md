# PowerUP card logic (phase5)

The [CyberStorm PPC](cyberstorm-ppc.md) and the [BlizzardPPC](blizzard-ppc.md) carry the same kind of logic of their own between the 68k processor, the PowerPC processor and the Amiga. This page holds what the two cards share: the control registers, the interrupts, the reset, the start-up order, the memory at the top of the address space and the PCI bridge. The CyberStorm Mk III, a card with no PowerPC, has the same registers.

No phase5 document on these registers was found. The user manuals only say that the two processors share the bus and see the whole address space of the computer. Everything below was read from the source code of an emulator and of two operating systems that run on the cards. Where they differ, both are given.

## How the parts hang together

```mermaid
flowchart LR
    AMI["Amiga main board<br/>chip RAM, custom chips, CIAs, Zorro"]
    LOG["Card logic<br/>registers at $F60000"]
    M68["68040 or 68060"]
    PPC["PowerPC 603e or 604e"]
    RAM["Card RAM<br/>72-pin SIMMs"]
    ROM["Flash ROM<br/>at $F00000"]
    SCSI["SCSI chip<br/>at $F40000"]
    PCI["PCI bridge<br/>at $FFFE0000"]
    GFX["CyberVision PPC,<br/>BlizzardVision PPC or G-REX"]
    AMI <--> LOG
    M68 <--> LOG
    PPC <--> LOG
    LOG <--> RAM
    LOG --> ROM
    LOG <--> SCSI
    LOG <--> PCI <--> GFX
    style AMI fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style LOG fill:#E0F7FA,stroke:#00838F,color:#00838F
    style M68 fill:#E0F7FA,stroke:#00838F,color:#00838F
    style PPC fill:#E0F7FA,stroke:#00838F,color:#00838F
    style RAM fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style ROM fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style SCSI fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style PCI fill:#E0F2F1,stroke:#00695C,color:#00695C
    style GFX fill:#FFF3E0,stroke:#E65100,color:#E65100
```

The drawing shows what can reach what. It was worked out from the registers and memory map below, not taken from a schematic.

## Registers at $F60000

Eight byte registers, 8 bytes apart. A write works like the Amiga's own INTENA: with bit 7 set, the other bits written as 1 are set in the register; with bit 7 clear, the bits written as 1 are cleared. Bits written as 0 do not change. The LOCK register is the exception, see below.

!!! info "Not in the Commodore documents"
    | Offset | Name here | What it does |
    |---|---|---|
    | $00 | RESET | Holds parts of the machine in reset. A bit at 0 means "held" |
    | $08 | IRQ | Interrupts from the card to the Amiga. Active low. NetBSD calls it "enable" and does not use it |
    | $10 | WAITSTATE | Memory wait states for each processor |
    | $18 | SHADOW | Self reset, flash write, Kickstart in RAM. Can only be written after the unlock sequence |
    | $20 | LOCK | Unlock sequence, and the lock that keeps the other processor off the bus |
    | $28 | INT | Which processor gets the Amiga's interrupts |
    | $30 | IPL_EMU | Interrupt level of the PowerPC side |
    | $38 | INT_LVL | Interrupt requests from the 68k to the PowerPC, one bit for each level. Active low |

    The registers answer to the low 8 address bits, so they repeat every 256 bytes in $F60000-$F6FFFF.

    WinUAE starts the PowerPC when bit $10 of RESET goes from 0 to 1, not because it is 1. An emulator that only looks at the level would start it at power-on, before there is a program for it: [WinUAE, cpuboard.cpp lines 1463 to 1467](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1463-L1467).

    Source: [WinUAE, cpuboard.cpp lines 53 to 64](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L53-L64), [WinUAE, cpuboard.cpp lines 1236 to 1241](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1236-L1241) and [WinUAE, cpuboard.cpp lines 1438 to 1442](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1438-L1442); [NetBSD, p5reg.h lines 37 to 51](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/p5reg.h#L37-L51); [Linux 2.6.22, amigappc.h lines 39 to 46](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/include/asm-ppc/amigappc.h#L39-L46). The three agree on every offset that they name.

### Bits

!!! info "Not in the Commodore documents"
    | Register | Bit | Meaning |
    |---|---|---|
    | RESET $00 | $10 | PowerPC runs (0 = held in reset) |
    | | $08 | 68k runs |
    | | $04 | Amiga. Clearing it resets the whole computer |
    | | $02 | "Aux" reset. Not known what it resets |
    | | $01 | SCSI chip runs |
    | IRQ $08 | $01 | SCSI chip asks for an interrupt (0 = yes) |
    | | $02 | SCSI interrupt let through (0 = yes) |
    | | $08, $10 | Two bits the PowerPC clears together to interrupt the 68k |
    | | $20 | Set by MorphOS. Meaning not known |
    | WAITSTATE $10 | $08, $04 | PowerPC write, PowerPC read |
    | | $02, $01 | 68k write, 68k read |
    | SHADOW $18 | $40 | Self reset guard, see "Reset" |
    | | $08 | Always reads 1 |
    | | $04 | 0 = flash ROM can be written (CyberStorm only) |
    | | $01 | 0 = Kickstart is taken from card RAM (CyberStorm only) |
    | INT $28 | $02 | 0 = the PowerPC interrupt levels are in use |
    | | $01 | 1 = the 68k gets the Amiga's interrupts, 0 = the PowerPC gets them |
    | | $40, $10 | Always read 1 |
    | IPL_EMU $30 | $40 | 1 = all interrupts to the PowerPC off |
    | | $38 | The Amiga's interrupt level now, active low. Read only |
    | | $07 | The level the PowerPC masks, active low |
    | INT_LVL $38 | $40 to $01 | Level 7 down to level 1. 0 = asked for |

    Source: [WinUAE, cpuboard.cpp lines 73 to 144](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L73-L144) (bit names and remarks), [WinUAE, cpuboard.cpp lines 1236 to 1261](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1236-L1261) (what a read gives), [WinUAE, cpuboard.cpp lines 200 to 247](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L200-L247) (how the interrupt bits are used); [NetBSD, p5reg.h lines 50 to 97](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/p5reg.h#L50-L97); [Linux 2.6.22, amigappc.h lines 48 to 82](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/include/asm-ppc/amigappc.h#L48-L82).

WAITSTATE: Linux has a boot option for 60 ns SIMMs. It sets both PowerPC bits ($08 and $04). Without the option it leaves the register alone and counts the memory as 70 ns. Source: [Linux 2.6.22, apus_setup.c lines 129 to 135](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_setup.c#L129-L135) and [Linux 2.6.22, apus_setup.c line 179](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_setup.c#L179).

Not known: how many clocks each wait state bit adds. A measurement on a card would settle it.

### Unlock sequence

!!! info "Not in the Commodore documents"
    Write $60, then $50, then $30 to LOCK. SHADOW can now be written, and on the CyberStorm so can the flash ROM. Another value ($00 or $70) closes it again. NetBSD writes these three values as they are; Linux makes them from pairs of the bits $40, $20 and $10.

    In WinUAE any write to LOCK that is not the next step ends the sequence, also a write that only changes bit 0.

    Bit 0 of LOCK is a lock between the processors. While it is cleared by one processor, the other cannot use memory, or stands still, until the first sets it again. WinUAE's authors were not sure which of the two it is.

    Source: [WinUAE, cpuboard.cpp lines 109 to 115](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L109-L115), [WinUAE, cpuboard.cpp lines 1395 to 1437](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1395-L1437); [NetBSD, machdep.c lines 351 to 362](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c#L351-L362); [Linux 2.6.22, apus_setup.c lines 468 to 475](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_setup.c#L468-L475).

### Telling the two cards apart

!!! info "Not in the Commodore documents"
    A read of LOCK gives bit $10 set on both cards, and bit $08 set only on the BlizzardPPC. On the BlizzardPPC bit $04 says that Kickstart is taken from RAM.

    The BlizzardPPC has four extra byte addresses in the same block. They do the work that SHADOW does on the CyberStorm:

    | Offset | Write | What happens |
    |---|---|---|
    | $12 | any value | Kickstart is taken from card RAM |
    | $13 | any value | Kickstart is taken from the ROM again |
    | $92 | $42 | The flash ROM can be written |
    | $93 | any value | The flash ROM is protected again |

    Source: [WinUAE, cpuboard.cpp lines 66 to 71](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L66-L71), [WinUAE, cpuboard.cpp lines 1241 to 1248](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1241-L1248), [WinUAE, cpuboard.cpp lines 1374 to 1391](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1374-L1391). NetBSD also writes $00 to offset $13 before it restarts an Amiga 1200: [NetBSD, machdep.c lines 349 to 357](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c#L349-L357).

## Interrupts

Only one of the two processors gets the Amiga's interrupts at a time.

```mermaid
flowchart TB
    SRC["Amiga interrupt level 1 to 7<br/>from Paula"]
    MAS{"INT bit 0"}
    M68["68k takes the level<br/>as on any Amiga"]
    CMP["Level compared with<br/>IPL_EMU bits 2 to 0"]
    PPC["PowerPC external interrupt"]
    LVL["INT_LVL<br/>written by the 68k"]
    IRQ["IRQ bits $08 and $10<br/>cleared by the PowerPC"]
    P2["Amiga level 2 (PORTS)"]
    SRC --> MAS
    MAS -- "1" --> M68
    MAS -- "0" --> CMP -- "level is higher" --> PPC
    LVL -- "INT bit 0 is 1" --> PPC
    IRQ --> P2 --> SRC
    style SRC fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style MAS fill:#E0F7FA,stroke:#00838F,color:#00838F
    style M68 fill:#E0F7FA,stroke:#00838F,color:#00838F
    style CMP fill:#E0F7FA,stroke:#00838F,color:#00838F
    style PPC fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style LVL fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style IRQ fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
    style P2 fill:#E0F2F1,stroke:#00695C,color:#00695C
```

!!! info "Not in the Commodore documents"
    - **68k in charge (INT bit 0 = 1).** The 68k asks for the PowerPC by clearing a bit in INT_LVL. The PowerPC gets its external interrupt when a level that is asked for is above the level it masks.
    - **PowerPC in charge (INT bit 0 = 0).** The Amiga's level is shown, inverted, in bits 5 to 3 of IPL_EMU. The PowerPC gets its external interrupt while that level is higher than the one it masks. With the 68k in charge these three bits read as all ones.
    - **PowerPC to 68k.** Clearing both PowerPC bits in IRQ gives the Amiga a level 2 interrupt. The SCSI chip uses the same level.
    - The PowerPC has one interrupt input for all of this. The software reads IPL_EMU to find the level.

    Source: [WinUAE, cpuboard.cpp lines 200 to 247](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L200-L247), [WinUAE, cpuboard.cpp lines 1087 to 1112](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1087-L1112) and [WinUAE, cpuboard.cpp lines 1257 to 1261](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1257-L1261); [NetBSD, pic_amiga.c lines 90 to 149](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/pic_amiga.c#L90-L149); [Linux 2.6.22, apus_setup.c lines 495 to 534](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_setup.c#L495-L534). NetBSD puts both SCSI drivers on level 2: [NetBSD, cbiiisc.c lines 161 to 164](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/cbiiisc.c#L161-L164), [NetBSD, bppcsc.c lines 164 to 167](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/bppcsc.c#L164-L167).

To change the masked level, Linux and NetBSD do two writes to IPL_EMU, one that sets bits and one that clears bits, both with bit $40, so interrupts are off between the two.

## Reset and start-up order

!!! info "Not in the Commodore documents"
    After a reset the registers hold: RESET and IRQ all ones, IPL_EMU $40, LOCK $01. After power-on the others are $7F.

    Source: [WinUAE, cpuboard.cpp lines 1826 to 1835](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1826-L1835).

The 68k starts first. The flash ROM is at $F00000, and the program in it runs on the 68k while the Amiga starts. On the BlizzardPPC it also starts the PowerPC part of the PowerUP software that is kept in the flash: [WinUAE, winuaechangelog.txt line 7950](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L7950), [WinUAE, winuaechangelog.txt lines 7982 to 7984](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L7982-L7984).

!!! info "Not in the Commodore documents"
    - The PowerPC starts when RESET bit $10 goes from 0 to 1. It is stopped when the bit goes to 0.
    - Clearing bit $08 stops the 68k. Setting it again starts the 68k as after a reset. An operating system that runs on the PowerPC alone does this first.
    - SHADOW bit $40, when set, keeps a processor from resetting itself: the 68k can then only change the PowerPC bit, and the PowerPC only the 68k bit. The Amiga bit cannot be changed at all.
    - To restart the computer: unlock with $60, $50, $30, clear SHADOW bit $40, clear RESET bit $04.

    Source: [WinUAE, cpuboard.cpp lines 1461 to 1507](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1461-L1507); [NetBSD, machdep.c lines 345 to 364](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c#L345-L364); [Linux 2.6.22, apus_setup.c lines 463 to 477](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_setup.c#L463-L477).

What NetBSD does when the 68k has handed over, as an example of a PowerPC system taking the computer ([NetBSD, locore.S lines 103 to 155](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/locore.S#L103-L155)):

1. Turns translation off, with the exception vectors at $FFF00000.
2. Writes $08 to RESET: the 68k stops.
3. Turns off all interrupts of both CIA chips and all custom chip interrupts and DMA.
4. Writes $FF to INT_LVL: no level asked for.
5. Writes $03 to INT: the PowerPC gets the Amiga's interrupts, with levels.
6. Writes $40, then $87, to IPL_EMU: interrupts on, nothing masked.
7. Turns the instruction cache on first, the data cache after it. A remark in the code says the computer hangs with the other order. ([NetBSD, locore.S lines 198 to 215](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/locore.S#L198-L215))

## Memory at the top: $FFF00000

With its vectors at the top of memory, the PowerPC starts at $FFF00100 after a reset. The card shows 512 KB of its own RAM there, so the 68k can write the PowerPC's vectors before it lets it run.

!!! info "Not in the Commodore documents"
    | Kickstart in RAM | What $FFF00000-$FFF7FFFF shows |
    |---|---|
    | Off | The last 512 KB of card RAM |
    | On | The 512 KB before the last 512 KB. The last 512 KB holds the Kickstart copy |

    The BlizzardPPC protects the Kickstart copy against writes. The CyberStorm does not. With no RAM on the card nothing is shown there.

    Source: [WinUAE, cpuboard.cpp lines 1116 to 1159](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1116-L1159), [WinUAE, cpuboard.cpp lines 1161 to 1186](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1161-L1186). Linux says the same from its side: the memory size AmigaOS gives is 512 KB short because of the PowerPC vectors, and may be another 512 KB short because of the ROM copy: [Linux 2.6.22, apus_setup.c lines 660 to 690](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_setup.c#L660-L690).

## Address block at $F00000

!!! info "Not in the Commodore documents"
    | Address | SCSI chip running | SCSI chip in reset |
    |---|---|---|
    | $F00000-$F3FFFF | Flash ROM | Flash ROM |
    | $F40000-$F4FFFF | SCSI chip | Flash ROM |
    | $F50000-$F5FFFF | On the CyberStorm with 128 KB flash: the control registers again. On the BlizzardPPC: nothing | Flash ROM |
    | $F60000-$F6FFFF | Control registers | Control registers |

    Source: [WinUAE, cpuboard.cpp lines 1443 to 1460](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L1443-L1460).

| Card | Flash ROM | Codes the chip gives when asked | Source |
|---|---|---|---|
| CyberStorm PPC (phase5) | 128 KB | $01, $20 | [WinUAE, cpuboard.cpp lines 3116 to 3142](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L3116-L3142) |
| BlizzardPPC | 512 KB. Card data is kept at offset $50000 | $01, $A4 | same |

A note by the author of WinUAE says cards made by DCE have a 512 KB flash on the CyberStorm too, and that this was not tried: [WinUAE, winuaechangelog.txt lines 8030 to 8031](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L8030-L8031).

### Card letters

A short text at $F00010 in the flash ROM names the card. It starts with letters and goes on with the serial number.

| First letter | Card |
|---|---|
| D, E | CyberStorm PPC |
| F | CyberStorm Mk III (no PowerPC) |
| H | BlizzardPPC 603e, no SCSI |
| I | BlizzardPPC 603e+, with SCSI |

The second letter gives the PowerPC bus clock: A means 60 MHz, others (B, C, D) mean 66.67 MHz. Source: [NetBSD, machdep.c lines 302 to 330](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c#L302-L330), [NetBSD, p5bus.c lines 108 to 136](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/p5bus.c#L108-L136).

!!! info "Not in the Commodore documents"
    When the ROM image has no text, WinUAE writes "DB" for a CyberStorm PPC and "ID" plus a third letter for a BlizzardPPC: H with a 68060, B with a 68040, A with a 68LC040.
    Source: [WinUAE, cpuboard.cpp lines 2536 to 2577](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cpuboard.cpp#L2536-L2577).

### ROM versions

Images of versions 44.67, 44.69 and 44.71 are known, with separate BlizzardPPC images for the 68040 and the 68060. Source: [WinUAE, rommgr.cpp lines 846 to 863](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/rommgr.cpp#L846-L863). phase5's update files for 44.69 (9 April 2000) and 44.71 (26 April 2002) are on Aminet, uploaded with permission: [FlashUpdates-09042000](http://aminet.net/package/driver/other/FlashUpdates-09042000), [FlashUpdates-26042002](http://aminet.net/package/driver/other/FlashUpdates-26042002). The PCI busboard G-REX works with 44.69 and 44.71 according to the [NetBSD wiki](https://wiki.netbsd.org/users/rkujawa/g-rex), and only with 44.71 according to WinUAE: [WinUAE, winuaechangelog.txt line 6849](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-win32/winuaechangelog.txt#L6849). The two disagree.

## PCI bridge

The slot for the graphics card is a PCI bus. The bridge between the processor bus and PCI was worked out by driver writers. No phase5 document was found. The best account is [Programming the G-REX PCI bridge](https://wiki.netbsd.org/users/rkujawa/g-rex) by the writer of the NetBSD driver.

!!! info "Not in the Commodore documents"
    | Address | Size | What it is |
    |---|---|---|
    | $80000000 and up | varies | Memory of PCI cards on a G-REX |
    | $E0000000 | 16 MB + 128 KB | Permedia 2 on the graphics cards |
    | $FFFA0000 | 64 KB (WinUAE: 128 KB) | PCI I/O |
    | $FFFC0000 | 128 KB | PCI configuration registers |
    | $FFFE0000 | 4 KB or 64 KB, by ROM version | The bridge's own registers |

    In the configuration area, the graphics card (CyberVision PPC or BlizzardVision PPC) is at offset 0. On a G-REX the first slot is at offset $1000, the second at $2000, the third at $4000: $1000 shifted left by the device number. Function 1 is $100 further. An address with no card behind it gives a bus error.

    Order of the bytes: a 32-bit read at offset 0 gives the device number in the upper half and the maker in the lower half ($3D07104C on the graphics cards). A 16-bit read at 0 gives the device number, at 2 the maker: [NetBSD, p5pb.c lines 468 to 472](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/pci/p5pb.c#L468-L472).

    Source: [NetBSD, p5pbreg.h lines 32 to 84](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/pci/p5pbreg.h#L32-L84), [NetBSD, p5pb.c lines 339 to 363](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/pci/p5pb.c#L339-L363); [Programming the G-REX PCI bridge](https://wiki.netbsd.org/users/rkujawa/g-rex), section 2.

The flash ROM gives the PCI cards their addresses before Kickstart starts an operating system. I/O addresses in a card's address register are absolute on a G-REX, but relative to $FFFA0000 on the two graphics cards. Memory addresses are absolute on all. Source: the same page, sections 1b and 2.

The bridge's own registers are 32 bits wide, $10 apart:

!!! info "Not in the Commodore documents"
    | Offset | Write | Read |
    |---|---|---|
    | $00 | Bit 1: 1 = big-endian PCI access | Bit 31: 1 = no PCI interrupt waiting. Bit 5: 1 = PCI interrupts off. Bit 1: big-endian. On a G-REX also: bit 25 is always 1, bit 4: 1 = INT2 chosen, bit 2 = bit 0 of offset $20 |
    | $10 | Bit 0: 1 = interrupts come as INT2, 0 = INT6. Bit 1: 1 = interrupts off (G-REX) | Bit 0: interrupts on |
    | $30 | Bit 1: as bit 1 of offset $00 | 0 |

    Source: [WinUAE, pci.cpp lines 1116 to 1163](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/pci.cpp#L1116-L1163), [WinUAE, pci.cpp lines 1192 to 1235](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/pci.cpp#L1192-L1235). For the graphics cards without a G-REX, WinUAE takes bit 0 of offset $10 as "interrupts on". **The sources disagree about the G-REX:** the NetBSD wiki page says that there, too, writing $01 to offset $10 turns the interrupts on, and that they always come as INT2. The table above follows WinUAE. NetBSD and Linux know offsets $00 and $10: [NetBSD, p5pbreg.h lines 62 to 69](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/pci/p5pbreg.h#L62-L69), [Linux 2.6.22, apus_pci.h lines 16 to 31](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_pci.h#L16-L31).

With a ROM that knows the G-REX, each PCI area also shows up in the list of Autoconfig boards as maker 8512, product 101. The driver uses that list to find the memory range: [NetBSD, p5membar.c lines 55 to 117](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/pci/p5membar.c#L55-L117).

## Caches

Neither manual says that the hardware keeps the caches of the two processors in step. Linux does not trust it: before a device reads memory it writes the PowerPC's data cache back line by line, and before the processor reads what a device wrote it writes changed lines back and then drops them (`dcbf` and `icbi` on each line). Source: [Linux 2.6.22, apus_setup.c lines 406 to 460](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_setup.c#L406-L460). An account of the PowerUP software says that both caches must be flushed at each change from one processor to the other: [Wikipedia, WarpOS](https://en.wikipedia.org/wiki/WarpOS).

Not known: whether the PowerPC watches the 68k's bus cycles at all. A test on a card, one processor writing and the other reading a cached line, would settle it.

## Clocks

- PowerPC bus: 60 or 66.67 MHz by the card letter. Linux measures it against the Amiga's E clock and accepts 50, 60 and 67 MHz: [Linux 2.6.22, apus_setup.c lines 205 to 242](https://github.com/torvalds/linux/blob/7dcca30a32aadb0520417521b0c44f42d09fe05c/arch/ppc/platforms/apus_setup.c#L205-L242).
- PowerPC time base: bus clock divided by 4: [NetBSD, machdep.c lines 340 to 342](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c#L340-L342).
- PowerPC clock: bus clock times the ratio in the top four bits of the processor's HID1 register: [NetBSD, machdep.c lines 332 to 333](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amigappc/amigappc/machdep.c#L332-L333).
- SCSI chip: 50 MHz: [NetBSD, cbiiisc.c lines 127 to 132](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/cbiiisc.c#L127-L132), [NetBSD, bppcsc.c lines 133 to 138](https://github.com/NetBSD/src/blob/75e7fd7ec56e8c81b41ef0b692a99817513b1c63/sys/arch/amiga/dev/bppcsc.c#L133-L138).

## Not known

| What | What would settle it |
|---|---|
| Names of the logic chips on the cards and their equations | A photo that can be read, or a dump of the chips |
| How the bus is shared, cycle by cycle, and which processor wins | A logic analyser on a card |
| What the "aux" reset does, and IRQ bits $04 and $20 | Tests on a card |
| What the bridge register at offset $20 is for | WinUAE keeps bit 0 of it. On a G-REX it reads back as bit 2 of offset $00. A test on a card would settle the rest |
| Which Autoconfig bytes the card gives besides maker and product | A dump from a real card |

## Sources

- WinUAE, cpuboard.cpp, pci.cpp, ncr_scsi.cpp, rommgr.cpp and the change log, at the lines linked above. Read. The cpuboard.cpp of FS-UAE is the same file and does not count as a second source.
- Radoslaw Kujawa, *Programming the G-REX PCI bridge*, version 0.4: <https://wiki.netbsd.org/users/rkujawa/g-rex>. Read.
- NetBSD, sys/arch/amigappc and sys/arch/amiga/pci, at the lines linked above. Read.
- Linux 2.6.22, arch/ppc and include/asm-ppc (the "APUS" port, since taken out of Linux), at the lines linked above. Read.
- phase5, *CyberStorm PPC* user manual: <https://amiga.resource.cx/manual/CSPPC.pdf>. Read (German part).
- DCE, *Blizzard 603e / 603e+ Power Board* user manual, June 2000: <https://amiga.resource.cx/manual/BlizzardPPC-de.pdf>. Read.
