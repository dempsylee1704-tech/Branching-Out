import json


def filter_users_by_name(name):
    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if user["name"].lower() == name.lower()]

    for user in filtered_users:
        print(user)

def filter_by_age(users, age):
    result = []
    for user in users:
        if user["age"] == age:
            result.append(user)
    return result

def filter_by_email(users, email):
    result = []
    for user in users:
        if user["email"].lower() == email.lower():
            result.append(user)
    return result

if __name__ == "__main__":
    with open("users.json", "r") as file:
        users = json.load(file)

    filter_option = input("What would you like to filter by? (Currently, only (name/age/email) are supported): ").strip().lower()

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_users_by_name(name_to_search)

    elif filter_option == "age":
        age_to_search = int(input("Enter a number to filter users: "))
        result = filter_by_age(users, age_to_search)
        for user in result:
            print(user)

    elif filter_option == "email":
        email_to_search = input("Enter a email to filter users: ").strip()
        result = filter_by_email(users, email_to_search)
        for user in result:
            print(user)


    else:
        print("Filtering by that option is not yet supported.")