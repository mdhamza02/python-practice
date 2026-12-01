class Employee:
    def __init__(self, emp_id, emp_name):
        self.emp_id = emp_id
        self.emp_name = emp_name

class Salary(Employee):
    def __init__(self, emp_id, emp_name, basic_salary, bonus):
        super().__init__(emp_id, emp_name)
        self.basic_salary = basic_salary
        self.bonus = bonus

    def calculate_salary(self):
        total_salary = self.basic_salary + self.bonus
        return total_salary

    def display(self):
        print("Employee Details")
        print("Employee ID:", self.emp_id)
        print("Employee Name:", self.emp_name)
        print("Basic Salary:", self.basic_salary)
        print("Bonus:", self.bonus)
        print("Total Salary:", self.calculate_salary())
emp1 = Salary(101, "jin", 25000, 5000)
emp1.display()


class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

class Car(Vehicle):
    def __init__(self, brand, model, fuel_type, seating_capacity):
        super().__init__(brand, model)
        self.fuel_type = fuel_type
        self.seating_capacity = seating_capacity

    def display(self):
        print("Car Information")
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Fuel Type:", self.fuel_type)
        print("Seating Capacity:", self.seating_capacity)

car1 = Car("Toyota", "Innova", "Diesel", 7)
car1.display()
