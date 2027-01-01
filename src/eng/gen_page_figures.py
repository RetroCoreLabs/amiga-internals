#!/usr/bin/env python3
"""Draws the pictures of the hardware pages: src/docs/assets/figures/*.svg.

Run from anywhere:   python3 src/eng/gen_page_figures.py          (writes the files)
                     python3 src/eng/gen_page_figures.py --check  (fails when a file is behind)

The colours mean the same in every picture: blue the processor, teal chips, green memory, purple disks,
magenta what leaves the computer, grey the parts on the board between them. The facts in the pictures are
sourced on the pages that show them.
"""
import os

from svg_figure import COLOURS, INK, SOFT, Figure, ask, board, pins, plug, run, square, step, wave

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs", "assets", "figures"))


def sound_path():
    f = Figure("sound-path", 960, 560, "The way of a sound, from memory to the plug",
               "Agnus fetches samples from chip memory for the four channels of Paula, or the processor writes them. On the A500 "
               "channels 0 and 3 leave on pin 31, left, and channels 1 and 2 on pin 30, right. Each side passes a filter on the "
               "board and ends at an audio plug. The line of the power light switches both filters.")
    f.card(28, 72, 200, 172, "green", "Chip memory", ["the samples,", "8 bits each"], centre=True)
    for i, (value, high) in enumerate(((12, 1), (58, 1), (90, 1), (71, 1), (30, 1), (52, 1), (80, 1), (38, 1))):
        f.parts.append(f'<rect x="{52 + i * 19.5}" y="{232 - value * 0.6:.1f}" width="15" height="{value * 0.6:.1f}" rx="2" fill="{COLOURS["green"][1]}"/>')
    f.arrow([(128, 244), (128, 292)], "green", "one word per channel", (140, 266), anchor="start", size=13)
    f.text(140, 283, "in each screen line", 13, COLOURS["green"][1], 600)
    f.card(28, 296, 200, 80, "teal", "Agnus", ["address and memory access"], centre=True)
    f.arrow([(228, 336), (292, 336)], "teal")
    f.card(28, 440, 200, 80, "blue", "68000", ["or writes AUDxDAT itself"], centre=True)
    f.arrow([(228, 480), (260, 480), (260, 372), (292, 372)], "blue")

    f.rect(296, 72, 290, 370, "teal", radius=12, shadow=True)
    f.parts.append(f'<path d="M296 104V84a12 12 0 0 1 12 -12H574a12 12 0 0 1 12 12V104z" fill="{COLOURS["teal"][1]}"/>')
    f.text(441, 94, "Paula", 16, "#FFFFFF", 700, "middle")
    rows = [(0, 2), (3, 3), (1, 1), (2, 4)]
    for i, (channel, turns) in enumerate(rows):
        y = 118 + i * 74 + (14 if i > 1 else 0)
        f.rect(312, y, 258, 64, "teal", fill="#FFFFFF")
        f.text(324, y + 26, f"Channel {channel}", 14.5, weight=700)
        f.text(324, y + 46, "period, volume", 13, SOFT)
        wave(f, 440, y + 12, 118, 40, "teal", turns, steps=26 + turns * 4)
    # The two channels of one side join in front of the pin.
    for top, side, pin in ((118, "left", "pin 31"), (280, "right", "pin 30")):
        f.parts.append(f'<path d="M570 {top + 32}H602V{top + 106}H570" fill="none" stroke="{COLOURS["teal"][1]}" stroke-width="2.6"/>')
        f.arrow([(602, top + 69), (668, top + 69)], "teal", pin, (634, top + 60), size=13)

    f.card(672, 145, 140, 84, "grey", "Filter, left", ["cuts high tones"], centre=True)
    f.card(672, 307, 140, 84, "grey", "Filter, right", ["cuts high tones"], centre=True)
    f.arrow([(812, 187), (846, 187)], "magenta")
    f.arrow([(812, 349), (846, 349)], "magenta")
    plug(f, 882, 187, "magenta", "Left", "audio plug")
    plug(f, 882, 349, "magenta", "Right", "audio plug")
    f.card(612, 460, 320, 80, "teal", "CIA-A, port line PA1", ["power light, and part of the filter in or out"], centre=True)
    f.arrow([(742, 460), (742, 395)], "teal", dashed=True)
    f.parts.append(f'<path d="M742 307V233" stroke="{COLOURS["teal"][1]}" stroke-width="2.6" stroke-dasharray="7 5" marker-end="url(#a-teal)"/>')
    f.text(441, 470, "Channels to the sides as on the A500.", 13.5, SOFT, 400, "middle")
    return f


def floppy_path():
    f = Figure("floppy-path", 960, 600, "How the Amiga reaches a floppy drive",
               "The processor drives motor, side and step through CIA-B port B. The drive answers through CIA-A port A and "
               "the FLAG pin of CIA-B. The bits of the track go between the drive and Paula, and Agnus moves them to and "
               "from chip memory.")
    strong = COLOURS["purple"][1]
    f.card(28, 226, 170, 128, "blue", "68000", ["gives the orders,", "looks at the answers,", "unpacks the track"], centre=True)
    f.card(270, 72, 260, 122, "teal", "CIA-B port B, $BFD100", ["motor, select, side,", "direction, step"], centre=True, size=14.5)
    f.card(270, 226, 260, 100, "teal", "CIA-A port A, $BFE001", ["ready, track 0,", "write protect, disk change"], centre=True)
    f.card(270, 356, 260, 80, "teal", "CIA-B, FLAG pin", ["index pulse, once a turn"], centre=True)
    f.arrow([(113, 226), (113, 133), (266, 133)], "blue", "orders", (190, 124))
    f.arrow([(270, 276), (202, 276)], "teal", "answers", (236, 266), size=13)
    f.arrow([(270, 396), (113, 396), (113, 358)], "teal", "interrupt", (190, 387), size=13)

    # The drive with a disk in it, seen from above.
    f.rect(620, 72, 312, 364, "purple", radius=14, shadow=True, fill="#FFFFFF")
    f.parts.append(f'<path d="M620 104V86a14 14 0 0 1 14 -14H918a14 14 0 0 1 14 14V104z" fill="{strong}"/>')
    f.text(776, 94, "Drive 0 to 3", 16, "#FFFFFF", 700, "middle")
    f.parts.append(f'<circle cx="776" cy="258" r="128" fill="#4A4458" filter="url(#sh)"/>')
    for r in range(56, 125, 10):
        f.parts.append(f'<circle cx="776" cy="258" r="{r}" fill="none" stroke="#8E86A3" stroke-width="1.2"/>')
    f.parts.append(f'<circle cx="776" cy="258" r="106" fill="none" stroke="#FFB300" stroke-width="4"/>'
                   f'<circle cx="776" cy="258" r="40" fill="#CFD8DC" stroke="{INK}" stroke-width="1.5"/>'
                   f'<rect x="768" y="250" width="16" height="16" rx="2" fill="{INK}"/>'
                   f'<rect x="792" y="266" width="7" height="16" rx="2" fill="{INK}"/>')
    # The head on its arm, over the bright track.
    f.parts.append(f'<rect x="768" y="352" width="16" height="66" rx="3" fill="#90A4AE" stroke="{INK}" stroke-width="1.2"/>'
                   f'<rect x="762" y="352" width="28" height="22" rx="4" fill="#FFB300" stroke="{INK}" stroke-width="1.5"/>')
    f.text(752, 420, "the head", 13.5, INK, 600, "end")
    f.arrow([(530, 133), (616, 133)], "teal")
    f.arrow([(620, 276), (534, 276)], "purple")
    f.arrow([(620, 396), (534, 396)], "purple")

    f.card(620, 494, 312, 82, "teal", "Paula", ["DSKLEN  DSKBYTR  DSKSYNC  ADKCON"], centre=True, size=13.5)
    f.arrow([(740, 436), (740, 490)], "purple", "read bits", (730, 468), anchor="end")
    f.arrow([(812, 494), (812, 440)], "teal", "write bits", (822, 468), anchor="start")
    f.card(270, 494, 260, 82, "teal", "Agnus", ["DSKPT, memory access"], centre=True)
    f.arrow([(534, 535), (616, 535)], "teal", "words", (575, 525), both=True)
    f.card(28, 494, 170, 82, "green", "Chip memory", ["the raw track"], centre=True)
    f.arrow([(202, 535), (266, 535)], "green", both=True)
    return f


def site_map():
    f = Figure("site-map", 960, 520, "How the pages hang together",
               "A machine has a board. The board leads to its chip set, the chips and their versions, to the components with "
               "their file formats, and to the expansion.")
    f.card(28, 212, 200, 111, "blue", "Machines", ["A1000, A500, A2000,", "A600, A1200,", "A3000, A4000"], centre=True)
    f.card(276, 212, 210, 111, "grey", "Board of one model", ["revisions, memory map,", "clocks, ports"], centre=True)
    f.arrow([(228, 268), (272, 268)], "blue")
    f.card(540, 72, 180, 90, "teal", "Chip sets", ["OCS, ECS, AGA,", "PAL and NTSC"], centre=True)
    f.card(752, 72, 180, 90, "teal", "Chips", ["Agnus, Denise, Paula,", "CIA, Gary, Gayle ..."], centre=True, size=13.5)
    f.card(752, 192, 180, 90, "teal", "Versions of a chip", ["part numbers and", "what differs"], centre=True)
    f.card(540, 312, 180, 90, "magenta", "Components", ["floppy drive, keyboard,", "mouse, ports, sound"], centre=True, size=13.5)
    f.card(752, 312, 180, 90, "purple", "File formats", ["ADF, DMS, IPF, HDF,", "Kickstart ROM"], centre=True)
    f.card(540, 422, 180, 70, "grey", "Expansion", ["Zorro, PCMCIA, cards"], centre=True, size=13.5)
    for y in (117, 357, 457):
        f.arrow([(486, 268), (513, 268), (513, y), (536, y)], "grey")
    f.arrow([(720, 117), (748, 117)], "teal")
    f.arrow([(842, 162), (842, 188)], "teal")
    f.arrow([(720, 357), (748, 357)], "magenta")
    return f


