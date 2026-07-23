from internal.ui.printers import header, text
from internal.helpers.helpers import clear_screen, exit, sleep
from internal.cmd.validation.input_validation import select_option

# api_registry= {
#     "get": get_user(),
#     "post": get_post(),
#     "create": create_post(),
#     "update": update_post(),
#     "delete": delete_post(),
# }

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

def handle_choice(choice):
    if choice:
        match choice:
            case 1:
                text("Getting user data")
                sleep()
                # msg = execute_input("get")
                # if msg is not None: 
                    # success("User data retrieved successfully!")
                
            case 2:
                text("Getting post")
                sleep()
                # msg = execute_input("get")
                # if msg is not None:
                    # success("Post retrieved successfully!")

            case 3:
                text("Creating new post")
                sleep()
                # msg = execute_input("create")
                # if msg is not None:
                    # success("Post created successfully!")

            case 4:
                text("Updating post")
                sleep()
                # msg = execute_input("update")
                # if msg:
                    # success("Post updated successfully!")

            case 5:
                text("Deleting post")
                sleep()
                # msg = execute_input("post")
                # if msg:
                    # success("Post deleted successfully!")

            case 6:
                text("Exiting Program")
                sleep()
                exit()

def main_menu():
    while True:
        clear_screen()
        header("Main Menu")

        menu = ("1. Get User", "2. Get Post", "3. Create Post", "4. Update Post", "5. Delete Post", "6. Exit")
        options = len(menu)
        text("\n".join(map(str, menu)))

        choice = select_option(options)
        return choice

    
    
