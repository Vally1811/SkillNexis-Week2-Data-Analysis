import pandas as pd

# Load the CSV file
df = pd.read_csv('sales_data.csv')

# Sort by 'category' (ascending: A-Z) and then 'total_price' (descending: highest first)
sorted_df = df.sort_values(by=['category', 'total_price'], ascending=[True, False])

print("=== Top 10 Rows Sorted by Category (A-Z) & Total Price (High-Low) ===")
print(sorted_df[['order_id', 'category', 'product_name', 'quantity', 'total_price']].head(10))
