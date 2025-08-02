from manage_users import Users

def open_manage_users(parent,user_data):
    global users
    users = Users(user_data)
    users.grab_set()
    print("Manage Users Opened")
    parent.withdraw()


    print("Users Opened")

