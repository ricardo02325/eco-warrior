import os
import sys


if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    os.chdir(sys._MEIPASS)


import menu


if __name__ == "__main__":
    menu.menu_principal()
