from internal.ui.printers import header, text
from internal.helpers.helpers import clear_screen, exit, sleep
from internal.cmd.validation.input_validation import select_option
from internal.services.api_actions import get_user, get_post, create_post, update_post, delete_post 

api_registry= {
    1: get_user,
    2: get_post,
    3: create_post,
    4: update_post,
    5: delete_post,
}

# def execute_input(method=""):
#     for key, func in api_registry.items:
#         if method.lower() == key:
#             clear_screen()
#             err = func
#             if err is not None:
#                 error(err)
#                 sleep()
            # return "success"
#     return None

def process_choice(choice):
    action = api_registry.get(choice)
    if action:
        text(action())
        sleep()   
    else:
        text("Exiting Program")
        sleep()
        exit()
    return

def main_menu():
    clear_screen()
    header("Main Menu")

    menu = ("1. Get User", "2. Get Post", "3. Create Post", "4. Update Post", "5. Delete Post", "6. Exit")
    options = len(menu)
    text("\n".join(map(str, menu)))

    choice = select_option(options)
    return choice

    
    
