import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("database/employees.db")

# Load employee data
df = pd.read_sql_query(
    "SELECT * FROM employees",
    connection
)

print("\nEMPLOYEE INSIGHTS\n")

# Highest salary department
salary_data = df.groupby("Department")["Salary_INR"].mean()

highest_salary_department = salary_data.idxmax()

print(
    f"Highest average salary department: {highest_salary_department}"
)

# Best performance department
performance_data = df.groupby("Department")["Performance_Rating"].mean()

best_department = performance_data.idxmax()

print(
    f"Best performance department: {best_department}"
)

# Most preferred work mode
common_work_mode = df["Work_Mode"].mode()[0]

print(
    f"Most preferred work mode: {common_work_mode}"
)

# Total employees
total_employees = len(df)

print(
    f"Total employees analyzed: {total_employees}"
)

connection.close()