# How facts are sourced

Each page names its sources, so that a reader can check it. A detail that no Commodore document gives is marked.

## Kinds of source, best first

1. **A Commodore document:** a manual, a board schematic, a service manual. Named with edition and page or sheet.
2. **A chip maker's data sheet.** Named with its date or revision.
3. **A measurement or a test on the real machine or the real ROM.** The page says what was run and what was seen.
4. **Another site or book.** Named and linked. Used when the first three are silent.

## Details the documents leave out

The Commodore documents are silent or unclear on many details: exact timing, odd cases, registers of the later board chips. Such a detail is put in a box marked "Not in the Commodore documents", so a reader knows no Commodore document backs it. When a driver, a data sheet, a test or a web page backs it, the box names that source. When the box names no source, the detail has not been checked against a document.

When documents disagree on a detail, or a document does not fit what programs need, the internet is searched for what real machines do. The page then gives what each document says, what the search found with links, and which value the page uses. When nothing settles it, the page says so.

The box looks like this:

```markdown
!!! info "Not in the Commodore documents"
    The detail, stated exactly.
    Source: the driver, data sheet, test or web page that backs it, with a link to the exact place.
```

## Rules

- A fact with no Commodore document behind it is written in a "Not in the Commodore documents" box. If something is not known at all, the page says "Not known".
- When two documents disagree, the page gives both and says which one a test supports, if there was one.
- Text, tables and drawings from Commodore documents are described in our own words. Short quotes are marked as quotes.
- No ROM image, disk image or scanned manual is kept in this repository. The pages link to where they can be found.
- Numbers are written with their base: `$DFF000` or `0xDFF000` for hex, plain digits for decimal.
- Diagrams are Mermaid, with the house colours of the RetroCore Labs standard. A picture Mermaid cannot draw (memory maps, bytes, before and after) is an SVG file under `src/docs/assets/`, written by a script in `src/eng/`, with its own light background and a text that says what it shows.