def blitter_path():
    f = Figure("blitter-path", 960, 400, "The way of a word through the blitter",
               "Source A passes the first and last word masks and a shift, source B a shift, source C nothing. The logic function "
               "joins the three. The result passes the fill step, sets the zero flag and goes to destination D.")
    for i, name in enumerate("ABC"):
        f.card(28, 72 + i * 104, 150, 84, "green", "Source " + name, ["one word"], centre=True)
    f.card(224, 72, 150, 84, "teal", "Masks", ["first and last word"], centre=True, size=13.5)
    f.card(420, 72, 150, 84, "teal", "Shift", ["by ASH"], centre=True)
    f.card(420, 176, 150, 84, "teal", "Shift", ["by BSH"], centre=True)
    f.arrow([(178, 114), (220, 114)], "green")
    f.arrow([(374, 114), (416, 114)], "teal")
    f.arrow([(178, 218), (416, 218)], "green")
    f.arrow([(178, 322), (612, 322)], "green")
    f.card(616, 72, 140, 292, "teal", "Logic function", ["LF7-0", "", "one bit of A,", "one bit of B,", "one bit of C", "give one bit"], centre=True)
    f.arrow([(570, 114), (612, 114)], "teal")
    f.arrow([(570, 218), (612, 218)], "teal")
    f.card(800, 72, 132, 72, "orange", "Zero flag", ["all bits 0?"], centre=True)
    f.card(800, 182, 132, 72, "teal", "Fill", ["if turned on"], centre=True)
    f.card(800, 292, 132, 72, "green", "Destination D", ["one word"], centre=True)
    f.arrow([(756, 218), (796, 218)], "teal")
    f.arrow([(866, 182), (866, 148)], "teal")
    f.arrow([(866, 254), (866, 288)], "teal")
    return f


def denise_path():
    f = Figure("denise-path", 960, 470, "From words to dots",
               "Agnus writes bitplane and sprite words to Denise. Shift registers turn them into dots, the bitplanes are delayed "
               "for scrolling, then priority and collision, the colour table and the red, green and blue pins.")
    f.card(28, 72, 262, 124, "teal", "Agnus writes the words", ["BPLxDAT for bitplanes,", "SPRxDATA and SPRxDATB", "for sprites"], centre=True)
    f.card(349, 72, 262, 124, "teal", "Shift registers", ["one bit per dot"], centre=True)
    f.cells(368, 146, 28, 32, [(b, "teal" if b == "1" else "grey", 1) for b in "10110010"], 14)
    f.card(670, 72, 262, 124, "teal", "Scroll delay", ["BPLCON1"], centre=True)
    for k, x in ((0, 712), (1, 740)):
        f.cells(x, 140 + k * 26, 28, 18, [("", "grey" if k == 0 else "teal", 1)] * 5, 13)
    f.card(670, 246, 262, 90, "teal", "Priority and collision", ["which object is in front", "at this dot"], centre=True)
    f.card(349, 246, 262, 90, "teal", "Colour table", ["hold-and-modify and", "half-bright, if on"], centre=True)
    f.rect(28, 246, 262, 90, "magenta", shadow=True, fill="#FFFFFF")
    for x, colour, name in ((76, "#C62828", "R"), (159, "#2E7D32", "G"), (242, "#1565C0", "B")):
        f.parts.append(f'<circle cx="{x}" cy="278" r="19" fill="{colour}"/>')
        f.text(x, 283, name, 15, "#FFFFFF", 700, "middle")
    f.text(159, 322, "red, green and blue pins", 14, anchor="middle")
    f.card(670, 376, 262, 69, "teal", "CLXDAT", ["what has touched what"], centre=True)
    f.arrow([(290, 134), (345, 134)], "teal")
    f.arrow([(611, 134), (666, 134)], "teal")
    f.arrow([(801, 196), (801, 242)], "teal")
    f.arrow([(670, 291), (615, 291)], "teal")
    f.arrow([(349, 291), (294, 291)], "magenta")
    f.arrow([(801, 336), (801, 372)], "teal")
    return f


def sprite_flow():
    f = Figure("sprite-flow", 960, 520, "What one sprite channel does during a picture",
               "The pointer is loaded in the vertical blank. Two words go to the position and control registers. From the start line "
               "on two data words are fetched in each line. At the stop line two new control words are fetched.")
    step(f, 60, 72, 250, 62, "teal", ["Vertical blank:", "the pointer is loaded"], 1)
    step(f, 60, 170, 250, 62, "teal", ["Fetch 2 words", "SPRxPOS, SPRxCTL: disarmed"], 2, 14)
    ask(f, 60, 268, 250, 50, ["Line = VSTART?"])
    step(f, 60, 354, 250, 62, "green", ["Each line: fetch 2 words", "SPRxDATA, SPRxDATB: armed"], 3, 14)
    ask(f, 60, 452, 250, 50, ["Line = VSTOP?"])
    f.arrow([(185, 134), (185, 166)], "teal")
    f.arrow([(185, 232), (185, 264)], "teal")
    f.arrow([(185, 318), (185, 350)], "orange", "yes", (195, 338), anchor="start")
    f.arrow([(185, 416), (185, 448)], "green")
    f.arrow([(310, 293), (360, 293), (360, 250), (240, 250), (240, 264)], "orange", "no: next line", (370, 276), anchor="start")
    f.arrow([(310, 477), (360, 477), (360, 385), (314, 385)], "orange", "no: next line", (370, 436), anchor="start")
    f.arrow([(60, 477), (30, 477), (30, 208), (56, 208)], "orange", "yes", (38, 440), anchor="start")
    # The picture on the screen, with the lines in which each step happens.
    f.parts.append(f'<rect x="520" y="72" width="412" height="430" rx="18" fill="#37474F" filter="url(#sh)"/>'
                   f'<rect x="540" y="92" width="372" height="390" rx="8" fill="#0D47A1"/>')
    f.parts.append('<rect x="540" y="92" width="372" height="44" rx="8" fill="#1B2631"/>')
    f.text(726, 119, "vertical blank: 1, then 2", 14, "#FFFFFF", 600, "middle")
    shape = ["0011111100", "0111111110", "1110110111", "1111111111", "1111111111", "1101111011", "1110000111", "0111111110", "0011111100"]
    for r, row in enumerate(shape):
        for c, bit in enumerate(row):
            if bit == "1":
                f.parts.append(f'<rect x="{640 + c * 17}" y="{210 + r * 17}" width="17" height="17" fill="#FFB300"/>')
    for y, name in ((210, "VSTART"), (363, "VSTOP")):
        f.parts.append(f'<path d="M548 {y}H904" stroke="#FFFFFF" stroke-width="1.8" stroke-dasharray="6 5"/>')
        f.text(552, y - 8, name, 14, "#FFFFFF", 700)
    f.text(552, 292, "3 in every", 14, "#FFFFFF", 600)
    f.text(552, 311, "line here", 14, "#FFFFFF", 600)
    f.text(552, 388, "2 again: a new place for this channel", 14, "#FFFFFF", 600)
    return f


def paula_disk():
    f = Figure("paula-disk", 960, 480, "The way of a word through the disk part of Paula",
               "Reading: pulses from the drive give a bit clock and fill a shift register; the bits are compared with DSKSYNC, shown "
               "a byte at a time in DSKBYTR and put in a buffer that Agnus empties into chip memory. Writing goes back through the "
               "buffer and a send register.")
    f.card(28, 72, 130, 380, "purple", "Drive", centre=True)
    f.parts.append(f'<circle cx="93" cy="262" r="52" fill="#4A4458"/><circle cx="93" cy="262" r="38" fill="none" stroke="#FFB300" stroke-width="3"/>'
                   f'<circle cx="93" cy="262" r="17" fill="#CFD8DC" stroke="{INK}" stroke-width="1.3"/>')
    f.card(232, 72, 190, 111, "teal", "Bit clock", ["from the pulses,", "2 or 4 microseconds"], centre=True, size=13.5)
    f.card(466, 72, 190, 111, "teal", "Shift register", ["16 bits"], centre=True)
    f.cells(481, 142, 20, 24, [(b, "teal" if b == "1" else "grey", 1) for b in "01000100"], 13)
    f.card(722, 72, 210, 111, "teal", "Buffer", ["3 words"], centre=True)
    f.cells(737, 142, 60, 24, [("word", "teal", 1)] * 3, 13)
    f.arrow([(158, 127), (228, 127)], "purple", "DKRD*", (193, 117), size=13)
    f.arrow([(422, 127), (462, 127)], "teal")
    f.arrow([(656, 127), (718, 127)], "teal")
    f.card(232, 236, 190, 72, "teal", "DSKBYTR", ["one byte"], centre=True)
    f.card(466, 236, 190, 90, "teal", "Compare", ["with DSKSYNC,", "at every bit"], centre=True)
    f.arrow([(500, 183), (500, 208), (327, 208), (327, 232)], "teal")
    f.arrow([(561, 183), (561, 232)], "teal")
    f.card(722, 236, 210, 72, "teal", "Agnus", ["3 slots in a line"], centre=True)
    f.card(722, 380, 210, 72, "green", "Chip memory", ["the raw track"], centre=True)
    f.arrow([(850, 187), (850, 232)], "teal", both=True)
    f.arrow([(827, 312), (827, 376)], "green", both=True)
    f.card(466, 380, 190, 72, "teal", "Send register", ["16 bits"], centre=True)
    f.arrow([(750, 183), (750, 210), (689, 210), (689, 416), (660, 416)], "teal")
    f.arrow([(466, 416), (162, 416)], "teal", "DKWD*, DKWE", (314, 406))
    return f


