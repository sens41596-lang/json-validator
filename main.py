import json

with open("users.json", "r") as file:
    users = json.load(file)

for user in users:
    user_id = user["id"]
    email = user["email"]
    age = user["age"]

    if "@" not in email or "." not in email:
        print(f"User ID {user_id} is invalid: Invalid email format")

    elif age <= 0:
        print(f"User ID {user_id} is invalid: Age must be greater than 0")
