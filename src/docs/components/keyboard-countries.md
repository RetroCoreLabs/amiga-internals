# Keyboards of the countries

What is printed on the keys of the American, British, Norwegian, Danish and Swedish/Finnish keyboards, and what each key gives with the key map of the country. Where the keys sit is on [Keyboards of the Amiga models](keyboard-models.md).

The keyboard does not know its country. It sends the same code for the same place, whatever is printed there. The key map in the computer turns the code into a character. On Workbench 1.3 the program `System/SetMap` puts it in place, on 3.1 the preferences program `Prefs/Input` ("Keyboard Type").

The startup file of the American Workbench 1.3 (34.20) runs `SetMap usa1` with the remark "Activate the ()/* on keypad", the Norwegian one (34.21) `SetMap n` with the same remark. So the map that the machine starts with lacks the pad keys that came with the A500, and a disk without that line leaves them dead.

| Country | Key map | Keys | Chart in the A500 manual |
|---|---|---|---|
| America | `usa1` | 94 | not compared |
| Britain | `gb` | 94 | C-16 |
| Norway | `n` | 96 | C-22 |
| Denmark | `dk` | 96 | C-9 |
| Sweden and Finland | `s` | 96 | C-21 |

There is no key map for Finland of its own on any Workbench disk that was looked at; the manual has one chart for both countries.

## Print

"Above" is printed at the top left and comes with Shift. "Below" is what the key gives alone. "Right" is the extra print at the right-hand side of the Nordic keys.

### Britain, where it differs from America

| Code | America, above and below | Britain, above and below |
|---|---|---|
| `$02` | `@` `2` | `"` `2` |
| `$03` | `#` `3` | `£` `3` |
| `$2A` | `"` `'` | `@` `#` |

Key `$00` has `~` over `` ` `` on the photograph of a British A500, as in America. The chart C-16 has an apostrophe there, and the key map `gb` gives one.

### Shared by Norway, Denmark and Sweden/Finland

| Code | Above | Below | Right, above | Right, below |
|---|---|---|---|---|
| `$02` | `"` | `2` | `@` | |
| `$06` | `&` | `6` | `^` | |
| `$07` | `/` | `7` | `&` | |
| `$08` | `(` | `8` | `*` | |
| `$09` | `)` | `9` | `(` | |
| `$0A` | `=` | `0` | `)` | |
| `$0B` | `?` | `+` | `_` | `-` |
| `$0C` | `` ` `` | `´` | `+` | `=` |
| `$1A` | Å | | | |
| `$1B` | `^` | `¨` | | |
| `$2B` (extra key) | `*` | `'` | | |
| `$38` | `;` | `,` | `<` | |
| `$39` | `:` | `.` | `>` | |
| `$3A` | `_` | `-` | `?` | `/` |
| `$5A` (pad) | `{` | `[` | | |
| `$5B` (pad) | `}` | `]` | | |

