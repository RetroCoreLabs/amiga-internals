#!/usr/bin/env python3
"""Draws the pictures of the WHDLoad pages: src/docs/assets/whdload/*.svg.

Run from anywhere:   python3 src/eng/gen_whdload_figures.py          (writes the files)
                     python3 src/eng/gen_whdload_figures.py --check  (fails when a file is behind)

Only the standard library is used. Every picture has its own light background, so it reads the same
on the light and the dark page. Text is at least 13 units high and at least 4.5:1 against what is
behind it. The facts in the pictures are sourced on the pages that show them.
"""
import os
import sys
from html import escape

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs", "assets", "whdload"))

# name: (light fill, strong colour for borders, title bars and arrows)
COLOURS = {
    "blue": ("#E3F2FD", "#0D47A1"),
    "teal": ("#E0F7FA", "#006978"),
    "green": ("#E8F5E9", "#1B5E20"),
    "purple": ("#F3E5F5", "#6A1B9A"),
    "orange": ("#FFF3E0", "#B53D00"),
    "red": ("#FFEBEE", "#B71C1C"),
    "grey": ("#ECEFF1", "#37474F"),
}
INK = "#1B2631"
SOFT = "#455A64"
SANS = "'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "'DejaVu Sans Mono',Consolas,Menlo,monospace"


class Figure:
    """One picture. Coordinates are in units of the view box; y grows downwards."""

    def __init__(self, name, width, height, title, description):
        self.name = name
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-labelledby="t d" font-family="{SANS}">',
            f'<title id="t">{escape(title)}</title>',
            f'<desc id="d">{escape(description)}</desc>',
            '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/>'
            '<stop offset="1" stop-color="#F1F5F9"/></linearGradient>'
            '<filter id="sh" x="-5%" y="-10%" width="110%" height="130%"><feDropShadow dx="0" dy="2" '
            'stdDeviation="2.5" flood-color="#1B2631" flood-opacity="0.18"/></filter>']
        for key in COLOURS:
            self.parts.append(
                f'<marker id="a-{key}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" '
                f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{COLOURS[key][1]}"/></marker>')
        self.parts.append("</defs>")
        self.parts.append(f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="16" fill="url(#bg)" '
                          'stroke="#CFD8DC" stroke-width="1.5"/>')
        self.text(28, 40, title, 22, weight=700)

    def text(self, x, y, value, size=15, colour=INK, weight=400, anchor="start", mono=False):
        family = f' font-family="{MONO}"' if mono else ""
        self.parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{colour}" font-weight="{weight}" '
                          f'text-anchor="{anchor}"{family}>{escape(value)}</text>')

    def rect(self, x, y, w, h, colour, dashed=False, radius=8, shadow=False, fill=None):
        light, strong = COLOURS[colour]
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill or light}" '
                          f'stroke="{strong}" stroke-width="1.8"' + (' stroke-dasharray="7 5"' if dashed else "")
                          + (' filter="url(#sh)"' if shadow else "") + "/>")

    def card(self, x, y, w, h, colour, title, lines=(), size=14, mono=False, centre=False):
        """A box with a coloured title bar and lines of text under it."""
        strong = COLOURS[colour][1]
        need = 55 + (len(lines) - 1) * (size + 7) + 14
        if h < need:
            sys.exit(f"{self.name}: the box \"{title}\" is {h} high and needs {need}")
        self.rect(x, y, w, h, colour, shadow=True)
        self.parts.append(f'<path d="M{x} {y + 32}V{y + 8}a8 8 0 0 1 8 -8H{x + w - 8}a8 8 0 0 1 8 8V{y + 32}z" fill="{strong}"/>')
        self.text(x + w / 2, y + 22, title, 15, "#FFFFFF", 700, "middle")
        for i, line in enumerate(lines):
            place = x + w / 2 if centre else x + 13
            self.text(place, y + 55 + i * (size + 7), line, size, anchor="middle" if centre else "start", mono=mono)

    def arrow(self, points, colour, label=None, at=None, dashed=False, anchor="middle", both=False, size=13.5):
        """A line through the points with an arrow head at the end; the label stands at `at`."""
        strong = COLOURS[colour][1]
        path = "M" + "L".join(f"{x} {y}" for x, y in points)
        self.parts.append(f'<path d="{path}" fill="none" stroke="{strong}" stroke-width="2.6" stroke-linejoin="round" '
                          f'marker-end="url(#a-{colour})"' + (f' marker-start="url(#a-{colour})"' if both else "")
                          + (' stroke-dasharray="7 5"' if dashed else "") + "/>")
        if label:
            self.text(at[0], at[1], label, size, strong, 600, anchor)

    def number(self, x, y, value, colour):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="14" fill="{COLOURS[colour][1]}"/>')
        self.text(x, y + 5, str(value), 15, "#FFFFFF", 700, "middle")

    def cells(self, x, y, w, h, items, size=14):
        """Bytes in a row: items are (text, colour, width in cells)."""
        for value, colour, count in items:
            self.rect(x, y, w * count, h, colour, radius=3)
            self.text(x + w * count / 2, y + h / 2 + size * 0.36, value, size, anchor="middle", mono=True, weight=600)
            x += w * count

    def svg(self):
        return "\n".join(self.parts) + "\n</svg>\n"


