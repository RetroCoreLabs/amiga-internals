# Keyboard

The Amiga keyboard has its own small processor. It scans the keys and sends one 8-bit code for each key going down and each key going up. The computer receives the codes through the serial register of CIA-A and answers each code with a short pulse.

How the keyboards of the machines look, and which key stands where, is on [Keyboard models](keyboard-models.md). What is printed on the keys in each country is on [Keyboards of the countries](keyboard-countries.md).

"HRM" is the Amiga Hardware Reference Manual. Its appendix G is the keyboard interface specification for the A1000, A500, A2000 and A3000. Sources are listed at the end.

## Wires

Four wires join keyboard and computer:

| Wire | Driven by | Notes |
|---|---|---|
| +5 V | computer | |
| Ground | | |
| KCLK (keyboard clock) | keyboard only | Open collector, pulled up at both ends. Goes to the CNT pin of CIA-A |
| KDAT (keyboard data) | keyboard and computer | Open collector, pulled up at both ends. Goes to the SP pin of CIA-A |

Both lines are high when nothing is being sent.

Connector pins, as listed in HRM appendix E (the A500 keyboard is inside the case and has no outside connector):

| Pin | A1000 (RJ11) | A2000, A3000 |
|---|---|---|
| 1 | +5 V | KCLK |
| 2 | KCLK | KDAT |
| 3 | KDAT | not connected |
| 4 | Ground | Ground |
| 5 | | +5 V |

Source: HRM appendix G, [first page][g-top]; HRM chapter 8, [The Keyboard][c8-kbd]; HRM appendix E, [Keyboard connector][e-kbd].

## One code on the wire

The KDAT line is active low: a high level (+5 V) is a 0 bit, a low level (0 V) is a 1 bit.

Sending one 8-bit code:

1. Both lines are high.
2. The keyboard puts the first data bit on KDAT.
3. About 20 microseconds later it pulls KCLK low.
4. KCLK stays low for about 20 microseconds, then goes high.
5. About 20 microseconds later the keyboard puts the next bit on KDAT.
6. Steps 3 to 5 repeat until 8 bits are sent. One bit takes about 60 microseconds, which is about 17,000 bits a second.
7. After the last KCLK pulse the keyboard lets KDAT go high.
8. The keyboard waits for the handshake from the computer.

Bit order: the code is turned one place to the left before sending, so the bits go out in the order 6, 5, 4, 3, 2, 1, 0, 7. Bit 7 (the up/down bit) is sent last.

```
KCLK  ‾‾‾‾‾\_/‾‾‾\_/‾‾‾\_/‾‾‾\_/‾‾‾\_/‾‾‾\_/‾‾‾\_/‾‾‾\_/‾‾‾‾‾‾‾‾‾
KDAT  ‾‾‾\_____X_____X_____X_____X_____X_____X_____X_____/‾‾‾‾‾‾‾
          bit 6  bit 5 bit 4 bit 3 bit 2 bit 1 bit 0 bit 7
```

Example: key B is code `$35` = 00110101. B going down is sent as the bits 0 1 1 0 1 0 1 0. B going up is `$B5` = 10110101, sent as 0 1 1 0 1 0 1 1. A 1 bit is a low level on KDAT.

Source: HRM appendix G, [Keyboard Communications][g-comm], [Keycodes][g-codes].

## How the computer receives it

- CIA-A's serial register is in input mode (control register A bit 6 = 0).
- Each rising edge of KCLK on the CNT pin shifts the level of KDAT on the SP pin into the shift register.
- After 8 clock pulses the byte is in the serial data register (`$BFEC01`) and CIA-A sets its serial interrupt bit (ICR bit 3). That gives interrupt level 2 (INTREQ bit 3) when enabled.

The byte in the serial data register holds wire levels, so it is upside down and turned. To get the key code: invert all 8 bits, then turn the byte one place to the right (bit 0 moves to bit 7).

