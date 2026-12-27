# Sound

Paula has four sound channels, numbered 0 to 3. Each channel plays 8-bit signed samples through its own digital-to-analogue converter, at its own rate and volume. The sample data is fetched from chip memory by Agnus (DMA), or written by the processor one word at a time. The four outputs are mixed into two, left and right, pass a low-pass filter on the board and go to the two audio plugs.

"HRM" is the Amiga Hardware Reference Manual, "TRM" the A500/A2000 Technical Reference Manual. Sources are listed at the end.

```mermaid
flowchart LR
    RAM["Sample data in chip memory"] -->|"one word per channel per screen line"| AG["Agnus: pointer and DMA"]
    AG --> P["Paula: 4 channels, period, volume, converter"]
    CPU["68000 writes AUDxDAT"] --> P
    P -->|"pin 31, LEFT"| FL["Low-pass filter, left"]
    P -->|"pin 30, RIGHT"| FR["Low-pass filter, right"]
    FL --> JL["Left audio plug"]
    FR --> JR["Right audio plug"]
    LED["CIA-A PA1, power light"] -.->|"filter in or out"| FL
    LED -.-> FR
    style RAM fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style AG fill:#E0F7FA,stroke:#00838F,color:#00838F
    style P fill:#E0F7FA,stroke:#00838F,color:#00838F
    style CPU fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    style FL fill:#FFF3E0,stroke:#E65100,color:#E65100
    style FR fill:#FFF3E0,stroke:#E65100,color:#E65100
    style JL fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style JR fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style LED fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
```

## Registers

Each channel has six registers. Channel n starts at `$DFF0A0 + $10 * n`. All are write-only.

| Register | Channel 0 | Channel 1 | Channel 2 | Channel 3 | Chip | Content |
|---|---|---|---|---|---|---|
| AUDxLCH | `$DFF0A0` | `$DFF0B0` | `$DFF0C0` | `$DFF0D0` | Agnus | Start address of the sample data, high bits (3 bits; 5 bits with the enhanced chip set) |
| AUDxLCL | `$DFF0A2` | `$DFF0B2` | `$DFF0C2` | `$DFF0D2` | Agnus | Start address, low 15 bits (bits 15-1; the data starts on an even address) |
| AUDxLEN | `$DFF0A4` | `$DFF0B4` | `$DFF0C4` | `$DFF0D4` | Paula | Length of the sample data in words (1 word = 2 samples) |
| AUDxPER | `$DFF0A6` | `$DFF0B6` | `$DFF0C6` | `$DFF0D6` | Paula | Period: colour clocks per sample |
| AUDxVOL | `$DFF0A8` | `$DFF0B8` | `$DFF0C8` | `$DFF0D8` | Paula | Volume |
| AUDxDAT | `$DFF0AA` | `$DFF0BA` | `$DFF0CA` | `$DFF0DA` | Paula | One word of sample data: high byte is played first, then the low byte |

AUDxLCH and AUDxLCL lie next to each other, so one 32-bit write to AUDxLCH sets the whole address.

Other registers that take part:

| Register | Address | Bits | Use |
|---|---|---|---|
| DMACON (write), DMACONR `$DFF002` (read) | `$DFF096` | 0-3 AUD0EN-AUD3EN, 9 DMAEN | Turn the DMA of each channel on and off. A channel fetches data only when its bit and DMAEN are both 1 |
| ADKCON (write), ADKCONR `$DFF010` (read) | `$DFF09E` | 0-7 | Let a channel change the volume or period of the next channel |
| INTREQ / INTREQR | `$DFF09C` / `$DFF01E` | 7-10 AUD0-AUD3 | Interrupt request of each channel, level 4 |
| INTENA / INTENAR | `$DFF09A` / `$DFF01C` | 7-10 | Enables for those |
| CIA-A PRA | `$BFE001` | 1 | Power light and low-pass filter |

Source: HRM appendix B, [register summary in address order][b-sum]; HRM appendix A, [AUDxLCH, AUDxLCL][a-lc], [AUDxLEN][a-len], [AUDxPER][a-per], [AUDxVOL][a-vol], [AUDxDAT][a-dat], [ADKCON][a-adkcon], [INTENA][a-intena]; HRM chapter 5, [Playing the Waveform][c5-play] (table 5-3).

## Samples

One sample is one byte, a signed number from -128 to 127. Two samples make one word; the sample in the high byte (the lower address) is played first. The converter's smallest step is about 3 millivolts; at full volume the output swings between about +0.4 V and -0.4 V.

Source: HRM appendix A, [AUDxDAT][a-dat]; HRM chapter 5, [Selecting the Volume][c5-vol].

## Period and sample rate

AUDxPER is a 16-bit number: how many colour clocks each sample lasts.

| | NTSC | PAL |
|---|---|---|
| Colour clock | 3,579,545 Hz | 3,546,895 Hz |
| One colour clock | 0.279365 microseconds | 0.281937 microseconds |
| Samples per second | 3,579,545 / period | 3,546,895 / period |
| Period for a wanted rate | 3,579,545 / rate | 3,546,895 / rate |
| Lowest period with DMA | 124 | 123 |
| Highest rate with DMA | 28,867 per second | 28,867 per second |

