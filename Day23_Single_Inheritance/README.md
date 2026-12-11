<p align="center">
  <img src="banner.svg" alt="Day 23 - Python Single Inheritance by Sudhanshu Dhande" width="100%">
</p>

# 🐍 DAY 23 — Python OOP: Single Inheritance

## 🎯 Learning Objectives

Today I will learn:

- What is Inheritance?
- What is Single Inheritance?
- What are Parent and Child classes?
- How to reuse parent class methods.
- How to access parent class attributes.
- How to use `super()` in inheritance.
- How to override parent class methods.
- How inheritance supports code reusability.
- How to implement inheritance in real-world applications.

---

## 🌟 Day 23 — Understand Single Inheritance Before Coding

**Inheritance** is an OOP concept that lets a new class reuse attributes and methods from an existing class. Think of a parent sharing common features with a child: the child receives those features and can also add its own.

### What is Single Inheritance?
When **one child class inherits from only one parent class**, it is called Single Inheritance. Example: a `Car` class can inherit common features such as `start()` from a `Vehicle` class and add its own features.

```python
class Vehicle:                 # Parent class
    def start(self):
        print("Vehicle started")

class Car(Vehicle):            # Child class
    def open_boot(self):
        print("Boot opened")

my_car = Car()
my_car.start()                 # Inherited method
my_car.open_boot()             # Child's own method
```

**Remember these terms:**
- **Parent / Base class:** Gives its features to another class.
- **Child / Derived class:** Inherits features from a parent class.
- **`super()`:** Accesses the next class in the MRO, commonly to call a parent constructor or method.
- **Method overriding:** Defining an inherited method again in the child class.
- **Code reusability:** Reusing existing code instead of writing it again.

**Easy memory trick:** Single Inheritance = **One Child + One Parent**.

---

## 📚 Part 1 — Theory: Understand Before Coding

### 1. What is Inheritance?

Inheritance is an OOP concept in which one class acquires the properties and methods of another class.

In simple words:

**Inheritance = A child class can reuse the attributes and methods of a parent class.**

### 2. What is Single Inheritance?

When one child class inherits from only one parent class, it is called Single Inheritance.

Example:

```python
class Parent:
    def show(self):
        print("This is Parent Class")


class Child(Parent):
    def display(self):
        print("This is Child Class")


obj = Child()

obj.show()
obj.display()
```

**Output:**

```text
This is Parent Class
This is Child Class
```

### 3. Important Terms

| Term          | Meaning                              |
| ------------- | ------------------------------------ |
| Parent Class  | Class whose properties are inherited |
| Child Class   | Class that inherits another class    |
| Base Class    | Another name for parent class        |
| Derived Class | Another name for child class         |
| Inheritance   | Reusing parent class functionality   |

### 4. Inheritance Syntax

```python
class Parent:
    pass


class Child(Parent):
    pass
```

### 5. Single Inheritance with Constructor

```python
class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks


s1 = Student("Rahul", 85)

print(s1.name)
print(s1.marks)
```

**Output:**

```text
Rahul
85
```

### 6. Single Inheritance with Method Overriding

```python
class Animal:
    def sound(self):
        print("Animal makes sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


d1 = Dog()
d1.sound()
```

**Output:**

```text
Dog barks
```

### 7. Advantages of Single Inheritance

- Code reusability.
- Less code duplication.
- Easy maintenance.
- Better class organization.
- Supports method overriding.

---

## 🧠 Part 2 — Theory Questions (15)

Answer in your own words.

1. What is inheritance in Python?
2. What is single inheritance?
3. What is a parent class?
4. What is a child class?
5. What is the difference between a base class and a derived class?
6. Why do we use inheritance?
7. How do we inherit a parent class?
8. Can a child class access parent class methods?
9. Can a child class have its own constructor?
10. What is the purpose of `super()`?
11. What happens when a child class does not override a parent method?
12. Can a child class override a parent method?
13. What are the advantages of inheritance?
14. What is the difference between inheritance and composition?
15. Give three real-world examples of single inheritance.

---

## 💻 Part 3 — Practice Problems (15 Questions)

### 🟢 Level 1 — Basic Single Inheritance

**Q1. Person and Student**

Create a `Person` class and inherit it into a `Student` class.

**Concept:** Basic Single Inheritance.

**Requirements:**

- Create a parent class named `Person`.
- Store `name` and `age`.
- Create a child class named `Student`.
- Store `roll_number` and `marks`.
- Create a method to display all student details.

**Steps to Solve:**

