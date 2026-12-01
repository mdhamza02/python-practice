numbers = set()
for i in range(10):
    num = int(input("Enter a number: "))
    numbers.add(num)

print("\nUnique Numbers:", numbers)

numbers.add(100)
print("After adding:", numbers)

numbers.discard(10)
print("After removing:", numbers)

check_num = int(input("Enter number to check: "))

if check_num in numbers:
    print("Number exists in the set")
else:
    print("Number does not exist in the set")

set2 = {20, 30, 40, 50, 60}
print("Second Set:", set2)

print("Union:", numbers.union(set2))

print("Intersection:", numbers.intersection(set2))

print("Difference:", numbers.difference(set2))

print("Total Unique Elements:", len(numbers))


employee = {
    "employee_id": 101,
    "name": "Hammu",
    "age": 22,
    "department": "IT",
    "salary": 25000
}

print("Employee Details:", employee)

print("Employee Name:", employee["name"])
print("Employee Salary:", employee["salary"])

employee["experience"] = "2 Years"
print("After adding experience:", employee)

employee["salary"] = 30000
print("Updated Salary:", employee["salary"])

employee.pop("age")
print("After removing age:", employee)

print("Dictionary Keys:", employee.keys())

print("Dictionary Values:", employee.values())

print("\nEmployee Information:")

for key, value in employee.items():
    print(key, ":", value)

if "department" in employee:
    print("Department key exists")
else:
    print("Department key does not exist")

