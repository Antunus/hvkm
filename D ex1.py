import pandas as pd
import numpy as np

# Step 1: Create a dictionary with the given data
data = {
    'Id': [1, 2, 3, 4],
    'Name': ['Pankaj', 'Meghna', 'David', 'Lisa'],
    'Role': ['CEO', None, None, None],
    'Salary': [100, 200, None, None]
}

# Step 2: Create a DataFrame from the dictionary
df = pd.DataFrame(data)
print("=== Original DataFrame ===")
print(df)

# Step 3: Print initial 2 and last 2 values
print("\n=== First 2 Rows ===")
print(df.head(2))

print("\n=== Last 2 Rows ===")
print(df.tail(2))

# Step 4: Check the total number of null values
print("\n=== Total Null Values in Each Column ===")
print(df.isnull().sum())
print(f"\nTotal null values in DataFrame: {df.isnull().sum().sum()}")

# Step 5: Print detailed information of the DataFrame
print("\n=== Detailed DataFrame Info ===")
print(df.info())

# Step 6: Drop all rows with null values
df_no_null_rows = df.dropna()
print("\n=== DataFrame after Dropping Rows with Null Values ===")
print(df_no_null_rows)

# Step 7: Drop all columns with null values
df_no_null_cols = df.dropna(axis=1)
print("\n=== DataFrame after Dropping Columns with Null Values ===")
print(df_no_null_cols)

# Step 8: Fill null values of Salary column with 300
df_filled_salary = df.copy()
df_filled_salary['Salary'] = df_filled_salary['Salary'].fillna(300)
print("\n=== DataFrame after Filling Null Salary Values with 300 ===")
print(df_filled_salary)

# Step 9: Fill null values of Role column with 'CEO'
df_filled_role = df.copy()
df_filled_role['Role'] = df_filled_role['Role'].fillna('CEO')
print("\n=== DataFrame after Filling Null Role Values with 'CEO' ===")
print(df_filled_role)