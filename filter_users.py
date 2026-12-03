import json


def filter_users_by_name(name):
    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if user["name"].lower() == name.lower()]

    if len(filtered_users) == 0:
        print("No users with that name found.")
    for user in filtered_users:
        print(user)


def filter_users_by_age(age):
    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if user.get("age") == age]

    if len(filtered_users) == 0:
        print("No users with that age found.")
    for user in filtered_users:
        print(user)


def filter_users_by_email(email):
    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if user.get("email", "").lower() == email.lower()]

    if len(filtered_users) == 0:
        print("No users with that email found.")
    for user in filtered_users:
        print(user)


if __name__ == "__main__":
    filter_option = input("What would you like to filter by? type 'name'/'age'/'email': ").strip().lower()

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_users_by_name(name_to_search)
    elif filter_option == "age":
        while True:
            try:
                age_input = input("Enter an age to filter users: ").strip()
                age_to_search = int(age_input)
                if int(age_to_search) <= 0:
                    raise TypeError()
                break
            except TypeError:
                print("Age must be greater than zero. Please try again.")
            except ValueError:
                print("Type int value. Please try again.")
        filter_users_by_age(age_to_search)
    elif filter_option == "email":
        email_to_search = input("Enter a email to filter users: ").strip()
        filter_users_by_email(email_to_search)
    else:
        print("Filtering by that option is not yet supported.")
