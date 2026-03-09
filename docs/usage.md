# Usage Examples

## Programmatic
```python
from employee_manager_pkg.employee_manager import EmployeeManager
mgr = EmployeeManager("data/employees.csv")
mgr.add_employee("101", "Alice", "QA", "50000")
mgr.search_employee("Alice")
mgr.delete_details("101")
