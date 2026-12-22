import pandas as pd

# Load the CSV file
df = pd.read_csv('sales_data.csv')

# 1. Check for missing values
print("=== Missing Values Per Column ===")
print(df.isnull().sum())

# 2. Check for duplicate rows
print("\n=== Duplicate Rows Count ===")
print(df.duplicated().sum())

# 3. Remove any duplicate rows
df_cleaned = df.drop_duplicates()

# 4. Handle any missing values (fill numeric with median, text with 'Unknown')
num_cols = df_cleaned.select_dtypes(include='number').columns
text_cols = df_cleaned.select_dtypes(exclude='number').columns

df_cleaned[num_cols] = df_cleaned[num_cols].fillna(df_cleaned[num_cols].median())
df_cleaned[text_cols] = df_cleaned[text_cols].fillna('Unknown')

# 5. Verify after cleaning
print("\n=== Missing Values After Cleaning ===")
print(df_cleaned.isnull().sum())
print("\n=== Duplicate Rows After Cleaning ===")
print(df_cleaned.duplicated().sum())
print("\n=== Final Shape ===")
print(df_cleaned.shape)