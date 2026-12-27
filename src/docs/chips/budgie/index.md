# Budgie

Budgie is a board logic chip found only in the Amiga 1200. It works beside [Gayle](../gayle/index.md). The Big Book of Amiga Hardware describes it as a RAM and bus controller that also handles the expansion slot under the trapdoor, "a baby version of the Buster chip", and says that the trapdoor slot is electrically almost a Zorro II slot.

Budgie has no registers that any document or driver that was read names.

## Versions

| Name | Commodore part number | Used on | Source |
|---|---|---|---|
| Budgie rev 0 | 391425-01 | A1200 boards of revision 1A (and the boards up to the change to rev A) | Big Book of Amiga Hardware; Amiga Hardware Database |
| Budgie rev A | 391425-02 | A1200 boards of revision 2B | Big Book of Amiga Hardware; Amiga Hardware Database |

The A1200 schematic names the chip "BUDGIE" at board position U20 and calls it an ASIC. Source: A1200 System Schematics Service Addendum, chip list; A1200 Schematics, 1992. In the chip list of the addendum the part number is printed as "391???".

## What is known about its job

Very little is written down, so this section is short on purpose.

- It makes the control lines for the chip RAM chips of the Amiga 1200 ("DRAM controller"). Source: Big Book of Amiga Hardware.
- It runs the 150-pin slot under the trapdoor, where processor cards and memory cards go. Source: Big Book of Amiga Hardware; Amiga Hardware Database, A1200.

Not known:

- The pin list.
- Which clocks it makes or takes.
- Whether it takes part in bus arbitration for a card in the trapdoor slot that masters the bus.
- What differs between rev 0 and rev A.

The A1200 schematic sheets (see Sources) show Budgie with every pin and net name and would settle all four. The scan has no usable text, so the sheets have to be read by eye.

For a machine model that runs programs, nothing in Budgie has to be modelled as a chip: chip RAM access timing is that of the display chip Alice, and memory on a trapdoor card is plain memory in the address ranges given on the [Amiga 1200 page](../../machines/a1200/index.md).

## Machines

- [Amiga 1200](../../machines/a1200/index.md)

## Sources

- Big Book of Amiga Hardware, page "Budgie": <https://bigbookofamigahardware.com/bboah/product.aspx?id=1483>. Read.
- Amiga Hardware Database, page A1200: <https://amiga.resource.cx/mod/a1200.html>. Read. Backs which board revision carries which Budgie.
- A1200 Schematics, Commodore, 1992: <https://archive.org/details/A1200_Schematics_1992_Commodore>, and A1200 System Schematics Service Addendum, Commodore, 1992: <https://archive.org/details/A1200_System_Schematics_Service_Addendum_1992_Commodore>. Only the text that the scans give was read.