def clock_tree():
    f = Figure("clock-tree", 960, 510, "One crystal, all the clocks",
               "The crystal divided by four gives the processor clock 7M, by eight the colour clock C1. C3 is C1 moved a quarter "
               "later, CDAC is 7M moved 90 degrees. The 68000 makes the E clock for the CIA timers.")
    f.card(28, 72, 190, 410, "grey", "Crystal", ["28.63636 MHz", "on NTSC machines", "", "28.37516 MHz", "on PAL machines"], centre=True)
    square(f, 45, 280, 34, 10, [1, 0] * 8, "grey")
    rows = [("7M, processor clock", "crystal / 4", [1, 1, 0, 0] * 4), ("CDAC", "7M moved 90 degrees", None),
            ("C1, colour clock (CCK)", "crystal / 8", [1, 1, 1, 1, 0, 0, 0, 0] * 2),
            ("C3 (CCKQ)", "C1 moved 90 degrees later", [0, 0, 1, 1, 1, 1, 0, 0] * 2)]
    for i, (name, how, levels) in enumerate(rows):
        y = 72 + i * 108
        f.rect(290, y, 258, 86, "grey", shadow=True)
        f.text(304, y + 24, name, 15, weight=700)
        f.text(304, y + 44, how, 13.5, SOFT)
        if levels:
            square(f, 304, y + 55, 20, 14, levels, "grey")
    f.arrow([(218, 115), (286, 115)], "grey", "/ 4", (250, 105))
    f.arrow([(218, 331), (286, 331)], "grey", "/ 8", (250, 321))
    f.arrow([(419, 158), (419, 176)], "grey")
    f.arrow([(419, 374), (419, 392)], "grey")
    f.card(610, 72, 126, 86, "blue", "68000", ["makes E"], centre=True)
    f.card(806, 72, 126, 86, "teal", "CIA-A, CIA-B", ["timers"], centre=True)
    f.arrow([(548, 115), (606, 115)], "grey")
    f.arrow([(736, 115), (802, 115)], "blue", "E clock", (770, 105), size=13)
    f.text(770, 136, "7M / 10", 13, COLOURS["blue"][1], 600, "middle")
    f.card(610, 180, 322, 302, "teal", "Agnus, Denise, Paula", ["the custom chips"], centre=True)
    for y in (223, 331, 439):
        f.arrow([(548, y), (606, y)], "grey")
    f.rect(640, 290, 262, 82, "teal", fill="#FFFFFF")
    f.text(771, 324, "Line counter in Agnus", 15, anchor="middle", weight=700)
    f.text(771, 348, "one step per colour clock", 14, anchor="middle")
    f.arrow([(610, 331), (636, 331)], "teal")
    return f


def interrupt_path():
    f = Figure("interrupt-path", 960, 560, "The path of an interrupt",
               "Agnus and Paula's own sources go straight into Paula. CIA-A and expansion cards share the INT2 line, CIA-B and "
               "expansion cards the INT6 line. Paula masks them and gives the 68000 the highest level.")
    f.card(28, 72, 230, 72, "teal", "Agnus", ["blitter, copper, vertical blank"], centre=True, size=13.5)
    for y, cia, line in ((186, "CIA-A", "INT2*"), (376, "CIA-B", "INT6*")):
        step(f, 28, y, 230, 52, "teal", [cia + " IRQ"])
        step(f, 28, y + 80, 230, 52, "grey", ["Expansion " + line])
        f.rect(330, y, 92, 132, "red", shadow=True, fill=COLOURS["red"][1])
        f.text(376, y + 62, line, 17, "#FFFFFF", 700, "middle")
        f.text(376, y + 84, "line", 14, "#FFFFFF", 400, "middle")
        f.arrow([(258, y + 26), (326, y + 26)], "teal")
        f.arrow([(258, y + 106), (326, y + 106)], "grey")
        f.arrow([(422, y + 66), (492, y + 66)], "red")
    f.arrow([(258, 108), (492, 108)], "teal")
    f.rect(496, 72, 250, 460, "teal", radius=12, shadow=True)
    f.parts.append(f'<path d="M496 104V84a12 12 0 0 1 12 -12H734a12 12 0 0 1 12 12V104z" fill="{COLOURS["teal"][1]}"/>')
    f.text(621, 94, "Paula", 16, "#FFFFFF", 700, "middle")
    inner = [(122, ["Own sources", "serial, disk, sound"]), (222, ["INTREQ", "who has asked"]),
             (322, ["AND INTENA", "who may ask, and the master bit"]), (422, ["Highest level wins", "one number, 1 to 6"])]
    for i, (y, lines) in enumerate(inner):
        f.rect(512, y, 218, 68, "teal", fill="#FFFFFF")
        f.text(621, y + 29, lines[0], 14.5, anchor="middle", weight=700)
        f.text(621, y + 50, lines[1], 13.5, SOFT, anchor="middle")
        if i:
            f.arrow([(621, y - 32), (621, y - 4)], "teal")
    pins(f, 818, 400, 114, 112, "blue")
    f.card(818, 400, 114, 112, "blue", "68000", ["takes the", "interrupt"], centre=True)
    f.arrow([(730, 456), (805, 456)], "red")
    f.text(777, 440, "IPL0*", 13, COLOURS["red"][1], 600, "middle")
    f.text(777, 478, "to", 13, COLOURS["red"][1], 600, "middle")
    f.text(777, 495, "IPL2*", 13, COLOURS["red"][1], 600, "middle")
    return f


def slot_choice():
    f = Figure("slot-choice", 960, 560, "Who gets the slot",
               "Refresh, disk, sound, sprites and bitplanes come first, then the copper, then the blitter, unless the processor has "
               "waited three slots and BLTPRI is 0, and last the processor.")
    step(f, 50, 66, 330, 38, "grey", ["A slot begins"])
    ask(f, 50, 132, 330, 72, ["Refresh, disk, sound, sprite", "or bitplane wants it?"])
    ask(f, 50, 240, 330, 58, ["Copper wants it?"])
    ask(f, 50, 334, 330, 58, ["Blitter wants it?"])
    ask(f, 440, 328, 250, 70, ["Processor has waited", "3 slots and BLTPRI = 0?"], 14)
    step(f, 742, 138, 190, 60, "green", ["That fetch", "gets the slot"], 1)
    step(f, 742, 239, 190, 60, "teal", ["Copper", "gets the slot"], 2)
    step(f, 742, 333, 190, 60, "teal", ["Blitter", "gets the slot"], 3)
    step(f, 470, 462, 190, 60, "blue", ["Processor", "gets the slot"], 4)
    f.arrow([(215, 104), (215, 128)], "grey")
    for a, b in ((204, 236), (298, 330)):
        f.arrow([(215, a), (215, b)], "orange", "no", (225, a + 20), anchor="start")
    f.arrow([(380, 168), (738, 168)], "orange", "yes", (404, 158))
    f.arrow([(380, 269), (738, 269)], "orange", "yes", (404, 259))
    f.arrow([(380, 363), (436, 363)], "orange", "yes", (404, 353))
    f.arrow([(690, 363), (738, 363)], "orange", "no", (712, 353))
    f.arrow([(565, 398), (565, 458)], "orange", "yes", (575, 430), anchor="start")
    f.arrow([(215, 392), (215, 492), (466, 492)], "orange", "no", (225, 424), anchor="start")
    return f


def reset_kinds():
    f = Figure("reset-kinds", 960, 540, "Three ways to a reset",
               "Power-on and the keyboard pull the reset line of the board, which restarts the 68000 and resets the chips. The RESET "
               "instruction resets only the chips, drives and cards. Then OVL reads high and the ROM is at address zero.")
    f.card(28, 72, 280, 90, "red", "Power-on", ["the reset line is low", "for about 1 second"], centre=True)
    f.card(340, 72, 280, 90, "red", "Keyboard reset", ["Ctrl and both Amiga keys"], centre=True)
    f.card(652, 72, 280, 90, "blue", "68000 RESET instruction", ["the reset line is low for", "about 17 microseconds"], centre=True)
    f.rect(28, 208, 592, 46, "red", shadow=True, fill=COLOURS["red"][1])
    f.text(324, 237, "Reset line of the board, RST", 16, "#FFFFFF", 700, "middle")
    f.arrow([(168, 162), (168, 204)], "red")
    f.arrow([(480, 162), (480, 204)], "red")
    f.card(28, 304, 280, 90, "blue", "68000 restarts", ["reads the addresses at", "$000000 and $000004"], centre=True)
    f.card(340, 304, 592, 90, "teal", "Everything else goes to its reset state", ["both CIAs, the custom chips,", "the drives, the expansion cards"], centre=True)
    f.arrow([(168, 254), (168, 300)], "red")
    f.arrow([(480, 254), (480, 300)], "red")
    f.arrow([(792, 162), (792, 300)], "blue", "not the 68000 itself", (782, 236), anchor="end")
    f.card(340, 440, 592, 72, "purple", "OVL reads high", ["the ROM can be read at address zero"], centre=True)
    f.arrow([(636, 394), (636, 436)], "teal")
    return f


