
marks = []

for i in range(5):
    mark = int(input("Enter student mark: "))
    marks.append(mark)

print("\nStudent Marks:", marks)

marks.append(85)
print("After append:", marks)

marks.insert(1, 90)
print("After insert:", marks)

marks.remove(85)
print("After remove:", marks)

print("Highest Mark:", max(marks))
print("Lowest Mark:", min(marks))

total = sum(marks)
average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)

marks.sort()
print("Sorted Marks:", marks)

count = 0

for mark in marks:
    if mark > 75:
        count += 1

print("Students scored above 75:", count)

print("Marks greater than or equal to 50:")

for mark in marks:
    if mark >= 50:
        print(mark)

  products = ("Television", "Air conditioner", "Washing Machine", "Fridge", "Heater")

print("Shopping Cart:", products)

print("First Product:", products[0])
print("Last Product:", products[-1])

print("First 3 Products:", products[:3])

print("Is Fridge available?", "Fridge" in products)

print("Fridge Count:", products.count("Fridge"))

print("Heater Position:", products.index("Heater"))

new_products = ("Mobile", "Computer")
updated_cart = products + new_products

print("Updated Cart:", updated_cart)

print("Repeated Cart:", products * 2)

print("\nIndividual Products:")

for product in products:
    print(product)
