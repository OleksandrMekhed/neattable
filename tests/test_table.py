import pytest

from neattable import Table, bold, display_width, italic, style


@pytest.fixture(autouse=True)
def no_styles(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.delenv("FORCE_COLOR", raising=False)


def test_basic_table():
    table = Table(["Name", "City"], [["John", "Malmo"], ["Alex", "Lund"]])
    assert str(table) == (
        "----------------\n"
        "| Name | City  |\n"
        "----------------\n"
        "| John | Malmo |\n"
        "| Alex | Lund  |\n"
        "----------------"
    )


@pytest.mark.parametrize("char", ["-", "=", "*", "+"])
def test_border_styles(char):
    lines = str(Table(["A"], [["x"]], border=char)).splitlines()
    assert lines[0] == char * 5
    assert lines[-1] == char * 5


def test_align_right_and_center():
    table = Table(["Price"], [[5], [150]], align="right", header_align="center")
    lines = str(table).splitlines()
    assert lines[1] == "| Price |"
    assert lines[3] == "|     5 |"
    assert lines[4] == "|   150 |"


def test_align_per_column():
    table = Table(["Name", "No"], [["A", 1], ["Long", 22]], align=["left", "right"])
    assert str(table).splitlines()[3] == "| A    |  1 |"


def test_all_lines_have_same_width():
    table = Table(["Name", "Mood"], [["John", "🙂"], ["李雷", "🎉🎉"]], align="center")
    widths = {display_width(line) for line in str(table).splitlines()}
    assert len(widths) == 1


def test_none_becomes_empty_cell():
    assert str(Table(["A"], [[None]])).splitlines()[3] == "|   |"
    assert "| None |" in str(Table(["A"], [["None"]]))


def test_no_headers():
    assert str(Table(rows=[["a", "b"]])) == "---------\n| a | b |\n---------"


def test_empty_table_has_header_only():
    assert str(Table(["A"])) == "-----\n| A |\n-----"


def test_wrong_row_length():
    with pytest.raises(ValueError):
        Table(["A", "B"], [["only one"]])


def test_wrong_options():
    with pytest.raises(ValueError):
        Table(["A"], border="==")
    with pytest.raises(ValueError):
        Table(["A"], [["x"]], align="middle").render()
    with pytest.raises(ValueError):
        Table(["A"], header_style="underline")


def test_styles_off_with_no_color():
    assert bold("hi") == "hi"
    assert italic("hi") == "hi"


def test_styles_on_with_force_color(monkeypatch):
    monkeypatch.delenv("NO_COLOR")
    monkeypatch.setenv("FORCE_COLOR", "1")
    assert bold("hi") == "\033[1mhi\033[0m"
    assert style("hi", "bold", "italic") == "\033[1m\033[3mhi\033[0m"


def test_styled_header_keeps_alignment(monkeypatch):
    monkeypatch.delenv("NO_COLOR")
    monkeypatch.setenv("FORCE_COLOR", "1")
    lines = str(Table(["Name"], [["Alex"]], header_style="bold")).splitlines()
    assert display_width(lines[1]) == display_width(lines[3])


def test_styled_cells_keep_alignment(monkeypatch):
    monkeypatch.delenv("NO_COLOR")
    monkeypatch.setenv("FORCE_COLOR", "1")
    lines = str(Table(["Name"], [[bold("John")], ["Alex"]])).splitlines()
    assert display_width(lines[3]) == display_width(lines[4])
