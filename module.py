import math

num = float(input("Enter a number: "))

print("Square Root:", math.sqrt(num))

if num >= 0 and num.is_integer():
    print("Factorial:", math.factorial(int(num)))
else:
    print("Factorial is not possible for this number")

print("Ceiling Value:", math.ceil(num))
print("Floor Value:", math.floor(num))




import random

num = random.randint(1, 50)

while True:
    guess = int(input("Guess a number between 1 and 50: "))

    if guess > num:
        print("Too High")

    elif guess < num:
        print("Too Low")

    else:
        print("Congratulations! You guessed correctly.")
        break


from datetime import date

dob = input("Enter your date of birth (YYYY-MM-DD): ")

birth_date = date.fromisoformat(dob)

today = date.today()

age = today.year - birth_date.year

if (today.month, today.day) < (birth_date.month, birth_date.day):
    age -= 1

print("Date of Birth:", birth_date)
print("Your Age:", age, "years")