def video_path():
    f = Figure("video-path", 960, 500, "From a colour number to the monitor",
               "Bitplanes and sprites give a colour number that picks one of 32 registers of 12 bits. After hold-and-modify or "
               "half-bright a resistor ladder makes the voltages of the red, green and blue pins. The digital pins, the background "
               "signal ZD and the sync signals go out beside them.")
    f.card(28, 72, 200, 100, "green", "Bitplanes and sprites", ["a colour number,", "0 to 31"], centre=True)
    f.card(272, 72, 230, 100, "teal", "32 colour registers", ["12 bits each"], centre=True)
    for i, colour in enumerate(("#000000", "#FFFFFF", "#CC0000", "#EE7700", "#EECC00", "#22AA22", "#0066CC", "#7733AA", "#DD66AA", "#885522")):
        f.parts.append(f'<rect x="{287 + i * 20}" y="142" width="18" height="18" rx="3" fill="{colour}" stroke="#78909C" stroke-width="1"/>')
    f.card(546, 72, 170, 100, "teal", "Changed, if on", ["hold-and-modify", "or half-bright"], centre=True)
    f.card(762, 72, 170, 100, "magenta", "Digital pins", ["DR, DG, DB, DI"], centre=True)
    f.arrow([(228, 122), (268, 122)], "green")
    f.arrow([(502, 122), (542, 122)], "teal")
    f.arrow([(716, 122), (758, 122)], "teal")
    f.card(546, 222, 386, 90, "teal", "Resistor ladder", ["4 bits become one of 16 voltages,", "three times"], centre=True)
    f.arrow([(631, 172), (631, 218)], "teal")
    for i, h in enumerate((8, 16, 24, 32, 40)):
        f.parts.append(f'<rect x="{872 + i * 10}" y="{304 - h}" width="8" height="{h}" fill="{COLOURS["teal"][1]}"/>')
    f.rect(272, 222, 230, 90, "magenta", shadow=True, fill="#FFFFFF")
    for x, colour, name in ((318, "#C62828", "R"), (387, "#2E7D32", "G"), (456, "#1565C0", "B")):
        f.parts.append(f'<circle cx="{x}" cy="254" r="19" fill="{colour}"/>')
        f.text(x, 259, name, 15, "#FFFFFF", 700, "middle")
    f.text(387, 298, "RED, GREEN, BLUE pins", 14, anchor="middle")
    f.arrow([(546, 267), (506, 267)], "teal")
    f.card(28, 222, 200, 90, "magenta", "ZD pin", ["\"this dot is", "background\""], centre=True)
    f.arrow([(128, 172), (128, 218)], "green")
    f.card(272, 376, 230, 90, "magenta", "Mono video jack", ["on the A500 and", "the A2000"], centre=True)
    f.arrow([(387, 312), (387, 372)], "magenta")
    f.card(546, 376, 170, 90, "teal", "Agnus", ["makes the", "sync signals"], centre=True)
    f.card(762, 376, 170, 90, "magenta", "Sync pins", ["HSYNC, VSYNC,", "CSYNC"], centre=True)
    f.arrow([(716, 421), (758, 421)], "teal")
    return f


def autoconfig_flow():
    f = Figure("autoconfig-flow", 960, 580, "Autoconfig, one card after the other",
               "After a reset the first card in the chain answers at $E80000. Kickstart reads what it is and gives it an address, or "
               "tells it to keep quiet. The card then lets the next one in the chain answer.")
    step(f, 40, 72, 262, 64, "red", ["Reset", "no card is configured"], 1)
    step(f, 355, 72, 262, 64, "grey", ["Card with /CFGIN low", "answers at $E80000"], 2)
    step(f, 670, 72, 262, 64, "blue", ["Kickstart reads", "registers 00 to 3C"], 3)
    f.arrow([(302, 104), (351, 104)], "red")
    f.arrow([(617, 104), (666, 104)], "grey")
    ask(f, 355, 184, 262, 54, ["Room for the card?"])
    f.arrow([(801, 136), (801, 160), (486, 160), (486, 180)], "blue")
    f.arrow([(355, 211), (171, 211), (171, 280)], "orange", "yes", (181, 250), anchor="start")
    f.arrow([(617, 211), (801, 211), (801, 280)], "orange", "no", (811, 250), anchor="start")
    step(f, 40, 284, 262, 64, "blue", ["Kickstart writes the address", "to 4A, then to 48"], 4)
    step(f, 670, 284, 262, 64, "blue", ["Kickstart writes any value", "to 4C: \"shut up\""], 4)
    step(f, 40, 392, 262, 64, "grey", ["Card answers at its new", "address, /CFGOUT low"], 5)
    step(f, 670, 392, 262, 64, "grey", ["Card answers nowhere,", "/CFGOUT low"], 5)
    f.arrow([(171, 348), (171, 388)], "blue")
    f.arrow([(801, 348), (801, 388)], "blue")
    step(f, 355, 490, 262, 64, "grey", ["The next card in the chain", "answers at $E80000"], 6)
    f.arrow([(171, 456), (171, 522), (351, 522)], "grey")
    f.arrow([(801, 456), (801, 522), (621, 522)], "grey")
    # The chain of cards.
    for i in range(3):
        x = 340 + i * 106
        f.rect(x, 306, 80, 104, "grey", shadow=True, fill="#FFFFFF")
        f.text(x + 40, 338, f"Card {i + 1}", 14, anchor="middle", weight=700)
        f.parts.append(f'<rect x="{x + 14}" y="350" width="52" height="26" rx="3" fill="{COLOURS["teal"][1]}"/>')
        for k in range(8):
            f.parts.append(f'<rect x="{x + 10 + k * 8}" y="410" width="5" height="8" fill="#B08D2E"/>')
        if i:
            f.arrow([(x - 26, 392), (x - 3, 392)], "grey")
    f.text(486, 440, "/CFGOUT of one card is", 13.5, SOFT, anchor="middle")
    f.text(486, 458, "/CFGIN of the next", 13.5, SOFT, anchor="middle")
    return f


def blizzard_board():
    return board("blizzard-ppc", "BlizzardPPC", "The card logic joins the trapdoor slot of the Amiga 1200, the PowerPC 603e, the 68k "
                 "processor, the memory, the flash ROM, the SCSI chip and the slot for a graphics card.",
                 ("teal", "Card logic", ["registers at $F60000"]),
                 [("grey", "Trapdoor slot", ["of the Amiga 1200"], [("both", None, None)], None),
                  ("blue", "PowerPC 603e", ["160 to 240 or 250 MHz"], [("both", None, None)], None),
                  ("blue", "68040 or 68060", ["the 68k processor"], [("both", None, None)], None)],
                 [("green", "2 x 72-pin SIMM", ["up to 256 MB, 32 bits"], [("both", None, None)], None),
                  ("purple", "Flash ROM", ["512 KB, $F00000"], [("out", None, None)], None),
                  ("purple", "53C710, 603e+ only", ["Fast SCSI-2, $F40000"], [("both", None, None)], None),
                  ("grey", "Slot for graphics", ["BlizzardVision PPC, G-REX 1200"], [("both", None, None)], None)])


def cyberstorm_board():
    return board("cyberstorm-ppc", "CyberStorm PPC", "The card logic joins the processor slot of the Amiga, the PowerPC 604e, the 68k "
                 "processor, the memory, the flash ROM, the SCSI chip and the slot for a graphics card.",
                 ("teal", "Card logic", ["registers at $F60000"]),
                 [("grey", "Processor slot", ["of the Amiga, 200 pins"], [("both", None, None)], None),
                  ("blue", "PowerPC 604e", ["150 to 233 MHz"], [("both", None, None)], None),
                  ("blue", "68040 or 68060", ["the 68k processor"], [("both", None, None)], None)],
                 [("green", "4 x 72-pin SIMM", ["up to 128 MB, 64 bits"], [("both", None, None)], None),
                  ("purple", "Flash ROM", ["128 KB, $F00000"], [("out", None, None)], None),
                  ("purple", "53C770", ["Ultra Wide SCSI, $F40000"], [("both", None, None)], None),
                  ("grey", "Slot, 120 pins", ["CyberVision PPC, G-REX 4000"], [("both", None, None)], None)])


