import os
import sys

_RESET = "\033[0m"
_CODES = {
    "bold": "\033[1m",
    "italic": "\033[3m",
}
STYLES = ("plain", "bold", "italic")


def _enable_windows_ansi() -> None:
    """
    Turns on ANSI escape codes in the Windows console (Windows 10 and newer).
    """
    if os.name != "nt":
        return
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)  # standard output
        mode = ctypes.c_uint32()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            kernel32.SetConsoleMode(handle, mode.value | 0x0004)  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
    except Exception:
        pass


def styles_enabled() -> bool:
    """
    Decides whether to use styles: FORCE_COLOR turns them on, NO_COLOR turns them off,
    otherwise they are used only when the output is a terminal.
    """
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("FORCE_COLOR"):
        return True
    return sys.stdout.isatty()


_enable_windows_ansi()


def style(text: object, *names: str) -> str:
    """
    Applies one or more styles to the text.
    """
    text = str(text)
    for name in names:
        if name not in STYLES:
            raise ValueError(f"Unknown style {name!r}. Use one of: {', '.join(STYLES)}")
    codes = "".join(_CODES[name] for name in names if name != "plain")
    if not codes or not styles_enabled():
        return text
    return f"{codes}{text}{_RESET}"


def bold(text: object) -> str:
    """
    Returns the text in bold.
    """
    return style(text, "bold")


def italic(text: object) -> str:
    """
    Returns the text in italic.
    """
    return style(text, "italic")


def plain(text: object) -> str:
    """
    Returns the text without styles.
    """
    return str(text)
