# student_info.py

first_name = input("Enter your first name: ")
surname = input("Enter your surname: ")
age = int(input("Enter your age: "))
fav_number = float(input("Enter your favourite number: "))

full_name = f"{first_name} {surname}"

print(f"\nWelcome, {full_name}!")

print(f"Name in UPPERCASE: {full_name.upper()}")
print(f"Name in Title Case: {full_name.title()}")

age_in_months = age * 12
print(f"Age in months: {age_in_months}")

rounded_number = round(fav_number, 2)
print(f"Favourite number (rounded to 2 decimals): {rounded_number}")

print("\n--- Data Types ---")
print(f"First name type: {type(first_name)}")
print(f"Surname type: {type(surname)}")
print(f"Age type: {type(age)}")
print(f"Favourite number type: {type(fav_number)}")
