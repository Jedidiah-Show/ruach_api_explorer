from internal.cmd.cli.menu import main_menu, process_choice

def main():
    while True:
        choice = main_menu()
        process_choice(choice)

main()