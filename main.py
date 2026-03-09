from employee_manager import EmployeeManager

manager = EmployeeManager("data/employees.csv")

while True:

    print("\nEmployee Data Manager")
    print("1 View All Employees")
    print("2 Search Employee")
    print("3 Filter Department")
    print("4 Add Employee")
    print("5 Search by ID")
    print("6 Delete Details")
    print("7 Exit")


    choice = input("Enter choice: ")

    if choice == "1":
        manager.show_all()

    elif choice == "2":
        name = input("Enter employee name: ")
        manager.search_employee(name)

    elif choice == "3":
        dept = input("Enter department: ")
        manager.filter_department(dept)

    elif choice == "4":

        emp_id = int(input("Enter ID: "))
        name = input("Enter Name: ")
        dept = input("Enter Department: ")
        salary = int(input("Enter Salary: "))

        manager.add_employee(emp_id, name, dept, salary)

    elif choice == "5":
        id = input("Enter id: ")
        manager.filter_id(id)

    elif choice == "6":
        id = input("Enter ID to delete: ")
        manager.delete_details(id)

    elif choice == "7":
        print("Exiting program")
        break

    else:
        print("Invalid choice")
