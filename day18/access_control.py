# ---------------------------------------
#  Access Control Decorator
# ---------------------------------------

def role_required(allowed_roles):
    def decorator(func):
        def wrapper(user_role, *args, **kwargs):

            if user_role not in allowed_roles:
                return f" Access Denied! '{user_role}' role cannot access '{func.__name__}'."

            print(f"Access Granted to '{user_role}' for '{func.__name__}'")
            return func(user_role, *args, **kwargs)

        return wrapper
    return decorator


# ---------------------------------------
#  Secure Functions
# ---------------------------------------

@role_required(["admin"])
def delete_user(user_role, user_id):
    return f"User {user_id} deleted by {user_role}"

@role_required(["admin", "manager"])
def view_reports(user_role):
    return f"Reports viewed by {user_role}"

@role_required(["admin", "staff", "manager"])
def update_profile(user_role, user_name):
    return f"{user_role} updated profile for {user_name}"


# ---------------------------------------
#  Test the Access Control System
# ---------------------------------------

if __name__ == "__main__":
    print(delete_user("admin", 101))      # Allowed
    print(delete_user("guest", 101))      # Blocked

    print(view_reports("manager"))        # Allowed
    print(view_reports("guest"))          # Blocked

    print(update_profile("staff", "John"))  # Allowed
    print(update_profile("guest", "John"))  # Blocked
