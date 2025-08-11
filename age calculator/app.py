from datetime import date

# Get birth year from the user
birth_year = input("Enter your birth year: ")

# Check if input is a number
if birth_year.isdigit():
    current_year = date.today().year
    age = current_year - int(birth_year)

    # Friendly message
    if age <= 0:
        print("Oops! You haven't been born yet?")
    elif age < 10:
        print(f"You are {age} years old — a little star! 🌟")
    elif age < 18:
        print(f"You are {age}, a super cool teen! 😎")
    else:
        print(f"You are {age} years young! 🎉")
else:
    print("Please enter a valid number.")
