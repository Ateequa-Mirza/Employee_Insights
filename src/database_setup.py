import sqlite3
import pandas as pd

# Load employee dataset
df = pd.read_csv("data/employees.csv")

# Remove unwanted column
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

# Create SQLite database connection
connection = sqlite3.connect("database/employees.db")

# Store dataset into SQL table
df.to_sql(
    "employees",
    connection,
    if_exists="replace",
    index=False
)

print("Database created successfully.")

print("\nFirst 5 Rows:\n")
print(df.head())

connection.close()