def the_idea():
    f = Figure("the-idea", 960, 484, "The same game, from floppy and with WHDLoad",
               "Left: a game started from floppy talks to the disk drive itself. Right: the Slave sends the game's disk "
               "reads to WHDLoad, which takes the data from memory or from the hard disk.")
    f.text(240, 78, "From floppy", 17, COLOURS["orange"][1], 700, "middle")
    f.text(720, 78, "With WHDLoad", 17, COLOURS["green"][1], 700, "middle")
    f.parts.append('<path d="M480 64V460" stroke="#90A4AE" stroke-width="1.5" stroke-dasharray="4 6"/>')
    f.card(90, 98, 300, 100, "purple", "The game", ["has taken over the whole Amiga", "reads the disk with its own code"], centre=True)
    f.arrow([(240, 198), (240, 268)], "orange", "drives the chips itself", (252, 238), anchor="start")
    f.card(90, 272, 300, 78, "orange", "Floppy drive", ["the disk has to be in the drive"], centre=True)
    f.text(240, 388, "AmigaOS is gone:", 15, SOFT, 600, "middle")
    f.text(240, 410, "to get it back, start the Amiga again.", 15, SOFT, 400, "middle")
    f.card(520, 98, 190, 100, "purple", "The game", ["runs as before,", "a few places changed"], centre=True)
    f.card(735, 98, 190, 100, "teal", "The Slave", ["small helper made", "for this one game"], centre=True)
    f.arrow([(710, 160), (731, 160)], "purple")
    f.arrow([(830, 198), (830, 222), (720, 222), (720, 240)], "teal", "asks for data", (842, 224), anchor="start")
    f.card(570, 244, 300, 78, "blue", "WHDLoad", ["the same program for every game"], centre=True)
    f.arrow([(650, 322), (650, 356)], "blue")
    f.arrow([(790, 322), (790, 356)], "blue")
    f.card(530, 360, 210, 72, "green", "Memory", ["if it was read ahead"], centre=True, size=13.5)
    f.card(752, 360, 176, 72, "green", "Hard disk", ["if it was not"], centre=True, size=13.5)
    f.text(720, 460, "One key ends the game and brings Workbench back.", 15, SOFT, 600, "middle")
    return f


def the_drawer():
    f = Figure("the-drawer", 960, 430, "What lies in the drawer of an installed game",
               "An installed game is a drawer with a Slave, an icon, the game's data and a read-me. WHDLoad itself, its "
               "settings file and the Kickstart images are shared by all games.")
    f.rect(28, 66, 560, 336, "grey", dashed=True, radius=12, fill="#FAFBFC")
    f.text(48, 94, "The game's drawer", 16, COLOURS["grey"][1], 700)
    f.card(48, 112, 250, 122, "teal", "Game.slave", ["The helper program", "that knows this one game.", "Says how much memory it wants."])
    f.card(318, 112, 250, 122, "blue", "Game.info", ["The icon to click.", "Its default tool is WHDLoad;", "its tooltypes are the options."])
    f.card(48, 256, 250, 124, "purple", "The game's data", ["Disk.1, Disk.2: whole floppies,", "or a drawer, often \"data\",", "with the single files."])
    f.card(318, 256, 250, 124, "green", "ReadMe", ["Which version of the game,", "how much memory,", "which key quits."])
    f.rect(612, 66, 320, 336, "grey", dashed=True, radius=12, fill="#FAFBFC")
    f.text(632, 94, "Shared by all games", 16, COLOURS["grey"][1], 700)
    f.card(632, 112, 280, 72, "blue", "C:WHDLoad", ["The program itself."])
    f.card(632, 198, 280, 72, "orange", "S:WHDLoad.prefs", ["Options for all games. Not needed."])
    f.card(632, 284, 280, 96, "purple", "DEVS:Kickstarts/", ["Only for games that need AmigaOS:", "ROM images and their .RTB files."], size=13.5)
    return f


