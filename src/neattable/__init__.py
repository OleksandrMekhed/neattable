"""
neattable: small, dependency-free tables and text styles for the terminal.
"""

from .style import bold, italic, plain, style
from .table import Table, print_table
from .width import display_width

__all__ = ["Table", "print_table", "style", "bold", "italic", "plain", "display_width"]
__version__ = "0.1.0"
