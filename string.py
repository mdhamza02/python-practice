
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

full_name = first_name + " " + last_name

print(f"\nFull Name: {full_name}")

print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())

print("Total Characters:", len(full_name))

print("\nCharacters in Full Name:")

for char in full_name:
    if char == " ":
        continue
    print(char)

if full_name.startswith("A"):
    print("Full name starts with A")
else:
    print("Full name does not start with A")

print("First 3 Characters:", full_name[:3])
print("Last 3 Characters:", full_name[-3:])
