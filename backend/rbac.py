# rbac.py

USER_ROLES = {
    "admin": "ADMIN",
    "alice": "USER",
    "bob": "USER"
}

def get_role(user_id):
    return USER_ROLES.get(user_id, "USER")

def require_admin(user_id):
    return get_role(user_id) == "ADMIN"
