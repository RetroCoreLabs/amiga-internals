# Buster

Buster is the expansion bus controller. It stands between the processor bus and the Zorro card slots. It does two jobs:

1. It turns an access by the processor into a Zorro II or Zorro III bus cycle, and an access by a Zorro card that owns the bus into a processor bus cycle.
2. It decides who owns the bus: the processor, a device on the board, or one of the cards.

This page describes the chip of the Amiga 3000 and 4000, which Commodore calls Fat Buster or Super Buster. The Amiga 2000 has an older, smaller Buster for Zorro II only; it has no page of its own yet, see the [Amiga 2000](../../machines/a2000/index.md).

Buster has no registers. A program cannot read or write anything in it.

## Versions

| Name | Level | Commodore part number | Used in | What differs | Source |
|---|---|---|---|---|---|
| Buster 5721 | | 318075-01 | A2000 | Zorro II only | Big Book of Amiga Hardware |
| Buster 5731 rev A | | 318075-02 | A2000 | Zorro II only | Big Book of Amiga Hardware |
| Super Buster (part number ends -06) | I | 390529-06 | A3000 | No Zorro III bus masters | Big Book of Amiga Hardware |
| Super Buster rev 7 | I | 390539-07 | A3000; the Amiga Hardware Database also names "Fat Buster 7" on A4000 boards of revision 1 | No Zorro III bus masters | Big Book of Amiga Hardware; Amiga Hardware Database |
| Super Buster rev 9 | II | 390537-09 (listed for the A4000) and 390539-09 (listed for the A3000 and the A2631 card) | A4000, A3000, A2631 | Zorro III bus masters and burst; two faults, see below | Big Book of Amiga Hardware |
| Super Buster rev 11 | II | 390539-11 | A4000, A4000 tower | The two faults of rev 9 repaired | Big Book of Amiga Hardware |

The revision number is taken to be the last two digits of the part number; the Big Book of Amiga Hardware lists the part numbers and speaks of revisions 7, 9 and 11. The Commodore specification of the level II chip is headed "Fat Buster II, CSG 4145-013".

What Dave Haynie, who designed the chip, says about the levels (quoted on the Big Book of Amiga Hardware page):

- Level I, up to rev 7, is in all Amiga 3000 machines. It does not handle a Zorro III card that masters the bus.
- Level II has about twice the logic. Rev 9 shipped first with the Amiga 4000. It has two faults: a weak synchronizer stage that upsets some Zorro III cards that are only read and written, and a short window in the Zorro III arbiter in which a card's cycle that is just starting can be taken for a registration pulse, which locks the bus.
- Rev 11 repairs both and is needed for Zorro III cards that master the bus. It also works in the Amiga 3000, where it removes a race between Fat Gary and the chip bus during Zorro II DMA to chip RAM.

## Pins

84-pin package. From the Fat Buster II specification, section 1.3. A star after a name means the line is true when low. Direction: i = input, o = output, io = both.

| Pin | Name | Dir | Pin | Name | Dir | Pin | Name | Dir | Pin | Name | Dir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FCS* | io | 22 | WAIT* | i | 43 | ABOE2* | o | 64 | SLAVE3* | io |
| 2 | CCS* | io | 23 | BR* | io | 44 | ABOE0* | o | 65 | SLAVE2* | io |
| 3 | A2 | io | 24 | BG* | o | 45 | MS2 | i | 66 | SLAVE1* | io |
| 4 | A1 | io | 25 | BGACK* | io | 46 | MTCR* | io | 67 | SLAVE0* | io |
| 5 | A0 | io | 26 | HLT* | i | 47 | CINH* | io | 68 | BIGZ* | o |
| 6 | RW | io | 27 | BERR* | o | 48 | A3 | io | 69 | EBG4* | o |
| 7 | SIZ0 | io | 28 | GND | | 49 | CBREQ* | i | 70 | GND | |
| 8 | SIZ1 | io | 29 | RESET* | i | 50 | CBACK* | o | 71 | EBG3* | o |
| 9 | AS* | io | 30 | CPUCLK | i | 51 | IOZ2* | i | 72 | EBG2* | o |
| 10 | DS* | o | 31 | C7M | i | 52 | MEMZ2* | i | 73 | EBG1* | o |
| 11 | DSACK0* | i | 32 | CDAC* | i | 53 | ADDRZ3* | i | 74 | EBG0* | o |
| 12 | DSACK1* | io | 33 | D2P* | o | 54 | MS1 | i | 75 | ABOE1* | o |
| 13 | STERM* | io | 34 | DBOE1* | o | 55 | OWN* | io | 76 | EBR4* | i |
| 14 | GND | | 35 | DBOE0* | o | 56 | GND | | 77 | EBR3* | i |
| 15 | RMC* | io | 36 | DBR16* | o | 57 | EBGACK* | io | 78 | EBR2* | i |
| 16 | SBR* | i | 37 | DBLT | o | 58 | CLK90 | i | 79 | EBR1* | i |
| 17 | SBG* | o | 38 | READ | io | 59 | SLAVE4* | io | 80 | EBR0* | i |
| 18 | CIIN* | io | 39 | EDS2* | io | 60 | EA2 | io | 81 | MS0 | i |
| 19 | MTACK* | io | 40 | EDS3* | io | 61 | EA3 | io | 82 | BINT* | io |
| 20 | DTACK* | io | 41 | LOCK*/EA1 | io | 62 | EDS0* | io | 83 | EDS1* | io |
| 21 | DOE | io | 42 | VCC | | 63 | EBCLR* | o | 84 | VCC | |