Example from the manual: a 1 kHz tone from a table of 8 samples needs 8,000 samples a second, which is one sample every 125 microseconds; on NTSC the period is 125 / 0.279365 = 447.

Why there is a lowest period: Agnus gives each channel one memory slot per screen line, and one slot brings one word, which is two samples. So DMA can bring at most two samples per line. With a period below 124 (NTSC) or 123 (PAL) the next word is not there in time and Paula plays the last word again.

Highest period: 65535.

### Where 124 comes from, and what period 100 does

One word lasts two periods, and a line is 227 colour clocks. On average a period of 114 would be enough (2 x 114 = 228). The limit is higher because a request can just miss the moment at which Paula sends its requests for the line. This is our own sum, from the slot times on this page:

| Step | Colour clocks |
|---|---|
| The channel takes a word and asks for the next one just too late, and waits for the next line | 227 |
| From sending the requests to the channel's memory slot | 13 (channel 0), 15, 17, 19 (channel 3) |
| Paula sees the word | 1 |
| Total | 241 (channel 0) to 247 (channel 3) |

Half of 247 is 123.5. This fits the manual's 123 and 124.

At period 100 a word lasts 200 clocks, but only one word comes every 227. About one word in eight or nine is then played twice. The samples do go out faster, but the tune does not run faster than one word a line allows, and the repeated words are heard as roughness. Checked in an emulator with a table of 64 different samples: at period 124 every sample came once and in order, at period 100 words were repeated.

Source: HRM chapter 5, [Selecting the Data Output Rate][c5-rate], [Limitations on Selection of Sampling Period][c5-limits], [Specifying the Period Value][c5-period]; HRM appendix A, [AUDxPER][a-per].

!!! info "Not in the Commodore documents"
    A period value of 0 works as 65536. Periods from 1 up are counted as written; below the DMA limit each fetched word is simply played more than once.

    Source: [WinUAE, audio.cpp lines 2717 to 2725](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L2717-L2725).

## Volume

AUDxVOL:

| Bits | Meaning |
|---|---|
| 15-7 | Not used |
| 6 | 1 = full volume (64), whatever bits 5-0 hold |
| 5-0 | Volume 0 to 63. 0 = silent |

So the usable values are 0 to 64, a straight scale: output = sample * volume / 64. The manual describes the levels as the share of time the output is switched on: at 63 it is on for 63 parts of 64, at 64 all the time.

| Volume | Decibel |
|---|---|
| 64 | 0 |
| 48 | -2.5 |
| 32 | -6.0 |
| 16 | -12.0 |

Source: HRM appendix A, [AUDxVOL][a-vol]; HRM chapter 5, [Selecting the Volume][c5-vol] (table 5-2).

!!! info "Not in the Commodore documents"
    Paula keeps 7 bits of the volume. Any value from 64 to 127 plays at volume 64. A value of 128 has none of the 7 bits set and is silent. Bits 15 to 7 do nothing.

    Source: [WinUAE, audio.cpp lines 1550 to 1557](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1550-L1557).

## Playing with DMA

Steps for software: write the address (AUDxLCH/LCL), the length in words (AUDxLEN), the volume and the period; then set the channel's bit and DMAEN in DMACON.

