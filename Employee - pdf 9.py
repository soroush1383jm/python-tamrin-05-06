#%%
class Employee:

    def __init__(self, employee_id, name, orginal_salary):
        self.employee_id = employee_id
        self.name = name
        self.orginal_salary = orginal_salary

    def calculate_gross_salary(self):
        return self.orginal_salary

    def calculate_tax(self):
        return self.calculate_gross_salary() * 0.10

    def calculate_salary(self):
        return self.calculate_gross_salary() - self.calculate_tax()

    def show_info(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Orginal Salary:", self.orginal_salary)
        print("Gross Salary:", self.calculate_gross_salary())
        print("Tax (10%):", self.calculate_tax())
        print("Salary:", self.calculate_salary())



emp_id = input("Employee ID: ")
name = input("Employee Name: ")
salary = float(input("Orginal Salary: "))

employee = Employee(emp_id, name, salary)

employee.show_info()
# %%
