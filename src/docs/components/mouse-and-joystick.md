# Mouse and joystick

Every Amiga has two 9-pin control ports. A mouse, a digital joystick, a pair of paddles, an analogue joystick or a light pen can be plugged into either. The pins go to three chips:

- pins 1 to 4 go to Denise, which holds two 8-bit counters per port (JOY0DAT, JOY1DAT)
- pin 6 goes to CIA-A port A (fire button)
- pins 5 and 9 go to Paula, which can read them as buttons, drive them as outputs, or time a resistor on them (POTGO, POTGOR, POT0DAT, POT1DAT)

"HRM" is the Amiga Hardware Reference Manual. Sources are listed at the end.

## Naming of the two ports

The manual uses both "port 1 and port 2" and "port 0 and port 1" for the same two connectors.

| This page | Case print | Register number | Normal use |
|---|---|---|---|
| Left port | 1 | 0 (JOY0DAT, POT0DAT) | Mouse |
| Right port | 2 | 1 (JOY1DAT, POT1DAT) | Joystick |

On the board drawings the right port is connector J11 and the left port is J12.

Source: HRM chapter 8, [Registers used with the controller port][c8-regs]; HRM appendix E, [Game Controller Interface][e-game].

## Connector pins

9-pin D connector with pins (male) on the computer.

| Pin | Joystick | Mouse or trackball | Paddle pair | Analogue joystick | Light pen | Goes to |
|---|---|---|---|---|---|---|
| 1 | Forward (up) | V pulse | | Button 3 | | Denise |
| 2 | Back (down) | H pulse | | | | Denise |
| 3 | Left | VQ pulse | Left paddle button | Button 1 | | Denise |
| 4 | Right | HQ pulse | Right paddle button | Button 2 | | Denise |
| 5 | | Middle button | Right paddle resistor | Resistor X | Pen pressed to screen | Paula POTxX |
| 6 | Fire button | Left button | | | Beam trigger | CIA-A PA6 (left port), PA7 (right port); light pen input of Agnus |
| 7 | +5 V | +5 V | +5 V | +5 V | +5 V | |
| 8 | Ground | Ground | Ground | Ground | Ground | |
| 9 | Second button | Right button | Left paddle resistor | Resistor Y | Second button | Paula POTxY |

- Pins 5, 6 and 9 can also be made outputs.
- All switch inputs are active low at the connector: a closed switch joins the pin to ground.
- +5 V: 125 mA at most, 200 mA surge, for both ports together.

Source: HRM chapter 8, [Controller Port Interface][c8-port] (table 8-1); HRM appendix E, [Joy Sticks][e-joy], [Digital Joysticks][e-dig], [Proportional Controllers][e-prop], [Light Pen][e-pen].

## Registers

| Register | Address | Access | Chip | Use |
|---|---|---|---|---|
| JOY0DAT | `$DFF00A` | read | Denise | Left port: two 8-bit counters |
| JOY1DAT | `$DFF00C` | read | Denise | Right port: two 8-bit counters |
| JOYTEST | `$DFF036` | write | Denise | Sets all four counters at once |
| POT0DAT | `$DFF012` | read | Paula | Left port: two 8-bit resistor counters |
| POT1DAT | `$DFF014` | read | Paula | Right port: two 8-bit resistor counters |
| POTGOR | `$DFF016` | read | Paula | Levels on pins 5 and 9 of both ports (old name POTINP) |
| POTGO | `$DFF034` | write | Paula | Output control for pins 5 and 9, and start of the resistor counters |
| CIA-A PRA | `$BFE001` | read, write | CIA-A | Bits 6 and 7: fire buttons |
| CIA-A DDRA | `$BFE201` | read, write | CIA-A | Direction of those bits |
| BPLCON0 | `$DFF100` | write | Agnus, Denise | Bit 3 turns the light pen latch on |
| VPOSR, VHPOSR | `$DFF004`, `$DFF006` | read | Agnus | Beam position, frozen by the light pen |

Source: HRM chapter 8, [Registers used with the controller port][c8-regs]; HRM appendix A, [JOY0DAT, JOY1DAT][a-joy], [JOYTEST][a-joytest], [POT0DAT, POT1DAT][a-pot], [POTGO, POTGOR][a-potgo].

## JOY0DAT and JOY1DAT

| Bits | Name | Content |
|---|---|---|
| 15-8 | Y7-Y0 | Vertical counter, clocked by pins 1 and 3 |
| 7-0 | X7-X0 | Horizontal counter, clocked by pins 2 and 4 |

