# neattable

**Neat text tables and simple text styles for the terminal. Pure Python, no dependencies.**

```
==================================
|     Event     |  City  | Price |
==================================
| Jazz night    | Prague |    25 |
| Opera         | Vienna |   120 |
| Rock festival | Lisbon |  85.5 |
==================================
```

## Features

- **Tables** with a frame of your choice: `-`, `=`, `*`, `+` or any other character
- **Alignment**: left, center or right, for headers and cells, for all columns or each one separately
- **Text styles**: bold, italic, or both at once, anywhere inside a normal `print`
- **Wide characters** done right: emoji, accented letters and CJK keep the frame straight
- **Safe output**: styles turn off by themselves in files, pipes and logs
- **Zero dependencies**: only the Python standard library
- **Clear errors**: wrong rows or options explain what is wrong

## Installation

```bash
pip install neattable
```

Requires Python 3.10 or newer.

## Quick start

```python
from neattable import print_table

print_table(["Name", "City"], [["Lukas", "Berlin"], ["Sofia", "Madrid"]])
```

```
------------------
| Name  | City   |
------------------
| Lukas | Berlin |
| Sofia | Madrid |
------------------
```

## Tables

There are two ways to build a table.

**All data at once** — use `print_table`:

```python
from neattable import print_table

print_table(
    ["Event", "City", "Price"],
    [
        ["Jazz night", "Prague", 25],
        ["Opera", "Vienna", 120],
        ["Rock festival", "Lisbon", 85.5],
    ],
    border="=",
)
```

**Row by row**, for example in a loop — use `Table` and `add_row`:

```python
from neattable import Table

table = Table(["Name", "City", "Age"], border="=", align=["left", "left", "right"])
table.add_row(["Emma", "Amsterdam", 31]).add_row(["Matteo", "Rome", 27])
print(table)
```

```
============================
| Name   | City      | Age |
============================
| Emma   | Amsterdam |  31 |
| Matteo | Rome      |  27 |
============================
```

`add_row` returns the table, so calls can be chained. `None` becomes an empty cell.

### Frames

Any single character can be the frame:

```python
print_table(["Name", "City"], [["Anna", "Vienna"]], border="*")
```

```
*****************
| Name | City   |
*****************
| Anna | Vienna |
*****************
```

The column separator and the space around cells can be changed too:

```python
print_table(["Name", "City"], [["Elsa", "Stockholm"]], border="~", vertical=":", padding=2)
```

```
~~~~~~~~~~~~~~~~~~~~~~~~
:  Name  :  City       :
~~~~~~~~~~~~~~~~~~~~~~~~
:  Elsa  :  Stockholm  :
~~~~~~~~~~~~~~~~~~~~~~~~
```

### Alignment

`align` sets the cells, `header_align` sets the headers. Give one value for every column,
or a list with one value per column:

```python
print_table(
    ["Event", "City", "Price"],
    [["Jazz night", "Prague", 25], ["Opera", "Vienna", 120], ["Rock festival", "Lisbon", 85.5]],
    border="=",
    header_align="center",
    align=["left", "center", "right"],
)
```

```
==================================
|     Event     |  City  | Price |
==================================
| Jazz night    | Prague |    25 |
| Opera         | Vienna |   120 |
| Rock festival | Lisbon |  85.5 |
==================================
```

### Header style

Headers are bold by default. Change it with `header_style`:

```python
print_table(headers, rows, header_style="italic")             # italic
print_table(headers, rows, header_style="plain")              # no style
print_table(headers, rows, header_style=["bold", "italic"])   # bold italic
```

### Emoji and accented letters

The frame stays straight even with characters that take two cells in the terminal:

```python
print_table(
    ["Name", "City", "Mood"],
    [["Zoë", "Brussels", "🙂"], ["Søren", "Copenhagen", "🎉🎉"], ["Łukasz", "Kraków", None]],
    border="*",
    align="center",
)
```

```
******************************
| Name   | City       | Mood |
******************************
|  Zoë   |  Brussels  |  🙂  |
| Søren  | Copenhagen | 🎉🎉 |
| Łukasz |   Kraków   |      |
******************************
```

How emoji look depends on the terminal font, but the frame is calculated correctly.

## Text styles

`bold`, `italic` and `style` return a normal string, so they work anywhere inside `print`:

```python
from neattable import bold, italic, style

print(bold("--- Main menu ---"))                   # the whole line
print("Total:", bold(170), "EUR")                  # one word
print(f"Status: {italic('stopped')}")              # inside an f-string
print(style("Warning", "bold", "italic"))          # several styles at once
```

Styled text can also go into table cells, the frame stays straight:

```python
print_table(["#", "Menu"], [[1, "Show all"], [2, bold("Exit")]])
```

### When styles are shown

| Situation                                   | Styles |
|---------------------------------------------|--------|
| Terminal                                    | on     |
| Output to a file, a pipe or CI logs         | off    |
| `NO_COLOR` environment variable is set      | off    |
| `FORCE_COLOR` environment variable is set   | on     |

**PyCharm:** the Run window is not a real terminal, so styles are off there by default.
Run the program from the PyCharm Terminal tab, turn on
*Run → Edit Configurations → Modify options → Emulate terminal in output console*,
or add `FORCE_COLOR=1` to the environment variables of the run configuration.

Italic also needs a terminal font that has an italic version.

## All table options

| Option         | Values                                                | Default  |
|----------------|-------------------------------------------------------|----------|
| `border`       | one character: `"-"`, `"="`, `"*"`, `"+"`, ...        | `"-"`    |
| `vertical`     | one character between columns                         | `"\|"`   |
| `align`        | `"left"`, `"center"`, `"right"` or a list per column  | `"left"` |
| `header_align` | the same as `align`                                   | `"left"` |
| `header_style` | `"plain"`, `"bold"`, `"italic"` or a list of them     | `"bold"` |
| `padding`      | number of spaces around each cell                     | `1`      |

## Errors

Mistakes stop the program with a `ValueError` that says what is wrong:

```python
print_table(["Name", "City"], [["Lukas"]])
# ValueError: The row has 1 cells, but the table has 2 columns

print_table(["Name"], [["Lukas"]], align="middle")
# ValueError: Unknown alignment 'middle'. Use one of: left, center, right

print_table(["Name"], [["Lukas"]], border="==")
# ValueError: border must be one character, for example '-', '=', '*' or '+'
```

## Development

```bash
git clone https://github.com/OleksandrMekhed/neattable
cd neattable
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest                      # run the tests
python examples/demo.py     # see all features in the terminal
```

## License

MIT