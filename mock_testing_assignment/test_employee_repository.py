import unittest
from unittest.mock import patch, Mock
from employee_repository import EmployeeRepository

class TestEmployeeRepository(unittest.TestCase):

    @patch('employee_repository.requests.get')
    def test_get_employees_success(self, mock_get):
        mock_data = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_data
        mock_get.return_value = mock_response

        repo = EmployeeRepository("https://fakeapi.com/employees")
        result = repo.get_employees()

        self.assertEqual(result[0]['id'], 1)
        self.assertEqual(result[1]['id'], 2)
        self.assertEqual(result[2]['id'], 3)

    @patch('employee_repository.requests.get')
    def test_get_employees_sorted_by_id(self, mock_get):
        mock_data = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_data
        mock_get.return_value = mock_response

        repo = EmployeeRepository("https://fakeapi.com/employees")
        result = repo.get_employees()

        ids = [emp['id'] for emp in result]
        self.assertEqual(ids, [1, 2, 3])

    @patch('employee_repository.requests.get')
    def test_get_employees_error(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response

        repo = EmployeeRepository("https://fakeapi.com/employees")

        with self.assertRaises(Exception):
            repo.get_employees()

if __name__ == '__main__':
    unittest.main()