def one_run():
    f = Figure("one-run", 960, 690, "One run, from the click to the way back",
               "Five lanes: user, AmigaOS, WHDLoad, Slave and game. Time runs downwards. AmigaOS is off from "
               "step 4 until WHDLoad has put everything back; a load from the hard disk wakes it for a moment.")
    lanes = [("You", "grey"), ("AmigaOS", "green"), ("WHDLoad", "blue"), ("Slave", "teal"), ("The game", "purple")]
    for i, (name, colour) in enumerate(lanes):
        x = 112 + i * 184
        f.parts.append(f'<path d="M{x} 100V664" stroke="{COLOURS[colour][1]}" stroke-width="1.4" stroke-dasharray="3 6" opacity="0.7"/>')
        f.rect(x - 76, 62, 152, 34, colour, fill=COLOURS[colour][1])
        f.text(x, 85, name, 16, "#FFFFFF", 700, "middle")
    f.parts.append('<rect x="212" y="262" width="168" height="296" rx="10" fill="#CFD8DC" opacity="0.55"/>')
    f.text(296, 300, "AmigaOS is off:", 14, INK, 700, "middle")
    f.text(296, 320, "no multitasking,", 13.5, INK, 400, "middle")
    f.text(296, 338, "no interrupts of its own", 13.5, INK, 400, "middle")

    def step(lane, y, h, lines, n):
        colour = lanes[lane][1]
        x = 112 + lane * 184
        f.rect(x - 82, y, 164, h, colour, shadow=True)
        f.number(x - 82, y, n, colour)
        for k, line in enumerate(lines):
            f.text(x, y + 23 + k * 18, line, 13.5, anchor="middle")
    step(0, 116, 36, ["double-click the icon"], 1)
    f.arrow([(194, 134), (210, 134)], "grey")
    step(1, 116, 36, ["starts WHDLoad"], 2)
    f.arrow([(378, 134), (394, 134)], "green")
    step(2, 116, 110, ["checks the machine,", "loads the Slave,", "gets the memory,", "reads the data ahead", "(Preload)"], 3)
    step(2, 250, 56, ["switches AmigaOS off,", "sets the chips"], 4)
    f.arrow([(562, 278), (578, 278)], "blue")
    step(3, 250, 74, ["loads the main program,", "changes the places", "that would go wrong"], 5)
    f.arrow([(746, 300), (762, 300)], "teal")
    step(4, 278, 46, ["runs"], 6)
    f.arrow([(848, 324), (848, 366), (750, 366)], "purple")
    step(3, 342, 54, ["\"I need data\" lands", "in the Slave"], 7)
    f.arrow([(582, 376), (566, 376)], "teal")
    step(2, 350, 92, ["copies it from memory,", "or wakes AmigaOS for", "a moment to read", "the hard disk"], 8)
    f.arrow([(562, 424), (578, 424)], "blue")
    step(3, 412, 36, ["hands back"], 9)
    f.arrow([(746, 430), (848, 430), (848, 448)], "teal")
    f.text(860, 440, "6 to 10 repeat", 13, COLOURS["purple"][1], 600)
    step(4, 452, 40, ["goes on playing"], 10)
    step(0, 500, 36, ["press the quit key"], 11)
    f.arrow([(194, 518), (394, 518)], "grey")
    step(2, 500, 56, ["sees the key at", "the next interrupt"], 12)
    f.text(580, 522, "(68010 or better. On a 68000 the Slave", 13, SOFT)
    f.text(580, 540, "looks for the key and calls WHDLoad.)", 13, SOFT)
    f.arrow([(480, 556), (480, 580)], "blue")
    step(2, 584, 56, ["writes held saves, puts", "chips and memory back"], 13)
    f.arrow([(398, 612), (382, 612)], "blue")
    step(1, 594, 36, ["Workbench is back"], 14)
    return f


