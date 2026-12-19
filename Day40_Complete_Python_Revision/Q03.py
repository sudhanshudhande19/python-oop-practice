# Q03. Employee Inheritance

# Create an Employee parent class and a Manager child class.

# Steps:

    # Store employee ID and name in the parent class.
    # Add department information in the child class.
    # Use super() to initialize parent attributes.
    # Override a display method.
    # Create and display a manager object.

# -----------------------------------------------------------------------------------------

class Employee:

    def __init__(self,employee_id,name):
        self.employee_id = employee_id
        self.name = name

class Manager(Employee):

    def __init__(self, employee_id, name, department_info):
        super().__init__(employee_id, name)
        self.department_info = department_info

        print(f'Employee ID = {employee_id}')
        print(f'Name = {name}')
        print(f'Department  = {department_info}')

obj = Manager(101,'Sudhanshu','Data Scince')
