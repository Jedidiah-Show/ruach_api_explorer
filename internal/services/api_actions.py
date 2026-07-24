from internal.cmd.validation.input_validation import enter_choice

def get_user():
    user_id = enter_choice("Enter User ID: ", int)
    return user_id
    

def get_post():
    post_id = enter_choice("Enter Post ID: ", int)
    return post_id

def create_post():
    title = enter_choice("Enter Title: ", str)
    body = enter_choice("Enter Body: ", str)
    user_id = enter_choice("Enter User ID: ", int)
    return f"""
    Title: {title},
    Body: {body},
    User ID: {user_id},
    """

def update_post():
    post_id = enter_choice("Enter Post ID: ", int)
    title = enter_choice("Enter New Title: ", str)
    return f"""
    Post ID: {post_id},
    New Title: {title},
    """

def delete_post():
    user_id = enter_choice("Enter User ID: ", int)
    return user_id