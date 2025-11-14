import sqlite3

conn = sqlite3.connect('database/ecommerce.db')
cursor = conn.cursor()

# List all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("Tables in database:")
for table in tables:
    print(f"  - {table[0]}")

# Sample queries
print("\nSample Queries:")
print("-" * 50)

cursor.execute("SELECT COUNT(*) FROM products")
print(f"Total products: {cursor.fetchone()[0]}")

cursor.execute("SELECT COUNT(*) FROM customers")
print(f"Total customers: {cursor.fetchone()[0]}")

cursor.execute("SELECT COUNT(*) FROM orders")
print(f"Total orders: {cursor.fetchone()[0]}")

cursor.execute("""
    SELECT o.order_id, c.first_name, c.last_name, o.order_date, o.status
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    LIMIT 5
""")
print("\nSample order with customer info (first 5):")
for row in cursor.fetchall():
    print(f"  Order {row[0]}: {row[1]} {row[2]} - {row[3]} - {row[4]}")

cursor.execute("""
    SELECT p.product_name, SUM(oi.quantity) as total_sold
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.product_id
    ORDER BY total_sold DESC
    LIMIT 5
""")
print("\nTop 5 products by quantity sold:")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[1]} units")

conn.close()
print("\n✓ Database verification complete!")

