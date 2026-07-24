from colorama import Fore

def text(msg):
    print(Fore.WHITE + str(msg))

def header(msg):
    heading = "Ruach API Explorer"
    text("=" * len(heading))
    text(Fore.YELLOW + heading)
    text(msg)
    text("=" * len(heading))

def success(msg):
    text(Fore.GREEN + msg)

def error(msg):
    text(Fore.RED + msg)

def prompter(prompt):
    prompt = Fore.WHITE + prompt
    entry = input(prompt).strip()
    return entry