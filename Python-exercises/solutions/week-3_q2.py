# EXERCISE 2
# Employee class — Class Attributes vs Instance Attributes
#
# PROBLEM SUMMARY:
# Create an Employee class that tracks individual employee names (instance attribute)
# and maintains a shared list of ALL employee names (class attribute).
#
# KEY CONCEPTS COVERED:
# - Class attributes (shared across ALL instances)
# - Instance attributes (unique to EACH instance)
# - Instance methods (functions that operate on a specific instance)
# - The difference between self.attribute and ClassName.attribute
# ============================================================================


class Employee:
    # CLASS ATTRIBUTE — shared by ALL Employee instances.
    # Think of it as a "global notebook" that every employee can write into.
    # There is only ONE copy of this list, no matter how many employees exist.
    employee_list = []

    def __init__(self, name):
        # INSTANCE ATTRIBUTE — unique to THIS specific employee.
        # Each Employee object gets its own 'name'.
        # 'self' refers to the particular instance being created right now.
        self.name = name

    def add_employee(self):
        # We use Employee.employee_list (not self.employee_list) to make it
        # crystal clear that we are modifying the CLASS-level list, not
        # creating a new instance-level attribute.
        #
        # WHY Employee.employee_list instead of self.employee_list?
        #   - Both READ the same list (Python looks up the class if it's
        #     not found on the instance).
        #   - But using Employee.employee_list is explicit and avoids
        #     confusion. It signals "this belongs to the class, not me."
        Employee.employee_list.append(self.name)


# ============================================================================
# MAIN CODE — runs when the script is executed
# ============================================================================

# 1 & 2. Collect employee names from the user
name1 = input("Enter name of Employee 1: ")
name2 = input("Enter name of Employee 2: ")

# 3. Create Employee instances and register them in the shared list
emp1 = Employee(name1)   # __init__ sets emp1.name = name1
emp1.add_employee()      # adds emp1.name to Employee.employee_list

# 4. Same for the second employee
emp2 = Employee(name2)
emp2.add_employee()

# 5. Print individual names (instance attributes)
print(f"Employee 1 name: {emp1.name}")
print(f"Employee 2 name: {emp2.name}")

# 6. Print the shared class-level list that contains ALL names
print(f"All employees: {Employee.employee_list}")


# ============================================================================
# ALTERNATIVE APPROACH 1 — Auto-register in __init__
# ============================================================================
# Instead of requiring a separate add_employee() call, you could add the
# name automatically when the object is created:
#
#   class Employee:
#       employee_list = []
#
#       def __init__(self, name):
#           self.name = name
#           Employee.employee_list.append(name)   # auto-register
#
# This way you never forget to call add_employee(). However, the exercise
# explicitly asks for a separate method, so we keep them separate above.
#
# ============================================================================
# ALTERNATIVE APPROACH 2 — Using a @classmethod
# ============================================================================
# A @classmethod receives the class itself (cls) as its first argument
# instead of an instance (self). This is useful when the method only needs
# to touch class-level data:
#
#   class Employee:
#       employee_list = []
#
#       def __init__(self, name):
#           self.name = name
#
#       @classmethod
#       def add_employee(cls, name):
#           cls.employee_list.append(name)
#
#   emp1 = Employee("A")
#   Employee.add_employee(emp1.name)
#
# ============================================================================
# COMMON MISTAKES TO AVOID
# ============================================================================
# 1. Using a mutable default like employee_list = [] as a CLASS attribute is
#    intentional here — it is shared. But never use mutable defaults in
#    function signatures (def f(items=[])). That is a different pitfall!
#
# 2. Forgetting that class attributes are SHARED. If you modify the list
#    through one instance, ALL instances see the change.
#
# 3. Writing self.employee_list = [] inside __init__ would SHADOW the class
#    attribute and create a separate list for each instance — not what we want.
#
# BEGINNER TIP:
# If you are unsure whether an attribute is class-level or instance-level,
# try printing it from two different instances and see if changes in one
# show up in the other.