What the hardware then does, per channel. The numbers in brackets are the states of the [state machine](#the-state-machine-step-by-step).

1. When DMA is turned on, the channel copies AUDxLEN into its length counter and asks Agnus for a word and for a restart of the pointer (state 001).
2. Agnus fetches a word at the place where the pointer still stands, and only then loads the pointer from AUDxLC. So this first word is old data. Paula throws it away. This is why the manual says the first word is not used.
3. When that first word arrives, the channel raises its **first interrupt** (INTREQ bit 7 + n) and asks for the next word (state 101). Address and length have been copied, so software may now write a new address and length for the part that is to follow.
4. The second word that arrives is the first word of the sound. The channel takes it and plays the **high byte first**, for one period (010), then the low byte for one period (011). The period counter is loaded from AUDxPER at the start of each byte.
5. Each time the channel takes a word it asks for the next one. With each word that arrives the length counter goes down by one.
6. When the channel asks for a word while the counter is at 1, it also asks for a **restart**: Agnus fetches the last word of the part and then loads the pointer from AUDxLC again.
7. When that last word arrives, the counter is loaded again from AUDxLEN. The interrupt for it waits until the last word starts to play.
8. Playing goes on with the new (or the same) part without a gap, until the channel's DMA bit is cleared.

A part of 4 words at period 200 therefore gives one interrupt every 4 x 2 x 200 = 1600 colour clocks, after the first one.

Timing facts:

- Requests from Paula reach Agnus once per screen line. The data comes back about 14 colour clocks later.
- The sound slots are at horizontal counts `$11`, `$13`, `$15` and `$17` for channels 0, 1, 2 and 3 (chart numbers `$0D` to `$13`, see [Memory access slots](memory-access-slots.md)).
- The channel's state machine is clocked by the colour clock.
- Turning the DMA bit off stops the channel. Turning it on again starts from the address in AUDxLC, not from where it stopped, unless the bit was off for less than two sample periods.

Changing AUDxPER or AUDxVOL while a channel plays takes effect without stopping it: the new period is used the next time the period counter is loaded, the new volume at once.

Source: HRM chapter 5, [The Audio State Machine][c5-state], [Joining Tones][c5-join], [Telling the System About the Data][c5-data], [Playing the Waveform][c5-play], [Stopping the Audio DMA][c5-stop]; HRM appendix A, [AUDxDAT][a-dat].

!!! info "Not in the Commodore documents"
    - The length counter is 16 bits and is compared with 1, so a length of 0 plays 65,536 words and a length of 1 plays one word over and over.

    Source: [WinUAE, audio.cpp lines 1870 to 1890](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1870-L1890).

!!! info "Not in the Commodore documents"
    - Paula hands over its requests once per line, in the colour clock after the line's first refresh slot (count 4). A request made later waits for the next line.
    - The pointer is loaded again *after* the fetch that carries the restart request.
    - The channel sees a word that comes by DMA 1 colour clock after the write to AUDxDAT. A word written by the processor is seen at once.
    - A sound interrupt shows in INTREQ 1 colour clock after the channel asked for it.

    Source: [WinUAE, custom.cpp lines 9995 to 10011](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L9995-L10011), [WinUAE, custom.cpp lines 10071 to 10082](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L10071-L10082), [WinUAE, custom.cpp lines 11300 to 11312](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L11300-L11312), [WinUAE, audio.cpp lines 1581 to 1590](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1581-L1590), [WinUAE, audio.cpp lines 2623 to 2636](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L2623-L2636).

From turning DMA on to the first sound, worked out from these facts, for channel 0:

| When | What happens |
|---|---|
| Line L, before count 4 | DMA is turned on; the channel asks for a word and a restart |
| Line L, count `$11` | The word to throw away is fetched |
| Line L, count `$13` | The first interrupt shows in INTREQ |
| Line L + 1, count `$11` | The first word of the sound is fetched |
| Line L + 1, count `$12` | The high byte goes to the converter |

If DMA is turned on after count 4, everything is one line later. The other channels are 2, 4 and 6 counts later. The interrupt at count `$13` was checked in an emulator that follows these rules, not on a real machine.

Not known: whether a real Paula keeps to these counts exactly. A program on a real machine that turns DMA on at a known beam position and reads INTREQR and VHPOSR in a loop would settle it.

## Playing without DMA

With the channel's DMA bit off, the processor writes sample words to AUDxDAT itself.

1. A write to AUDxDAT starts the channel at once: the high byte is played for one period, then the low byte for one period.
2. At each change from the low byte back to the high byte, the channel looks at its interrupt request bit. If the bit is clear, the channel takes the word that is now in AUDxDAT, raises its interrupt request and plays on.
3. If the interrupt request bit is still set at that change, the channel stops and goes back to idle. The converter keeps the last value.

So the processor must write the next word and clear the interrupt request before the present word has been played out, which is two sample periods.

!!! info "Not in the Commodore documents"
    The first write to AUDxDAT, the one that starts an idle channel, raises the channel's interrupt request at once. The write starts the channel only if that interrupt request bit was clear before; with the bit already set, the channel stays idle.

    Source: [WinUAE, audio.cpp lines 1823 to 1862](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1823-L1862).

Period and volume work as with DMA.

Source: HRM chapter 5, [Using Direct (Non-DMA) Audio Output][c5-direct], [The Audio State Machine][c5-state]; HRM chapter 7, [Audio Interrupts][c7-aud].

!!! info "Not in the Commodore documents"
    The manual's figure looks at the interrupt request bit at the end of the low byte. In the reference code the look is 1 colour clock before that end, so the program has one clock less. At period 1 it is at the start of the low byte.

    Source: [WinUAE, audio.cpp lines 1720 to 1743](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1720-L1743), [WinUAE, audio.cpp lines 1963 to 1975](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1963-L1975).

## The state machine, step by step

Each channel is a small state machine. HRM figure 5-8 draws it with these state numbers.

```mermaid
stateDiagram-v2
    direction TB
    s000: 000 idle
    s001: 001 first word on its way
    s101: 101 second word on its way
    s010: 010 high byte plays
    s011: 011 low byte plays
    [*] --> s000
    s000 --> s001: DMA turned on
    s000 --> s010: processor writes AUDxDAT, interrupt bit clear
    s001 --> s101: word arrives (thrown away), interrupt
    s101 --> s010: word arrives
    s010 --> s011: period over
    s011 --> s010: period over
    s011 --> s000: period over, DMA off, interrupt bit still set
    s001 --> s000: DMA turned off
    s101 --> s000: DMA turned off
    classDef idle fill:#E3F2FD,stroke:#0D47A1,color:#0D47A1
    classDef wait fill:#FFF3E0,stroke:#E65100,color:#E65100
    classDef play fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    class s000 idle
    class s001,s101 wait
    class s010,s011 play
```

| From | To | When | What the channel does |
|---|---|---|---|
| 000 | 001 | DMA is on | Loads the length counter; asks for a word and a restart |
| 000 | 010 | DMA off, AUDxDAT written, interrupt bit clear | Takes the word; loads the period; asks for the interrupt |
| 001 | 101 | A word arrives | Asks for the interrupt; asks for the next word; counts the length down, unless it is 1 |
| 001, 101 | 000 | DMA is turned off | Nothing more |
| 101 | 010 | A word arrives | Takes the word; loads the period; asks for the next word |
| 010 | 011 | Period over | Low byte to the converter; loads the period |
| 011 | 010 | Period over, and DMA on *or* interrupt bit clear | Takes the word in AUDxDAT; loads the period. DMA on: asks for the next word, and for the interrupt if the length was loaded again since the last time. DMA off: asks for the interrupt |
| 011 | 000 | Period over, DMA off, interrupt bit set | Stops; the converter keeps the low byte |

While 010 or 011 runs with DMA on, each word that arrives counts the length down, or loads it again when it stands at 1.

What follows from the table, and is easy to get wrong:

- **Turning DMA off does not stop the sound at once.** In 010 and 011 the DMA bit is looked at only when the low byte ends. The word that plays is played out. If the interrupt bit is clear at that point, the channel does not stop: it goes on as if the processor fed it, and plays the word that is in AUDxDAT.
- **A stopped channel does not go to zero.** The converter holds the last low byte, and the volume still works on it. The capacitor at the board's output takes this steady level away, see [the filters](#the-low-pass-filter-and-the-power-light).
- **DMA off and on again within one word** is not seen by the channel, so the sound is not started again. That is why the manual asks for a wait of two sample periods.
- **A length of 1** never counts down: the same word is played over and over, with an interrupt for each word.

Source: HRM chapter 5, [The Audio State Machine][c5-state], figure 5-8.

!!! info "Not in the Commodore documents"
    - The request for the second word goes out when the first word arrives. The figure does not show it; the text only says it "has already gone out".
    - An interrupt that still waits for the last word when the channel stops is not lost. It is raised when DMA is turned on the next time, at the change from 000 to 001.

    Source: [WinUAE, audio.cpp lines 1823 to 1846](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1823-L1846), [WinUAE, audio.cpp lines 1868 to 1890](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1868-L1890).

## When the interrupt fires

| Mode | INTREQ bit 7 + n is set |
|---|---|
| DMA on | Once at the start, when the first word (the one thrown away) arrives; then once for each pass, just as the last word of the part starts to play |
| DMA off | When the first write to AUDxDAT starts the channel, then each time a word has been played out and the next one is taken (at the change from low byte to high byte) |

All four are level 4. Within level 4 the system software serves them in the order channel 2, 0, 3, 1.

Source: HRM chapter 7, [Audio Interrupts][c7-aud], [interrupt priorities][c7-prio]; HRM chapter 5, [The Audio State Machine][c5-state]; HRM appendix A, [INTENA][a-intena].

## One channel changing the next: ADKCON

ADKCON (`$DFF09E`) is set and cleared like INTENA: bit 15 = 1 sets the bits written as 1, bit 15 = 0 clears them.

| Bit | Name | Meaning |
|---|---|---|
| 7 | ATPER3 | Channel 3 changes nothing; its own output is turned off |
| 6 | ATPER2 | Channel 2 sets the period of channel 3 |
| 5 | ATPER1 | Channel 1 sets the period of channel 2 |
| 4 | ATPER0 | Channel 0 sets the period of channel 1 |
| 3 | ATVOL3 | Channel 3 changes nothing; its own output is turned off |
| 2 | ATVOL2 | Channel 2 sets the volume of channel 3 |
| 1 | ATVOL1 | Channel 1 sets the volume of channel 2 |
| 0 | ATVOL0 | Channel 0 sets the volume of channel 1 |

Bits 8 to 14 of ADKCON belong to the disk and the serial port.

A channel with either of its bits set makes no sound itself. Its data words are no longer two samples each. Each word is written into a register of the next higher channel when the period counter of the changing channel runs out:

| Bits set | What each data word is |
|---|---|
| Volume bit only | A volume for the next channel: bits 6-0 as in AUDxVOL |
| Period bit only | A period for the next channel: all 16 bits as in AUDxPER |
| Both | By turns: first word volume, second word period, third word volume, and so on |

When the words are handed on, and when the next one is asked for:

| Bits set | Handed on | Next word asked for, and pass interrupt |
|---|---|---|
| None | (played by the channel itself) | When the low byte ends (011 to 010) |
| Volume only | When the low byte ends (011 to 010): one word every two periods | The same moment |
| Period only | When the high byte ends (010 to 011): one word every two periods | The same moment |
| Both | Volume when the low byte ends, period when the high byte ends: one word every period | At both moments |

So with one bit set, a table of 2 volume words at period 500 changes the next channel's volume every 1000 colour clocks. With both bits set the changing channel uses its words twice as fast, so the lowest safe period for it is twice as high, about 247.

A new volume is heard at once. A new period is used when the next channel starts its next sample.

The lengths of the two channels' data need not be the same. The changing channel still uses its own period (how often a word is handed on) and its own address and length.

Source: HRM chapter 5, [Modulating Sound][c5-mod] (tables 5-4 and 5-5); HRM appendix A, [ADKCON][a-adkcon]; HRM chapter 5, [The Audio State Machine][c5-state].

!!! info "Not in the Commodore documents"
    A period word of 0 handed to the next channel works as 65536, as with a direct write.

    Source: [WinUAE, audio.cpp lines 1655 to 1668](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1655-L1668).

## Left and right

**On the A500, channels 0 and 3 come out left, channels 1 and 2 right.** This page uses that, because the reports from real A500s, two editions of the manual, the serial connector page and the reference code all say it.

The sources do not all agree. The third edition of the manual says the opposite, and so do reports from an A2000 and an A3000. For those two machines the question is open. Two things are the same everywhere: channels 0 and 3 share one output and channels 1 and 2 the other, and the boards whose schematics were read do not cross Paula's two pins.

Paula has two analogue outputs: pin 31 (AUDA, called LEFT on the schematics) and pin 30 (AUDB, called RIGHT).

### What the boards do

| Board | Schematic | Pin 31 goes to | Pin 30 goes to |
|---|---|---|---|
| A500 revision 5 | [A500 system schematics][sch-a500], #312511-02, sheet 4 of 9 | Left jack, CN4 | Right jack, CN3 |
| A500 revision 6A/7 | The same book, #312511-03, sheet 4 of 8 | Left jack, CN4 | Right jack, CN3 |
| A2000 revision 6 | [A2000 system schematics][sch-a2000], #312721, sheet 2 of 12 | LEFT AUDIO, CN205 | RIGHT AUDIO, CN204 |
| A3000 | [A3000 system schematics][sch-a3000], #313311 revision D, sheet 10 of 18 | The line named FLTLEFT, CN402 | The line named FLTRIGHT, CN403 |

On all four the serial port's sound output is taken from the left side and its sound input is mixed into the right side.

### What is said about the channels

| Where | Left | Right |
|---|---|---|
| HRM [second edition (1989)][hrm2], chapter 5, and [an older print][hrm1] (the archive says 1985, but it covers the A500 and A2000, so it is later) | 0 and 3 | 1 and 2 |
| HRM first edition (1986), page 136, as reported in [this thread][forum-lr]; not read by us | 0 and 3 | 1 and 2 |
| HRM [third edition (1991)][hrm3], [chapter 5][c5-chan] | 1 and 2 | 0 and 3 |
| The same three prints, serial connector ([appendix E][e-serpins]) | 0 and 3 | 1 and 2 |
| A500 Service Manual, "Paula Block Diagram", page 13 | 0 and 1 | 2 and 3 |
| *Amiga System Programmer's Guide* (Abacus, 1988), as quoted in [this report][emu198x-lr]; not read by us | 0 and 3 | 1 and 2 |
| [AHI user guide][ahi], notes on paula.audio | 1 and 2 | 0 and 3 |
| The reference code, WinUAE and FS-UAE, as it is **heard** (see the box below) | 0 and 3 | 1 and 2 |

!!! info "Not in the Commodore documents"
    The reference code plays channels 0 and 3 on the left. It is easy to read the other way, because the function that gets channels 0 and 3 has "right" in its name. What counts is the order in which the samples reach the host:

    1. Channels 0 and 3 are added together, and so are 1 and 2. The sum of 0 and 3 is written first: [WinUAE, audio.cpp lines 1254 to 1269](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L1254-L1269).
    2. Both writing functions put their sample in the same buffer, one after the other: [audio.cpp lines 521 to 555](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L521-L555), [od-unix/sounddep/sound.h line 43](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-unix/sounddep/sound.h#L43).
    3. The two are changed over only when the user turns on the option "sound_stereo_swap_paula": [od-generic/sound_common.cpp lines 52 to 71](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/od-generic/sound_common.cpp#L52-L71).
    4. The host takes the first sample of each two as front left: [SDL_audio.h, "Channel layouts"](https://github.com/libsdl-org/SDL/blob/release-3.2.0/include/SDL3/SDL_audio.h#L86-L111).

    FS-UAE does the same: [audio.cpp lines 1254 to 1269](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/audio.cpp#L1254-L1269).

The manual changed sides in chapter 5 between the second and the third edition, but its serial connector page was left as it was. The service manual's drawing pairs the channels in a way no other source does. It is a block drawing and is taken as a slip.

### What people heard on real machines

| Machine | Channels 0 and 3 came out | Who |
|---|---|---|
| A500 | Left | darkcoder, with one cable connected at a time; that_punk_guy ([forum thread][forum-lr], 2004) |
| A600 | Left | darkcoder |
| A1200 | Left | darkcoder; that_punk_guy; Calgor (2011) |
| A2000 | Right | darkcoder |
| A3000 | Right | Calgor |
| A4000D | From the red jack, which is on the right but labelled "L" | darkcoder |
| A4000T | From the red jack on the right; on the left in the headphones | darkcoder |

The same thread has more people who say "0 and 3 left" or "0 and 3 right" for machines they do not name. The same tester's finding is also on [Usenet][usenet-lr]. There Dave Haynie of Commodore said that 0 and 3 right was the plan and that the A2000 followed the A1000. He guessed that the A500, A600 and A1200 were wired wrong, and added that he had not checked.

### What to make of it

- For the **A500**: channels 0 and 3 are **left**. Both people who name an A500 heard it so. The second edition, the older print, the serial connector page, the Abacus book and the reference code say the same. The third edition and the AHI guide say the opposite. With pin 31 wired to the left jack, this puts channels 0 and 3 on pin 31.
- For the **A600 and A1200** the reports say the same as for the A500.
- For the **A2000 and A3000** the reports say 0 and 3 **right**, one report for each machine. That fits the third edition, but not the schematics: these boards also take pin 31 to the left, so the same chip should give the same sides as on the A500.
- Nothing we found explains the difference. A board that differs from its schematic, jacks that were swapped or named from the wrong side, or Paula chips that differ would each do it.
- The guess that the A500 board crosses the two lines is not borne out by its schematic.

Not known: whether the A2000 and A3000 really have the sides the other way round, and why the third edition changed the sentence.

!!! warning "The test that would settle the rest"
    No measurement at the chip itself was found. On a real A500, with the board revision and the marking on the Paula chip written down:

    1. Play a tone on channel 0 alone, then 1, 2 and 3.
    2. For each, measure at **Paula's pins 31 and 30** with an oscilloscope, or with a probe and an amplifier.
    3. For each, measure at the two jacks and note the jack's label, its colour and its place seen from the back.
    4. Do the same on an A2000 or A3000, and if the pins differ, change the Paula chips over and repeat.

    Step 2 tells which channels are on pin 31, and is free from doubt about cables, labels and boards. Step 4 tells whether the chip or the board makes the difference.

Other sources: HRM appendix J, [Paula pin assignment][j-paula]. The schematics and the older editions were read from scans.

## The low-pass filter and the power light

A low-pass filter sits between Paula and the audio plugs. It takes away the high tones that come from the steps between samples.

- The manual says it starts to cut at about 4 kHz, and that tones above about 7 kHz are much weakened. The TRM says a two-pole filter with its corner near 6 kHz. The part values below give lower figures.
- On the A500 and on the A2000 with the later board (called B2000 in the TRM), software can take the filter out of the path. The control is the same pin that sets the brightness of the power light: CIA-A port A bit 1 (`$BFE001`, /LED).

| CIA-A PRA bit 1 | Power light | Filter |
|---|---|---|
| 0 | Bright | In the path |
| 1 | Dim | Bypassed |

- With the filter out, sample rates above about 14,000 per second sound brighter, but an outside filter may be needed.
- The A1000 and the first A2000 board have no such control: the filter is always in.
- On the A2000 video slot the unfiltered left and right signals are on pins 33 and 35, and the /LED line is on pin 31.

Source: HRM chapter 5, [Low-Pass Filter][c5-filter]; HRM appendix E, [Port Signal Assignments for 8520 CIAs][e-portsig]; TRM, list of A500 differences ("Audio filter cut-out") and the B2000 video slot signals ("Raw audio", "Filter cutoff (/LED)").

### The parts on the A500 board

From the schematics #312511-03, sheet 4 of 8 (revision 6A/7), and #312511-02, sheet 4 of 9 (revision 5), in the [A500 system schematics][sch-a500]. The part numbers are those of the right side. The left side has the same values.

```mermaid
flowchart LR
    P["Paula pin 30 or 31"] --> A["1. Always in:<br/>360 ohm and 0.1 uF<br/>corner 4,421 Hz"]
    A --> B["2. Switched:<br/>two 10K, 6800 pF, 3900 pF<br/>corner 3,091 Hz"]
    B --> C["3. Coupling:<br/>22 uF into 1,390 ohm<br/>5.1 Hz"]
    C --> J["Audio jack"]
    L["Power light dim:<br/>transistor bridges the two 10K"] -.-> B
    style P fill:#E0F7FA,stroke:#00838F,color:#00838F
    style A fill:#FFF3E0,stroke:#E65100,color:#E65100
    style B fill:#FFF3E0,stroke:#E65100,color:#E65100
    style C fill:#FFF3E0,stroke:#E65100,color:#E65100
    style J fill:#E8F5E9,stroke:#2E7D32,color:#2E7D32
    style L fill:#F3E5F5,stroke:#7B1FA2,color:#7B1FA2
```

| Stage | Parts | Sum | Result |
|---|---|---|---|
| 1. Fixed low-pass, one pole | R331 360 ohm across C331 0.1 uF | 1 / (2 pi x 360 x 0.0000001) | 4,421 Hz |
| 2. Switched low-pass, two poles, gain 1 | R332 and R333 10K, C332 6800 pF (feedback), C333 3900 pF (to ground) | 1 / (2 pi x 10,000 x square root of (6800 pF x 3900 pF)) | 3,091 Hz |
| | The same | Quality: half the square root of (6800 / 3900) | 0.660 |
| 3. Coupling, high-pass | C334 22 uF beside C335 0.33 uF (0.22 uF on revision 5), into R334 1K + R335 390 ohm | 1 / (2 pi x 1,390 x 0.00002233) | 5.1 Hz |

The 1K and 390 ohm also divide the sound down to 28 percent. On revision 6A/7 a 6800 pF part at the jack works with them as one more low-pass at about 83 kHz, far above hearing; on revision 5 the part is 100 pF.

The switched stage is bypassed by a transistor (Q331, MPF102) that bridges the two 10K resistors. The sheet has the note "LED off, filters bypassed". Stage 1 stays in the path.

What the sums give, in decibels, for ideal parts:

| Tone | Light dim (stage 1) | Stage 2 alone | Light bright (1 and 2) |
|---|---|---|---|
| 1,000 Hz | -0.2 | -0.2 | -0.4 |
| 2,000 Hz | -0.8 | -1.1 | -1.9 |
| 3,000 Hz | -1.6 | -3.4 | -5.0 |
| 4,000 Hz | -2.6 | -6.3 | -8.9 |
| 5,000 Hz | -3.6 | -9.4 | -12.9 |
| 7,000 Hz | -5.4 | -14.6 | -20.0 |
| 10,000 Hz | -7.9 | -20.6 | -28.4 |
| 15,000 Hz | -11.0 | -27.5 | -38.5 |

With the light bright the sound is 3 dB down at about 2,400 Hz. These are sums from the part values, not measurements of a machine.

### The A2000 and A3000 boards

Read from the A2000 schematic #312721 revision 6, sheet 2, and the A3000 schematic #313311 revision D, sheet 10:

- Stage 2 has the same parts as on the A500, so also 3,091 Hz and 0.660.
- Stage 1 has the 360 ohm resistor, but its capacitor is marked "0pF": there is no low-pass there.
- Instead there is a 0.1 uF capacitor at the jack, after the 1K and beside the 390 ohm: 1 / (2 pi x 281 x 0.0000001) = 5,672 Hz. What is plugged in also loads this point and moves the corner up.

### The figures others give

| Where | Fixed filter | Filter switched by the power light bit |
|---|---|---|
| A500 schematic, this page's sums | one pole, 4,421 Hz | two poles, 3,091 Hz, quality 0.660 |
| HRM chapter 5 | not named | starts to cut at about 4 kHz, strong above about 7 kHz |
| TRM | not named | two-pole, corner near 6 kHz |
| [WinUAE, audio.cpp lines 2282 to 2284](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/audio.cpp#L2282-L2284), and [FS-UAE, lines 2279 to 2281](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/audio.cpp#L2279-L2281) | two one-pole stages, about 6,200 Hz and about 20,000 Hz | three more one-pole stages at about 7,000 Hz |
| A table passed round among tracker music programmers ([quoted in this forum thread][filter-forum]) | A500: one pole, about 4,900 Hz. A1200: none | two-pole Butterworth, about 3,275 Hz |

For the A500 this page uses the sums from the schematic. The tracker programmers' table is close to them; the reference code's rounded figures are not.

Not known: the part values on the A1000, A600, A1200 and A4000 boards, and how far a real A500 is from the sums. The boards' schematics, and a sweep of tones measured at the jack of a real machine with the light bright and dim, would settle it.

## Sound pins on other connectors

- Serial connector: sound out (AUDO) on pin 15 (A1000) or pin 11 (later models); sound in (AUDI) on pin 16 (A1000) or pin 18 (later models). The input is mixed into the right output after Paula; the computer cannot read it. See [Serial port](serial-port.md).
- A1000 television connector (8-pin DIN): pin 3 audio left, pin 8 audio right.

Source: HRM appendix E, [Serial pin assignment][e-serpins], [RF Monitor][e-rf].

## Sources

- Amiga Hardware Reference Manual, chapter 5 "Audio Hardware": [The Amiga Sound Hardware][c5-hw], [Deciding Which Channel to Use][c5-chan], [Telling the System About the Data][c5-data], [Selecting the Volume][c5-vol], [Selecting the Data Output Rate][c5-rate], [Limitations on Selection of Sampling Period][c5-limits], [Specifying the Period Value][c5-period], [Playing the Waveform][c5-play], [Stopping the Audio DMA][c5-stop], [Joining Tones][c5-join], [Modulating Sound][c5-mod], [Low-Pass Filter][c5-filter], [Using Direct (Non-DMA) Audio Output][c5-direct], [The Audio State Machine][c5-state].
- Amiga Hardware Reference Manual, appendix A: [ADKCON][a-adkcon], [AUDxDAT][a-dat], [AUDxLCH, AUDxLCL][a-lc], [AUDxLEN][a-len], [AUDxPER][a-per], [AUDxVOL][a-vol], [INTENA][a-intena]; appendix B: [register summary in address order][b-sum].
- Amiga Hardware Reference Manual, chapter 7: [Audio Interrupts][c7-aud], [interrupt priorities][c7-prio].
- Amiga Hardware Reference Manual, appendix E: [Serial pin assignment][e-serpins], [RF Monitor][e-rf], [Port Signal Assignments for 8520 CIAs][e-portsig]; appendix J: [Paula pin assignment][j-paula].
- AHI user guide, [notes on the paula.audio driver][ahi]; Usenet, [comp.sys.amiga.hardware thread on left and right][usenet-lr]; Audacity forum, [Amiga low pass filter][filter-forum].
- Older editions of the Hardware Reference Manual, scans: [an older print][hrm1], [second edition][hrm2], [third edition][hrm3].
- Schematics, scans: [A500 revisions 5, 6A and 7][sch-a500], [A2000 revision 6][sch-a2000], [A3000][sch-a3000]. A500 Service Manual, "Paula Block Diagram", page 13.
- FS-UAE and WinUAE: the lines named in the boxes on this page. SDL: [SDL_audio.h, release 3.2.0](https://github.com/libsdl-org/SDL/blob/release-3.2.0/include/SDL3/SDL_audio.h).
- Reports on left and right: [amiga.org forum thread][forum-lr], [Emu198x issue 1514][emu198x-lr].
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987: list of A500 differences, B2000 video slot signals. [Text of the scan on archive.org][trm].

[c5-hw]: https://amigadev.grimore.org/Hardware_Manual_guide/node00d7.html
[c5-chan]: https://amigadev.grimore.org/Hardware_Manual_guide/node00d9.html
[c5-data]: https://amigadev.grimore.org/Hardware_Manual_guide/node00db.html
[c5-vol]: https://amigadev.grimore.org/Hardware_Manual_guide/node00dc.html
[c5-rate]: https://amigadev.grimore.org/Hardware_Manual_guide/node00dd.html
[c5-limits]: https://amigadev.grimore.org/Hardware_Manual_guide/node00de.html
[c5-period]: https://amigadev.grimore.org/Hardware_Manual_guide/node00df.html
[c5-play]: https://amigadev.grimore.org/Hardware_Manual_guide/node00e0.html
[c5-stop]: https://amigadev.grimore.org/Hardware_Manual_guide/node00e1.html
[c5-join]: https://amigadev.grimore.org/Hardware_Manual_guide/node00e4.html
[c5-mod]: https://amigadev.grimore.org/Hardware_Manual_guide/node00e7.html
[c5-filter]: https://amigadev.grimore.org/Hardware_Manual_guide/node00ee.html
[c5-direct]: https://amigadev.grimore.org/Hardware_Manual_guide/node00ef.html
[c5-state]: https://amigadev.grimore.org/Hardware_Manual_guide/node00f2.html
[a-adkcon]: https://amigadev.grimore.org/Hardware_Manual_guide/node0012.html
[a-dat]: https://amigadev.grimore.org/Hardware_Manual_guide/node0013.html
[a-lc]: https://amigadev.grimore.org/Hardware_Manual_guide/node0014.html
[a-len]: https://amigadev.grimore.org/Hardware_Manual_guide/node0015.html
[a-per]: https://amigadev.grimore.org/Hardware_Manual_guide/node0016.html
[a-vol]: https://amigadev.grimore.org/Hardware_Manual_guide/node0017.html
[a-intena]: https://amigadev.grimore.org/Hardware_Manual_guide/node0036.html
[b-sum]: https://amigadev.grimore.org/Hardware_Manual_guide/node0060.html
[c7-aud]: https://amigadev.grimore.org/Hardware_Manual_guide/node016b.html
[c7-prio]: https://amigadev.grimore.org/Hardware_Manual_guide/node016f.html
[e-serpins]: https://amigadev.grimore.org/Hardware_Manual_guide/node0106.html
[e-rf]: https://amigadev.grimore.org/Hardware_Manual_guide/node00fa.html
[e-portsig]: https://amigadev.grimore.org/Hardware_Manual_guide/node0117.html
[j-paula]: https://amigadev.grimore.org/Hardware_Manual_guide/node023d.html
[ahi]: https://www.lysator.liu.se/ahi/v4-site/files/ahi/doc/ahiusr_17.html
[usenet-lr]: https://groups.google.com/g/comp.sys.amiga.hardware/c/qt_zas1-sBA
[filter-forum]: https://forum.audacityteam.org/t/amiga-low-pass-filter/28445
[trm]: https://archive.org/download/CommodoreAmigaA500A2000TechnicalReferenceManual/Commodore%20Amiga%20A500-A2000%20Technical%20Reference%20Manual_text.pdf
[hrm1]: https://archive.org/details/Amiga_Hardware_Reference_Manual_1985_Commodore
[hrm2]: https://archive.org/details/commodore-amiga-hardware-reference-manual-2nd
[hrm3]: https://archive.org/details/amiga-hardware-reference-manual-3rd-edition
[sch-a500]: https://www.devili.iki.fi/pub/Commodore/docs/books/System%20Schematics%20A500%20Revisions%205%2C%206A%2C%207.pdf
[sch-a2000]: https://archive.org/details/a-2000-system-schematics-revision-6-pn-314135-02-aug-1989
[sch-a3000]: https://archive.org/details/a-3000-system-schematics-pn-314677-02-1990-apr
[forum-lr]: https://forum.amiga.org/index.php?topic=7862
[emu198x-lr]: https://github.com/emu198x/emu198x/issues/1514
