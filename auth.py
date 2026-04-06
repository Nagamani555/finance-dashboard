def check_admin(role):
    if role != "admin":
        raise Exception("Not authorized")