# NCR 53C710

The NCR 53C710 is the SCSI chip on the board of the Amiga 4000 tower. NCR calls it a "SCSI I/O processor": it runs the SCSI bus and it also moves the data to and from memory by itself, as a bus master, so it needs no separate DMA chip. It works by reading a small program of its own, called SCRIPTS, from the computer's memory.

It handles SCSI-1 and Fast SCSI-2 (up to 10 megabytes a second synchronous), single-ended or differential. Source: NCR 53C710 Data Manual, chapter 1.

## Versions

| Part | Bus clock | Source |
|---|---|---|
| 53C710 | bus mode 1 up to 25 MHz | Data Manual, preface |
| 53C710-1 | bus mode 2 (68040-type bus) up to 33 MHz | Data Manual, preface |

The chip's revision is read in bits 7 to 4 of the CTEST8 register.

Not known: which of the two parts, and which revision, Commodore fitted on the Amiga 4000 tower. A photo of the board or a read of CTEST8 would settle it.

## Where it sits in the Amiga 4000 tower

| Item | Value | Source |
|---|---|---|
| Register block | $DD0040-$DD007F (64 bytes) | Linux a4000t.c; NetBSD afsc.c |
| Byte order | big-endian: the layout in the table below | Linux a4000t.c; NetBSD siopreg.h |
| Interrupt | level 2, the PORTS interrupt (INTREQ bit 3) | Linux a4000t.c |
| SCSI clock | 50 MHz | Linux a4000t.c |
| Own SCSI address | 7 | Linux a4000t.c |
| Start-up values the driver adds | DMODE bit FC2 set, DCNTL bit EA set | Linux a4000t.c |