The other keys have the American print. The charts draw `$0C` as `\` over `/`; the photographed keys and the key maps have the two accents.

### Where the three differ

| Code | Norway | Denmark | Sweden and Finland |
|---|---|---|---|
| `$03` | `£` over `3`, right `#` | `#` over `3` | `£` over `3`, right `#` |
| `$04` | `$` over `4` | `¤` over `4`, right `$` | `$` over `4` |
| `$29` | Ø, right `:` over `;` | Æ, right `:` over `;` | Ö, right `:` over `;` |
| `$2A` | Æ, right `"` over `'` | Ø, right `"` over `'` | Ä, right `"` over `'` |
| `$30` (extra key) | `>` over `<`, right `¦` over `\` | `>` over `<` | `>` over `<` |

Norway and Denmark have Æ and Ø the other way round.

A Swedish A1200 has `(` and `)` on the two pad keys, not `{ [` and `} ]`, and a whole bar on `$0D`.

### Print on the front of the number pad

On the A500, A2000 and A3000: `(` Num L, `)` Scr L, `*` Prt Sc, 7 Home, 8 up, 9 Pg Up, 4 left, 6 right, 1 End, 2 down, 3 Pg Dn, 0 Ins, `.` Del. The key maps do not use this print: these keys give their digits.

## What the keys give

Read from the key map files on the disks of Workbench 1.3 (34.20). The files on the disks of 1.3 (34.21, Norwegian), 2.04, 2.1 (38.35) and 3.1 (40.42) hold the same maps for these four countries.

Four characters for each key: alone, with Shift, with Alt, with Shift and Alt. An underlined accent waits for the next letter.

| Code | `gb` | `n` | `dk` | `s` |
|---|---|---|---|---|
| `$00` | `'` `~` `` ` `` `~` | `` ` `` `~` `` ` `` `~` | as `n` | as `n` |
| `$01` | `1` `!` `¹` `!` | as `gb` | as `gb` | as `gb` |
| `$02` | `2` `"` `²` `@` | as `gb` | as `gb` | as `gb` |
| `$03` | `3` `£` `³` `#` | as `gb` | `3` `#` `³` `#` | as `gb` |
| `$04` | `4` `$` `¢` `$` | as `gb` | `4` `¤` `¢` `$` | as `gb` |
| `$05` | `5` `%` `¼` `%` | as `gb` | as `gb` | as `gb` |
| `$06` | `6` `^` `½` `^` | `6` `&` `½` `^` | as `n` | as `n` |
| `$07` | `7` `&` `¾` `&` | `7` `/` `¾` `&` | as `n` | as `n` |
| `$08` | `8` `*` `·` `*` | `8` `(` `·` `*` | as `n` | as `n` |
| `$09` | `9` `(` `«` `(` | `9` `)` `«` `(` | as `n` | as `n` |
| `$0A` | `0` `)` `»` `)` | `0` `=` `»` `)` | as `n` | as `n` |
| `$0B` | `-` `_` `-` `_` | `+` `?` `-` `_` | as `n` | as `n` |
| `$0C` | `=` `+` `=` `+` | <u>´</u> <u>`` ` ``</u> `=` `+` | as `n` | as `n` |
| `$0D` | `\` `\|` `\` `\|` | as `gb` | as `gb` | as `gb` |
| `$1A` | `[` `{` `[` `{` | å Å `[` `{` | as `n` | as `n` |
| `$1B` | `]` `}` `]` `}` | <u>¨</u> <u>^</u> `]` `}` | as `n` | as `n` |
| `$29` | `;` `:` `;` `:` | ø Ø `;` `:` | æ Æ `;` `:` | ö Ö `;` `:` |
| `$2A` | `#` `@` `'` `"` | æ Æ `'` `"` | ø Ø `'` `"` | ä Ä `´` `"` |
| `$2B` | nothing | `'` `*`, Alt changes nothing | `'` `*` `·` `·` | `'` `*` ü Ü |
| `$30` | nothing | `<` `>` `\` `\|` | `<` `>` `«` `»` | as `n` |
| `$38` | `,` `<` `,` `<` | `,` `;` `,` `<` | as `n` | as `n` |
| `$39` | `.` `>` `.` `>` | `.` `:` `.` `>` | as `n` | as `n` |
| `$3A` | `/` `?` `/` `?` | `-` `_` `/` `?` | as `n` | as `n` |
| `$5A` | `(` always | `[` `{` | as `n` | as `n` |
| `$5B` | `)` always | `]` `}` | as `n` | as `n` |

In the Danish map Shift with pad 7 gives `~` and Shift with pad 8 gives `@`. Nothing on the keys tells it.

The right-hand print on the Nordic keys is what the key gives with Alt (below) and with Shift and Alt (above).

### Where print and key map do not agree

- `$00`, Britain: print `` ` ``, key map `'`. With Alt it gives `` ` ``.
- `$2A`, Sweden: print `'` at the right, key map `´` with Alt.
- `$2B` and `$30` give characters with Alt that are not on the key: `·` and `«` `»` in Denmark, ü, Ü, `\` and `|` in Sweden.
- `$0D`: print is a bar broken in two, the character is the plain bar `|`.

### The maps of Workbench 1.2 for the A1000 are different

The disk of Workbench 1.2 (33.43) for the German A1000 holds other maps under the same names. The five pad codes `$5A` to `$5E` give nothing, and:

| Map | Code | 33.43 | From 1.3 |
|---|---|---|---|
| `gb` | `$00` | `` ` `` `°` | `'` `~` |
| `gb` | `$2A` | `'` `@` | `#` `@` |
| `n` | `$02`, `$03`, `$06` | the two Alt characters change places | |
| `n` | `$30` | `<` `>` `«` `»` | `<` `>` `\` `\|` |
| `dk` | `$00` | `{` `[` | `` ` `` `~` |
| `dk` | `$04` | `4` `$` | `4` `¤` |
| `dk` | `$07` | `7` `\` | `7` `/` |
| `dk` | `$0D` | `}` `]` | `\` `\|` |
| `dk` | `$1B` | `*` `/` | <u>¨</u> <u>^</u> |
| `dk` | `$2B` | `\|` `^` | `'` `*` |
| `s` | `$0D` | `*` `^` | `\` `\|` |
| `s` | `$2B` | ü Ü `~` `§` | `'` `*` ü Ü |

The 1.2 disk for the A500 (33.56) has the maps of 1.3 with small differences: `dk` `$1B` gives a plain `^`, `s` `$0D` still gives `*` `^`, and in `gb` the pad `+` gives a dot when Shift or Alt is held and Help gives nothing.

So the A1000 keyboards of these countries may have had another print than the A500's. No photograph or chart of one was found; what was printed on them is not known.

## Not looked at

The German, French, Italian, Spanish, Swiss, Canadian and Icelandic keyboards. The A500 manual has charts for more countries in the same appendix, and the disks have the key maps `d`, `f`, `i`, `e`, `ch1`, `ch2`, `cdn` and `is`.

## Sources

- Introduction to the Amiga 500, Commodore, 1987, appendix C, pages C-9, C-16, C-21 and C-22. [Scan on archive.org](https://archive.org/details/1987-introduction-to-the-amiga-500).
- The files `devs/keymaps/gb`, `n`, `dk` and `s` on the Workbench and Extras disks named above, read byte by byte. How a key map is built: Amiga ROM Kernel Reference Manual, Libraries, chapter [Keymap Library](https://wiki.amigaos.net/wiki/Keymap_Library).
- Photographs of keyboards: British and Danish A500 and Swedish A1200 in the [Big Book of Amiga Hardware](https://bigbookofamigahardware.com/bboah/product.aspx?id=8), pictures [a500_2_big.jpg](https://bigbookofamigahardware.com/bboah/media/download_photos/a500_2_big.jpg), [a500_1_big.jpg](https://bigbookofamigahardware.com/bboah/media/download_photos/a500_1_big.jpg) and [a1200key_swedish_1_big.jpg](https://bigbookofamigahardware.com/bboah/media/download_photos/a1200key_swedish_1_big.jpg); [Norwegian A3000 keyboard](http://amiga.kolla.no/A3000-keyboard-n.jpg).
