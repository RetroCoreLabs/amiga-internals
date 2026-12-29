# How facts are sourced

Every fact on this site says where it comes from. A reader must be able to check it.

## Kinds of source, best first

1. **A Commodore document:** a manual, a board schematic, a service manual. Named with edition and page or sheet.
2. **A chip maker's data sheet.** Named with its date or revision.
3. **A measurement or a test on the real machine or the real ROM.** The page says what was run and what was seen.
4. **Another site or book.** Named and linked. Used when the first three are silent.

## Details the documents leave out

The Commodore documents are silent or unclear on many details: exact timing, odd cases, registers of the later board chips. Such a detail is taken from working technical reference code, checked there by reading it, and written as a fact. It is put in a box marked "Not in the Commodore documents", so a reader knows no Commodore document backs it.

When a document and the reference code disagree on a detail, two separate reference implementations are read and the internet is searched widely for what real machines do. The page then gives what the document says, what each of the two implementations does, what the search found with links, and which value the page uses and why. Where nothing else decides, the reference code's value is used, because that code runs the real software.

The reference code is two open-source Amiga emulators, [WinUAE](https://github.com/tonioni/WinUAE) and [FS-UAE](https://github.com/FrodeSolheim/fs-uae). Every detail taken from them links to the exact file and lines on GitHub, pinned to the commit that was read, so it can be checked:

```markdown
!!! info "Not in the Commodore documents"
    The detail, stated exactly.
    Source: [WinUAE, custom.cpp lines 69 to 73](https://github.com/tonioni/WinUAE/blob/d90954e20349370bb934f4fc96321184b5de2983/custom.cpp#L69-L73).
```

Both programs are under the GNU General Public License. Their code, tables and comments are never copied here; the pages describe the hardware behaviour in our own words.

Something found in neither is written as "Not known", with what would settle it.

## Rules

- A fact with no Commodore document behind it is written in a "Not in the Commodore documents" box. If something is not known at all, the page says "Not known".
- When two documents disagree, the page gives both and says which one a test or the reference code supports.
- Text, tables and drawings from Commodore documents are described in our own words. Short quotes are marked as quotes.
- No ROM image, disk image or scanned manual is kept in this repository. The pages link to where they can be found.
- Numbers are written with their base: `$DFF000` or `0xDFF000` for hex, plain digits for decimal.
- Diagrams are Mermaid, with the house colours of the RetroCore Labs standard. A picture Mermaid cannot draw (memory maps, bytes, before and after) is an SVG file under `src/docs/assets/`, written by a script in `src/eng/`, with its own light background and a text that says what it shows.