What the groups are, from section 2 of the specification:

| Group | Pins | What they do |
|---|---|---|
| Clocks | CPUCLK, CLK90, C7M, CDAC* | CPUCLK is the processor clock, 16 to 25 MHz. CLK90 is CPUCLK delayed by at least 10 ns. C7M is the 7.09 or 7.16 MHz clock that times Zorro II; CDAC is C7M a quarter period later |
| Chip selects from the board | MEMZ2*, IOZ2*, ADDRZ3* | Tell Buster that the address belongs to Zorro II memory space, Zorro II I/O space or Zorro III space. Buster does nothing until one of them is low |
| Processor bus | AS*, DS*, RW, SIZ1-0, A3-A0, RMC*, DSACK1-0*, STERM*, CBREQ*, CBACK*, CIIN*, BERR*, HLT*, RESET*, WAIT* | The 68030 bus lines. WAIT* low holds Buster off: no Zorro cycle starts while it is low |
| Zorro bus | CCS*, FCS*, EDS3-0*, EA3-EA1, READ, DOE, CINH*, MS2-MS0, SLAVE4-0*, DTACK*, MTCR*, MTACK*, BINT*, LOCK* | CCS* is the Zorro II cycle strobe, FCS* the Zorro III one. MS2-MS0 carry the function code. SLAVE lines: the addressed card answers on its own line |
| Buffer control | ABOE2-0*, DBOE1-0*, DBR16*, DBLT, D2P*, BIGZ* | Turn the address and data buffers between the two buses on and off and set their direction |
| Arbitration | BR*, BG*, BGACK*, SBR*, SBG*, EBR4-0*, EBG4-0*, EBGACK*, OWN*, EBCLR* | Bus request and grant for the processor bus, for one device on the board, and for five card slots |

## Processor access to a Zorro II card

Source: Fat Buster II specification, sections 1.2.1.1 and 2.3.

1. The cycle starts when the processor owns the bus, AS* is low, WAIT* is high and MEMZ2* or IOZ2* is low.
2. Buster lines the start up with the falling edge of CDAC and the rising edge of C7M and then pulls CCS* low. CCS* is what a Zorro II card sees as the 68000 address strobe. Data strobes and buffer enables follow by the Zorro II rules.
3. Buster samples DTACK* on the falling edge of C7M, starting one and a half C7M periods after CCS* went low.
4. On the next falling edge of C7M after DTACK* was seen, Buster lets CCS* go and pulls DSACK1* low towards the processor. The access is a 16-bit access for the processor.
5. Buster itself gives DTACK* on the Zorro bus, off the falling edge of CDAC after CCS* went low, unless a card holds it back with the line that Zorro II calls XRDY (MTCR* on Buster) or takes over with the line that Zorro II calls OVR (CINH* on Buster).

Differences between the two selects:

| Select | Meant for | Cache | Read size |
|---|---|---|---|
| MEMZ2* | Zorro II memory | CIIN* is left high, the 68030 may cache the data | Every read is a full 16-bit read |
| IOZ2* | Zorro II I/O | CIIN* is pulled low, no caching | The size the processor asked for |

Buster does not start a new cycle until DTACK*, MTCR*, CINH* and all SLAVE lines have gone back to high. This keeps a slow Zorro II card from disturbing the next access.

If the processor holds RMC* low at the end of a cycle (the TAS instruction), Buster keeps CCS* low into the next cycle, which gives the card a 68000-type read-modify-write cycle.

## Processor access to a Zorro III card

Source: Fat Buster II specification, section 1.2.1.2.

