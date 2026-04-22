"""
QUESTION 4: The Tech Startup

Burak is the HR manager at a growing tech startup. The company started with
just 3 people and now has over 50 employees. Burak needs a system to track
employees and generate some basic statistics.

Here's what Burak needs:

- Each employee has a name, department, and salary.
- The company needs to track the total number of employees and the total
  salary expenditure across ALL employees (class-level tracking).
- There should be a class method called from_string that can create an
  employee from a string like "Ayşe Kaya-Engineering-15000".
- There should be a class method called employee_stats that returns a
  string like: "Total Employees: 5, Total Salary: 75000"
- There should be a static method called is_valid_salary(amount) that
  returns True if the salary is a positive number, False otherwise.
- There should be a static method called department_list() that returns
  the list of valid departments: ["Engineering", "Marketing", "HR", "Sales"]
- When an employee gets a raise, it should update both the individual
  salary and the company's total salary expenditure.

Create an Employee class that satisfies all of Burak's requirements.

Test with:
    e1 = Employee("Burak Özkan", "HR", 12000)
    e2 = Employee("Selin Ay", "Engineering", 18000)
    e3 = Employee.from_string("Mert Çelik-Marketing-14000")

    print(Employee.employee_stats())
    print(Employee.is_valid_salary(-500))   # False
    print(Employee.is_valid_salary(5000))   # True
    print(Employee.department_list())

    e2.give_raise(2000)
    print(Employee.employee_stats())  # total salary should reflect the raise

OOP Concepts: Class variables, class methods, static methods, @classmethod
"""
