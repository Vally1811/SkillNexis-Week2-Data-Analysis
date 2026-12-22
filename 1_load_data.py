import pandas as pd

# Load the CSV file
df = pd.read_csv('sales_data.csv')

# Display first 5 rows
print("=== First 5 Rows ===")
print(df.head())

# Display shape (rows, columns)
print("\n=== Dataset Shape ===")
print(df.shape)

# Display column names, data types, and non-null counts
print("\n=== Basic Info ===")
df.info()

# Display summary statistics
print("\n=== Summary Statistics ===")
print(df.describe())