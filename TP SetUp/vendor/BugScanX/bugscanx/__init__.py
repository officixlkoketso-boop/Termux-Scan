import os
import threading
from pyfiglet import Figlet
from rich import print


def import_modules():
    def task():
        try:
            from bugscanx.modules.scanners import host_scanner
            from bugscanx.modules.scrapers.subfinder import subfinder
        except Exception:
            pass

    threading.Thread(target=task, daemon=True).start()


figlet = Figlet(font="calvin_s")


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def banner():
    clear_screen()
    print("""
    [bold bright_cyan]+---+---+  +---+---+---+---+[/bold bright_cyan]
    [bold bright_cyan]| T | P |  | S | C | A | N |[/bold bright_cyan]
    [bold bright_cyan]+---+---+  +---+---+---+---+[/bold bright_cyan]
    [bold bright_magenta] TP SCAN - authorized host testing [/bold bright_magenta]
    """)


def ascii(text, color="bold magenta", indentation=2):
    clear_screen()
    ascii_banner = figlet.renderText(text)
    shifted_banner = "\n".join((" " * indentation) + line 
                              for line in ascii_banner.splitlines())
    print(f"[{color}]{shifted_banner}[/{color}]")
    print()


import_modules()