def memory():
    f = Figure("memory", 960, 590, "Who owns the memory while a game runs",
               "Before: AmigaOS and programs use chip and fast memory. While the game runs: chip memory from address 0 is "
               "BaseMem; the old content is kept in other memory together with WHDLoad, the Slave, ExpMem and the data read ahead.")
    f.text(190, 80, "Before: AmigaOS", 16, COLOURS["green"][1], 700, "middle")
    f.text(610, 80, "While the game runs", 16, COLOURS["purple"][1], 700, "middle")

    def block(x, y, w, h, colour, lines, bold=True):
        f.rect(x, y, w, h, colour, radius=5)
        for i, line in enumerate(lines):
            f.text(x + w / 2, y + h / 2 + 5 + (i - (len(lines) - 1) / 2) * 19, line, 14.5 if i == 0 else 13.5,
                   weight=700 if i == 0 and bold else 400, anchor="middle")
    f.text(28, 118, "Fast", 14, SOFT, 700)
    f.text(28, 136, "memory", 14, SOFT, 700)
    f.text(28, 372, "Chip", 14, SOFT, 700)
    f.text(28, 390, "memory", 14, SOFT, 700)
    block(90, 98, 200, 214, "green", ["AmigaOS, programs", "and free memory"])
    block(90, 336, 200, 60, "grey", ["Free, or screens", "of AmigaOS"])
    block(90, 396, 200, 132, "green", ["AmigaOS", "vectors, system data,", "Workbench screen"])
    f.text(300, 526, "address 0", 13.5, SOFT, 600)
    block(490, 98, 240, 38, "green", ["AmigaOS, resting"])
    block(490, 136, 240, 38, "blue", ["WHDLoad"])
    block(490, 174, 240, 34, "teal", ["The Slave"])
    block(490, 208, 240, 52, "purple", ["ExpMem", "extra memory, if the Slave asks"])
    block(490, 260, 240, 52, "orange", ["Data read ahead (Preload)", "and the saved chip memory"])
    block(490, 336, 240, 60, "grey", ["Chip memory above BaseMem", "AmigaOS rests here too"])
    block(490, 396, 240, 132, "purple", ["BaseMem", "from address 0 up,", "8 KB to 2 MB,", "all for the game"])
    f.arrow([(290, 446), (396, 446), (396, 286), (486, 286)], "orange", "kept in", (388, 344), anchor="end")
    f.text(388, 362, "safety", 13.5, COLOURS["orange"][1], 600, "end")
    f.text(480, 566, "Example with fast memory. Without it, everything lies in the chip memory above BaseMem.", 14, SOFT, 600, "middle")
    f.arrow([(758, 528), (758, 400)], "purple", both=True)
    f.text(772, 440, "ws_BaseMemSize", 14, COLOURS["purple"][1], 700, mono=True)
    f.text(772, 460, "the Slave says", 13.5, SOFT)
    f.text(772, 478, "how much", 13.5, SOFT)
    f.arrow([(758, 258), (758, 210)], "purple", both=True)
    f.text(772, 232, "ws_ExpMem", 14, COLOURS["purple"][1], 700, mono=True)
    f.text(772, 250, "chip memory if there", 13.5, SOFT)
    f.text(772, 268, "is not enough fast", 13.5, SOFT)
    return f


def patching():
    f = Figure("patching", 960, 560, "How a game is changed so that it asks WHDLoad",
               "The game's call to its own disk loader is overwritten with a call into the Slave. The Slave turns the "
               "game's wishes into a WHDLoad call. The example addresses are made up.")
    f.text(28, 76, "Example. The game's program lies at $10000 and calls its own disk loader at $1A400.", 14.5, SOFT)
    f.text(28, 112, "Before", 17, COLOURS["orange"][1], 700)
    f.text(118, 112, "at $10560", 14, SOFT, mono=True)
    f.cells(28, 124, 58, 40, [("4E", "grey", 1), ("B9", "grey", 1), ("00", "orange", 1), ("01", "orange", 1), ("A4", "orange", 1), ("00", "orange", 1)])
    f.text(392, 149, "jsr $1A400", 16, mono=True, weight=700)
    f.arrow([(516, 144), (596, 144)], "orange")
    f.card(600, 96, 332, 94, "orange", "The game's own loader", ["turns the motor on, steps the head,", "reads and decodes the track"], size=13.5)
    f.card(28, 206, 440, 118, "teal", "Patch list in the Slave", ["PL_START", "PL_PS   $560,_load   ; put a jsr here", "PL_END"], mono=True)
    f.text(486, 252, "resload_Patch walks the list and", 14.5, INK)
    f.text(486, 272, "writes 6 bytes over the old call,", 14.5, INK)
    f.text(486, 292, "then empties the processor caches.", 14.5, INK)
    f.arrow([(248, 324), (248, 372)], "teal")
    f.text(28, 364, "After", 17, COLOURS["green"][1], 700)
    f.text(118, 364, "at $10560", 14, SOFT, mono=True)
    f.cells(28, 376, 58, 40, [("4E", "grey", 1), ("B9", "grey", 1), ("address of _load", "teal", 4)])
    f.text(392, 401, "jsr _load", 16, mono=True, weight=700)
    f.arrow([(516, 396), (596, 396)], "teal")
    f.card(600, 344, 332, 118, "teal", "_load, in the Slave", ["reads what the game wanted from the", "registers, puts it in WHDLoad's order:", "offset, length, disk number, address"], size=13.5)
    f.arrow([(766, 462), (766, 490)], "teal")
    f.card(28, 460, 520, 76, "blue", "WHDLoad", ["resload_DiskLoad copies the bytes to where the game wants them"], size=14)
    f.rect(600, 494, 332, 40, "blue")
    f.text(766, 519, "jsr (resload_DiskLoad,a2)", 14.5, mono=True, weight=600, anchor="middle")
    f.arrow([(600, 514), (552, 514)], "blue")
    return f


