import re
import unicodedata

_ANSI = re.compile(r"\x1b\[[0-9;]*m")


def strip_ansi(text: str) -> str:
    """
    Removes ANSI style codes from the text.
    """
    return _ANSI.sub("", text)


def _char_width(char: str) -> int:
    if unicodedata.combining(char) or char in "\u200b\u200d\ufe0f":
        return 0
    if unicodedata.east_asian_width(char) in ("W", "F"):
        return 2
    return 1


def display_width(text: str) -> int:
    """
    Returns how many terminal cells the text takes.
    """
    return sum(_char_width(char) for char in strip_ansi(text))
