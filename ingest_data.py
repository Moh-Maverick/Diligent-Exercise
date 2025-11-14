import csv
import sqlite3
import os
from pathlib import Path

# Configuration
DATA_DIR = "data"
DATABASE_DIR = "database"
DATABASE_FILE = os.path.join(DATABASE_DIR, "ecommerce.db")

# Create database directory if it doesn't exist
os.makedirs(DATABASE_DIR, exist_ok=True)

def create_database_schema(conn):
    """Create all tables with proper relationships"""
    cursor = conn.cursor()
    
    # Enable foreign key constraints
    cursor.execute("PRAGMA foreign_keys = ON")
    
    # Create products table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL CHECK(price >= 0),
            stock_quantity INTEGER NOT NULL DEFAULT 0 CHECK(stock_quantity >= 0),
            description TEXT
        )
    """)
    
    # Create customers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            city TEXT NOT NULL,
            state TEXT NOT NULL,
            pincode TEXT,
            registration_date TEXT NOT NULL
        )
    """)
    
    # Create orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('Pending', 'Processing', 'Shipped', 'Delivered', 'Cancelled', 'Returned')),
            shipping_city TEXT NOT NULL,
            shipping_state TEXT NOT NULL,
            shipping_pincode TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE RESTRICT
        )
    """)
    
    # Create order_items table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL CHECK(quantity > 0),
            unit_price REAL NOT NULL CHECK(unit_price >= 0),
            total_price REAL NOT NULL CHECK(total_price >= 0),
            FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE RESTRICT
        )
    """)
    
    # Create payments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            payment_date TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount >= 0),
            status TEXT NOT NULL CHECK(status IN ('Completed', 'Pending', 'Failed', 'Refunded')),
            FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE RESTRICT
        )
    """)
    
    # Create indexes for better query performance
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_orders_customer_id ON orders(customer_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_orders_date ON orders(order_date)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_order_items_order_id ON order_items(order_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_order_items_product_id ON order_items(product_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_payments_order_id ON payments(order_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_products_category ON products(category)")
    
    conn.commit()
    print("✓ Database schema created successfully")
    print("  - Tables: products, customers, orders, order_items, payments")
    print("  - Foreign keys and constraints configured")
    print("  - Indexes created for performance\n")

def handle_null_value(value, default=None):
    """Handle null/empty values appropriately"""
    if value is None or value == '' or value.strip() == '':
        return default
    return value.strip()

def insert_products(conn, csv_file):
    """Insert products data"""
    cursor = conn.cursor()
    count = 0
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                cursor.execute("""
                    INSERT INTO products (product_id, product_name, category, price, stock_quantity, description)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    int(row['product_id']),
                    handle_null_value(row['product_name'], 'Unknown Product'),
                    handle_null_value(row['category'], 'Uncategorized'),
                    float(row['price']) if row['price'] else 0.0,
                    int(row['stock_quantity']) if row['stock_quantity'] else 0,
                    handle_null_value(row.get('description'), None)
                ))
                count += 1
                if count % 20 == 0:
                    print(f"  Inserted {count} products...", end='\r')
            except Exception as e:
                print(f"\n  Error inserting product {row.get('product_id')}: {e}")
                continue
    
    conn.commit()
    print(f"  ✓ Inserted {count} products")
    return count

def insert_customers(conn, csv_file):
    """Insert customers data"""
    cursor = conn.cursor()
    count = 0
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                cursor.execute("""
                    INSERT INTO customers (customer_id, first_name, last_name, email, phone, city, state, pincode, registration_date)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    int(row['customer_id']),
                    handle_null_value(row['first_name'], 'Unknown'),
                    handle_null_value(row['last_name'], 'Unknown'),
                    handle_null_value(row['email'], f"customer{row['customer_id']}@email.com"),
                    handle_null_value(row.get('phone'), None),
                    handle_null_value(row['city'], 'Unknown'),
                    handle_null_value(row['state'], 'Unknown'),
                    handle_null_value(row.get('pincode'), None),
                    handle_null_value(row['registration_date'], '1900-01-01')
                ))
                count += 1
                if count % 40 == 0:
                    print(f"  Inserted {count} customers...", end='\r')
            except Exception as e:
                print(f"\n  Error inserting customer {row.get('customer_id')}: {e}")
                continue
    
    conn.commit()
    print(f"  ✓ Inserted {count} customers")
    return count

def insert_orders(conn, csv_file):
    """Insert orders data"""
    cursor = conn.cursor()
    count = 0
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                cursor.execute("""
                    INSERT INTO orders (order_id, customer_id, order_date, status, shipping_city, shipping_state, shipping_pincode)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    int(row['order_id']),
                    int(row['customer_id']),
                    handle_null_value(row['order_date'], '1900-01-01'),
                    handle_null_value(row['status'], 'Pending'),
                    handle_null_value(row['shipping_city'], 'Unknown'),
                    handle_null_value(row['shipping_state'], 'Unknown'),
                    handle_null_value(row.get('shipping_pincode'), None)
                ))
                count += 1
                if count % 100 == 0:
                    print(f"  Inserted {count} orders...", end='\r')
            except Exception as e:
                print(f"\n  Error inserting order {row.get('order_id')}: {e}")
                continue
    
    conn.commit()
    print(f"  ✓ Inserted {count} orders")
    return count