def powerup_board():
    return board("powerup-parts", "What can reach what on a PowerUP card", "The card logic joins the Amiga main board, both processors, "
                 "the memory of the card, the flash ROM, the SCSI chip and the PCI bridge with the graphics card behind it.",
                 ("teal", "Card logic", ["registers at $F60000"]),
                 [("grey", "Amiga main board", ["chip RAM, custom chips,", "CIAs, Zorro"], [("both", None, None)], None),
                  ("blue", "68040 or 68060", ["the 68k processor"], [("both", None, None)], None),
                  ("blue", "PowerPC", ["603e or 604e"], [("both", None, None)], None)],
                 [("green", "Card RAM", ["72-pin SIMMs"], [("both", None, None)], None),
                  ("purple", "Flash ROM", ["at $F00000"], [("out", None, None)], None),
                  ("purple", "SCSI chip", ["at $F40000"], [("both", None, None)], None),
                  ("grey", "PCI bridge", ["at $FFFE0000"], [("both", None, None)], ("both", None)),
                  ("magenta", "Graphics card", ["CyberVision PPC, G-REX", "or BlizzardVision PPC"], [], None)])


def powerup_interrupts():
    f = Figure("powerup-interrupts", 960, 460, "Which processor gets the Amiga's interrupts",
               "With INT bit 0 at 1 the 68k takes the level as on any Amiga. With it at 0 the level is compared with the IPL_EMU bits "
               "and a higher one interrupts the PowerPC. Each processor can also interrupt the other.")
    f.card(28, 72, 220, 90, "red", "Amiga interrupt", ["level 1 to 7,", "from Paula"], centre=True)
    ask(f, 312, 86, 210, 62, ["INT bit 0?"], 15)
    f.arrow([(248, 117), (308, 117)], "red")
    f.card(692, 72, 240, 90, "blue", "68k", ["takes the level", "as on any Amiga"], centre=True)
    f.arrow([(522, 117), (688, 117)], "orange", "it is 1", (605, 107))
    ask(f, 292, 214, 250, 70, ["Level higher than", "IPL_EMU bits 2 to 0?"], 14)
    f.arrow([(417, 148), (417, 210)], "orange", "it is 0", (427, 184), anchor="start")
    f.card(692, 214, 240, 70, "blue", "PowerPC", ["external interrupt"], centre=True)
    f.arrow([(542, 249), (688, 249)], "orange", "yes", (605, 239))
    f.card(692, 356, 240, 72, "teal", "INT_LVL", ["written by the 68k"], centre=True)
    f.arrow([(812, 356), (812, 288)], "teal", "if INT bit 0 is 1", (802, 326), anchor="end")
    f.card(28, 356, 220, 72, "red", "Amiga level 2", ["PORTS"], centre=True)
    f.arrow([(138, 356), (138, 166)], "red")
    f.card(312, 356, 250, 72, "teal", "IRQ bits $08 and $10", ["cleared by the PowerPC"], centre=True)
    f.arrow([(312, 392), (252, 392)], "teal")
    return f


def rigid_disk():
    f = Figure("rigid-disk-blocks", 960, 560, "The blocks at the start of the disk",
               "The RDSK block points to the bad block list, the drive start-up code, the file system headers with their code in "
               "LSEG blocks, and the partition blocks. Each partition block says which cylinders its partition has.")
    f.card(28, 72, 140, 324, "blue", "RDSK", ["one of the", "blocks 0 to 15"], centre=True)
    rows = [(72, "rdb_BadBlockList", "red", ["BADB list"]), (156, "rdb_DriveInit", "teal", ["LSEG", "drive start-up"]),
            (240, "rdb_FileSysHeaderList", "teal", ["FSHD", "one file system"]), (324, "rdb_PartitionList", "purple", ["PART 1"])]
    for y, name, colour, lines in rows:
        step(f, 358, y, 150, 58, colour, lines)
        f.arrow([(168, y + 36), (354, y + 36)], "blue", name, (260, y + 26), size=13)
    step(f, 660, 240, 100, 58, "teal", ["LSEG"])
    step(f, 842, 240, 90, 58, "teal", ["LSEG"])
    f.arrow([(508, 269), (656, 269)], "teal", "fhb_SegListBlocks", (582, 259), size=13)
    f.arrow([(760, 269), (838, 269)], "teal", "lsb_Next", (799, 259), size=13)
    step(f, 660, 324, 150, 58, "purple", ["PART 2"])
    f.arrow([(508, 353), (656, 353)], "purple", "pb_Next", (582, 343), size=13)
    f.text(28, 446, "The disk, from its first cylinder", 15, weight=700)
    for x, w, colour, name in ((28, 200, "grey", "these blocks"), (228, 366, "purple", "Partition 1"), (594, 338, "purple", "Partition 2")):
        f.rect(x, 460, w, 46, colour, radius=3)
        f.text(x + w / 2, 488, name, 14.5, anchor="middle", weight=600)
    f.arrow([(433, 382), (433, 456)], "purple", dashed=True)
    f.arrow([(735, 382), (735, 456)], "purple", dashed=True)
    f.text(443, 424, "cylinders LowCyl to HighCyl", 13.5, COLOURS["purple"][1], 600)
    f.text(28, 534, "Not to scale. The blocks should lie outside every partition.", 13.5, SOFT)
    return f


def a1222_board():
    return board("a1222-board", "AmigaOne A1222", "Most of the board hangs on the P1022 processor. The main programmable chip is on its local bus, "
                 "a second one with two plugs behind it.",
                 ("blue", "P1022", ["two e500v2 cores", "", "memory control", "SATA, USB", "network, display"]),
                 [("green", "DDR3 SO-DIMM", ["the memory"], [("both", None, None)], None),
                  ("purple", "microSD card", ["U-Boot"], [("in", None, None)], None),
                  ("grey", "PCI Express slot", ["4 lanes"], [("both", None, None)], None),
                  ("teal", "Helper processor", ["power, fans, heat,", "on serial port 1"], [("both", None, None)], None)],
                 [("magenta", "TFP410", ["DVI-D plug"], [("out", None, None)], None),
                  ("magenta", "WM8776", ["sound"], [("both", None, None)], None),
                  ("magenta", "Two KSZ9021RN", ["gigabit network"], [("both", None, None)], None),
                  ("teal", "Main CPLD", ["on the local bus"], [("both", None, None)], ("both", None)),
                  ("teal", "GPIO CPLD", ["two plugs"], [("out", "SPI", "blue")], None)])


def x1000_board():
    return board("x1000-board", "AmigaOne X1000", "The PA6T processor holds memory control, PCI Express, network and serial. The Xena chip has its "
                 "own slot, and the SB600 brings the ordinary PC ports.",
                 ("blue", "PA6T-1682M", ["two cores", "", "memory control", "PCI Express", "network, serial"]),
                 [("green", "Four DDR2 sockets", ["the memory"], [("both", None, None)], None),
                  ("purple", "SPI flash", ["CFE firmware"], [("both", None, None)], None),
                  ("purple", "CompactFlash", ["a card socket"], [("both", None, None)], None),
                  ("teal", "Programmable chip", ["on the local bus"], [("both", None, None)], None)],
                 [("teal", "XMOS XS1-L2", ["Xena"], [("both", None, None)], ("both", None)),
                  ("grey", "Xorro slot", ["wired to Xena"], [], None),
                  ("grey", "PCI Express slots", ["for cards"], [("both", None, None)], None),
                  ("teal", "ATI SB600", ["bus 5"], [("both", None, None)], ("both", None)),
                  ("magenta", "PC ports", ["SATA, IDE, USB, sound,", "clock, PCI slots"], [], None)])


def amigaone_board():
    return board("amigaone-board", "AmigaOne", "The Articia S joins processor, memory, AGP and PCI. The VIA south bridge on PCI has the "
                 "PC ports and gives the processor its interrupt.",
                 ("teal", "Articia S", ["memory", "PCI and AGP"]),
                 [("blue", "PowerPC G3 or G4", ["100 or 133 MHz bus"], [("both", None, None)], ("up", "interrupt")),
                  ("teal", "VIA VT82C686B", ["PCI device 7"], [("both", None, None)], ("both", None)),
                  ("magenta", "PC ports", ["IDE, USB, sound, floppy,", "serial, parallel, clock,", "keyboard, mouse"], [], None)],
                 [("green", "SDRAM", ["up to 2 GB"], [("both", None, None)], None),
                  ("purple", "Boot ROM", ["512 KB, $FFF00000"], [("out", None, None)], None),
                  ("grey", "AGP, 66 MHz PCI slot", ["PCI bus 1"], [("both", None, None)], None),
                  ("grey", "Three 33 MHz PCI slots", ["PCI bus 0"], [("both", None, None)], None),
                  ("magenta", "3Com 3C920", ["network"], [("both", None, None)], None)])


def pegasos_board():
    return board("pegasos-board", "Pegasos II", "The Marvell MV64361 joins the processor card, the memory, two PCI buses and the gigabit network. "
                 "The VIA south bridge has the boot ROM and the PC ports.",
                 ("teal", "Marvell MV64361", ["memory", "two PCI buses", "interrupts", "network"]),
                 [("blue", "Processor card", ["750CXe or MPC7447"], [("both", None, None), ("out", "interrupt", "red")], None),
                  ("purple", "Boot ROM, 512 KB", ["Open Firmware"], [], ("up", None)),
                  ("teal", "VIA VT8231", ["PCI bus 1, device 12,", "interrupt on pin 31"], [("both", None, None), ("in", "interrupt", "red")], ("both", None)),
                  ("magenta", "PC ports", ["IDE, USB, sound, floppy,", "second network, serial,", "parallel, clock"], [], None)],
                 [("green", "DDR memory", ["up to 2 GB"], [("both", None, None)], None),
                  ("grey", "AGP slot", ["PCI bus 0"], [("both", None, None)], None),
                  ("magenta", "88E1111", ["gigabit network"], [("both", None, None)], None),
                  ("grey", "Three PCI slots", ["PCI bus 1"], [("both", None, None)], None),
                  ("magenta", "VT6306", ["FireWire"], [("both", None, None)], None)])


