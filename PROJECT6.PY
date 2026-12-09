
class Person:
    def __init__(self, person_name, person_age):
        self.name = person_name
        self.age = person_age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee:
    def __init__(self, employee_name, employee_age, employee_id=None, salary=0):
        self.name = employee_name
        self.age = employee_age
        self.__employee_id = employee_id
        self.__salary = salary

    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.__employee_id)
        print("Salary: $", self.__salary, sep="")


class Manager(Employee):
    def __init__(self, manager_name, manager_age, employee_id, salary, department):
        super().__init__(manager_name, manager_age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)


class Developer(Employee):
    def __init__(self, developer_name, developer_age, employee_id, salary, programming_language):
        super().__init__(developer_name, developer_age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print("Programming Language:", self.programming_language)


print("--- Python OOP Project: Employee Management System ---")

employee_list = []

while True:
    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    user_input = input("\nEnter your choice: ")

    if not user_input.isdigit():
        print("Invalid input! Please enter numbers only.")
        continue

    user_choice = int(user_input)

    if user_choice == 1:
        person_name = input("Enter Name: ")

        age_input = input("Enter Age: ")

        if not age_input.isdigit():
            print("Invalid Age! Please enter numbers only.")
            continue

        person_age = int(age_input)

        person_object = Person(person_name, person_age)
        employee_list.append(person_object)

        print(f"\nPerson created with name: {person_name} and age: {person_age}.")

    elif user_choice == 2:
        employee_name = input("Enter Name: ")

        age_input = input("Enter Age: ")

        if not age_input.isdigit():
            print("Invalid Age! Please enter numbers only.")
            continue

        employee_age = int(age_input)
        employee_id = input("Enter Employee ID: ")

        salary_input = input("Enter Salary: ")

        try:
            salary = float(salary_input)
        except ValueError:
            print("Invalid Salary! Please enter a valid number.")
            continue

        employee_object = Employee(employee_name, employee_age, employee_id, salary)
        employee_list.append(employee_object)

        print(f"\nEmployee created with name: {employee_name}, age: {employee_age}, ID: {employee_id}, and salary: ${salary}.")

    elif user_choice == 3:
        manager_name = input("Enter Name: ")

        age_input = input("Enter Age: ")

        if not age_input.isdigit():
            print("Invalid Age! Please enter numbers only.")
            continue

        manager_age = int(age_input)
        employee_id = input("Enter Employee ID: ")

        salary_input = input("Enter Salary: ")

        try:
            salary = float(salary_input)
        except ValueError:
            print("Invalid Salary! Please enter a valid number.")
            continue

        department = input("Enter Department: ")

        manager_object = Manager(manager_name, manager_age, employee_id, salary, department)
        employee_list.append(manager_object)

        print(f"\nManager created with name: {manager_name}, age: {manager_age}, ID: {employee_id}, salary: ${salary}, and department: {department}.")

    elif user_choice == 4:

        if len(employee_list) == 0:
            print("Record not found")

        else:
            print("\nChoose details to show:")
            print("1. Person")
            print("2. Employee")
            print("3. Manager")

            detail_input = input("Enter your choice: ")

            if not detail_input.isdigit():
                print("Invalid input! Please enter numbers only.")
                continue

            detail_choice = int(detail_input)

            if detail_choice == 1:
                found = False

                for employee_data in employee_list:
                    if type(employee_data) == Person:
                        print("\nPerson Details:")
                        employee_data.display()
                        found = True

                if not found:
                    print("Person record not found.")

            elif detail_choice == 2:
                found = False

                for employee_data in employee_list:
                    if type(employee_data) == Employee:
                        print("\nEmployee Details:")
                        employee_data.display()
                        found = True

                if not found:
                    print("Employee record not found.")

            elif detail_choice == 3:
                found = False

                for employee_data in employee_list:
                    if type(employee_data) == Manager:
                        print("\nManager Details:")
                        employee_data.display()
                        found = True

                if not found:
                    print("Manager record not found.")

            else:
                print("Invalid choice! Please enter valid choice.")

    elif user_choice == 5:
        print("\nExiting the system. All resources have been freed.")
        print("\nGoodbye!")
        break

    else:
        print("\nInvalid choice. Please enter valid choice!")

    print("\n--- Choose another operation ---")
