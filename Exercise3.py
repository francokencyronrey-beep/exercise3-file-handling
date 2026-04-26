# Exercise 3: File + Error Handling

def save_user(username, age):
    try:
        with open("users.txt", "a") as file:
            file.write(f"{username} - {age}\n")
    except Exception as e:
        print("Error saving file:", e)

def display_users():
    try:
        with open("users.txt", "r") as file:
            print("\nSaved Users:")
            print("-------------------")
            print(file.read())
    except FileNotFoundError:
        print("\nNo users found yet.")
    except Exception as e:
        print("Error reading file:", e)

def main():
    try:
        username = input("Enter username: ")

        if username.strip() == "":
            raise ValueError("Username cannot be empty.")

        age_input = input("Enter age: ")
        age = int(age_input)

        if age <= 0:
            raise ValueError("Age must be positive.")

        # Save to file
        save_user(username, age)

        # Display all users
        display_users()

    except ValueError as ve:
        print("Input Error:", ve)

    except Exception as e:
        print("Unexpected Error:", e)

    finally:
        print("\nSystem complete.")

# Run the program
main()