1. Create the `Person` class.
2. Add a constructor to initialize name and age.
3. Create `Student(Person)`.
4. Add a constructor for roll number and marks.
5. Use `super()` to initialize parent attributes.
6. Create a student object and display all details.

**Q2. Animal and Dog**

Create an `Animal` parent class and a `Dog` child class.

**Concept:** Inheriting Parent Methods.

**Requirements:**

- Create an `Animal` class.
- Add a method `eat()`.
- Create a `Dog` class that inherits `Animal`.
- Add a method `bark()`.
- Call both methods using a Dog object.

**Steps to Solve:**

1. Create the parent class.
2. Define the `eat()` method.
3. Create the child class.
4. Define the `bark()` method.
5. Create a Dog object.
6. Call both inherited and child methods.

**Q3. Vehicle and Car**

Create a `Vehicle` class and inherit it into `Car`.

**Concept:** Reusing Parent Attributes.

**Requirements:**

- Parent class stores brand and model.
- Child class stores fuel type.
- Create a method to display vehicle details.
- Use `super()` in the child constructor.

**Steps to Solve:**

1. Create the Vehicle class.
2. Initialize brand and model.
3. Create `Car(Vehicle)`.
4. Initialize fuel type in the child.
5. Use `super()` to initialize parent attributes.
6. Display all details.

**Q4. Employee and Developer**

Create an `Employee` parent class and a `Developer` child class.

**Concept:** Inheritance with Instance Methods.

**Requirements:**

- Parent stores employee name and salary.
- Parent has a method `display_employee()`.
- Child stores programming language.
- Child has a method `display_developer()`.
- Display both parent and child information.

**Steps to Solve:**

1. Create the Employee class.
2. Add name and salary.
3. Create the Developer child class.
4. Add programming language.
5. Use the inherited method.
6. Display complete details.

**Q5. Bank Account and Savings Account**

Create a `BankAccount` class and inherit it into `SavingsAccount`.

**Concept:** Real-World Inheritance.

**Requirements:**

- Parent stores account holder and balance.
- Parent has deposit and withdraw methods.
- Child stores interest rate.
- Child has a method to calculate interest.
- Display account information.

**Steps to Solve:**

1. Create the BankAccount class.
2. Initialize account holder and balance.
3. Create deposit and withdraw methods.
4. Create SavingsAccount.
5. Use `super()` in its constructor.
6. Calculate interest using balance and interest rate.
7. Test deposit, withdrawal and interest calculation.

### 🟡 Level 2 — Intermediate Single Inheritance

**Q6. Product and Electronics**

Create a `Product` parent class and an `Electronics` child class.

**Concept:** Inheritance with Multiple Attributes.

**Requirements:**

- Parent stores product name and price.
- Child stores warranty period and brand.
- Use `super()` to initialize parent attributes.
- Create a method to display complete product details.

**Steps to Solve:**

1. Create the Product class.
2. Initialize name and price.
3. Create the Electronics child class.
4. Add brand and warranty.
5. Use `super()` in the constructor.
6. Display all attributes.

**Q7. College and Student**

Create a `College` parent class and a `Student` child class.

**Concept:** Inheritance with Class and Instance Attributes.

**Requirements:**

- Parent stores college name.
- Parent has a method to display college information.
- Child stores student name and roll number.
- Child displays both college and student information.

**Steps to Solve:**

1. Create the College class.
2. Add college name.
3. Create a college information method.
4. Create the Student child class.
5. Add student details.
6. Reuse the parent method.
7. Display complete information.

**Q8. Person and Teacher**

Create a `Person` parent class and a `Teacher` child class.

**Concept:** Inheritance with `super()`.

**Requirements:**

- Parent stores name and age.
- Child stores teacher ID and subject.
- Initialize parent attributes using `super()`.
- Create a method to display all details.

**Steps to Solve:**

1. Create the Person class.
2. Initialize name and age.
3. Create the Teacher child class.
4. Add teacher ID and subject.
5. Call the parent constructor using `super()`.
6. Display all information.

**Q9. Animal Sound**

Create an `Animal` parent class and a `Cat` child class.

**Concept:** Method Overriding.

**Requirements:**

- Parent has a `sound()` method.
- Child overrides the `sound()` method.
- Display a different sound for Cat.
- Use `super()` to call the parent method as well.

**Steps to Solve:**

1. Create the Animal class.
2. Define its sound method.
3. Create the Cat child class.
4. Override the sound method.
5. Call the parent method using `super()`.
6. Display both messages.

