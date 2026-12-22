import pandas as pd

# Load the CSV file
df = pd.read_csv('sales_data.csv')

# Group by 'category' and calculate total revenue ('total_price')
revenue_by_category = df.groupby('category')['total_price'].sum().reset_index()

# Rename column for clarity and sort highest to lowest
revenue_by_category.columns = ['category', 'total_revenue']
revenue_by_category = revenue_by_category.sort_values(by='total_revenue', ascending=False)

print("=== Total Revenue by Category ===")
print(revenue_by_category)