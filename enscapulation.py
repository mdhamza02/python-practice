class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def update_marks(self, new_marks):
        self.__marks = new_marks
        print("Marks updated successfully!")

    def display_details(self):
        print("Student Details")
        print("Student Name:", self.__name)
        print("Student Marks:", self.__marks)
student1 = Student("theone", 85)

student1.display_details()

student1.update_marks(95)

student1.display_details()

student1.__marks = 100

print("\nAfter Direct Modification:")
student1.display_details()
