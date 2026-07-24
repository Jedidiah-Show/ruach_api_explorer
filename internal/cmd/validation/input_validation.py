from internal.ui.printers import error, prompter
from internal.helpers.helpers import sleep, exit

def select_option(options):
    while True:
        try:
            entry = prompter("Select an option: ")
            if entry == "exit":
                exit()
            try:
                choice = int(entry)
                if not 1 <= choice <= options:
                    error(f"Valid input is between 1 - {options}")
                    sleep()
                    continue
            except ValueError:
                error("Please use numbers only!")
                sleep()
                continue
            else:
                return choice
        except KeyboardInterrupt:
            exit("interrupt")
        return entry

def enter_choice(message, type: int | str):
    while True:
        try:
            entry = prompter(message)
            if entry == "exit":
                break
            if type is int:
                try:
                    choice = int(entry)
                    if not 1 <= choice:
                        error("ID cannot be 0")
                        sleep()
                        continue
                except ValueError:
                    error("Please use numbers only!")
                    sleep()
                    continue
                else:
                    return choice
            else:
                if not entry.isalpha():
                    continue
                else:
                    return entry.title()
        except KeyboardInterrupt:
            exit("interrupt")
    exit()