def insert_order_items(conn, csv_file):
    """Insert order items data"""
    cursor = conn.cursor()
    count = 0
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                cursor.execute("""
                    INSERT INTO order_items (item_id, order_id, product_id, quantity, unit_price, total_price)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    int(row['item_id']),
                    int(row['order_id']),
                    int(row['product_id']),
                    int(row['quantity']) if row['quantity'] else 1,
                    float(row['unit_price']) if row['unit_price'] else 0.0,
                    float(row['total_price']) if row['total_price'] else 0.0
                ))
                count += 1
                if count % 200 == 0:
                    print(f"  Inserted {count} order items...", end='\r')
            except Exception as e:
                print(f"\n  Error inserting order item {row.get('item_id')}: {e}")
                continue
    
    conn.commit()
    print(f"  ✓ Inserted {count} order items")
    return count

def insert_payments(conn, csv_file):
    """Insert payments data"""
    cursor = conn.cursor()
    count = 0
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                cursor.execute("""
                    INSERT INTO payments (payment_id, order_id, payment_date, payment_method, amount, status)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    int(row['payment_id']),
                    int(row['order_id']),
                    handle_null_value(row['payment_date'], '1900-01-01'),
                    handle_null_value(row['payment_method'], 'Unknown'),
                    float(row['amount']) if row['amount'] else 0.0,
                    handle_null_value(row['status'], 'Pending')
                ))
                count += 1
                if count % 100 == 0:
                    print(f"  Inserted {count} payments...", end='\r')
            except Exception as e:
                print(f"\n  Error inserting payment {row.get('payment_id')}: {e}")
                continue
    
    conn.commit()
    print(f"  ✓ Inserted {count} payments")
    return count

def verify_data(conn):
    """Verify the inserted data"""
    cursor = conn.cursor()
    
    print("\n" + "="*50)
    print("DATA VERIFICATION")
    print("="*50)
    
    tables = ['products', 'customers', 'orders', 'order_items', 'payments']
    total_records = 0
    
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        total_records += count
        print(f"  {table:15} : {count:>6} records")
    
    print(f"\n  {'Total':15} : {total_records:>6} records")
    
    # Check foreign key integrity
    print("\n" + "="*50)
    print("REFERENTIAL INTEGRITY CHECK")
    print("="*50)
    
    # Check orders -> customers
    cursor.execute("""
        SELECT COUNT(*) FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """)
    orphan_orders = cursor.fetchone()[0]
    print(f"  Orphan orders (invalid customer_id): {orphan_orders}")
    
    # Check order_items -> orders
    cursor.execute("""
        SELECT COUNT(*) FROM order_items oi
        LEFT JOIN orders o ON oi.order_id = o.order_id
        WHERE o.order_id IS NULL
    """)
    orphan_items = cursor.fetchone()[0]
    print(f"  Orphan order_items (invalid order_id): {orphan_items}")
    
    # Check order_items -> products
    cursor.execute("""
        SELECT COUNT(*) FROM order_items oi
        LEFT JOIN products p ON oi.product_id = p.product_id
        WHERE p.product_id IS NULL
    """)
    orphan_products = cursor.fetchone()[0]
    print(f"  Orphan order_items (invalid product_id): {orphan_products}")
    
    # Check payments -> orders
    cursor.execute("""
        SELECT COUNT(*) FROM payments p
        LEFT JOIN orders o ON p.order_id = o.order_id
        WHERE o.order_id IS NULL
    """)
    orphan_payments = cursor.fetchone()[0]
    print(f"  Orphan payments (invalid order_id): {orphan_payments}")
    
    if orphan_orders == 0 and orphan_items == 0 and orphan_products == 0 and orphan_payments == 0:
        print("\n  ✓ All referential integrity checks passed!")

def main():
    """Main function to orchestrate the data ingestion"""
    print("="*50)
    print("E-COMMERCE DATA INGESTION TO SQLITE")
    print("="*50)
    print(f"\nDatabase: {DATABASE_FILE}")
    
    # Remove existing database if it exists
    if os.path.exists(DATABASE_FILE):
        print(f"\n⚠ Existing database found. Removing it...")
        os.remove(DATABASE_FILE)
    
    # Connect to database
    conn = sqlite3.connect(DATABASE_FILE)
    
    try:
        # Create schema
        print("\n[1/6] Creating database schema...")
        create_database_schema(conn)
        
        # Insert data in correct order (respecting foreign key dependencies)
        print("[2/6] Inserting products...")
        products_count = insert_products(conn, os.path.join(DATA_DIR, "products.csv"))
        
        print("\n[3/6] Inserting customers...")
        customers_count = insert_customers(conn, os.path.join(DATA_DIR, "customers.csv"))
        
        print("\n[4/6] Inserting orders...")
        orders_count = insert_orders(conn, os.path.join(DATA_DIR, "orders.csv"))
        
        print("\n[5/6] Inserting order items...")
        order_items_count = insert_order_items(conn, os.path.join(DATA_DIR, "order_items.csv"))
        
        print("\n[6/6] Inserting payments...")
        payments_count = insert_payments(conn, os.path.join(DATA_DIR, "payments.csv"))
        
        # Verify data
        verify_data(conn)
        
        print("\n" + "="*50)
        print("✓ DATA INGESTION COMPLETED SUCCESSFULLY!")
        print("="*50)
        print(f"\nDatabase location: {os.path.abspath(DATABASE_FILE)}")
        print(f"\nSummary:")
        print(f"  Products      : {products_count}")
        print(f"  Customers     : {customers_count}")
        print(f"  Orders        : {orders_count}")
        print(f"  Order Items   : {order_items_count}")
        print(f"  Payments      : {payments_count}")
        print(f"  Total Records : {products_count + customers_count + orders_count + order_items_count + payments_count}")
        
    except Exception as e:
        print(f"\n❌ Error during data ingestion: {e}")
        conn.rollback()
        raise
    finally:
        conn.close()

if __name__ == "__main__":
    main()

