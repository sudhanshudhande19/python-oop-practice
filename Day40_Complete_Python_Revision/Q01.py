# Q01. Student Management Class

# Create a Student class.

# Steps:

    # Create attributes for student ID, name, and marks.
    # Initialize them using __init__().
    # Create a method to display student details.
    # Create three different student objects.
    # Display all student records.

#-------------------------------------------------------------------------------------------------

class Student:

    def __init__(self,student_id, name, marks):
        self.Student_ID = student_id
        self.Name = name
        self.Marks = marks

    def info(self):
        print('=======Student Info==========')
        print(f'Student ID = {self.Student_ID}')
        print(f'Name = {self.Name}')
        print(f'Marks = {self.Marks}')

obj1 = Student(101,'sudhanshu',80)
obj2 = Student(102,'kunal',70)
obj3 = Student(103,'Aditya',60)

obj1.info()
obj2.info()
obj3.info()