Both counters are 8 bits wide and wrap round in both directions (255 + 1 = 0, 0 - 1 = 255). They always run and can be read at any time.

How the pins reach Denise: each pair of pins shares one Denise pin. Denise reads the first signal on one half of the colour clock and the second on the other half.

| Connector pin | Joystick | Mouse | Denise pin | Read at |
|---|---|---|---|---|
| Left 1 | Forward | V (Y) | 38, M0V | colour clock high |
| Left 3 | Left | VQ (YQ) | 38, M0V | colour clock low |
| Left 2 | Back | H (X) | 9, M0H | colour clock high |
| Left 4 | Right | HQ (XQ) | 9, M0H | colour clock low |
| Right 1 | Forward | V (Y) | 39, M1V | colour clock high |
| Right 3 | Left | VQ (YQ) | 39, M1V | colour clock low |
| Right 2 | Back | H (X) | 8, M1H | colour clock high |
| Right 4 | Right | HQ (XQ) | 8, M1H | colour clock low |

Source: HRM appendix A, [JOY0DAT, JOY1DAT][a-joy] (the table of Denise pins; the manual writes the two times as "CCK" and "CCK*").

### How the two pins drive a counter

The lowest two bits of each counter are made straight from the two pins. The upper six bits count up or down each time the lowest two bits wrap.

With the pin levels written as logic values at the connector (1 = high):

| Counter bit | Vertical counter | Horizontal counter |
|---|---|---|
| Bit 1 | NOT VQ (pin 3) | NOT HQ (pin 4) |
| Bit 0 | V XOR VQ (pin 1 XOR pin 3) | H XOR HQ (pin 2 XOR pin 4) |

The manual's own table (figure 8-2) for V and VQ:

| V | VQ | Bit 1 | Bit 0 |
|---|---|---|---|
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |

Source: HRM chapter 8, [Reading Mouse/Trackball Controllers][c8-mouse] (figure 8-2).

!!! info "Not in the Commodore documents"
    The upper six bits follow the lowest two like a normal binary counter: when the two-bit value steps from 3 to 0 the upper six bits go up by one, when it steps from 0 to 3 they go down by one. A jump of two steps at once (for example 0 to 2) does not change the upper bits.

    Source: [WinUAE, inputdevice.cpp lines 3636 to 3661](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L3636-L3661).

### Mouse

A mouse gives two pulse trains per direction, a quarter of a period apart. Which one leads tells the direction.

| Movement | Counter |
|---|---|
| Right | X goes up |
| Left | X goes down |
| Down (towards the user) | Y goes up |
| Up (away from the user) | Y goes down |

- The Amiga mouse gives about 200 counts per inch.
- Software reads the register once per picture, subtracts the earlier value from the new one as signed 8-bit numbers, and so gets the movement since last time.
- If a counter moves more than 127 between two reads, direction and distance cannot be told any more. At 200 counts per inch and one read per picture that is about 38 inches per second.

Source: HRM chapter 8, [Reading Mouse/Trackball Controllers][c8-mouse], [Counter Limitations][c8-limits]; HRM appendix E, [Mouse/Trackball][e-mouse].

The pin levels a mouse must give to make a counter count up, worked out from the table above (1 = high). For counting down, read the rows from bottom to top.

| Lowest two bits | V or H (pin 1 or 2) | VQ or HQ (pin 3 or 4) |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 2 | 0 | 0 |
| 3 | 1 | 0 |
| 0, and the upper six bits go up by one | 1 | 1 |

Only one pin changes at each step. An empty port has both pins high, so its lowest two bits read 0.

