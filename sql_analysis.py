import pandas as pd
import sqlite3

# Load your CSV and push it into an in-memory SQLite database table called 'sales'
df = pd.read_csv('sales_data.csv')
conn = sqlite3.connect(':memory:')
df.to_sql('sales', conn, index=False, if_exists='replace')

# 1. Top 5 Customers by Total Spend
query_top_customers = """
SELECT
    customer_name,
    COUNT(order_id) AS total_orders,
    SUM(total_price) AS total_spent
FROM sales
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 5;
"""
print("=== Top 5 Customers ===")
print(pd.read_sql_query(query_top_customers, conn))

# 2. Overall Average Order Value (AOV) & Tier Breakdown using CASE
query_aov = """
SELECT
    ROUND(AVG(total_price), 2) AS overall_avg_order_value
FROM sales;
"""
print("\n=== Overall Average Order Value ===")
print(pd.read_sql_query(query_aov, conn))

query_tiers = """
SELECT
    customer_name,
    ROUND(AVG(total_price), 2) AS avg_order_value,
    CASE
        WHEN AVG(total_price) >= 20000 THEN 'High Value'
        WHEN AVG(total_price) >= 10000 THEN 'Medium Value'
        ELSE 'Standard'
    END AS customer_tier
FROM sales
GROUP BY customer_name
ORDER BY avg_order_value DESC
LIMIT 10;
"""
print("\n=== Top 10 Customers by Average Order Value & Tier ===")
print(pd.read_sql_query(query_tiers, conn))

conn.close()