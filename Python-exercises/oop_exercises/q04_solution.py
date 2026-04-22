"""
SOLUTION 4: The Tech Startup
Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Classic with class variables
# ============================================================
class EmployeeV1:
    total_employees = 0
    total_salary = 0

    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary
        EmployeeV1.total_employees += 1
        EmployeeV1.total_salary += salary

    @classmethod
    def from_string(cls, emp_string):
        name, department, salary = emp_string.split("-")
        return cls(name, department, int(salary))

    @classmethod
    def employee_stats(cls):
        return f"Total Employees: {cls.total_employees}, Total Salary: {cls.total_salary}"

    @staticmethod
    def is_valid_salary(amount):
        return isinstance(amount, (int, float)) and amount > 0

    @staticmethod
    def department_list():
        return ["Engineering", "Marketing", "HR", "Sales"]

    def give_raise(self, amount):
        if not self.is_valid_salary(amount):
            print("Invalid raise amount!")
            return
        self.salary += amount
        EmployeeV1.total_salary += amount
        print(f"{self.name} got a raise of {amount}. New salary: {self.salary}")


# ============================================================
# APPROACH 2: Using cls reference everywhere (more flexible for subclassing)
# ============================================================
class EmployeeV2:
    _total_employees = 0
    _total_salary = 0
    _valid_departments = ["Engineering", "Marketing", "HR", "Sales"]

    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary
        type(self)._total_employees += 1
        type(self)._total_salary += salary

    @classmethod
    def from_string(cls, emp_string, delimiter="-"):
        parts = emp_string.split(delimiter)
        if len(parts) != 3:
            raise ValueError(f"Expected 3 parts, got {len(parts)}")
        name, department, salary = parts
        return cls(name.strip(), department.strip(), int(salary.strip()))

    @classmethod
    def employee_stats(cls):
        return f"Total Employees: {cls._total_employees}, Total Salary: {cls._total_salary}"

    @classmethod
    def is_valid_salary(cls, amount):
        return isinstance(amount, (int, float)) and amount > 0

    @classmethod
    def department_list(cls):
        return cls._valid_departments.copy()

    def give_raise(self, amount):
        if not self.is_valid_salary(amount):
            raise ValueError("Raise amount must be a positive number.")
        self.salary += amount
        type(self)._total_salary += amount

    def __str__(self):
        return f"{self.name} ({self.department}) - Salary: {self.salary}"


# ============================================================
# APPROACH 3: Tracking all instances in a class-level list
# ============================================================
class EmployeeV3:
    _registry = []

    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary
        EmployeeV3._registry.append(self)

    @classmethod
    def from_string(cls, emp_string):
        name, department, salary = emp_string.split("-")
        return cls(name, department, int(salary))

    @classmethod
    def employee_stats(cls):
        total = len(cls._registry)
        total_sal = sum(emp.salary for emp in cls._registry)
        return f"Total Employees: {total}, Total Salary: {total_sal}"

    @classmethod
    def get_all_employees(cls):
        return list(cls._registry)

    @classmethod
    def get_by_department(cls, department):
        return [emp for emp in cls._registry if emp.department == department]

    @staticmethod
    def is_valid_salary(amount):
        return isinstance(amount, (int, float)) and amount > 0

    @staticmethod
    def department_list():
        return ["Engineering", "Marketing", "HR", "Sales"]

    def give_raise(self, amount):
        if not self.is_valid_salary(amount):
            print("Invalid raise amount!")
            return
        self.salary += amount
        print(f"{self.name} got a raise of {amount}. New salary: {self.salary}")

    def __repr__(self):
        return f"Employee('{self.name}', '{self.department}', {self.salary})"


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Classic Class Variables ===")
    e1 = EmployeeV1("Burak Özkan", "HR", 12000)
    e2 = EmployeeV1("Selin Ay", "Engineering", 18000)
    e3 = EmployeeV1.from_string("Mert Çelik-Marketing-14000")
    print(EmployeeV1.employee_stats())
    print(f"Valid salary -500? {EmployeeV1.is_valid_salary(-500)}")
    print(f"Valid salary 5000? {EmployeeV1.is_valid_salary(5000)}")
    print(f"Departments: {EmployeeV1.department_list()}")
    e2.give_raise(2000)
    print(EmployeeV1.employee_stats())

    print("\n=== Approach 2: Flexible cls References ===")
    e4 = EmployeeV2("Aylin Demir", "Sales", 13000)
    e5 = EmployeeV2.from_string("Can Yıldız - Engineering - 16000")
    print(e4)
    print(e5)
    print(EmployeeV2.employee_stats())

    print("\n=== Approach 3: Instance Registry ===")
    EmployeeV3._registry.clear()
    e6 = EmployeeV3("Deniz Kara", "HR", 11000)
    e7 = EmployeeV3("Efe Arslan", "Engineering", 17000)
    e8 = EmployeeV3.from_string("Gamze Şen-Engineering-15500")
    print(EmployeeV3.employee_stats())
    print(f"Engineering team: {EmployeeV3.get_by_department('Engineering')}")
    e7.give_raise(3000)
    print(EmployeeV3.employee_stats())