**Tested in an emulator:** with Kickstart 1.3, 60 counts right and 40 counts down moved the pointer from 0,0 to 60,40; with Kickstart 3.1.4, 286 and 108 counts moved it from 0,0 to 286,108 (read in Intuition's own fields MouseX and MouseY, at 100 counts a picture or less). On the high-resolution Workbench screen, one count across was one high-resolution dot. One count down was half a line of the picture without interlace.

Trap: a source that moves the counters faster than 127 counts a picture makes the pointer go the wrong way. A fast movement must be spread over several pictures.

Not known: the value of the counters after power-on, and whether a reset changes them. A read of JOY0DAT and JOY1DAT just after power-on on a real machine would settle it. A program should take the first value it reads as its starting point.

### Joystick

A digital joystick has four switches. A closed switch pulls its pin to ground. The same counter bits then show the switches. In the register, 1 = switch closed:

| Direction | Read as |
|---|---|
| Right | bit 1 |
| Left | bit 9 |
| Back (down) | bit 1 XOR bit 0 |
| Forward (up) | bit 9 XOR bit 8 |

This follows from the table above: bit 1 = NOT pin 4, and bit 1 XOR bit 0 = NOT pin 2, and the same for bits 9 and 8 with pins 3 and 1.

Example values of the low byte's lowest two bits: nothing pressed 00, right 11, back 01, right and back 10.

For paddles, the left and right joystick lines (pins 3 and 4) are the buttons of the left and right paddle.

Source: HRM chapter 8, [Reading Digital Joystick Controllers][c8-joy] (table 8-3); HRM appendix A, [JOY0DAT, JOY1DAT][a-joy]; HRM appendix E, [Digital Joysticks][e-dig]. The example values are worked out from the tables.

## JOYTEST

Write-only, `$DFF036`. One write sets the upper six bits of all four counters:

| Bits | Goes to |
|---|---|
| 15-10 | Y7-Y2 of both ports |
| 9, 8 | not used |
| 7-2 | X7-X2 of both ports |
| 1, 0 | not used |

The lowest two bits of each counter cannot be written; they always follow the pins. So after a write of `$0000` a joystick held to the right still reads 3 in the low byte.

Source: HRM appendix A, [JOYTEST][a-joytest].

## Fire buttons

| Bit of CIA-A PRA (`$BFE001`) | Pin | Meaning |
|---|---|---|
| 6 | Left port pin 6 | 0 = fire button or left mouse button pressed, 1 = not pressed |
| 7 | Right port pin 6 | 0 = pressed, 1 = not pressed |

The matching bits of DDRA (`$BFE201`) must be 0 (input). Setting a DDRA bit to 1 makes pin 6 an output driven by the PRA bit.

Source: HRM chapter 8, [Mouse Buttons][c8-buttons], [Reading Digital Joystick Controllers][c8-joy]; HRM appendix F, port list (see [8520 CIA](../chips/cia-8520/index.md)).

HRM appendix E, [Fire Buttons][e-fire], prints it the other way round (bit 7 = left port, bit 6 = right port) in its text, while its own drawing and all other parts of the manual give bit 6 = left port. Bit 6 = left port is right.

!!! info "Not in the Commodore documents"
    When a fire pin is set as an output and its PRA bit is 0, the bit reads 0 whatever the button does.

    Source: [WinUAE, inputdevice.cpp lines 3980 to 4014](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L3980-L4014).

## Second and third button: POTGO and POTGOR

Pins 5 and 9 of each port go to four Paula pins. POTGO (write) and POTGOR (read) have the same layout:

| Bit | Name | Meaning |
|---|---|---|
| 15 | OUTRY | 1 = right port pin 9 is an output |
| 14 | DATRY | Level of right port pin 9 (Paula pin 36) |
| 13 | OUTRX | 1 = right port pin 5 is an output |
| 12 | DATRX | Level of right port pin 5 (Paula pin 35) |
| 11 | OUTLY | 1 = left port pin 9 is an output |
| 10 | DATLY | Level of left port pin 9 (Paula pin 33): right mouse button |
| 9 | OUTLX | 1 = left port pin 5 is an output |
| 8 | DATLX | Level of left port pin 5 (Paula pin 32): middle mouse button |
| 7-1 | | Reserved for a chip identity number, reads 0 |
| 0 | START | Write 1: empty the timing capacitors and start the resistor counters |

- With an OUT bit at 1, Paula takes the resistor timing circuit off that pin and drives the pin to the level of the DAT bit.
- With an OUT bit at 0, the pin is an input. POTGOR shows its level, and the pin stays joined to the resistor counter.
- The pins have large capacitors. A change of level can take up to 300 microseconds.
- To read a button on such a pin: set OUT and DAT both to 1 (this pulls the pin up), then read POTGOR. 0 = pressed, 1 = not pressed.

So with the usual setting, the right mouse button is bit 10 of POTGOR and the middle mouse button is bit 8; the second joystick button of the right port is bit 14.

Source: HRM chapter 8, [Digital I/O on the Controller Port][c8-dio] (table 8-4); HRM appendix A, [POTGO, POTGOR][a-potgo] and [POT0DAT, POT1DAT][a-pot] (Paula pin numbers).

!!! info "Not in the Commodore documents"
    A write to POTGO takes a DAT bit only when the OUT bit beside it is 1 in the same write. With OUT written as 0, the DAT bit keeps the last level, and POTGOR then shows what the pin really carries: 1 once the capacitor has charged, 0 while a button holds the pin at ground.

    Source: [WinUAE, inputdevice.cpp lines 4496 to 4524](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L4496-L4524), [WinUAE, inputdevice.cpp lines 4052 to 4115](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L4052-L4115).

## Analogue inputs: POT0DAT and POT1DAT

| Bits | Content |
|---|---|
| 15-8 | Counter for pin 9 (Y) |
| 7-0 | Counter for pin 5 (X) |

POT0DAT is the left port, POT1DAT the right port. The four counters are 8 bits wide.

How one reading is made:

1. Software writes POTGO with bit 0 = 1, normally during vertical blanking. For an analogue joystick the value written is `$0001`.
2. All four counters are set to 0. The timing capacitors are emptied and held empty for the first 7 screen lines (NTSC) or 8 screen lines (PAL).
3. After that each capacitor charges through the resistor in the controller. A higher resistance charges it more slowly.
4. Once per screen line, each counter whose capacitor is still below the fixed threshold goes up by 1.
5. When the capacitor passes the threshold, the counter stops and keeps its value until the next start.
6. Software reads the counters during the next vertical blanking, then starts again.

So a higher count means a higher resistance. The counters can wrap past 255, but the parts are chosen so that this does not happen within one picture.

Parts: the resistor should be linear, 470 kilohm (528 kilohm at most). The capacitor on the board is 0.047 microfarad. Full charge takes at most one picture (16.6 milliseconds).

Readings jump about a little; software should average several.

Source: HRM chapter 8, [Interpreting Proportional Controller Position][c8-pot], [Proportional Controller Registers][c8-potregs], [Potentiometer Specifications][c8-potspec]; HRM appendix E, [Proportional Controllers][e-prop] (7 or 8 lines).

!!! info "Not in the Commodore documents"
    A counter counts only while its pin is an input (OUT bit 0). The hold-empty time is counted from the write to POTGO, not from the top of the picture. With a mouse or digital joystick plugged in, the pin is charged through a pull-up and the counter stops after a few lines unless a button holds the pin low.

    Source: [WinUAE, inputdevice.cpp lines 3862 to 3977](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L3862-L3977).

The hold-empty time, checked: the manual says 7 screen lines on NTSC and 8 on PAL. WinUAE holds for 8 lines on both ([WinUAE, inputdevice.cpp line 487](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L487), [WinUAE, inputdevice.cpp lines 3862 to 3977](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L3862-L3977)); FS-UAE does the same ([FS-UAE, inputdevice.cpp line 491](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/inputdevice.cpp#L491), [FS-UAE, inputdevice.cpp line 3933](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/inputdevice.cpp#L3933)). A web search found no test on a real machine, only copies of the manual's text. This page uses the manual's 7 and 8.

The fire button bits, checked: WinUAE ([WinUAE, inputdevice.cpp lines 3980 to 4014](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/inputdevice.cpp#L3980-L4014)) and FS-UAE ([FS-UAE, inputdevice.cpp line 4015](https://github.com/FrodeSolheim/fs-uae/blob/686a84f43a398afa0ab3ed104c8ace49fd37b158/inputdevice.cpp#L4015)) read the left port's button on bit 6 and the right port's on bit 7, as chapter 8 and appendix F say.

Not known: the threshold voltage and the exact charge curve, so the count for a given resistance cannot be worked out from the manual. The Paula data sheet or a measurement would settle it.

## Light pen

- The light pen's "beam trigger" line is pin 6 of one port. On the A1000 it is the left port. On the A500, A2000 and A3000 it is the right port, and a jumper inside can move it to the left port.
- The "pen pressed to screen" switch is on pin 5 and is read like the middle mouse button (POTGOR).
- BPLCON0 bit 3 (LPEN) = 1 turns the light pen latch on.

With the latch on:

1. The latch is armed when vertical blanking ends (line 20).
2. When the beam passes the pen, the trigger pulse freezes the beam position registers VPOSR and VHPOSR.
3. If no trigger comes, they freeze at the end of the picture.
4. They are let go again at the end of the next vertical blanking (line 20).

While frozen, the registers do not show the running beam position.

| Register | Bits | Content |
|---|---|---|
| VPOSR `$DFF004` | 15 | Long picture / short picture |
| | 14-1 | Chip identity, not part of the position |
| | 0 | V8, highest bit of the line number |
| VHPOSR `$DFF006` | 15-8 | V7-V0, line number |
| | 7-0 | H8-H1, horizontal position |

Position steps: 1 screen line (2 lines of an interlaced picture), and 2 low-resolution dots across.

There is no bit that says "the pen triggered". The manual's way: read VPOSR and VHPOSR as one 32-bit value twice. If the two values differ, the registers are running and the pen has not triggered. If they are the same, mask off the top 15 bits and compare with `$10500` (line 261): a smaller value is the pen position; a larger one means no trigger.

Source: HRM chapter 8, [Reading a Light Pen][c8-pen], [Reading the Light Pen Registers][c8-penregs]; HRM appendix E, [Light Pen][e-pen].

Not known: the fixed delay between the trigger pulse and the frozen horizontal value, and the freeze line on PAL machines (the manual gives only the NTSC line 261). A test with a pulse on pin 6 at a known beam position would settle it.

## Sources

- Amiga Hardware Reference Manual, chapter 8 "Interface Hardware": [Controller Port Interface][c8-port], [Registers used with the controller port][c8-regs], [Reading Mouse/Trackball Controllers][c8-mouse], [Counter Limitations][c8-limits], [Mouse Buttons][c8-buttons], [Reading Digital Joystick Controllers][c8-joy], [Interpreting Proportional Controller Position][c8-pot], [Proportional Controller Registers][c8-potregs], [Potentiometer Specifications][c8-potspec], [Reading a Light Pen][c8-pen], [Reading the Light Pen Registers][c8-penregs], [Digital I/O on the Controller Port][c8-dio].
- Amiga Hardware Reference Manual, appendix A "Register Summary": [JOY0DAT, JOY1DAT][a-joy], [JOYTEST][a-joytest], [POT0DAT, POT1DAT][a-pot], [POTGO, POTGOR][a-potgo].
- Amiga Hardware Reference Manual, appendix E "I/O Connectors and Interfaces": [Joy Sticks][e-joy], [Game Controller Interface][e-game], [Mouse/Trackball][e-mouse], [Digital Joysticks][e-dig], [Fire Buttons][e-fire], [Proportional Controllers][e-prop], [Light Pen][e-pen].

[c8-port]: https://amigadev.grimore.org/Hardware_Manual_guide/node017d.html
[c8-regs]: https://amigadev.grimore.org/Hardware_Manual_guide/node017e.html
[c8-mouse]: https://amigadev.grimore.org/Hardware_Manual_guide/node017f.html
[c8-limits]: https://amigadev.grimore.org/Hardware_Manual_guide/node0181.html
[c8-buttons]: https://amigadev.grimore.org/Hardware_Manual_guide/node0182.html
[c8-joy]: https://amigadev.grimore.org/Hardware_Manual_guide/node0183.html
[c8-pot]: https://amigadev.grimore.org/Hardware_Manual_guide/node0186.html
[c8-potregs]: https://amigadev.grimore.org/Hardware_Manual_guide/node0187.html
[c8-potspec]: https://amigadev.grimore.org/Hardware_Manual_guide/node0188.html
[c8-pen]: https://amigadev.grimore.org/Hardware_Manual_guide/node0189.html
[c8-penregs]: https://amigadev.grimore.org/Hardware_Manual_guide/node018a.html
[c8-dio]: https://amigadev.grimore.org/Hardware_Manual_guide/node018b.html
[a-joy]: https://amigadev.grimore.org/Hardware_Manual_guide/node0038.html
[a-joytest]: https://amigadev.grimore.org/Hardware_Manual_guide/node0039.html
[a-pot]: https://amigadev.grimore.org/Hardware_Manual_guide/node003a.html
[a-potgo]: https://amigadev.grimore.org/Hardware_Manual_guide/node003b.html
[e-joy]: https://amigadev.grimore.org/Hardware_Manual_guide/node00ff.html
[e-game]: https://amigadev.grimore.org/Hardware_Manual_guide/node0109.html
[e-mouse]: https://amigadev.grimore.org/Hardware_Manual_guide/node010a.html
[e-dig]: https://amigadev.grimore.org/Hardware_Manual_guide/node010b.html
[e-fire]: https://amigadev.grimore.org/Hardware_Manual_guide/node010c.html
[e-prop]: https://amigadev.grimore.org/Hardware_Manual_guide/node010d.html
[e-pen]: https://amigadev.grimore.org/Hardware_Manual_guide/node010e.html
