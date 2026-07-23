from internal.ui.printers import error, prompter
from internal.helpers.helpers import sleep, exit

def select_option(options):
    
    while True:
        try:
            entry = prompter("Select an option: ")
            if entry == "exit":
                break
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
    exit()

