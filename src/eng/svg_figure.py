"""What the scripts that draw the pictures of the site share: the colours, the parts of a picture, and
writing or checking the files. Only the standard library is used.

Every picture has its own light background, so it reads the same on the light and the dark page. Text is
at least 13 units high and at least 4.5:1 against what is behind it.
"""
import os
import sys
from html import escape

# name: (light fill, strong colour for borders, title bars and arrows)
COLOURS = {
    "blue": ("#E3F2FD", "#0D47A1"),
    "teal": ("#E0F7FA", "#006978"),
    "green": ("#E8F5E9", "#1B5E20"),
    "purple": ("#F3E5F5", "#6A1B9A"),
    "orange": ("#FFF3E0", "#B53D00"),
    "magenta": ("#FCE4EC", "#AD1457"),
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


def run(figures, folder, script):
    """Writes the pictures into the folder; with --check it only fails when a file is behind the script."""
    check = "--check" in sys.argv[1:]
    os.makedirs(folder, exist_ok=True)
    behind = []
    for draw in figures:
        figure = draw()
        path = os.path.join(folder, figure.name + ".svg")
        new = figure.svg()
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old == new:
            continue
        behind.append(figure.name)
        if not check:
            with open(path, "w", encoding="utf-8") as out:
                out.write(new)
    if check and behind:
        sys.exit("behind " + script + ": " + ", ".join(behind))
    print("pictures: %d, %s: %d" % (len(figures), "behind" if check else "written", len(behind)))
