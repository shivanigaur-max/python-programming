"""Solution parts B and C: run from this folder with  python main.py

Part B: after moving text_tools.py into tools/, the old import gives
ModuleNotFoundError: Python looks for text_tools.py next to main.py, and it is no longer there.
"""
from tools.money import format_sek
from tools.text_tools import initials, shout


def main():
    print(shout("hello"))             # HELLO!
    print(initials("Ada Lovelace"))   # A.L.
    print(format_sek(1234.5))         # 1234.50 SEK


# Part C: if you call your own file math.py, then "import math" imports YOUR file
# instead of Python's math library, and math.sqrt() no longer exists.

if __name__ == "__main__":
    main()
