from typing import Any, Iterable, Sequence

from .style import STYLES, style
from .width import display_width

ALIGNS = ("left", "center", "right")


def _check_align(value: str) -> str:
    if value not in ALIGNS:
        raise ValueError(f"Unknown alignment {value!r}. Use one of: {', '.join(ALIGNS)}")
    return value


def _check_style(value: str | Sequence[str]) -> tuple[str, ...]:
    names = (value,) if isinstance(value, str) else tuple(value)
    for name in names:
        if name not in STYLES:
            raise ValueError(f"Unknown style {name!r}. Use one of: {', '.join(STYLES)}")
    return names


def _check_char(value: str, name: str) -> str:
    if not isinstance(value, str) or display_width(value) != 1:
        raise ValueError(f"{name} must be one character, for example '-', '=', '*' or '+'")
    return value


def _pad(text: str, width: int, align: str) -> str:
    """
    Pads the text with spaces to the given display width.
    """
    gap = width - display_width(text)
    if align == "right":
        return " " * gap + text
    if align == "center":
        left = gap // 2
        return " " * left + text + " " * (gap - left)
    return text + " " * gap


class Table:
    """
    A text table.

        table = Table(["Name", "City"], border="=", header_align="center")
        table.add_row(["John", "Malmo"])
        print(table)

    border       one character for the frame lines: "-", "=", "*", "+" or any other
    vertical     one character between the columns, "|" by default
    align        alignment of the cells: "left", "center", "right",
                 or a list with one alignment per column
    header_align alignment of the headers, the same values as align
    header_style style of the headers: "plain", "bold", "italic" or a list of them
    padding      spaces between a cell and the vertical line
    """

    def __init__(
        self,
        headers: Sequence[Any] | None = None,
        rows: Iterable[Sequence[Any]] = (),
        *,
        border: str = "-",
        vertical: str = "|",
        align: str | Sequence[str] = "left",
        header_align: str | Sequence[str] = "left",
        header_style: str | Sequence[str] = "bold",
        padding: int = 1,
    ) -> None:
        self.headers = [str(value) for value in headers] if headers is not None else None
        self.rows: list[list[str]] = []
        self.border = _check_char(border, "border")
        self.vertical = _check_char(vertical, "vertical")
        self.align = align
        self.header_align = header_align
        self.header_style = _check_style(header_style)
        if padding < 0:
            raise ValueError("padding cannot be negative")
        self.padding = padding
        for row in rows:
            self.add_row(row)

    def add_row(self, row: Sequence[Any]) -> "Table":
        """
        Adds a row. None becomes an empty cell. Returns the table, so calls can be chained.
        """
        cells = ["" if value is None else str(value) for value in row]
        if self.headers is not None and len(cells) != len(self.headers):
            raise ValueError(f"The row has {len(cells)} cells, but the table has {len(self.headers)} columns")
        if self.rows and len(cells) != len(self.rows[0]):
            raise ValueError(f"The row has {len(cells)} cells, but earlier rows have {len(self.rows[0])}")
        self.rows.append(cells)
        return self

    def _columns(self) -> int:
        if self.headers is not None:
            return len(self.headers)
        return len(self.rows[0]) if self.rows else 0

    def _aligns(self, value: str | Sequence[str], count: int) -> list[str]:
        if isinstance(value, str):
            return [_check_align(value)] * count
        aligns = [_check_align(item) for item in value]
        if len(aligns) != count:
            raise ValueError(f"Got {len(aligns)} alignments for {count} columns")
        return aligns

    def render(self) -> str:
        """
        Returns the table as one string.
        """
        count = self._columns()
        if count == 0:
            return ""
        all_rows = ([self.headers] if self.headers is not None else []) + self.rows
        widths = [max(display_width(row[i]) for row in all_rows) for i in range(count)]
        cell_aligns = self._aligns(self.align, count)
        head_aligns = self._aligns(self.header_align, count)
        space = " " * self.padding

        line = self.border * (sum(widths) + count * (2 * self.padding + 1) + 1)

        def draw(cells: list[str], aligns: list[str], names: tuple[str, ...] = ()) -> str:
            parts = [style(_pad(cell, widths[i], aligns[i]), *names) for i, cell in enumerate(cells)]
            inner = f"{space}{self.vertical}{space}".join(parts)
            return f"{self.vertical}{space}{inner}{space}{self.vertical}"

        lines = [line]
        if self.headers is not None:
            lines += [draw(self.headers, head_aligns, self.header_style), line]
        lines += [draw(row, cell_aligns) for row in self.rows]
        if self.rows:
            lines.append(line)
        return "\n".join(lines)

    def __str__(self) -> str:
        return self.render()


def print_table(
    headers: Sequence[Any] | None,
    rows: Iterable[Sequence[Any]],
    **options: Any,
) -> None:
    """
    Builds and prints a table in one call. Takes the same options as Table.
    """
    print(Table(headers, rows, **options))