| Step | B going down |
|---|---|
| Wire levels, first bit sent = bit 7 of the register | 1 0 0 1 0 1 0 1 = `$95` |
| All bits inverted | 0 1 1 0 1 0 1 0 = `$6A` |
| Turned one place right | 0 0 1 1 0 1 0 1 = `$35` |

Source: HRM chapter 8, [How the Keyboard Data is Received][c8-recv]; the 8520 input mode in HRM appendix F (see [8520 CIA](../chips/cia-8520/index.md)). The worked example follows from the bit order and the active-low line.

## Handshake

After the eighth bit the computer must pull KDAT low for a moment and let it go high again. The keyboard sends nothing more until it has seen this pulse.

- The keyboard must notice a pulse of 1 microsecond or longer.
- Software must hold the line low for at least 85 microseconds to work with every keyboard model.

The computer makes the pulse with CIA-A: it switches the serial register to output mode (control register A bit 6 = 1), which pulls the SP pin and so KDAT low, waits, and switches back to input mode (bit 6 = 0).

Source: HRM appendix G, [Keyboard Communications][g-comm]; HRM chapter 8, [How the Keyboard Data is Received][c8-recv].

!!! info "Not in the Commodore documents"
    The keyboard takes the handshake as done when control register A bit 6 of CIA-A goes from 1 back to 0, that is at the end of the low pulse.

    Source: [WinUAE, cia.cpp lines 992 to 1022](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/cia.cpp#L992-L1022).

Which edge of the pulse the keyboard waits for is not in the manual; it asks only that a pulse of 1 microsecond is noticed.

**Tested in an emulator** (PAL Amiga 500, one key pressed with nothing waiting, the serial direction bit of CIA-A watched):

| Kickstart | Line pulled low, after the key went down | Held low for |
|---|---|---|
| 1.3 | about 570 microseconds | about 480 microseconds |
| 3.1.4 | about 590 microseconds | about 740 microseconds |

The eight bits take about 480 microseconds of the first number; the rest is the interrupt and the system's own code. Both hold the line much longer than the 85 microseconds the manual asks for. So one key takes the line for about 1.0 to 1.3 milliseconds.

Keys pressed while the keyboard waits are kept in the keyboard: its processor has a type-ahead buffer of 10 key codes. When the buffer overflows it sends `$FA`.

Source: HRM chapter 8, [How the Keyboard Data is Received][c8-recv]; HRM appendix G, [Special Codes][g-special].

Not known: where `$FA` stands among the ten waiting codes, before them, after them, or in the place of the lost one. The keyboard processor's ROM program would settle it.

## Key codes

- A key code is 7 bits (`$00`-`$7F`).
- Bit 7 is the up/down bit: 0 = the key went down, 1 = the key went up. So "key up" is the key code plus `$80`.
- The codes say where a key sits, not what is printed on it. The print differs from country to country.

The table gives the print on the USA keyboard.

| Code | Key | Code | Key | Code | Key | Code | Key |
|---|---|---|---|---|---|---|---|
| `$00` | `` ` `` `~` | `$10` | Q | `$20` | A | `$30` | key cut out of the left Shift (international keyboards only) |
| `$01` | 1 `!` | `$11` | W | `$21` | S | `$31` | Z |
| `$02` | 2 `@` | `$12` | E | `$22` | D | `$32` | X |
| `$03` | 3 `#` | `$13` | R | `$23` | F | `$33` | C |
| `$04` | 4 `$` | `$14` | T | `$24` | G | `$34` | V |
| `$05` | 5 `%` | `$15` | Y | `$25` | H | `$35` | B |
| `$06` | 6 `^` | `$16` | U | `$26` | J | `$36` | N |
| `$07` | 7 `&` | `$17` | I | `$27` | K | `$37` | M |
| `$08` | 8 `*` | `$18` | O | `$28` | L | `$38` | `,` `<` |
| `$09` | 9 `(` | `$19` | P | `$29` | `;` `:` | `$39` | `.` `>` |
| `$0A` | 0 `)` | `$1A` | `[` `{` | `$2A` | `'` `"` | `$3A` | `/` `?` |
| `$0B` | `-` `_` | `$1B` | `]` `}` | `$2B` | key cut out of Return (international keyboards only) | `$3B` | spare |
| `$0C` | `=` `+` | `$1C` | spare | `$2C` | spare | `$3C` | number pad `.` |
| `$0D` | `\` `\|` | `$1D` | number pad 1 | `$2D` | number pad 4 | `$3D` | number pad 7 |
| `$0E` | spare | `$1E` | number pad 2 | `$2E` | number pad 5 | `$3E` | number pad 8 |
| `$0F` | number pad 0 | `$1F` | number pad 3 | `$2F` | number pad 6 | `$3F` | number pad 9 |

| Code | Key | Code | Key | Code | Key |
|---|---|---|---|---|---|
| `$40` | Space | `$50` | F1 | `$60` | Left Shift |
| `$41` | Backspace | `$51` | F2 | `$61` | Right Shift |
| `$42` | Tab | `$52` | F3 | `$62` | Caps Lock |
| `$43` | number pad Enter | `$53` | F4 | `$63` | Ctrl |
| `$44` | Return | `$54` | F5 | `$64` | Left Alt |
| `$45` | Esc | `$55` | F6 | `$65` | Right Alt |
| `$46` | Del | `$56` | F7 | `$66` | Left Amiga (on some keyboards with the Commodore sign; the same key) |
| `$47` | spare | `$57` | F8 | `$67` | Right Amiga |
| `$48` | spare | `$58` | F9 | | |
| `$49` | spare | `$59` | F10 | | |
| `$4A` | number pad `-` | `$5A` | number pad `(` | | |
| `$4B` | not given | `$5B` | number pad `)` | | |
| `$4C` | Cursor up | `$5C` | number pad `/` | | |
| `$4D` | Cursor down | `$5D` | number pad `*` | | |
| `$4E` | Cursor right | `$5E` | number pad `+` | | |
| `$4F` | Cursor left | `$5F` | Help | | |

Notes:

- Codes `$5A` to `$5E` exist only on the A500, A2000 and A3000 keyboards. The A1000 keyboard has 89 keys, the A500 and A2000 keyboards 94 (European versions 96).
- "Spare" means the place exists in the key matrix but no key is fitted.
- `$4B` and `$68`-`$77` are in neither list of the manual. Not known whether any Commodore keyboard sends them; the keyboard processor's ROM would settle it.
- On the USA keyboard the wide Return key and the wide left Shift key cover the places of `$2B` and `$30`.

Source: HRM appendix G, [Matrix Table][g-matrix]; HRM chapter 8, [codes 40-5F][c8-40], [codes 60-67][c8-60], [codes 00-3F][c8-00]; TRM chapter 1 (number of keys, the five new number pad keys).

## Caps Lock

Caps Lock sends a code only when it is pushed down, never when it is let go. The up/down bit tells the state of the light in the key instead:

- pushed and the light went on: `$62` (bit 7 = 0)
- pushed and the light went off: `$E2` (bit 7 = 1)

The keyboard itself turns the light on and off.

Source: HRM appendix G, [Caps Lock Key][g-caps].

## Special codes

These are full 8-bit codes with no up/down bit. They are sent in the same bit order as key codes.

| Code | Meaning |
|---|---|
| `$78` | Reset warning: Ctrl and both Amiga keys are held. Not sent by all keyboards |
| `$F9` | The last code was not received right. The next code is that same code sent again |
| `$FA` | The keyboard's buffer of waiting codes has overflowed |
| `$FB` | Not used (was: keyboard processor failure) |
| `$FC` | The keyboard's self-test failed |
| `$FD` | Start of the list of keys that were down at power-on |
| `$FE` | End of that list |
| `$FF` | Not used (was: interrupt) |

Source: HRM appendix G, [Special Codes][g-special]; HRM chapter 8, [F0-FF hex][c8-f0].

## Losing step and getting it back

The keyboard and the computer can get out of step: the keyboard has finished a code while the computer is still in the middle of one. Then no handshake comes.

1. If no handshake arrives within 143 milliseconds after the last clock pulse, the keyboard takes it that step is lost.
2. It sends a single 1 bit (KDAT low, one KCLK pulse) and waits 143 milliseconds for a handshake.
3. It repeats step 2 until a handshake comes.
4. The computer has by then received a wrong byte. Because the keyboard sent 1 bits and the up/down bit is last, that byte looks like a key going up, which does little harm.
5. The keyboard sends `$F9`.
6. The keyboard sends the lost code again.

The computer cannot tell that step was lost; only the keyboard can.

Source: HRM appendix G, [Out-of-Sync Condition][g-sync].

## Power-up sequence

The same sequence runs when the computer is switched on with the keyboard plugged in, when a keyboard is plugged into a running computer, and after a keyboard reset.

1. Self-test: ROM checksum, a simple RAM test, a test of the watchdog timer.
2. Get in step: send single 1 bits, one every 143 milliseconds, until a handshake comes. This can go on for minutes while the computer starts. A keyboard plugged into a running computer needs at most 8 clocks. No `$F9` is sent after this kind of getting in step.
3. If the self-test failed: send `$FC`, do not wait for a handshake, and blink the Caps Lock light for ever in bursts, about one burst a second: 1 blink = ROM checksum, 2 = RAM, 3 = watchdog timer, 4 = a short between two row lines or one of the seven special keys (the manual says this fourth test is not built).
4. If the self-test passed: send `$FD`, then a key-down code for each key that is held (most often none), then `$FE`.
5. Turn the Caps Lock light off. Normal work starts.

The usual stream after power-on is therefore: one wrong byte from getting in step, `$FD`, `$FE`.

Source: HRM appendix G, [Power-Up Sequence][g-power].

Not known: how long the self-test takes. A measurement of KCLK from power-on to the first single bit would settle it.

On a keyboard with its own cable a RESET instruction in the computer does not start this sequence: none of the four wires carries a reset to the keyboard (see "Wires"). So a program must not wait for `$FD` and `$FE` after a RESET instruction. This follows from the list of wires. Not known for the A600 and A1200, where the keyboard processor sits on the main board; their schematics would settle it.

## Reset warning and keyboard reset

The user asks for a reset by holding Ctrl and both Amiga keys.

Keyboards with reset warning (some A1000 and A2000 keyboards):

1. The keyboard finishes whatever it was sending.
2. It sends `$78`. The computer must give the normal handshake. If it does not, the keyboard goes straight to the hard reset.
3. It sends `$78` a second time. The computer must pull KDAT low within 250 milliseconds. If it does not, hard reset.
4. The computer now has up to 10 seconds to finish its work (for example disk writes) while it keeps KDAT low.
5. When the computer lets KDAT go high, or when the 10 seconds are over, the keyboard does the hard reset.

Hard reset (all keyboards except the A500's):

1. The keyboard pulls KCLK low and starts a 500 millisecond timer.
2. When at least one of the three keys is let go and the 500 milliseconds have passed, the keyboard lets KCLK go high.
3. A circuit on the main board sees the 500 millisecond low level on KCLK and resets the computer.
4. The keyboard jumps to its own start: it runs the power-up sequence again, with `$FD` and `$FE`.

The A500 has a hard-wired reset from the three keys instead. Its keyboard does not send the reset warning.

Source: HRM appendix G, [Reset Warning][g-warn], [Hard Reset][g-hard]; TRM, list of A500 differences.

## Traps when sending keys to a program

These matter to anyone who feeds keys from a machine, a test or an emulator.

- **Wait for the handshake, not for a fixed time.** The keyboard holds 10 codes and one typed letter is two codes, so more than about five letters sent at once to a program that is busy are lost and give `$FA`.
- **Shift is a key like the others.** For a capital letter: Shift down, letter down, letter up, Shift up. When the user holds Shift while text is being typed for them, that Shift must first go up.
- **Caps Lock changes typed text.** The keyboard sends only the state of the light, the system does the rest.
- **The byte in the serial register is upside down and turned.** Code `$00` (the key left of 1) arrives as `$FF`.

The first point was tested in an emulator: ten letters typed at a program that did not answer for one second all arrived when the sender waited for the keyboard to be empty, and `$FA` came when it did not.

## Keys that can be told apart

The keys are wired as a grid of rows and columns (the grid is on the [keyboard processor](../chips/keyboard-controller/index.md) page). With three keys held on the corners of a rectangle in the grid, a fourth key seems pressed too.

- The A1000 keyboard sends the false fourth key.
- From the A500 on, the keyboard processor sees the simple cases and sends nothing until one of the keys is let go.
- Seven keys are wired on their own and never take part in this: Ctrl, both Shift keys, both Alt keys, both Amiga keys.

Source: HRM chapter 8, [Limitations of the Keyboard][c8-limits].

## Sources

- Amiga Hardware Reference Manual, appendix G "Keyboard Interface": [first page][g-top], [Keyboard Communications][g-comm], [Keycodes][g-codes], [Caps Lock Key][g-caps], [Out-of-Sync Condition][g-sync], [Power-Up Sequence][g-power], [Reset Warning][g-warn], [Hard Reset][g-hard], [Matrix Table][g-matrix], [Special Codes][g-special].
- Amiga Hardware Reference Manual, chapter 8 "Interface Hardware": [The Keyboard][c8-kbd], [How the Keyboard Data is Received][c8-recv], [raw key codes 00-3F][c8-00], [40-5F][c8-40], [60-67][c8-60], [F0-FF][c8-f0], [Limitations of the Keyboard][c8-limits].
- Amiga Hardware Reference Manual, appendix E: [Keyboard connector][e-kbd].
- Commodore Amiga A500/A2000 Technical Reference Manual, 1987, chapter 1 ("Extra keys on the keyboard", list of A500 differences). [Text of the scan on archive.org][trm].

[g-top]: https://amigadev.grimore.org/Hardware_Manual_guide/node0172.html
[g-comm]: https://amigadev.grimore.org/Hardware_Manual_guide/node0173.html
[g-codes]: https://amigadev.grimore.org/Hardware_Manual_guide/node0174.html
[g-caps]: https://amigadev.grimore.org/Hardware_Manual_guide/node0175.html
[g-sync]: https://amigadev.grimore.org/Hardware_Manual_guide/node0176.html
[g-power]: https://amigadev.grimore.org/Hardware_Manual_guide/node0177.html
[g-warn]: https://amigadev.grimore.org/Hardware_Manual_guide/node0178.html
[g-hard]: https://amigadev.grimore.org/Hardware_Manual_guide/node0179.html
[g-matrix]: https://amigadev.grimore.org/Hardware_Manual_guide/node017a.html
[g-special]: https://amigadev.grimore.org/Hardware_Manual_guide/node017b.html
[c8-kbd]: https://amigadev.grimore.org/Hardware_Manual_guide/node0197.html
[c8-recv]: https://amigadev.grimore.org/Hardware_Manual_guide/node0198.html
[c8-00]: https://amigadev.grimore.org/Hardware_Manual_guide/node019a.html
[c8-40]: https://amigadev.grimore.org/Hardware_Manual_guide/node019b.html
[c8-60]: https://amigadev.grimore.org/Hardware_Manual_guide/node019c.html
[c8-f0]: https://amigadev.grimore.org/Hardware_Manual_guide/node019d.html
[c8-limits]: https://amigadev.grimore.org/Hardware_Manual_guide/node019e.html
[e-kbd]: https://amigadev.grimore.org/Hardware_Manual_guide/node00f7.html
[trm]: https://archive.org/download/CommodoreAmigaA500A2000TechnicalReferenceManual/Commodore%20Amiga%20A500-A2000%20Technical%20Reference%20Manual_text.pdf