1. The cycle starts when the processor owns the bus, AS* is low, WAIT* is high and ADDRZ3* is low.
2. Buster pulls FCS* low on the rising edge of CLK90. The address buffers are turned off on the next falling edge of CPUCLK, the data buffers on at the following rising edge of CPUCLK, and the data strobes follow on the next rising edge of CLK90. (Zorro III puts address and data on the same lines, one after the other.)
3. Buster samples DTACK* on the rising edge of CLK90 and turns it into STERM* for the processor.
4. Burst: if the processor asks for a burst and the card pulls MTACK* low, Buster runs a multiple transfer cycle, pulsing MTCR* for each longword and counting A3-A2.
5. Interrupt acknowledge: Buster turns a 68030 interrupt acknowledge cycle into a Zorro III one. On the second rising edge of CLK90 after FCS* and MTCR* went low, it latches the SLAVE lines, picks one card by fixed priority, and lets that card give the vector.

## Card access to the processor bus

Source: Fat Buster II specification, sections 1.2.1.3 and 1.2.1.4.

- A Zorro II card that owns the bus and addresses something outside Zorro II space gets its cycle turned into a 68030 cycle. Buster samples CCS* and the data strobes with CLK90; a read starts on CCS*, a write waits for the data strobes. Buster then drives AS* and DS*. A1 says which half of the 32-bit bus is wanted on a read; a write goes to both halves. The end of the 68030 cycle becomes DTACK* for the card. If the answering part turns out to be 16 bits wide and A1 points at the lower half, Buster adds time and switches the data buffers. A part that is only 8 bits wide cannot be reached this way.
- A Zorro III card that owns the bus and addresses something outside Zorro III space gets a 68030 cycle with AS* and DS*, after FCS* and at least one data strobe have been seen. Only 32-bit parts can be reached. The end of the 68030 cycle is sent to the card as DTACK* on the next falling edge of CPUCLK.
- While a Zorro II card drives the bus, BIGZ* tells logic on the board to put the upper address byte, A31-A24, on the processor bus. That byte is normally $00.

## Who owns the bus

Source: Fat Buster II specification, section 1.2.2.

Three kinds of request reach the main arbiter. From lowest to highest priority: the Zorro II cards as a group, the Zorro III cards as a group, and one 68030-type device on the board (lines SBR* and SBG*). Not known: which device of the Amiga 3000 and 4000 boards is wired to SBR* and SBG*; the schematic sheets would settle it.

- Zorro II: a card holds its request line (EBR) low until its grant line (EBG) comes back. Buster picks among the cards by fixed priority, with a "fairness" bit for each card, so that a card that has just had the bus does not get it again before the others that are waiting.
- Zorro III: a card sends a 140 ns pulse on its request line to register, and another pulse to unregister. Buster gives a registered card the bus for up to eight cycles at a time, then moves on to the next registered card. A card that does not start its cycle within a few microseconds of the grant loses the grant and its registration. LOCK* low stops the hand-over for as long as it is held.
- For Zorro III cards Buster drives EBGACK* and OWN* itself. A Zorro II card drives them.
- Buster takes the processor bus by BR*, BG* and BGACK*. It samples and drives BR* only on the rising edge of CPUCLK, so that a card in the processor slot, which uses the falling edge, can share the line.
- EBCLR* is low while a request is waiting.

## Errors

- Two cards answering the same address (two SLAVE lines low) is a collision. Buster then pulls BINT* on the Zorro bus and BERR* on the processor bus.
- BINT* pulled low by a card is passed on to the processor as BERR*. A BERR* from elsewhere is not passed to the cards.

Source: Fat Buster II specification, sections 2.5.9, 2.6.5 and 2.6.8.

## Machines

- [Amiga 3000](../../machines/a3000/index.md): level I, rev 6 or 7
- [Amiga 4000](../../machines/a4000/index.md): rev 7 on the first boards, then level II rev 9, then rev 11

The Zorro II and Zorro III bus rules themselves are on the pages [Zorro II](../../expansion/zorro-ii.md) and [Zorro III](../../expansion/zorro-iii.md).

## Sources

- Integrated Circuit Specification for the Fat Buster II Expansion Bus Controller, CSG 4145-013, Dave Haynie, Commodore, 1991: <https://www.devili.iki.fi/mirrors/haynie/chips/buster/docs/buster2.pdf>. Sections 1 and 2 read; section 3 (timing tables) not. Backs the pin list and every rule on this page about cycles and arbitration.
- Big Book of Amiga Hardware, page "Buster": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1484>. Read. Backs the part numbers and the account of the revisions.
- Amiga Hardware Database, page A4000: <https://amiga.resource.cx/mod/a4000.html>. Read.

Not known: the exact timing numbers of section 3 of the specification. They are in the document above and were not carried over.
