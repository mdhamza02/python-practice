amount = int(input("Enter total shopping amount: "))
member = input("Are you a member? (yes/no): ")
if amount >= 2000 and member == "yes":
    print("Eligible for 20% discount")
else:
    print("Not eligible for discount")


attendance = int(input("Enter attendance percentage: "))
marks = int(input("Enter internal marks: "))
if attendance >= 75 and marks >= 40:
    print("Eligible for examination")
else:
    print("Not eligible for examination")
