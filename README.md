# Python Employee Management Mini Project

This is a beginner-friendly Python project for learning:

- Variables
- Functions
- Lists
- Dictionaries

The project is a small employee management program. You can list employees,
add a new employee, search by ID, update salaries, filter by department, and
calculate the average salary.

## Files

- `employee_management.py` - the main project
- `test_employee_management.py` - simple automated tests for the functions

## How to run the project

Use Python 3:

```bash
python3 employee_management.py
```

You will see a menu:

```text
Employee Management Mini Project
1. List all employees
2. Add a new employee
3. Find employee by ID
4. Update employee salary
5. Show employees by department
6. Show average salary
7. Exit
```

Choose a number and follow the prompts.

## How this project teaches Python basics

### 1. Variables

A variable stores a value.

```python
COMPANY_NAME = "Bright Future Tech"
```

The project also uses variables like `employee_id`, `name`, `department`, and
`salary` to store information entered by the user.

### 2. Dictionaries

A dictionary stores related data using key-value pairs.

```python
employee = {
    "id": 1,
    "name": "Aisha Khan",
    "department": "Engineering",
    "salary": 72000,
}
```

Here, `"name"` is a key and `"Aisha Khan"` is its value.

### 3. Lists

A list stores multiple values. In this project, the list stores many employee
dictionaries.

```python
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
]
```

### 4. Functions

A function is reusable code that performs one task.

```python
def find_employee_by_id(employee_list, employee_id):
    for employee in employee_list:
        if employee["id"] == employee_id:
            return employee

    return None
```

This function searches the list and returns the employee with the matching ID.

## Run the tests

Tests help you check that your functions still work after you edit the code.

```bash
python3 -m unittest
```

## Practice challenges

Try these after you understand the project:

1. Add an employee email field.
2. Add a function that removes an employee by ID.
3. Add a function that gives every employee a salary raise by percentage.
4. Add a function that counts how many employees are in each department.
5. Change the starting employee data to use your own example employees.
