# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System


class Employee:
    """Base class."""

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Dept: {self.department} | "
              f"Role: {self.role()} | Monthly pay: Rs. {self.calculate_salary():,.2f}")


class FullTimeEmployee(Employee):
    HRA_RATE = 0.20
    DA_RATE = 0.10

    def __init__(self, emp_id, name, department, base_salary, bonus=0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = base_salary * self.HRA_RATE
        self.da = base_salary * self.DA_RATE
        self.bonus = bonus

    def role(self):
        return "Full-Time"

    def calculate_salary(self):                       # overridden
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):                           # overridden
        super().display_info()
        print(f"     Breakdown -> Basic {self.base_salary:,.2f} + HRA {self.hra:,.2f} "
              f"+ DA {self.da:,.2f} + Bonus {self.bonus:,.2f}")


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, base_salary=0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def role(self):
        return "Part-Time"

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print(f"     Breakdown -> {self.hours_worked} hrs x Rs. {self.hourly_rate:,.2f}/hr")


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.attendance_factor = attendance_percent / 100

    def role(self):
        return "Intern"

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

    def display_info(self):
        super().display_info()
        print(f"     Breakdown -> Stipend {self.base_salary:,.2f} x attendance "
              f"{self.attendance_factor * 100:.0f}%")


def payroll_report(staff):
    print("=" * 78)
    print(f"{'UNIVERSITY MONTHLY PAYROLL REPORT':^78}")
    print("=" * 78)
    total = 0.0
    for person in staff:                 # polymorphism: same call, different behaviour
        person.display_info()
        total += person.calculate_salary()
    print("-" * 78)
    print(f"{'Total monthly expenditure:':<50}Rs. {total:,.2f}")

    print("\nDepartment-wise expenditure:")
    dept_totals = {}
    for p in staff:
        dept_totals[p.department] = dept_totals.get(p.department, 0) + p.calculate_salary()
    for dept, amt in dept_totals.items():
        print(f"  {dept:<18} Rs. {amt:,.2f}")
    print("=" * 78)


def main():
    staff = [
        FullTimeEmployee(1001, "Dr. Anita Sharma", "Computer Science", 85000, bonus=10000),
        FullTimeEmployee(1002, "Prof. Rakesh Verma", "Mathematics", 78000, bonus=8000),
        PartTimeEmployee(2001, "Neha Gupta", "Computer Science", 750, 60),
        PartTimeEmployee(2002, "Imran Khan", "Physics", 650, 48),
        Intern(3001, "Rohit Singh", "Administration", 12000, 92),
        Intern(3002, "Pooja Patel", "Library", 10000, 85),
    ]
    payroll_report(staff)


if __name__ == "__main__":
    main()
