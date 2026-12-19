# Q06. Multiple Inheritance

# Create a Person, Student, and Employee class.

# Steps:

    # Create separate methods in each parent class.
    # Create a WorkingStudent class inheriting from both Student and Employee.
    # Use super() appropriately.
    # Display the Method Resolution Order using __mro__.
    # Test the inherited methods.

# ----------------------------------------------------------------------------------------------------------------

class Person:
    def __init__(self, name, **kwargs):
        super().__init__(**kwargs)
        self.name = name

    def person_info(self):
        print(f"Name: {self.name}")


class Student(Person):
    def __init__(self, roll_no, **kwargs):
        super().__init__(**kwargs)
        self.roll_no = roll_no

    def student_info(self):
        print(f"Roll No: {self.roll_no}")


class Employee(Person):
    def __init__(self, salary, **kwargs):
        super().__init__(**kwargs)
        self.salary = salary

    def employee_info(self):
        print(f"Salary: {self.salary}")


class WorkingStudent(Student, Employee):
    def __init__(self, name, roll_no, salary):
        super().__init__(
            name=name,
            roll_no=roll_no,
            salary=salary
        )

    def working_student_info(self):
        print("Working Student Details")


# Creating object
ws = WorkingStudent("Sudhanshu", 101, 25000)

# Calling inherited methods
ws.working_student_info()
ws.person_info()
ws.student_info()
ws.employee_info()

# Display Method Resolution Order
print("\nMethod Resolution Order:")

for cls in WorkingStudent.__mro__:
    print(cls.__name__)