def disk_image():
    f = Figure("disk-image", 960, 430, "From a floppy to a number in a file",
               "A disk image holds the floppy's sectors one after the other. Block 880 is at byte 450,560. "
               "resload_DiskLoad copies any run of bytes from it.")
    cx, cy = 150, 235
    for r, colour in ((112, "#CFD8DC"), (94, "#B0BEC5"), (76, "#CFD8DC"), (58, "#B0BEC5"), (40, "#CFD8DC")):
        f.parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{colour}" stroke="#78909C"/>')
    f.parts.append(f'<path d="M{cx} {cy}L{cx + 76} {cy}A76 76 0 0 0 {cx + 65.8:.1f} {cy - 38}z" fill="{COLOURS["orange"][1]}" opacity="0.9"/>')
    f.parts.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="#CFD8DC" stroke="#78909C"/><circle cx="{cx}" cy="{cy}" r="20" fill="#FFFFFF" stroke="#78909C"/>')
    f.text(150, 90, "Floppy", 16, anchor="middle", weight=700)
    f.text(150, 378, "80 cylinders × 2 sides", 13.5, SOFT, anchor="middle")
    f.text(150, 397, "× 11 sectors × 512 bytes", 13.5, SOFT, anchor="middle")
    f.arrow([(272, 235), (332, 235)], "teal", "DIC", (302, 222))
    f.text(630, 90, "File Disk.1: 901,120 bytes, block after block", 16, anchor="middle", weight=700)
    widths = [("0", "grey", 1), ("1", "grey", 1), ("2", "grey", 1), ("…", "grey", 1), ("879", "grey", 1), ("880", "orange", 1), ("881", "orange", 1), ("882", "grey", 1), ("…", "grey", 1), ("1759", "grey", 1)]
    f.cells(340, 206, 59, 56, widths)
    f.arrow([(340, 288), (631, 288)], "orange", both=True)
    f.text(486, 310, "offset 880 × 512 = 450,560", 14.5, COLOURS["orange"][1], 700, "middle")
    f.arrow([(637, 288), (751, 288)], "blue", both=True)
    f.text(694, 310, "2 × 512 = 1,024", 14.5, COLOURS["blue"][1], 700, "middle")
    f.arrow([(694, 202), (694, 150)], "purple")
    f.rect(560, 112, 268, 36, "purple")
    f.text(694, 135, "memory of the game, $80000", 14.5, anchor="middle", weight=600)
    f.rect(340, 336, 592, 66, "blue", shadow=True)
    f.text(636, 363, "resload_DiskLoad (offset 450560, size 1024,", 15, anchor="middle", mono=True, weight=600)
    f.text(636, 385, "disk 1, destination $80000)", 15, anchor="middle", mono=True, weight=600)
    return f


def loading():
    f = Figure("loading", 960, 520, "The two ways a load can go",
               "If the data is in memory, WHDLoad copies it. If not, it brings AmigaOS back for a moment, reads the disk and "
               "switches AmigaOS off again.")
    f.card(28, 66, 250, 92, "purple", "The game", ["calls its loader;", "the call ends in the Slave"], centre=True)
    f.arrow([(278, 112), (346, 112)], "purple")
    f.card(350, 66, 250, 92, "teal", "The Slave", ["calls resload_LoadFile", "or resload_DiskLoad"], centre=True)
    f.arrow([(600, 112), (668, 112)], "teal")
    f.card(672, 66, 260, 92, "blue", "WHDLoad", ["Is the data already", "in memory?"], centre=True)
    f.rect(28, 212, 420, 230, "green", radius=12, fill="#F6FBF6")
    f.text(48, 240, "Yes: the fast way", 16.5, COLOURS["green"][1], 700)
    f.arrow([(740, 158), (740, 180), (238, 180), (238, 208)], "green", "yes", (720, 174), anchor="end")
    f.card(68, 256, 340, 72, "green", "Copy", ["from the data read ahead to the game"], centre=True)
    f.text(238, 360, "AmigaOS stays off.", 14.5, anchor="middle")
    f.text(238, 382, "The game goes on at once.", 14.5, anchor="middle")
    f.text(238, 412, "This is why Preload should be on.", 14.5, anchor="middle", weight=700)
    f.rect(480, 212, 452, 230, "orange", radius=12, fill="#FFFAF3")
    f.text(500, 240, "No: the long way", 16.5, COLOURS["orange"][1], 700)
    f.arrow([(860, 158), (860, 208)], "orange", "no", (870, 186), anchor="start")
    steps = ["Save what can be saved, bring AmigaOS partly back", "AmigaOS reads the file from the hard disk", "Switch AmigaOS off again, give the chips back"]
    for i, line in enumerate(steps):
        f.rect(520, 256 + i * 44, 392, 34, "orange")
        f.number(520, 273 + i * 44, i + 1, "orange")
        f.text(546, 278 + i * 44, line, 14)
    f.text(706, 410, "The screen or the sound can stumble. Some chip registers", 13.5, SOFT, anchor="middle")
    f.text(706, 428, "cannot be read, so they cannot be put back.", 13.5, SOFT, anchor="middle")
    f.arrow([(238, 442), (238, 468)], "green")
    f.arrow([(706, 442), (706, 468)], "orange")
    f.rect(28, 472, 904, 32, "blue")
    f.text(480, 493, "WHDLoad empties the processor caches and returns. The game goes on.", 14.5, anchor="middle", weight=600)
    return f


