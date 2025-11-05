import requests

class EmployeeRepository:
    def __init__(self, api_url):
        self.api_url = api_url

    def get_employees(self):
        response = requests.get(self.api_url)
        if response.status_code == 200:
            employees = response.json()
            employees = sorted(employees, key=lambda x: x['id'])
            return employees
        else:
            raise Exception("Failed to retrieve employees")
