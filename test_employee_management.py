import unittest

from employee_management import (
    add_employee,
    calculate_average_salary,
    find_employee_by_id,
    get_employees_by_department,
    update_salary,
)


class EmployeeManagementTest(unittest.TestCase):
    def setUp(self):
        self.employee_list = [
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

    def test_add_employee(self):
        employee = add_employee(
            self.employee_list,
            3,
            "Maya Singh",
            "Sales",
            61000,
        )

        self.assertEqual(employee["name"], "Maya Singh")
        self.assertEqual(len(self.employee_list), 3)

    def test_find_employee_by_id(self):
        employee = find_employee_by_id(self.employee_list, 1)

        self.assertEqual(employee["department"], "Engineering")

    def test_find_employee_by_id_returns_none_for_missing_employee(self):
        employee = find_employee_by_id(self.employee_list, 99)

        self.assertIsNone(employee)

    def test_update_salary(self):
        updated = update_salary(self.employee_list, 2, 58000)

        self.assertTrue(updated)
        self.assertEqual(self.employee_list[1]["salary"], 58000)

    def test_get_employees_by_department(self):
        engineers = get_employees_by_department(self.employee_list, "engineering")

        self.assertEqual(len(engineers), 1)
        self.assertEqual(engineers[0]["name"], "Aisha Khan")

    def test_calculate_average_salary(self):
        average_salary = calculate_average_salary(self.employee_list)

        self.assertEqual(average_salary, 63000)


if __name__ == "__main__":
    unittest.main()