**Q10. Employee Salary**

Create an `Employee` parent class and a `Manager` child class.

**Concept:** Inheritance and Method Overriding.

**Requirements:**

- Parent stores employee name and basic salary.
- Parent has a `calculate_salary()` method.
- Child stores bonus.
- Child overrides `calculate_salary()`.
- Calculate total salary including bonus.

**Steps to Solve:**

1. Create the Employee class.
2. Initialize employee name and salary.
3. Define the parent salary calculation.
4. Create the Manager child class.
5. Add bonus.
6. Override the salary method.
7. Use the parent calculation through `super()` if appropriate.
8. Display final salary.

### 🔴 Level 3 — Advanced Logic Building

**Q11. Library and Book**

Create a `LibraryItem` parent class and a `Book` child class.

**Concept:** Real-World Inheritance and Encapsulation.

**Requirements:**

- Parent stores title and item ID.
- Child stores author and price.
- Protect price using an appropriate encapsulation approach.
- Add a method to display item information.
- Use `super()` to initialize parent attributes.

**Steps to Solve:**

1. Create the LibraryItem class.
2. Initialize title and item ID.
3. Create the Book child class.
4. Add author and price.
5. Apply encapsulation to price.
6. Use `super()` in the constructor.
7. Display all book details.

**Q12. User and Admin**

Create a `User` parent class and an `Admin` child class.

**Concept:** Inheritance with Different Permissions.

**Requirements:**

- Parent stores username and email.
- Parent has a login method.
- Child stores admin level.
- Child has a method to manage users.
- Admin should be able to use the parent's login method.

**Steps to Solve:**

1. Create the User class.
2. Add username and email.
3. Create the login method.
4. Create the Admin child class.
5. Add admin level.
6. Create a user management method.
7. Test both parent and child methods.

**Q13. Transport Fare System**

Create a `Transport` parent class and a `Bus` child class.

**Concept:** Inheritance with Calculation Logic.

**Requirements:**

- Parent stores distance.
- Parent has a `calculate_fare()` method.
- Child stores fare per kilometer.
- Override the fare calculation method.
- Calculate the total bus fare.

**Steps to Solve:**

1. Create the Transport class.
2. Initialize distance.
3. Define the parent fare method.
4. Create the Bus child class.
5. Add fare per kilometer.
6. Override the fare method.
7. Calculate and display the fare.

**Q14. Online Shopping Discount**

Create a `Customer` parent class and a `PremiumCustomer` child class.

**Concept:** Inheritance and Polymorphism.

**Requirements:**

- Parent stores customer name and purchase amount.
- Parent calculates a regular discount.
- Child overrides the discount calculation.
- Premium customers receive a different discount.
- Display the final payable amount.

**Steps to Solve:**

1. Create the Customer class.
2. Initialize customer name and purchase amount.
3. Create a regular discount method.
4. Create PremiumCustomer.
5. Override the discount method.
6. Calculate the final amount.
7. Compare regular and premium customer results.

**Q15. Hospital Management System**

Create a `Person` parent class and a `Doctor` child class.

**Concept:** Complete Single Inheritance.

**Requirements:**

- Parent stores name and age.
- Child stores doctor ID and specialization.
- Use `super()` in the constructor.
- Override the display method.
- Call the parent display method using `super()`.
- Display complete doctor details.

**Steps to Solve:**

1. Create the Person class.
2. Initialize name and age.
3. Create a parent display method.
4. Create the Doctor child class.
5. Add doctor ID and specialization.
6. Use `super()` to initialize parent data.
7. Override the display method.
8. Call the parent display method.
9. Display all doctor information.

---

## 🏆 Part 4 — Main Challenge: Employee Management System

Build an Employee Management System using Single Inheritance.

### Class 1: Employee (Parent Class)

**Attributes:**

- employee_name
- employee_id
- basic_salary

**Methods:**

- `display_employee()`
- `calculate_annual_salary()`

### Class 2: Manager (Child Class)

**Attributes:**

- department
- bonus

**Methods:**

- `calculate_total_salary()`
- `display_manager()`

### Class 3: Developer (Child Class)

**Attributes:**

- programming_language
- project_count

**Methods:**

- `display_developer()`
- `calculate_project_bonus()`

### Requirements

1. Create the Employee parent class.
2. Store employee name, ID and salary.
3. Create Manager and Developer child classes.
4. Use inheritance correctly.
5. Use `super()` in child constructors.
6. Reuse parent class methods.
7. Override at least one method.
8. Calculate annual salary.
9. Calculate manager bonus.
10. Calculate developer project bonus.
11. Display complete employee information.
12. Create at least two manager objects and two developer objects.

