# Colours in diagrams

One meaning for each colour, in every diagram of this repository. The diagrams of the site are pictures drawn by the scripts in `src/eng/`: a light card, boxes with a strong title bar and dark text on a pale fill. Their colours are in `src/eng/svg_figure.py` and mean the same as here: blue `cpu`, teal `chip`, green `mem`, purple `disk`, magenta `out`, grey `bus`, orange `act`, red `stop`.

The rest of this page is for a diagram in Mermaid. It has strong fills with white text (black on amber) and a light border, so it can be read on the light and on the dark page.

## The colours

| Name | Use it for | Fill | Border | Text | Contrast of the text |
|---|---|---|---|---|---:|
| `cpu` blue | The processor, and what a program or Kickstart does | `#1565C0` | `#90CAF9` | `#fff` | 5.8 |
| `chip` teal | Custom chips, CIAs, bridges and card logic, and the parts inside them | `#006978` | `#80DEEA` | `#fff` | 6.4 |
| `mem` green | Memory, and data that lies in it | `#2E7D32` | `#A5D6A7` | `#fff` | 5.1 |
| `disk` purple | Drives, disks, ROMs, files and partitions: what stays when the power is off | `#7B1FA2` | `#CE93D8` | `#fff` | 8.2 |
| `out` magenta | What leaves the computer: picture, sound, network, plugs and pins | `#AD1457` | `#F48FB1` | `#fff` | 7.0 |
| `bus` grey | Expansion: slots, cards, buses and the wires between parts | `#455A64` | `#B0BEC5` | `#fff` | 7.2 |
| `act` amber | A question, a choice, or a state that waits | `#FFB300` | `#E65100` | `#000` | 11.7 |
| `stop` red | Reset, interrupts, refusals and errors | `#C62828` | `#EF9A9A` | `#fff` | 5.6 |

WCAG 2.1 level AA asks for a contrast of 4.5 for text. The numbers are calculated with the formula of that standard. On a dark page the dark fills would be hard to see by themselves; the light borders have at least 6.7 there. On a white page the dark fills stand out by themselves, and amber has its dark border.

## Lines to paste

Take only the lines the diagram uses.

```text
    classDef cpu fill:#1565C0,stroke:#90CAF9,stroke-width:2px,color:#fff
    classDef chip fill:#006978,stroke:#80DEEA,stroke-width:2px,color:#fff
    classDef mem fill:#2E7D32,stroke:#A5D6A7,stroke-width:2px,color:#fff
    classDef disk fill:#7B1FA2,stroke:#CE93D8,stroke-width:2px,color:#fff
    classDef out fill:#AD1457,stroke:#F48FB1,stroke-width:2px,color:#fff
    classDef bus fill:#455A64,stroke:#B0BEC5,stroke-width:2px,color:#fff
    classDef act fill:#FFB300,stroke:#E65100,stroke-width:2px,color:#000
    classDef stop fill:#C62828,stroke:#EF9A9A,stroke-width:2px,color:#fff
```

Then name the boxes: `class CPU,M68 cpu`.

## Rules

- Choose the colour by what the box **is**, not by how the diagram looks. Memory is green on every page.
- In Mermaid, never pale fills, and never text in the colour of the border.
- Never say something by colour alone. The words in the box must say it too, for readers who do not see the colours.
- Every `classDef` line has `fill`, `stroke`, `stroke-width:2px` and `color`. No other colours.
- No theme line (`%%{init}%%`) in a diagram. The site and GitHub choose light or dark by themselves.
- A diagram with one colour only says nothing with it. That is fine; do not add colours for decoration.
- The site shows the text colours of the `classDef` lines only because of `src/docs/js/mermaid-init.js`. Without it the site tool puts its own text colour in every box.
- A wide diagram is shrunk to the width of the page, and its text with it. If the text comes out smaller than the text of the page, let the diagram run from top to bottom (`flowchart TB`).
- Look at the page in the light and in the dark setting before sending the change.
