import unittest
from employee_manager import EmployeeManager


class TestEmployeeManager(unittest.TestCase):

    def setUp(self):
        self.manager = EmployeeManager("data/employees.csv")

    def test_load_data(self):
        self.assertTrue(len(self.manager.data) > 0)

    def test_search_employee(self):
        result = self.manager.data[self.manager.data["Name"] == "Amit"]
        self.assertFalse(result.empty)


if __name__ == "__main__":
    unittest.main()