!!! info "Not in the Commodore documents"
    All of the table above; no Commodore document on the Amiga 4000 tower board was found. In WinUAE the low eight address bits are used in the part of the $DD0000 block below the IDE port ($DD0000-$DD201F): offsets $40 to $FF reach the chip, with the low six bits as the register number, so the 64 registers are seen at $DD0040, again at $DD0080 and $DD00C0, and so on every $100 bytes; offsets $00 to $3F read 0. A longword read of $DD3000 on this model gives $FFFFFFFF.

    Source: [WinUAE, gayle.cpp lines 647 to 661](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L647-L661) and [WinUAE, gayle.cpp lines 699 to 716](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L699-L716) (the address decode); [WinUAE, ncr_scsi.cpp lines 432 to 436](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/ncr_scsi.cpp#L432-L436) (register number and byte order); [WinUAE, gayle.cpp lines 669 to 670](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/gayle.cpp#L669-L670) (the read of $DD3000).

## Registers

The chip has 64 register bytes. Each has two addresses in the data manual: one for a little-endian bus and one for a big-endian bus. In big-endian mode the four bytes of each longword are in the opposite order, so register address (big) = register address (little) XOR 3. The Amiga uses the big-endian addresses. Source: Data Manual, chapter 4, register address map.

| Offset (Amiga) | Offset (little-endian) | Name | What it is | Read/write |
|---|---|---|---|---|
| $00 | $03 | SIEN | SCSI interrupt enable | read/write |
| $01 | $02 | SDID | SCSI destination ID | read/write |
| $02 | $01 | SCNTL1 | SCSI control 1 | read/write |
| $03 | $00 | SCNTL0 | SCSI control 0 | read/write |
| $04 | $07 | SOCL | SCSI output control latch | read/write |
| $05 | $06 | SODL | SCSI output data latch | read/write |
| $06 | $05 | SXFER | SCSI transfer | read/write |
| $07 | $04 | SCID | SCSI chip ID | read/write |
| $08 | $0B | SBCL | SCSI bus control lines | read; a write sets the synchronous clock divider |
| $09 | $0A | SBDL | SCSI bus data lines | read |
| $0A | $09 | SIDL | SCSI input data latch | read |
| $0B | $08 | SFBR | SCSI first byte received | read/write |
| $0C | $0F | SSTAT2 | SCSI status 2 | read |
| $0D | $0E | SSTAT1 | SCSI status 1 | read |
| $0E | $0D | SSTAT0 | SCSI status 0 | read |
| $0F | $0C | DSTAT | DMA status | read |
| $10-$13 | $10-$13 | DSA | Data structure address | read/write |
| $14 | $17 | CTEST3 | Chip test 3 | read |
| $15 | $16 | CTEST2 | Chip test 2 | read |
| $16 | $15 | CTEST1 | Chip test 1 | read |
| $17 | $14 | CTEST0 | Chip test 0 | read/write |
| $18 | $1B | CTEST7 | Chip test 7 | read/write |
| $19 | $1A | CTEST6 | Chip test 6 | read/write |
| $1A | $19 | CTEST5 | Chip test 5 | read/write |
| $1B | $18 | CTEST4 | Chip test 4 | read/write |
| $1C-$1F | $1C-$1F | TEMP | Temporary stack | read/write |
| $20 | $23 | LCRC | Longitudinal parity | read/write |
| $21 | $22 | CTEST8 | Chip test 8 | read/write |
| $22 | $21 | ISTAT | Interrupt status | read/write |
| $23 | $20 | DFIFO | DMA FIFO | read/write |
| $24 | $27 | DCMD | DMA command | read/write |
| $25-$27 | $24-$26 | DBC | DMA byte counter, 24 bits | read/write |
| $28-$2B | $28-$2B | DNAD | DMA next address for data | read/write |
| $2C-$2F | $2C-$2F | DSP | DMA SCRIPTS pointer | read/write |
| $30-$33 | $30-$33 | DSPS | DMA SCRIPTS pointer save | read/write |
| $34-$37 | $34-$37 | SCRATCH | General use | read/write |
| $38 | $3B | DCNTL | DMA control | read/write |
| $39 | $3A | DWT | DMA watchdog timer | read/write |
| $3A | $39 | DIEN | DMA interrupt enable | read/write |
| $3B | $38 | DMODE | DMA mode | read/write |
| $3C-$3F | $3C-$3F | ADDER | Adder sum output | read |

The read/write column is as the manual's register headings and the Linux and NetBSD drivers use the registers; the scan of the manual's own read/write marks is not clear on every line.

Writing a longword to DSP makes the chip start fetching SCRIPTS instructions at that address (unless manual start mode is set in DMODE).

## Bits of each register

Bit 7 is on the left. Names and meanings from the Data Manual, chapter 4. "res" is a reserved bit.

### SCSI side

| Register | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| SCNTL0 | ARB1 | ARB0 | START | WATN | EPC | EPG | AAP | TRG |
| SCNTL1 | EXC | ADB | ESR | CON | RST | AESP | res | res |
| SDID | ID7 | ID6 | ID5 | ID4 | ID3 | ID2 | ID1 | ID0 |
| SIEN | M/A | FCMP | STO | SEL | SGE | UDC | RST | PAR |
| SCID | ID7 | ID6 | ID5 | ID4 | ID3 | ID2 | ID1 | ID0 |
| SXFER | DHP | TP2 | TP1 | TP0 | MO3 | MO2 | MO1 | MO0 |
| SOCL | REQ | ACK | BSY | SEL | ATN | MSG | C/D | I/O |
| SBCL (read) | REQ | ACK | BSY | SEL | ATN | MSG | C/D | I/O |
| SBCL (write) | | | | | | | SSCF1 | SSCF0 |
| SSTAT0 | M/A | FCMP | STO | SEL | SGE | UDC | RST | PAR |
| SSTAT1 | ILF | ORF | OLF | AIP | LOA | WOA | RST | SDP |
| SSTAT2 | FF3 | FF2 | FF1 | FF0 | SDP | MSG | C/D | I/O |

| Bit name | Meaning |
|---|---|
| ARB1, ARB0 | Arbitration mode |
| START | Start sequence: begin arbitration and selection |
| WATN | Select with ATN |
| EPC | Check parity |
| EPG | Make parity |
| AAP | Raise ATN on a parity error |
| TRG | Target role |
| EXC | One more clock of data set-up time |
| ADB | Drive the SCSI data lines from SODL |
| ESR | Allow selection and reselection of the chip |
| CON | Connected to the bus |
| RST (SCNTL1) | Drive the SCSI reset line |
| AESP | Send even parity (to test) |
| SDID, SCID | One bit for each SCSI address. SDID: the device to select. SCID: the chip's own address |
| M/A | Phase mismatch (initiator) or ATN raised (target) |
| FCMP | Function complete |
| STO | Selection timeout |
| SEL (SIEN, SSTAT0) | The chip was selected or reselected |
| SGE | SCSI gross error |
| UDC | The other device left the bus when it should not have |
| RST (SIEN, SSTAT0) | SCSI reset line seen |
| PAR | Parity error |
| DHP | Do not stop on a parity error or on ATN |
| TP2-TP0 | Synchronous transfer period |
| MO3-MO0 | Largest synchronous offset. 0 = asynchronous; 1 to 8 = that many bytes; higher values reserved |
| SOCL, SBCL bits | One bit for each SCSI control line. SOCL drives the line, SBCL (read) shows it |
| SSCF1-SSCF0 | Clock divider for synchronous transfer: 00 = as set in DCNTL, 01 = clock / 1, 10 = clock / 1.5, 11 = clock / 2 |
| ILF | The input data latch SIDL is full |
| ORF | The output data register is full |
| OLF | The output data latch SODL is full |
| AIP | Arbitration in progress |
| LOA | Lost arbitration |
| WOA | Won arbitration |
| RST (SSTAT1) | State of the SCSI reset line |
| SDP | State of the SCSI parity line (SSTAT1) or the latched parity (SSTAT2) |
| FF3-FF0 | Number of bytes in the SCSI FIFO |
| MSG, C/D, I/O (SSTAT2) | The phase lines as latched |

SODL, SIDL, SBDL and SFBR are plain 8-bit data registers: the byte to send, the byte received, the SCSI data lines as they are, and the first byte received in the last asynchronous phase.

### DMA side and interrupts

| Register | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| DSTAT | DFE | res | BF | ABRT | SSI | SIR | WTD | IID |
| DIEN | res | res | BF | ABRT | SSI | SIR | WTD | IID |
| ISTAT | ABRT | RST | SIGP | res | CON | res | SIP | DIP |
| DMODE | BL1 | BL0 | FC2 | FC1 | PD | FAM | U0 | MAN |
| DCNTL | CF1 | CF0 | EA | SSM | LLM | STD | FA | COM |
| DFIFO | res | BO6 | BO5 | BO4 | BO3 | BO2 | BO1 | BO0 |

| Bit name | Meaning |
|---|---|
| DFE | DMA FIFO empty |
| BF | Bus fault |
| ABRT (DSTAT, DIEN) | Aborted |
| SSI | Single-step interrupt |
| SIR | A SCRIPTS interrupt instruction was run |
| WTD | Watchdog timeout |
| IID | Illegal instruction |
| ABRT (ISTAT) | Abort the current operation |
| RST (ISTAT) | Software reset of the chip |
| SIGP | Signal process: a flag that the computer sets and a SCRIPTS program can test |
| CON (ISTAT) | Connected to the SCSI bus |
| SIP | A SCSI interrupt waits: read SSTAT0 |
| DIP | A DMA interrupt waits: read DSTAT |
| BL1-BL0 | Burst length: 00 = 1 transfer, 01 = 2, 10 = 4, 11 = 8 |
| FC2-FC1 | Function code bits put on the bus during the chip's own bus cycles |
| PD | Program/data: tells instruction fetches from data moves on a pin |
| FAM | Fixed address mode: DNAD does not count up |
| U0 | User-set transfer type bit |
| MAN | Manual start: writing DSP does not start the program; set STD to start |
| CF1-CF0 | SCSI clock divider: 00 = clock / 2 (37.51 to 50 MHz), 01 = clock / 1.5 (25.01 to 37.5 MHz), 10 = clock / 1 (16.67 to 25 MHz), 11 = clock / 3 (50.01 to 66.67 MHz) |
| EA | Enable acknowledge (for the 68030-type bus handshake) |
| SSM | Single-step mode |
| LLM | Low-level mode: no SCRIPTS, the computer runs the SCSI lines by hand |
| STD | Start DMA operation |
| FA | Fast arbitration |
| COM | 53C700 compatibility |
| BO6-BO0 | Byte offset counter of the DMA FIFO |

DWT sets the watchdog time for the chip's own bus cycles. DBC counts the bytes left in a block move. DNAD is the memory address of the next data. DSP is the address of the next SCRIPTS instruction; DSPS holds the second longword of the instruction that is being run. DSA is the base address for table-indirect instructions. TEMP holds the return address of a SCRIPTS call. ADDER shows the output of the chip's adder.

Reading DSTAT and SSTAT0 clears the interrupt causes they show. The chip stops running SCRIPTS when an interrupt comes, and goes on only when DSP is written or STD is set.

### Test registers

| Register | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| CTEST0 | res | BTD | GRP | EAN | HSC | ERF | res | DDIR |
| CTEST1 | FMT3 | FMT2 | FMT1 | FMT0 | FFL3 | FFL2 | FFL1 | FFL0 |
| CTEST2 | res | SIGP | SOFF | SFP | DFP | TEOP | DREQ | DACK |
| CTEST4 | MUX | ZMOD | SZM | SLBE | SFWR | FBL2 | FBL1 | FBL0 |
| CTEST5 | ADCK | BBCK | ROFF | MASR | DDIR | EOP | DREQ | DACK |
| CTEST7 | CDIS | SC1 | SC0 | NOTIME | DFP | EVP | TT1 | DIFF |
| CTEST8 | V3 | V2 | V1 | V0 | FLF | CLF | FM | SM |

| Bit name | Meaning |
|---|---|
| BTD | Byte-to-byte timer off |
| EAN | Active negation on |
| HSC | Halt the SCSI clock |
| ERF | Longer filtering of REQ and ACK |
| DDIR | Data transfer direction |
| FMT3-FMT0 | Which byte lanes of the DMA FIFO are empty |
| FFL3-FFL0 | Which byte lanes of the DMA FIFO are full |
| SIGP (CTEST2) | Copy of the signal process flag; reading CTEST2 clears the flag |
| SOFF | SCSI offset compare |
| SFP, DFP | Parity bit of the SCSI FIFO and of the DMA FIFO |
| TEOP | SCSI true end of process |
| DREQ, DACK | Data request and data acknowledge, as status (CTEST2) or as control (CTEST5) |
| MUX | Multiplexed host bus mode |
| ZMOD, SZM | High-impedance modes of the host pins and of the SCSI pins |
| SLBE | SCSI loopback |
| SFWR | Write enable of the SCSI FIFO |
| FBL2-FBL0 | DMA FIFO byte lane select |
| ADCK, BBCK | Clock the address counter and the byte counter by hand |
| ROFF | Reset the SCSI offset |
| MASR | Picks whether the low bits of CTEST5 set or reset |
| EOP | End of process |
| CDIS | Cache burst off |
| SC1-SC0 | Snoop control pins |
| NOTIME | Selection timeout off |
| EVP | Even parity on the host bus |
| TT1 | Transfer type bit |
| DIFF | Differential SCSI mode |
| V3-V0 | Chip revision |
| FLF | Flush the DMA FIFO |
| CLF | Clear the DMA and SCSI FIFOs |
| FM | Fetch pin mode |
| SM | Snoop pins mode |

GRP in CTEST0 means "generate receive parity for pass-through". CTEST3 gives a byte of the SCSI FIFO, CTEST6 a byte of the DMA FIFO. LCRC holds a running XOR of the bytes moved.

## SCRIPTS instructions

A SCRIPTS instruction is two longwords (three for a memory move). The first longword is loaded into DCMD (top byte) and DBC (low 24 bits), the second into DSPS. Bits 31-30 of the first longword give the kind. Source: Data Manual, chapter 5.

| Bits 31-30 | Kind | What it does |
|---|---|---|
| 00 | Block move | Moves bytes between memory and the SCSI bus in one phase. Bit 29 = indirect address, bit 28 = table indirect (count and address fetched from DSA + offset), bit 27 = opcode, bits 26-24 = the phase (MSG, C/D, I/O), bits 23-0 = byte count. Second longword = address |
| 01 | I/O | Bits 29-27 opcode: 000 select (reselect in the target role), 001 wait for disconnect (disconnect in the target role), 010 wait for reselect (wait for select in the target role), 011 set, 100 clear. Set and clear act on ATN, ACK, the target bit and carry. Opcodes 101 to 111 are the read/write kind |
| 01, opcode 101-111 | Read/write | Moves a byte between a register and SFBR, or changes a register with a value held in the instruction (move, OR, AND, add) |
| 10 | Transfer control | Bits 29-27 opcode: 000 jump, 001 call, 010 return, 011 interrupt. Each can depend on the phase and on the first byte received. A call saves the address of the next instruction in TEMP. An interrupt instruction stops the program and sets SIR; the second longword can then be read in DSPS |
| 11 | Memory move | Copies bytes from one memory address to another. Bits 23-0 = byte count, second longword = source, third = destination |

Some digits of the manual's opcode tables are lost in the scan; the opcode numbers above follow the order of the rows, which count up from 000. The return instruction word in the Linux header 53c700.h ($90080000: kind 10, opcode 010) agrees with that order.

## Machines

- [Amiga 4000](../../machines/a4000/index.md): the tower model only

See also the [SCSI page](../../components/hard-disk-scsi.md).

## Sources

- NCR 53C710, 53C710-1 SCSI I/O Processor Data Manual, NCR, June 1992: <https://bitsavers.trailing-edge.com/components/ncr_symbios/scsi/53C710/NCR_53C710_53C710-1_SCSI_IO_Processor_Data_Manual_Jun92.pdf>. Chapter 4 (registers) read; chapter 5 (instructions) read in part; the electrical chapters not. Backs the register map, every bit name and the instruction kinds.
- Linux, drivers/scsi/a4000t.c and 53c700.h: <https://github.com/torvalds/linux/tree/master/drivers/scsi>. Read. Back the address, the interrupt, the clock and the divider values.
- NetBSD, sys/arch/amiga/dev/afsc.c and siopreg.h: <https://github.com/NetBSD/src/tree/trunk/sys/arch/amiga/dev>. Read. Back the address and the big-endian register order.