def vectors():
    f = Figure("vectors", 960, 560, "Why the quit key works without help from the game",
               "On a 68010 or better WHDLoad moves the processor's vector table. Every interrupt reaches WHDLoad first; it looks "
               "at the keyboard and then goes on to the game's own routine.")
    f.card(28, 66, 220, 112, "grey", "An interrupt", ["example: level 3,", "the picture is done.", "Table place $6C"], centre=True, size=13.5)
    f.arrow([(248, 124), (314, 124)], "grey")
    f.card(318, 74, 270, 100, "orange", "The processor", ["fetches the address from", "VBR + $6C, and not from $6C"], centre=True)
    f.arrow([(588, 124), (654, 124)], "orange")
    f.card(658, 74, 274, 100, "blue", "WHDLoad's own table", ["the VBR points here;", "the game never sees it"], centre=True)
    f.arrow([(795, 174), (795, 214)], "blue")
    f.card(618, 218, 314, 96, "blue", "WHDLoad's routine", ["Was a key pressed?", "Is it the quit key?"], centre=True)
    f.arrow([(618, 270), (526, 270)], "red", "yes", (574, 262))
    f.card(258, 218, 264, 96, "red", "The end", ["the game stops,", "Workbench comes back"], centre=True)
    f.arrow([(795, 314), (795, 364)], "green", "no", (808, 344), anchor="start")
    f.card(618, 368, 314, 90, "purple", "The game's table at $0", ["the game has written its own", "address at $6C, as it always does"], centre=True)
    f.arrow([(618, 414), (526, 414)], "purple")
    f.card(258, 368, 264, 90, "purple", "The game's routine", ["runs as on the real floppy", "version"], centre=True)
    f.rect(28, 484, 904, 56, "orange")
    f.text(480, 507, "A plain 68000 has no VBR: the table is always at $0 and belongs to the game.", 14.5, anchor="middle", weight=700)
    f.text(480, 528, "There the quit key works only if the Slave itself looks for it (or with an ACA500 board).", 14.5, anchor="middle")
    return f


