import sys
from rich import print
from . import banner, ascii, handler


MENU_OPTIONS = {
    '1': ("HOST SCANNER", "bold cyan"),
    '2': ("PORT SCANNER", "bold white"),
    '3': ("CDN LOOKUP", "bold cyan"),
    '4': ("HOST INFO", "bold blue"),
    '5': ("HELP", "bold yellow"),
    '0': ("EXIT", "bold red"),
}


def main():
    try:
        while True:
            menu = (
                f"[{color}] [{k}]{' ' if len(k)==1 else ''} {desc}"
                for k, (desc, color) in MENU_OPTIONS.items()
            )
            banner()
            print('\n'.join(menu))

            choice = input("\n \033[36m[-]  Your Choice: \033[0m")
            if choice not in MENU_OPTIONS:
                continue

            if choice == '0':
                return

            ascii(MENU_OPTIONS[choice][0])
            try:
                getattr(handler, f'run_{choice}')()
                print("\n[yellow] Press Enter to continue...", end="")
                input()
            except KeyboardInterrupt:
                pass
    except (KeyboardInterrupt, EOFError):
        sys.exit()


if __name__ == "__main__":
    main()
