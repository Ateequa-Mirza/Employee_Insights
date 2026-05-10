import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# Database connection
connection = sqlite3.connect("database/employees.db")

# Load data
df = pd.read_sql_query(
    "SELECT * FROM employees",
    connection
)

# Average Salary by Department

salary_data = df.groupby("Department")["Salary_INR"].mean().reset_index()

plt.figure(figsize=(10,6))

sns.barplot(
    data=salary_data,
    x="Department",
    y="Salary_INR",
    hue="Department",
    palette="viridis",
    legend=False
)

plt.title(
    "Average Salary by Department",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Department")
plt.ylabel("Average Salary")

plt.tight_layout()

plt.savefig(
    "output/average_salary.png",
    dpi=300
)

plt.close()

# Employee Distribution

employee_count = df["Department"].value_counts()

colors = sns.color_palette("Set2")

plt.figure(figsize=(8,8))

plt.pie(
    employee_count,
    labels=employee_count.index,
    autopct="%1.1f%%",
    startangle=140,
    colors=colors
)

plt.title(
    "Employee Distribution by Department",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    "output/employee_distribution.png",
    dpi=300
)

plt.close()

# Performance Trend

performance_data = df.groupby("Department")["Performance_Rating"].mean().reset_index()

plt.figure(figsize=(10,6))

sns.lineplot(
    data=performance_data,
    x="Department",
    y="Performance_Rating",
    marker="o",
    linewidth=3,
    color="purple"
)

plt.title(
    "Average Performance Rating",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Department")
plt.ylabel("Performance Rating")

plt.tight_layout()

plt.savefig(
    "output/performance_trend.png",
    dpi=300
)

plt.close()

# Work Mode Distribution

work_mode = df["Work_Mode"].value_counts()

plt.figure(figsize=(8,6))

sns.barplot(
    x=work_mode.index,
    y=work_mode.values,
    hue=work_mode.index,
    palette="coolwarm",
    legend=False
)

plt.title(
    "Work Mode Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Work Mode")
plt.ylabel("Employee Count")

plt.tight_layout()

plt.savefig(
    "output/work_mode_distribution.png",
    dpi=300
)

plt.close()

print("Professional charts generated successfully.")

connection.close()