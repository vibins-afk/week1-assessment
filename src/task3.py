# • Create the marks NumPy array (4 students x 3 subjects) of your choice; print shape, student
# averages (axis=1), subject averages (axis=0), add 5 grace marks by broadcasting and
# compute weighted scores with np.dot

import numpy as np


marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 79],
    [55, 65, 70]
])

print(marks)

print("Shape:", marks.shape)
print("Size:", marks.size)
print("Data type:", marks.dtype)

student_avg = np.mean(marks, axis=1)

print("Student averages:", student_avg)

subject_avg = np.mean(marks, axis=0)

print("Subject averages:", subject_avg)

weights = np.array([0.2, 0.3, 0.5])

weighted_scores = np.dot(marks, weights)

print("Weighted scores:", weighted_scores)

# Load employees.csv with Pandas; use info(), describe(), loc, iloc and filtering

import pandas as pd

employees = pd.read_csv("data/employees.csv")

print(employees.loc[0, "name"])
print(employees.iloc[0, 1])

print("\nEmployee Information:")
employees.info()

print("\nEmployee Description:")
print(employees.describe())

high_earners = employees[employees["salary"] > 50000]

print("\nEmployees earning above 50000:")
print(high_earners)

chennai_employees = employees[employees["city"] == "Chennai"]

print("\nChennai Employees:")
print(chennai_employees)


# • Create departments.csv (department, head, budget) for Sales, HR, IT, Finance and one
# extra department with no employees; load the employees with 2 missing salaries and 1
# duplicate row of your own, then clean them (median fill, drop_duplicates, correct types)

employees_raw = pd.read_csv("data/employees_raw.csv")

departments = pd.read_csv("data/departments.csv")

print("\nRaw Employee Data:")
print(employees_raw)

print("\nDepartment Data:")
print(departments)

print("\nMissing values:")
print(employees_raw.isnull().sum())

median_salary = employees_raw["salary"].median()

employees_raw["salary"] = employees_raw["salary"].fillna(median_salary)

print("\nAfter filling missing salaries:")
print(employees_raw)

employees_raw = employees_raw.drop_duplicates()

print("\nAfter removing duplicates:")
print(employees_raw)

employees_raw["id"] = employees_raw["id"].astype(int)

employees_raw["salary"] = employees_raw["salary"].astype(int)

print("\nCorrected data types:")
print(employees_raw.dtypes)

print("\nFinal cleaned data:")
print(employees_raw)

print("\nFinal information:")
employees_raw.info()


# • Use groupby().agg() for headcount, average and maximum salary per department and
# pd.merge (inner, left, outer) with departments.csv; list the department with no employees
# Group employees by department and calculate summary

department_summary = employees_raw.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("\nDepartment Summary:")
print(department_summary)


inner_join = pd.merge(
    employees_raw,
    departments,
    on="department",
    how="inner"
)

print("\nInner Join:")
print(inner_join)

left_join = pd.merge(
    employees_raw,
    departments,
    on="department",
    how="left"
)

print("\nLeft Join:")
print(left_join)

outer_join = pd.merge(
    employees_raw,
    departments,
    on="department",
    how="outer"
)

print("\nOuter Join:")
print(outer_join)

empty_departments = outer_join[
    outer_join["id"].isna()
]["department"].unique()

print("\nDepartments with no employees listed")
print(empty_departments)

# Create 4 charts (bar, histogram, scatter, line) with title, axis labels and legend; save as PNG
# and add one sentence of insight for each

import matplotlib.pyplot as plt

# Bar Chart
plt.figure(figsize=(8, 5))

plt.bar(
    department_summary.index,
    department_summary["average_salary"],
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()

plt.savefig("average_salary.png")
plt.show()

plt.figure(figsize=(8, 5))

plt.hist(
    employees_raw["salary"],
    bins=5,
    label="Employee Salaries"
)

plt.title("Distribution of Employee Salaries")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()

plt.savefig("salary_histogram.png")
plt.show()

# Scatter Plot
plt.figure(figsize=(8, 5))

plt.scatter(
    employees_raw["id"],
    employees_raw["salary"],
    label="Employee Salary",
    color="green"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.savefig("employee_scatter.png")
plt.show()

# Line Chart
plt.figure(figsize=(8, 5))

plt.plot(
    employees_raw["id"],
    employees_raw["salary"],
    marker="o",
    label="Employee Salary",
    color="blue"
)

plt.title("Employee Salary Trend")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.savefig("employee_salary_line.png")
plt.show()

