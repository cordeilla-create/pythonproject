"""A beginner-friendly employee management mini project.

This project is intentionally small so new Python learners can see how
variables, functions, lists, and dictionaries work together.
"""


# A variable stores one value.
COMPANY_NAME = "Bright Future Tech"

# A list stores many values. Each value below is a dictionary.
employees = [
    {
        "id": 1,
        "name": "Aisha Khan",
        "department": "Engineering",
        "salary": 72000,
    },
    {
        "id": 2,
        "name": "Ben Carter",
        "department": "HR",
        "salary": 54000,
    },
    {
        "id": 3,
        "name": "Maya Singh",
        "department": "Sales",
        "salary": 61000,
    },
]


def add_employee(employee_list, employee_id, name, department, salary):
    """Create an employee dictionary and add it to the employee list."""
    employee = {
        "id": employee_id,
        "name": name,
        "department": department,
        "salary": salary,
    }

    employee_list.append(employee)
    return employee


def list_employees(employee_list):
    """Print every employee in the list."""
    if not employee_list:
        print("No employees found.")
        return

    print(f"\nEmployees at {COMPANY_NAME}")
    print("-" * 40)

    for employee in employee_list:
        print(
            f"ID: {employee['id']} | "
            f"Name: {employee['name']} | "
            f"Department: {employee['department']} | "
            f"Salary: ${employee['salary']}"
        )


def find_employee_by_id(employee_list, employee_id):
    """Return one employee dictionary that matches the employee ID."""
    for employee in employee_list:
        if employee["id"] == employee_id:
            return employee

    return None


def update_salary(employee_list, employee_id, new_salary):
    """Update an employee salary if the employee exists."""
    employee = find_employee_by_id(employee_list, employee_id)

    if employee is None:
        return False

    employee["salary"] = new_salary
    return True


def get_employees_by_department(employee_list, department):
    """Return a list of employees from one department."""
    matching_employees = []

    for employee in employee_list:
        if employee["department"].lower() == department.lower():
            matching_employees.append(employee)

    return matching_employees


def calculate_average_salary(employee_list):
    """Return the average salary for all employees."""
    if not employee_list:
        return 0

    total_salary = 0

    for employee in employee_list:
        total_salary += employee["salary"]

    return total_salary / len(employee_list)


def show_menu():
    """Print the menu choices for the interactive program."""
    print("\nEmployee Management Mini Project")
    print("1. List all employees")
    print("2. Add a new employee")
    print("3. Find employee by ID")
    print("4. Update employee salary")
    print("5. Show employees by department")
    print("6. Show average salary")
    print("7. Exit")


def get_number_from_user(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        user_input = input(prompt)

        if user_input.isdigit():
            return int(user_input)

        print("Please enter a whole number.")


def run_app():
    """Run the interactive employee management program."""
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            list_employees(employees)

        elif choice == "2":
            employee_id = get_number_from_user("Employee ID: ")
            name = input("Employee name: ")
            department = input("Department: ")
            salary = get_number_from_user("Salary: ")

            add_employee(employees, employee_id, name, department, salary)
            print(f"{name} was added successfully.")

        elif choice == "3":
            employee_id = get_number_from_user("Employee ID to search: ")
            employee = find_employee_by_id(employees, employee_id)

            if employee is None:
                print("Employee not found.")
            else:
                print(f"Found: {employee}")

        elif choice == "4":
            employee_id = get_number_from_user("Employee ID to update: ")
            new_salary = get_number_from_user("New salary: ")

            if update_salary(employees, employee_id, new_salary):
                print("Salary updated successfully.")
            else:
                print("Employee not found.")

        elif choice == "5":
            department = input("Department to search: ")
            matching_employees = get_employees_by_department(employees, department)
            list_employees(matching_employees)

        elif choice == "6":
            average_salary = calculate_average_salary(employees)
            print(f"Average salary: ${average_salary:.2f}")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please choose 1 to 7.")


if __name__ == "__main__":
    run_app()