def powerpc_kinds():
    f = Figure("powerpc-kinds", 960, 400, "Two kinds of PowerPC Amiga",
               "A classic Amiga with a PowerPC card runs PowerUP, WarpOS, MorphOS 1.4 or AmigaOS 4. A board made for the PowerPC runs "
               "AmigaOS 4, MorphOS or Linux.")
    f.card(28, 72, 240, 90, "blue", "Classic Amiga", ["1200, 3000, 4000"], centre=True)
    f.card(340, 72, 260, 90, "grey", "PowerPC card, 1997 on", ["CyberStorm PPC,", "BlizzardPPC"], centre=True)
    f.card(672, 72, 260, 90, "purple", "Runs", ["PowerUP, WarpOS,", "MorphOS 1.4, AmigaOS 4"], centre=True)
    f.arrow([(268, 117), (336, 117)], "blue")
    f.arrow([(600, 117), (668, 117)], "grey")
    f.parts.append('<path d="M28 188H932" stroke="#90A4AE" stroke-width="1.5" stroke-dasharray="4 6"/>')
    f.card(28, 214, 572, 69, "teal", "Board with north and south bridge", ["AmigaOne, Pegasos, X1000"], centre=True)
    f.card(28, 303, 572, 69, "teal", "Board with all in one chip", ["Sam, X5000, A1222, Efika, Mirari"], centre=True)
    f.card(672, 248, 260, 90, "purple", "Runs", ["AmigaOS 4, MorphOS,", "Linux"], centre=True)
    f.arrow([(600, 248), (636, 248), (636, 280), (668, 280)], "teal")
    f.arrow([(600, 338), (636, 338), (636, 306), (668, 306)], "teal")
    return f


def sam440_board():
    return board("sam440ep-board", "Sam440ep", "The 440EP processor holds memory control, PCI, serial, USB 1.1 and network. A PCI bridge carries the "
                 "slower devices.",
                 ("blue", "AMCC 440EP", ["the processor", "", "memory control", "PCI, UART", "USB 1.1, network"]),
                 [("green", "DDR memory", ["512 MB, 32 bits wide"], [("both", None, None)], None),
                  ("purple", "Flash ROM, 512 KB", ["U-Boot"], [("both", None, None)], None),
                  ("teal", "Lattice LFXP6C", ["programmable chip"], [("both", None, None)], None),
                  ("teal", "Clock M41ST84W", ["and two settings memories"], [("both", None, None)], None)],
                 [("magenta", "Two LAN8700", ["network ports"], [("both", None, None)], None),
                  ("magenta", "Radeon M9", ["66 MHz PCI"], [("both", None, None)], None),
                  ("purple", "SiI3114, four SATA", ["66 MHz PCI"], [("both", None, None)], None),
                  ("grey", "Pericom PI7C8150", ["PCI to PCI bridge"], [("both", None, None)], ("both", None)),
                  ("grey", "33 MHz PCI", ["slot, mini PCI, CS4281 sound,", "ISP1561 USB"], [], None)])


def sam460_board():
    return board("sam460ex-board", "Sam460ex", "Everything hangs on the 460EX processor, which holds memory control, serial, I2C and interrupts, and "
                 "has USB, SATA and network inside.",
                 ("blue", "AMCC 460EX", ["the processor", "", "memory control", "UART, I2C", "interrupts"]),
                 [("green", "DDR2 memory", ["up to 2 GB"], [("both", None, None)], None),
                  ("purple", "Flash ROM", ["U-Boot"], [("both", None, None)], None),
                  ("teal", "Lattice XP2", ["programmable chip"], [("both", None, None)], None),
                  ("teal", "Clock M41T62", ["and settings memories"], [("both", None, None)], None)],
                 [("magenta", "SM502", ["graphics and sound,", "PCI device 6"], [("both", None, None)], None),
                  ("magenta", "USB, SATA, network", ["inside the 460EX"], [("both", None, None)], None),
                  ("grey", "PCI slot", ["for a card"], [("both", None, None)], None),
                  ("grey", "PCI Express", ["4 lanes and 1 lane"], [("both", None, None)], None)])


def boot_order():
    f = Figure("boot-order", 960, 540, "From reset to the first disk",
               "Seven steps from reset to the system modules, then two questions: is there a boot disk in DF0, and did a card offer "
               "a boot device. If neither, the picture asks for a Workbench disk.")
    top = [("red", ["Reset", "ROM also at", "address 0"]), ("blue", ["The 68000 reads", "stack and start", "from the ROM"]),
           ("blue", ["Kickstart tests", "processor, ROM sum,", "memory, chips"]), ("green", ["Overlay off", "chip memory", "at address 0"])]
    for i, (colour, lines) in enumerate(top):
        step(f, 40 + i * 236, 76, 184, 84, colour, lines, i + 1, 14)
        if i:
            f.arrow([(40 + i * 236 - 52, 118), (40 + i * 236 - 4, 118)], top[i - 1][0])
    low = [("grey", ["Cards set up", "through Autoconfig"]), ("grey", ["Boot ROMs of cards", "copied and set up"]), ("blue", ["System modules", "are started"])]
    for i, (colour, lines) in enumerate(low):
        x = 748 - i * 236
        step(f, x, 210, 184, 70, colour, lines, i + 5, 14)
        f.arrow([(x, 245), (x - 48, 245)], colour)
    f.arrow([(840, 160), (840, 206)], "green")
    ask(f, 40, 210, 184, 70, ["Boot disk", "in DF0?"])
    f.arrow([(86, 280), (86, 356)], "orange", "yes", (96, 326), anchor="start")
    f.card(28, 360, 208, 90, "purple", "Floppy", ["its boot block", "is run"], centre=True)
    ask(f, 300, 344, 270, 66, ["A card offered", "a boot device?"])
    f.arrow([(178, 280), (178, 312), (435, 312), (435, 340)], "orange", "no", (300, 303))
    f.card(672, 330, 260, 72, "grey", "Card", ["its boot routine is run"], centre=True)
    f.arrow([(570, 377), (668, 377)], "orange", "yes", (617, 367))
    f.card(672, 432, 260, 80, "magenta", "Picture", ["asks for a Workbench disk"], centre=True)
    f.arrow([(435, 410), (435, 472), (668, 472)], "orange", "no", (445, 442), anchor="start")
    return f


def sound_states():
    f = Figure("sound-states", 960, 500, "The five states of a sound channel",
               "State 000 is idle. With DMA the channel goes through 001 and 101 to 010 and then plays the high and the low byte in "
               "turn, 010 and 011. A write to AUDxDAT by the processor starts 010 directly.")

    def state(x, y, colour, number, text):
        f.rect(x, y, 230, 62, colour, radius=31, shadow=True)
        f.text(x + 115, y + 27, number, 17, COLOURS[colour][1], 700, "middle", True)
        f.text(x + 115, y + 48, text, 14, anchor="middle")
    state(28, 84, "orange", "001", "first word on its way")
    state(702, 84, "orange", "101", "second word on its way")
    state(365, 226, "grey", "000", "idle")
    state(702, 402, "magenta", "010", "high byte plays")
    state(28, 402, "magenta", "011", "low byte plays")
    f.arrow([(258, 108), (698, 108)], "orange", "word arrives (thrown away), interrupt", (478, 98))
    f.arrow([(890, 146), (890, 398)], "orange", "word arrives", (880, 262), anchor="end")
    f.arrow([(702, 420), (262, 420)], "magenta", "period over", (480, 411))
    f.arrow([(258, 446), (698, 446)], "magenta", "period over", (480, 467))
    f.arrow([(365, 257), (90, 257), (90, 150)], "grey", "DMA turned on", (228, 248))
    f.arrow([(200, 146), (200, 190), (430, 190), (430, 222)], "orange", "DMA turned off", (315, 181))
    f.arrow([(760, 146), (760, 190), (530, 190), (530, 222)], "orange", "DMA turned off", (645, 181))
    f.arrow([(143, 402), (143, 350), (420, 350), (420, 292)], "magenta", "period over, DMA off,", (281, 323))
    f.text(281, 341, "interrupt bit still set", 13.5, COLOURS["magenta"][1], 600, "middle")
    f.arrow([(540, 288), (540, 350), (780, 350), (780, 398)], "grey", "processor writes AUDxDAT,", (662, 323))
    f.text(662, 341, "interrupt bit clear", 13.5, COLOURS["grey"][1], 600, "middle")
    f.parts.append(f'<circle cx="650" cy="257" r="8" fill="{COLOURS["grey"][1]}"/>')
    f.arrow([(642, 257), (599, 257)], "grey")
    return f


