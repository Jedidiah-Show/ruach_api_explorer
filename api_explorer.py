from internal.cmd.cli.menu import main_menu, handle_choice

def main():
    choice = main_menu()
    handle_choice(choice)

main()