def slave_header():
    f = Figure("slave-header", 960, 536, "The structure at the start of a Slave (54 bytes, version 20 and later)",
               "The structure WHDLoadSlave as rows of 16 bytes, coloured by what each field is for.")
    rows = [
        [("ws_Security", 4, "grey"), ("ws_ID  \"WHDLOADS\"", 8, "blue"), ("Version", 2, "blue"), ("Flags", 2, "orange")],
        [("ws_BaseMemSize", 4, "purple"), ("ws_ExecInstall", 4, "grey"), ("Game-Loader", 2, "teal"), ("Current-Dir", 2, "teal"), ("Dont-Cache", 2, "teal"), ("keys", 2, "red")],
        [("ws_ExpMem", 4, "purple"), ("name", 2, "green"), ("copy", 2, "green"), ("info", 2, "green"), ("kick-name", 2, "orange"), ("ws_kicksize", 4, "orange")],
        [("kick-crc", 2, "orange"), ("config", 2, "green"), ("Mem-Config", 2, "purple")],
    ]
    unit, left = 53, 84
    for i in range(16):
        f.text(left + unit * i + unit / 2, 78, str(i), 13, SOFT, anchor="middle", mono=True)
    y = 88
    for r, row in enumerate(rows):
        f.text(74, y + 33, str(r * 16), 14, SOFT, 700, "end", mono=True)
        x = left
        for name, size, colour in row:
            f.rect(x, y, unit * size, 52, colour, radius=4)
            words = name.split("-") if "-" in name else [name]
            for i, word in enumerate(words):
                f.text(x + unit * size / 2, y + 31 + (i - (len(words) - 1) / 2) * 17, word, 13.5, anchor="middle", weight=600, mono=size > 2)
            x += unit * size
        y += 62
    notes = [("blue", "Who it is: the mark and the version of WHDLoad it needs"), ("purple", "How much memory it wants"),
             ("teal", "Where its code starts, where the data lies, what not to keep in memory"), ("red", "The debug key and the quit key"),
             ("orange", "Special needs: the flags, and a Kickstart image"), ("green", "Texts and buttons for the start window"),
             ("grey", "Fixed: code that makes the file harmless when run as a program, and a field no longer used")]
    for i, (colour, line) in enumerate(notes):
        x, yy = 84 + (i % 2) * 330 - (30 if i % 2 else 0), 366 + (i // 2) * 0
        yy = 372 + i * 23
        f.rect(84, yy - 13, 18, 16, colour, radius=3)
        f.text(112, yy, line, 14.5)
    f.text(480, 304, "Fields of 2 bytes are distances from the start of the structure,", 13.5, SOFT)
    f.text(480, 322, "except Version, Flags, the CRC16 and the two keys.", 13.5, SOFT)
    return f


def fences():
    f = Figure("fences", 960, 470, "With a memory management unit: fences and caches",
               "Address ranges that are open while a game runs, and how each may be cached by default. Everything else is closed: "
               "touching it ends the game with a message.")
    f.text(250, 80, "What the game may touch", 16, anchor="middle", weight=700)
    f.text(620, 80, "Processor cache, by default", 16, anchor="middle", weight=700)
    rows = [("$0 to the end of BaseMem", "the game's memory", "purple", "off", "grey"),
            ("ExpMem", "extra memory", "purple", "on", "green"),
            ("The Slave and WHDLoad", "wherever they were loaded", "blue", "on", "green"),
            ("$BFD000 to $BFF000", "the two CIA chips", "teal", None, "grey"),
            ("$DFF000 to $DFF200", "the custom chips", "teal", None, "grey")]
    for i, (name, what, colour, cache, second) in enumerate(rows):
        y = 96 + i * 50
        f.rect(40, y, 420, 42, colour)
        f.text(54, y + 27, name, 15, weight=700)
        f.text(446, y + 27, what, 13.5, SOFT, anchor="end")
        if cache:
            f.rect(480, y, 280, 42, second)
            f.text(620, y + 27, cache, 14, anchor="middle", weight=600)
    f.rect(40, 356, 720, 46, "red", dashed=True)
    f.text(54, 385, "Everything else is closed to the processor", 15, COLOURS["red"][1], 700)
    f.text(746, 385, "a read or a write there is an access fault", 14, anchor="end")
    f.arrow([(760, 379), (800, 379)], "red")
    f.card(804, 316, 132, 112, "red", "Stop", ["the game ends,", "WHDLoad shows", "a message"], size=13)
    f.text(40, 436, "Used on the 68040 and 68060 without asking, on the 68030 only with the option MMU. Fences are set in pages of 4,096 bytes.", 13.5, SOFT)
    return f


def kickstart():
    f = Figure("kickstart", 960, 600, "A game that needs AmigaOS gets its own",
               "WHDLoad reads a Kickstart image and its relocation file, places the image in ExpMem with every address corrected, "
               "and the Slave starts it. It finds the game's drawer as a disk.")
    f.card(28, 62, 260, 94, "orange", "kick34005.A500", ["the ROM image, 262,144 bytes,", "supplied by the user"], centre=True, size=13.5)
    f.card(28, 170, 260, 94, "teal", "kick34005.A500.RTB", ["a list of the places in it", "that hold a ROM address"], centre=True, size=13.5)
    f.arrow([(288, 116), (340, 116), (340, 150), (376, 150)], "orange")
    f.arrow([(288, 218), (340, 218), (340, 184), (376, 184)], "teal")
    f.card(380, 96, 260, 138, "blue", "WHDLoad", ["checks size and CRC16,", "loads the image into ExpMem,", "corrects every listed address", "for the new place"], centre=True, size=13.5)
    f.text(790, 90, "ExpMem", 15.5, anchor="middle", weight=700)
    f.arrow([(640, 168), (694, 168)], "blue")
    f.rect(698, 104, 190, 128, "orange")
    f.text(793, 160, "Kickstart 1.3", 15.5, anchor="middle", weight=700)
    f.text(793, 182, "a copy at a new address", 13.5, anchor="middle")
    f.rect(698, 232, 190, 44, "purple")
    f.text(793, 259, "extra, if asked for", 14, anchor="middle", weight=600)
    f.arrow([(793, 276), (793, 316)], "orange")
    f.rect(28, 300, 660, 194, "purple", radius=12, fill="#FCF7FD")
    f.text(48, 328, "What then runs: a whole small Amiga", 16, COLOURS["purple"][1], 700)
    f.card(698, 320, 234, 116, "teal", "The Slave", ["changes many places in the", "Kickstart too, then starts it", "with a jump to its start + 2"], size=13.5, centre=True)
    f.arrow([(698, 378), (664, 378)], "teal")
    f.card(476, 344, 184, 130, "orange", "Kickstart", ["starts up as after", "power-on: exec, dos,", "graphics, the lot"], centre=True, size=13.5)
    f.arrow([(476, 408), (448, 408)], "orange")
    f.card(260, 344, 184, 130, "green", "Disks it finds", ["DF0: from Disk.1", "or DH0:, the game's", "drawer as a hard disk"], centre=True, size=13.5)
    f.arrow([(260, 408), (232, 408)], "green")
    f.card(48, 344, 180, 130, "purple", "The game", ["calls AmigaOS", "as it always did"], centre=True, size=13.5)
    f.rect(28, 520, 904, 56, "grey")
    f.text(480, 543, "Two different Kickstarts: the Amiga's own one rests meanwhile (it must be 2.0 or later).", 14.5, anchor="middle", weight=600)
    f.text(480, 564, "The one the game sees is a copy, of the version the game was written for.", 14.5, anchor="middle")
    return f


def relocation():
    f = Figure("relocation", 960, 640, "Inside a relocation file (.RTB)",
               "The first bytes of kick34005.A500.RTB read as a checksum followed by distances from one address in the ROM to "
               "the next, and what one correction does.")
    f.text(28, 74, "The first bytes of kick34005.A500.RTB", 15.5, weight=700)
    row = [("15", "blue", 1), ("26", "blue", 1), ("7D", "blue", 1), ("B3", "blue", 1), ("00", "orange", 1), ("00", "grey", 1), ("00", "orange", 1), ("04", "orange", 1),
           ("B4", "teal", 1), ("04", "teal", 1), ("08", "teal", 1), ("04", "teal", 1), ("04", "teal", 1), ("00", "orange", 1), ("02", "orange", 1), ("42", "orange", 1)]
    f.cells(28, 88, 56, 40, row, 15)
    f.arrow([(140, 128), (140, 152)], "blue")
    f.card(28, 156, 224, 112, "blue", "Which ROM", ["the checksum that stands", "in the ROM itself,", "24 bytes before its end"], size=13.5)
    f.arrow([(364, 128), (364, 152)], "orange")
    f.card(266, 156, 206, 112, "orange", "$00: a long step", ["skip to an even address,", "the next 2 bytes are", "the distance: 4"], size=13.5)
    f.arrow([(616, 128), (616, 152)], "teal")
    f.card(486, 156, 256, 112, "teal", "Not $00: a short step", ["the byte is the distance,", "$B4 = 180 bytes on,", "then 4, 8, 4 and 4"], size=13.5)
    f.arrow([(840, 128), (840, 152)], "orange")
    f.card(756, 156, 176, 112, "orange", "A long step", ["$0242 = 578", "bytes on"], size=13.5)
    f.text(28, 306, "So the places are", 15.5, weight=700)
    places = ["$4", "$B8", "$BC", "$C4", "$C8", "$CC", "$30E", "…"]
    x = 176
    for p in places:
        f.rect(x, 286, 84, 30, "teal", radius=15)
        f.text(x + 42, 306, p, 14.5, anchor="middle", mono=True, weight=600)
        x += 92
    f.text(28, 352, "What happens at each place, here at $4, when the ROM moves from $FC0000 to $280000 (made-up address)", 15, weight=700)
    f.cells(28, 366, 56, 40, [("00", "grey", 1), ("FC", "orange", 1), ("00", "grey", 1), ("D2", "grey", 1)], 15)
    f.text(140, 428, "$FC00D2, as in the ROM", 14, SOFT, anchor="middle")
    f.arrow([(268, 386), (596, 386)], "teal", "add the new place, take away the old", (432, 376))
    f.text(432, 408, "+ $280000 − $FC0000", 14.5, mono=True, anchor="middle", weight=600)
    f.cells(604, 366, 56, 40, [("00", "grey", 1), ("28", "green", 1), ("00", "grey", 1), ("D2", "grey", 1)], 15)
    f.text(716, 428, "$2800D2, right for the copy", 14, SOFT, anchor="middle")
    f.rect(28, 456, 442, 160, "grey", shadow=True)
    f.text(46, 484, "The end of the list", 15.5, weight=700)
    f.text(46, 510, "A long step with the distance 0.", 14.5)
    f.text(46, 532, "Kickstart 1.3 has 3,604 places in the list,", 14.5)
    f.text(46, 554, "Kickstart 1.2 has 3,419 and", 14.5)
    f.text(46, 576, "Kickstart 3.1 of the A1200 has 4,223.", 14.5)
    f.rect(490, 456, 442, 160, "purple", shadow=True)
    f.text(508, 484, "A second list, for Kickstart 1.2 and 1.3", 15.5, weight=700)
    f.text(508, 510, "After $FFFFFFFF come 19 offsets, 4 bytes each, then 0 and 0.", 14)
    f.text(508, 532, "There the ROM holds an address divided by 4,", 14)
    f.text(508, 554, "as the language BCPL does: $003FD2A2 × 4 = $FF4A88.", 14)
    f.text(508, 576, "Kickstart 3.1 has none of them.", 14)
    return f


FIGURES = [the_idea, the_drawer, one_run, memory, patching, disk_image, loading, vectors, slave_header, fences, kickstart, relocation]


def main():
    check = "--check" in sys.argv[1:]
    os.makedirs(OUT, exist_ok=True)
    behind = []
    for draw in FIGURES:
        figure = draw()
        path = os.path.join(OUT, figure.name + ".svg")
        new = figure.svg()
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old == new:
            continue
        behind.append(figure.name)
        if not check:
            with open(path, "w", encoding="utf-8") as out:
                out.write(new)
    if check and behind:
        sys.exit("behind src/eng/gen_whdload_figures.py: " + ", ".join(behind))
    print("pictures: %d, %s: %d" % (len(FIGURES), "behind" if check else "written", len(behind)))


if __name__ == "__main__":
    main()