def sound_filter():
    f = Figure("sound-filter", 960, 400, "The three filters behind Paula",
               "A fixed low-pass filter at 4,421 Hz, a low-pass filter at 3,091 Hz that is bridged when the power light is dim, and a "
               "coupling stage that takes away what is below 5.1 Hz.")
    step(f, 28, 118, 100, 62, "teal", ["Paula", "pin 30 or 31"], size=13.5)
    stages = [("1. Always in", ["360 ohm and 0.1 uF", "corner 4,421 Hz"], False), ("2. Switched", ["10K, 10K, 6800 pF, 3900 pF", "corner 3,091 Hz"], False),
              ("3. Coupling", ["22 uF into 1,390 ohm", "corner 5.1 Hz"], True)]
    for i, (name, lines, high) in enumerate(stages):
        x = 164 + i * 228
        f.card(x, 72, 196, 180, "grey", name, lines, centre=True, size=13.5)
        # The shape only: how loud a tone comes out, from low tones on the left to high ones on the right.
        curve = f"M{x + 22} 230C{x + 34} 172 {x + 44} 172 {x + 60} 172H{x + 174}" if high else f"M{x + 22} 172H{x + 100}C{x + 128} 172 {x + 138} 184 {x + 172} 230"
        f.parts.append(f'<path d="M{x + 20} 164V236H{x + 178}" fill="none" stroke="#78909C" stroke-width="1.5"/>'
                       f'<path d="{curve}" fill="none" stroke="{COLOURS["magenta"][1]}" stroke-width="3" stroke-linecap="round"/>')
        f.arrow([(x - (36 if i == 0 else 32), 149), (x - 4, 149)], "teal" if i == 0 else "grey")
    f.arrow([(816, 149), (846, 149)], "magenta")
    plug(f, 882, 149, "magenta", "Audio jack", "")
    f.card(372, 304, 236, 69, "teal", "Power light dim", ["a transistor bridges the two 10K"], centre=True, size=13.5)
    f.arrow([(490, 304), (490, 256)], "teal", dashed=True)
    f.text(626, 334, "The curves show the shape only: low tones", 13.5, SOFT)
    f.text(626, 353, "on the left, high tones on the right.", 13.5, SOFT)
    return f


def blizzard_1230():
    return board("blizzard-1230-iv", "Blizzard 1230 IV", "The card joins the trapdoor slot of the Amiga 1200, a 68030 at 50 MHz with a socket for a 68882, "
                 "one memory module of up to 128 MB, two jumpers, a battery clock and the connector for the SCSI kit.",
                 ("teal", "The card", ["1995", "in place of the", "68EC020"]),
                 [("grey", "Trapdoor slot", ["of the Amiga 1200, 150 pins"], [("both", None, None)], None),
                  ("blue", "68030", ["50 MHz, with MMU"], [("both", None, None)], ("both", "same clock")),
                  ("blue", "Socket for a 68882", ["floating point, 50 MHz"], [], None)],
                 [("green", "One 72-pin SIMM", ["1 to 128 MB"], [("both", None, None)], None),
                  ("orange", "Two jumpers", ["MAPROM and RAMSPEED"], [("in", None, None)], None),
                  ("grey", "Clock", ["with a battery"], [("both", None, None)], None),
                  ("purple", "SCSI kit, extra", ["and a second SIMM, 128 MB more"], [("both", None, None)], None)])


def card_memory():
    f = Figure("a1200-card-memory", 960, 560, "What each processor of the Amiga 1200 can reach",
               "The 68EC020 on the board reaches the first 16 MB: chip memory, a memory card, chips and Kickstart. The 68030 on the card reaches those "
               "and 4 GB in all. The 128 MB of the card lie from $44000000 to $4BFFFFFF, above 1 GB.")
    x, w = 180, 230
    for y, h, colour, lines, address in ((72, 56, "purple", ["Kickstart, 512 KB"], "$F80000"), (128, 92, "teal", ["chips, IDE, cards"], "$A00000"),
                                         (220, 138, "green", ["8 MB for fast memory", "on a plain memory card"], "$200000"),
                                         (358, 84, "green", ["2 MB chip memory"], "$000000")):
        f.rect(x, y, w, h, colour, radius=3)
        for i, line in enumerate(lines):
            f.text(x + w / 2, y + h / 2 + 5 + (i - (len(lines) - 1) / 2) * 21, line, 14.5, anchor="middle", weight=600 if i == 0 else 400)
        f.text(x - 10, y + h - 5, address, 13.5, SOFT, 400, "end", True)
    f.text(x + w / 2, 466, "The first 16 MB", 15, INK, 700, "middle")

    x2, w2 = 640, 290
    f.rect(x2, 72, w2, 370, "grey", radius=3, fill="#FFFFFF")
    f.rect(x2, 176, w2, 92, "green", radius=3)
    f.text(x2 + w2 / 2, 217, "128 MB on the card", 16, COLOURS["green"][1], 700, "middle")
    f.text(x2 + w2 / 2, 240, "the custom chips cannot reach it", 14, anchor="middle")
    f.text(x2 - 10, 190, "$4BFFFFFF", 13.5, SOFT, 400, "end", True)
    f.text(x2 - 10, 266, "$44000000", 13.5, SOFT, 400, "end", True)
    f.parts.append(f'<path d="M{x2} 314H{x2 + w2}" stroke="{COLOURS["orange"][1]}" stroke-width="2.2" stroke-dasharray="7 5"/>')
    f.text(x2 + w2 / 2, 336, "1 GB, $40000000", 14, COLOURS["orange"][1], 600, "middle")
    f.rect(x2, 418, w2, 24, "teal", radius=3)
    f.text(x2 + w2 / 2, 435, "the first 16 MB", 14, anchor="middle", weight=600)
    f.parts.append(f'<path d="M{x + w} 72L{x2} 418M{x + w} 442H{x2}" fill="none" stroke="#78909C" stroke-width="1.4" stroke-dasharray="4 4"/>')
    f.text(x2 + w2 / 2, 466, "All 4 GB, not to scale", 15, INK, 700, "middle")
    step(f, x, 488, w, 46, "blue", ["68EC020: this only"])
    step(f, x2, 488, w2, 46, "blue", ["68030 on the card: all of it"])
    return f


def resolutions():
    f = Figure("resolutions", 960, 500, "Picture sizes, all drawn to the same scale",
               "Left, the Amiga's own chips: 640 by 256, 640 by 480 and 1280 by 512 interlaced. Right, graphics cards: 800 by 600, 1024 by 768, "
               "1152 by 864 interlaced, 1280 by 1024 and 1600 by 1200.")
    floor, scale = 452, 0.3

    def screen(x, width, height, colour, label, fill, right=False):
        w, h = width * scale, height * scale
        f.rect(x, round(floor - h, 1), round(w, 1), round(h, 1), colour, radius=3, fill=fill)
        f.text(x + (w - 8 if right else 8), round(floor - h + 19, 1), label, 13.5, weight=600, anchor="end" if right else "start")
    f.card(28, 92, 384, 111, "teal", "The Amiga's own chips", ["Amiga 1200 and 4000: 256 colours", "in each of these three sizes.", "i = interlaced, thin lines flicker"], centre=True)
    screen(28, 1280, 512, "teal", "1280 \u00d7 512 i", "#E0F7FA", True)
    screen(28, 640, 480, "teal", "640 \u00d7 480", "#B2EBF2")
    screen(28, 640, 256, "teal", "640 \u00d7 256", "#80DEEA")
    for width, height, label, fill in ((1600, 1200, "1600 \u00d7 1200, 256 colours: CyberVision 64", "#FCE4EC"), (1280, 1024, "1280 \u00d7 1024, 16 million: Picasso IV", "#F8D7E3"),
                                       (1152, 864, "1152 \u00d7 864 i, 65,536: Picasso II", "#F8BBD0"), (1024, 768, "1024 \u00d7 768, 16 million: CyberVision 64", "#F5A9C3"),
                                       (800, 600, "800 \u00d7 600, 16 million: Picasso II", "#F48FB1")):
        screen(452, width, height, "magenta", label, fill)
    f.text(220, 478, "on the board", 15, COLOURS["teal"][1], 700, "middle")
    f.text(692, 478, "on a graphics card", 15, COLOURS["magenta"][1], 700, "middle")
    return f


def card_path():
    f = Figure("graphics-card-path", 960, 420, "Two ways to the monitor",
               "Workbench and programs that draw through AmigaOS go through the driver to the graphics card. Games that write to the custom chips "
               "come out of the video plug, and that picture goes through the card too. A switch on the card gives one of the two to the monitor.")
    f.card(28, 92, 196, 90, "blue", "Workbench", ["and programs that draw", "through AmigaOS"], centre=True)
    f.card(28, 278, 196, 90, "blue", "Games and demos", ["that write to the", "custom chips"], centre=True)
    f.card(272, 92, 176, 90, "purple", "Driver", ["Picasso96 or", "CyberGraphX"], centre=True)
    f.card(272, 278, 176, 90, "teal", "Custom chips", ["and the normal", "video plug"], centre=True)
    f.rect(496, 72, 262, 316, "grey", radius=12, shadow=True, fill="#FFFFFF")
    f.text(627, 378, "The graphics card", 15, COLOURS["grey"][1], 700, "middle")
    f.card(514, 92, 226, 90, "teal", "Video chip", ["with picture memory", "of its own"], centre=True)
    f.parts.append(f'<circle cx="627" cy="256" r="30" fill="{COLOURS["orange"][0]}" stroke="{COLOURS["orange"][1]}" stroke-width="2" filter="url(#sh)"/>')
    f.text(627, 261, "switch", 14, weight=700, anchor="middle")
    f.arrow([(224, 137), (268, 137)], "blue")
    f.arrow([(448, 137), (510, 137)], "purple")
    f.arrow([(627, 182), (627, 222)], "teal")
    f.arrow([(224, 323), (268, 323)], "blue")
    f.arrow([(448, 323), (627, 323), (627, 290)], "teal", "pass-through", (560, 343))
    f.arrow([(657, 256), (786, 256)], "magenta")
    f.rect(790, 200, 142, 104, "magenta", radius=10, shadow=True)
    f.rect(802, 212, 118, 80, "magenta", radius=5, fill="#FFFFFF")
    f.text(861, 257, "Monitor", 16, COLOURS["magenta"][1], 700, "middle")
    f.parts.append(f'<path d="M846 304V322M876 304V322M828 324H894" stroke="{COLOURS["magenta"][1]}" stroke-width="4" stroke-linecap="round"/>')
    return f


