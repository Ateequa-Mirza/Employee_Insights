import sqlite3
import pandas as pd

# Connect to SQLite database
connection = sqlite3.connect("database/employees.db")

# Load employee data
df = pd.read_sql_query(
    "SELECT * FROM employees",
    connection
)

print("\nFirst 5 Rows:\n")
print(df.head())

# Average salary analysis
avg_salary = pd.read_sql_query(
    """
    SELECT Department,
           AVG(Salary_INR) AS Average_Salary
    FROM employees
    GROUP BY Department
    ORDER BY Average_Salary DESC
    """,
    connection
)

print("\nAverage Salary by Department:\n")
print(avg_salary)

avg_salary.to_csv(
    "output/average_salary_analysis.csv",
    index=False
)

# Employee count analysis
employee_count = pd.read_sql_query(
    """
    SELECT Department,
           COUNT(*) AS Employee_Count
    FROM employees
    GROUP BY Department
    """,
    connection
)

print("\nEmployee Count by Department:\n")
print(employee_count)

employee_count.to_csv(
    "output/employee_count_analysis.csv",
    index=False
)

# Performance analysis
performance = pd.read_sql_query(
    """
    SELECT Department,
           AVG(Performance_Rating) AS Avg_Performance
    FROM employees
    GROUP BY Department
    ORDER BY Avg_Performance DESC
    """,
    connection
)

print("\nAverage Performance Rating:\n")
print(performance)

performance.to_csv(
    "output/performance_analysis.csv",
    index=False
)

print("\nSQL analysis completed successfully.")

connection.close()