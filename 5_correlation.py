import pandas as pd

# Load the CSV file
df = pd.read_csv('sales_data.csv')

# Select only numerical columns (quantity, unit_price, total_price)
# We exclude order_id since it is just an identifier
num_df = df[['quantity', 'unit_price', 'total_price']]

# Compute the correlation matrix
corr_matrix = num_df.corr()

print("=== Correlation Matrix (Numerical Columns) ===")
print(corr_matrix)