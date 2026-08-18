# ============================================================
# DIGIT AI - USER SESSION
# ============================================================

current_user = {
    "id": None,
    "full_name": None,
    "email": None
}


def set_user(user_id, full_name, email):
    """
    Store the currently logged-in user's information.
    """

    current_user["id"] = user_id
    current_user["full_name"] = full_name
    current_user["email"] = email


def clear_user():
    """
    Clear the current user session.
    """

    current_user["id"] = None
    current_user["full_name"] = None
    current_user["email"] = None


def get_user_id():
    return current_user["id"]


def get_user_name():
    return current_user["full_name"]


def get_user_email():
    return current_user["email"]