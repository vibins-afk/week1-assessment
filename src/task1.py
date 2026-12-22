# • Write bonus(salary, rate=0.1, *extras, **options) that returns salary * rate plus
# the extras; if options has cap, the result must not exceed it



def bonus(salary, rate=0.1, *extras, **options):

    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result

# • Create the class Employee(name, salary) with annual_salary() and
# Manager(Employee) with team_size that overrides get_details() and uses
# super().__init__()


print(bonus(30000, 0.1, 500, 200))
print(bonus(30000, 0.1, 500, 200, cap=3500))
print(bonus(4000, 0.2, 1000, 500, cap=7000))


class Employee:

    def __init__(self, name, salary):

        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Salary: {self.salary}, Team Size: {self.team_size}"


emp1 = Employee("Arun", 30000)

print(emp1.get_details())
print("Annual Salary:", emp1.annual_salary())

manager1 = Manager("Priya", 60000, 5)

print(manager1.get_details())
print("Annual Salary:", manager1.annual_salary())


# Create the custom exception InvalidSalaryError and raise it from Employee when the
# salary is negative; catch it with try/except/finally• Using the data below, build with a list comprehension the list of names with salary above
# 50000, use map and lambda to add a 10% raise, and use filter to keep Chennai
# employees


class InvalidSalaryError(Exception):
    pass


try:
    emp2 = Employee("Rahul", -500)

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")


# • Using the data below, build with a list comprehension the list of names with salary above
# 50000, use map and lambda to add a 10% raise, and use filter to keep Chennai
# employees
# • Use a for loop with continue (skip salary 0) and break (stop after the first salary above
# 85000)

employees = [
    {"name": "Arun", "salary": 30000, "city": "Chennai"},
    {"name": "Priya", "salary": 45000, "city": "Chennai"},
    {"name": "Rahul", "salary": 60000, "city": "Bangalore"},
    {"name": "Divya", "salary": 75000, "city": "Chennai"},
    {"name": "Karthik", "salary": 90000, "city": "Mumbai"},
    {"name": "Meena", "salary": 52000, "city": "Bangalore"},
    {"name": "Suresh", "salary": 68000, "city": "Chennai"},
    {"name": "Anitha", "salary": 48000, "city": "Mumbai"}
]

above_50000 = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", above_50000)

salaries = list(map(lambda emp: emp["salary"] * 1.10, employees))

print("Updated salaries:", salaries)

chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

chennai_names = [emp["name"] for emp in chennai_employees]

print("Chennai:", chennai_names)



salaries_list = [30000, 0, 45000, 60000, 90000, 52000, 68000]

for salary in salaries_list:

    if salary == 0:
        continue

    if salary > 85000:
        break

    print(salary)