### Expected Output

```text
===== EMPLOYEE MANAGEMENT SYSTEM =====

Employee Name: Rahul
Employee ID: E101
Basic Salary: 30000
Department: IT
Bonus: 10000
Total Monthly Salary: 40000
Annual Salary: 480000

===== DEVELOPER DETAILS =====

Employee Name: Amit
Employee ID: D101
Basic Salary: 25000
Programming Language: Python
Project Count: 5
Project Bonus: 5000
Total Monthly Salary: 30000
```

---

## 🎤 Part 5 — OOP Interview Questions (15)

**Q1. What is inheritance?**

**Answer:** Inheritance lets a child class use a parent class's features.

**Q2. What is single inheritance?**

**Answer:** One child class inherits from one parent class.

**Q3. What is a parent class?**

**Answer:** A class whose features are inherited by another class.

**Q4. What is a child class?**

**Answer:** A class that inherits features from a parent class.

**Q5. What is code reusability?**

**Answer:** Reusing existing code instead of writing it again.

**Q6. How do we inherit a class in Python?**

**Answer:** Put the parent class name in the child's parentheses: `class Child(Parent):`.

**Q7. Can a child class use parent methods?**

**Answer:** Yes. A child object can use inherited parent methods.

**Q8. Can a child class have its own constructor?**

**Answer:** Yes. It can define its own `__init__()` method.

**Q9. What is `super()`?**

**Answer:** It accesses the next class in the MRO, often to call a parent method or constructor.

**Q10. What is method overriding?**

**Answer:** Defining an inherited method again in the child class.

**Q11. What if a child does not override a method?**

**Answer:** The child uses the inherited method.

**Q12. Can a child class add its own attributes?**

**Answer:** Yes. It can have extra attributes of its own.

**Q13. What is one advantage of inheritance?**

**Answer:** It reduces repeated code and makes code easier to maintain.

**Q14. What is the difference between inheritance and composition?**

**Answer:** Inheritance means **is-a**; composition means **has-a**.

**Q15. Give a real-world example of single inheritance.**

**Answer:** `Car` inherits common features from `Vehicle`.

---

## 📁 Part 6 — GitHub Folder Structure

```text
Day23_Single_Inheritance/
│
├── README.md
│
├── theory/
│   └── single_inheritance.py
│
├── practice/
│   ├── basic_inheritance.py
│   ├── intermediate_inheritance.py
│   └── advanced_inheritance.py
│
├── project/
│   ├── employee.py
│   ├── manager.py
│   ├── developer.py
│   └── main.py
│
└── requirements.txt
```

### File Responsibilities

- `single_inheritance.py` — Theory examples.
- `basic_inheritance.py` — Q1–Q5.
- `intermediate_inheritance.py` — Q6–Q10.
- `advanced_inheritance.py` — Q11–Q15.
- `employee.py` — Parent Employee class.
- `manager.py` — Manager child class.
- `developer.py` — Developer child class.
- `main.py` — Run the final project.
- `README.md` — Learning notes and project documentation.

---

## 📊 Part 7 — Day 23 Target

| Task                | Target |
| ------------------- | -----: |
| Theory Questions    |     15 |
| Practice Problems   |     15 |
| Interview Questions |     15 |
| Main Challenge      |      1 |
| GitHub Update       |      1 |

---

## 🚫 Part 8 — Rules

- Understand the parent-child relationship.
- Attempt every question independently.
- Use `super()` where appropriate.
- Do not copy complete solutions.
- Use meaningful class and method names.
- Test inherited and overridden methods.
- Handle invalid input where required.

---

## ✅ Part 9 — Completion Checklist

- [ ] Understood inheritance.
- [ ] Understood single inheritance.
- [ ] Created parent and child classes.
- [ ] Used parent class attributes.
- [ ] Used parent class methods.
- [ ] Practised `super()`.
- [ ] Practised method overriding.
- [ ] Completed Q1–Q15.
- [ ] Completed Employee Management System.
- [ ] Prepared interview answers.
- [ ] Updated GitHub README.
- [ ] Pushed code to GitHub.

---

## 🚀 GitHub Commit

```bash
git add .
git commit -m "Day 23: Python single inheritance practice"
git push
```

**Day 23 Goal:** Understand single inheritance deeply and build reusable Python applications using parent and child classes.
