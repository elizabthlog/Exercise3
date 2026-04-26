try:
    username = input("Enter username: ")
    age_input = input("Enter age: ")
    age = int(age_input)

    with open("users.txt", "a") as file:
        file.write(f"{username} - {age}\n")

    print("User saved successfully!\n")

except ValueError:
    print("Error: Age must be a number.")

except Exception as e:
    print("Unexpected error:", e)

try:
    print("\nSaved Users:")
    with open("users.txt", "r") as file:
        for line in file:
            print(line.strip())
except FileNotFoundError:
    print("No users found yet.")

print("\nSystem complete.")