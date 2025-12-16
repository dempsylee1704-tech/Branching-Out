import json

def load_users(filename="users.json"):
    """Load users from a JSON file."""
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)

def filter_users_by_name(users, name):
    """Return users whose name matches"""
    filtered_users = [user for user in users if user["name"].lower() == name.lower()]
    return filtered_users


def filter_users_by_age(users, age):
    """Return users with the given age."""
    result = []
    for user in users:
        if user["age"] == age:
            result.append(user)
    return result

def filter_users_by_email(users, email):
    """Return users whose email matches"""
    result = []
    for user in users:
        if user["email"].lower() == email.lower():
            result.append(user)
    return result

def main():
    users = load_users()

    filter_option = input("What would you like to filter by? Options are (name/age/email): ").strip().lower()

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        result = filter_users_by_name(users, name_to_search)

    elif filter_option == "age":
        age_to_search = int(input("Enter a number to filter users: "))
        result = filter_users_by_age(users, age_to_search)


    elif filter_option == "email":
        email_to_search = input("Enter a email to filter users: ").strip()
        result = filter_users_by_email(users, email_to_search)


    else:
        print("Filtering by that option is not yet supported.")
        return

    for user in result:
        print(user)


if __name__ == "__main__":
    main()