def unix_machines():
    f = Figure("amiga-unix-machines", 960, 560, "Which Amiga can run Amiga Unix",
               "Without a memory management unit there is no Unix: that rules out the Amiga 1200 and the Amiga 4000/030 as sold. A 68030 with floating point runs "
               "Commodore's version on the SCSI of the Amiga 3000, the A2090 or the A2091, and otherwise only amigaux. A 68040 or 68060 runs only amigaux.")
    ask(f, 28, 78, 300, 76, ["Does the processor have", "an MMU?"])
    f.arrow([(328, 116), (612, 116)], "red", "no", (470, 107))
    f.card(616, 72, 316, 90, "red", "No Unix", ["Amiga 1200 as sold", "Amiga 4000/030 as sold"], centre=True)
    f.arrow([(178, 154), (178, 222)], "orange", "yes", (190, 194), anchor="start")
    ask(f, 28, 226, 300, 76, ["Is it a 68030 with", "floating point?"])
    f.arrow([(328, 264), (612, 264)], "orange", "no, a 68040 or 68060", (470, 255))
    f.card(616, 220, 316, 90, "teal", "Only amigaux", ["Amiga 1200 with a 68040 card:", "tested in an emulator"], centre=True)
    f.arrow([(178, 302), (178, 370)], "orange", "yes", (190, 342), anchor="start")
    ask(f, 28, 374, 300, 92, ["Is the disk on an Amiga 3000's", "own SCSI, an A2090", "or an A2091?"])
    f.arrow([(328, 420), (612, 420)], "orange", "no, IDE or an A4091", (470, 411))
    f.card(616, 368, 316, 111, "teal", "Only amigaux", ["Amiga 4000 with a full 68030 card,", "Amiga 1200 with a 68030 card", "with memory below 1 GB"], centre=True)
    f.arrow([(178, 466), (178, 494)], "orange", "yes", (190, 484), anchor="start")
    step(f, 28, 498, 300, 44, "green", ["Commodore's 2.1, or amigaux"])
    f.text(352, 525, "Commodore's version also runs on a 68020 with MMU and floating point, but not on an Amiga 4000.", 13.5, SOFT)
    return f


def amigaux_start():
    f = Figure("amigaux-start", 960, 500, "How amigaux starts",
               "Kickstart reads the boot block of the Unix partition. The first loader brings in the second, which loads the kernel and the drivers for the disk "
               "into fast memory below 1 GB and switches Kickstart off. The kernel then mounts its disk and loads the other drivers itself.")
    f.rect(28, 66, 904, 178, "blue", radius=12, fill="#FFFFFF")
    f.text(44, 90, "Kickstart still runs, and its driver reads the disk", 15, COLOURS["blue"][1], 700)
    f.rect(28, 284, 904, 188, "teal", radius=12, fill="#FFFFFF")
    f.text(44, 308, "Unix alone, with its own drivers", 15, COLOURS["teal"][1], 700)
    top = [("blue", ["Kickstart", "takes the partition", "with the highest priority"]), ("purple", ["First loader", "the boot block", "of that partition"]),
           ("purple", ["Second loader", "with a menu, and a way", "back to the last kernel"]), ("green", ["Fast memory below 1 GB", "kernel, driver of the disk,", "driver of the file system"])]
    for i, (colour, lines) in enumerate(top):
        x = 44 + i * 224
        step(f, x, 116, 200, 100, colour, lines, i + 1, 13.5)
        if i:
            f.arrow([(x - 24, 166), (x - 4, 166)], top[i - 1][0])
    low = [("teal", ["Kernel", "switches the MMU on,", "writes on the screen"]), ("purple", ["Root disk", "is opened with", "the loaded driver"]),
           ("grey", ["Other drivers", "network and graphics,", "from the disk"]), ("magenta", ["Login", "after some questions", "at the first start"])]
    for i, (colour, lines) in enumerate(low):
        x = 716 - i * 224
        step(f, x, 340, 200, 100, colour, lines, i + 5, 13.5)
        if i:
            f.arrow([(x + 224, 390), (x + 204, 390)], low[i - 1][0])
    f.arrow([(816, 244), (816, 280)], "green")
    return f


def processor_caches():
    f = Figure("processor-caches", 960, 500, "Three ways of a read",
               "A read goes to the cache first. If the cache has the address, the processor goes on without the bus. If not, the 68040 reads a whole line of 16 bytes "
               "from memory and keeps it. Chip registers and I/O must not be kept: such a read always goes out to the bus.")
    f.rect(28, 66, 470, 404, "blue", radius=12, fill="#FFFFFF")
    f.text(44, 90, "Inside the processor", 15, COLOURS["blue"][1], 700)
    f.card(48, 222, 156, 90, "blue", "Program", ["reads a longword"], centre=True)
    f.card(276, 108, 200, 111, "green", "Cache", ["lines of 16 bytes", ""], centre=True)
    f.cells(292, 186, 42, 22, [("4", "green", 1)] * 4, 12.5)
    f.card(276, 350, 200, 90, "orange", "Cache mode", ["set by the board,", "MMU or registers"], centre=True)
    f.card(700, 108, 232, 111, "green", "Fast memory", ["a line of 16 bytes:", "four longwords,", "or one burst"], centre=True)
    f.card(700, 350, 232, 90, "teal", "Chip registers, I/O", ["can change by themselves,", "so never kept"], centre=True)
    f.arrow([(126, 222), (126, 150), (272, 150)], "blue", "1", (150, 141))
    f.arrow([(272, 196), (240, 196), (240, 267), (208, 267)], "green", "found", (250, 262), anchor="start")
    f.arrow([(696, 163), (480, 163)], "green", "2   a line, when not found", (592, 152))
    f.arrow([(126, 312), (126, 395), (272, 395)], "blue")
    f.arrow([(476, 395), (696, 395)], "orange", "3   past the cache", (592, 384))
    f.text(592, 187, "then kept", 13, SOFT, 400, "middle")
    f.text(592, 419, "every time", 13, SOFT, 400, "middle")
    return f


def mc68060_pipelines():
    f = Figure("mc68060-pipelines", 960, 470, "The two pipelines of the 68060",
               "The fetch unit reads instructions from the cache, asks the branch cache where to go on, and puts them in a buffer. From there pairs go into two "
               "pipelines. The first takes every instruction, the second only simple ones that do not need the result of the first.")
    f.card(28, 92, 196, 90, "green", "Instruction cache", ["8 KB"], centre=True)
    f.card(28, 300, 196, 90, "purple", "Branch cache", ["256 branches,", "and where they went"], centre=True)
    f.card(272, 196, 176, 90, "teal", "Fetch", ["ahead of the", "program"], centre=True)
    f.arrow([(224, 137), (360, 137), (360, 192)], "green")
    f.arrow([(224, 345), (360, 345), (360, 290)], "purple", "go on here", (292, 336))
    f.arrow([(448, 241), (492, 241)], "teal")
    f.card(496, 196, 130, 90, "teal", "Buffer", ["instructions", "in a row"], centre=True)
    f.card(700, 92, 232, 111, "blue", "First pipeline", ["every instruction"], centre=True)
    f.card(700, 279, 232, 111, "blue", "Second pipeline", ["simple instructions,", "when ESS is 1", "and nothing stands in the way"], centre=True)
    f.arrow([(626, 222), (662, 222), (662, 147), (696, 147)], "blue")
    f.arrow([(626, 260), (662, 260), (662, 334), (696, 334)], "blue", dashed=True)
    f.text(480, 436, "Both together start at most one access to memory in a clock. The floating point unit works beside them.", 14, SOFT, 400, "middle")
    return f


FIGURES = [site_map, blitter_path, denise_path, sprite_flow, paula_disk, clock_tree,
           floppy_path, interrupt_path, slot_choice, reset_kinds, sound_path, sound_states,
           sound_filter, video_path, autoconfig_flow, blizzard_board, cyberstorm_board, powerup_board,
           powerup_interrupts, rigid_disk, a1222_board, x1000_board, amigaone_board, pegasos_board,
           powerpc_kinds, sam440_board, sam460_board, boot_order,
           blizzard_1230, card_memory, resolutions, card_path, unix_machines, amigaux_start, processor_caches, mc68060_pipelines]


if __name__ == "__main__":
    run(FIGURES, OUT, "src/eng/gen_page_figures.py")
