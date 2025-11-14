# Generate synthetic ecommerce CSV files
_Exported on 11/14/2025 at 15:17:14 GMT+5:30 from Cursor (2.0.43)_

---

**User**

Create 5 CSV files with synthetic ecommerce data for an online store, u can use the below example for generating
Example 5 csv file :
1. products.csv - 100+ products 
2. customers.csv - 200+ customers 
3. orders.csv - 500+ orders 
4. order_items.csv - 1000+ order items 
5. payments.csv - payment records

Requirements:
1.CSV format with headers
2. Maintain referential integrity between files
3. Realistic data with proper relationships
4. Include edge cases (like low stock, cancelled orders, failed payments etc)
5. Dates should be in yyyy-mm-dd formate since sqlite can parse it easily
6. Price Amount to be in INR 
7. Use Indian Names for customers and indian cities for locations
6. Save all 5 files in the data directory

---

**Cursor**

Checking the directory structure, then generating the 5 CSV files with synthetic ecommerce data.


Creating a Python script to generate the 5 CSV files with proper relationships and edge cases:


Creating a Python script to generate the CSV files with proper relationships:


```python
import csv
import random
from datetime import datetime, timedelta
from typing import List, Dict

# Indian names and cities
indian_first_names = [
    "Rajesh", "Priya", "Amit", "Kavita", "Vikram", "Anjali", "Rahul", "Sneha",
    "Arjun", "Meera", "Karan", "Divya", "Rohan", "Pooja", "Siddharth", "Neha",
    "Aditya", "Shreya", "Varun", "Riya", "Kunal", "Aishwarya", "Nikhil", "Tanvi",
    "Ravi", "Sakshi", "Manish", "Isha", "Harsh", "Ananya", "Yash", "Kritika",
    "Abhishek", "Swati", "Saurabh", "Nisha", "Gaurav", "Richa", "Deepak", "Monika",
    "Vishal", "Jyoti", "Ankit", "Pallavi", "Mohit", "Shilpa", "Ritesh", "Deepika",
    "Sandeep", "Kiran", "Pankaj", "Madhuri", "Ashish", "Suman", "Naveen", "Rekha"
]

indian_last_names = [
    "Kumar", "Sharma", "Patel", "Singh", "Gupta", "Verma", "Reddy", "Mehta",
    "Joshi", "Malhotra", "Agarwal", "Kapoor", "Shah", "Bansal", "Goyal", "Jain",
    "Chopra", "Arora", "Nair", "Iyer", "Menon", "Pillai", "Rao", "Nayak",
    "Das", "Bose", "Ghosh", "Banerjee", "Mukherjee", "Chatterjee", "Dutta", "Sarkar"
]

indian_cities = [
    "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata", "Pune",
    "Ahmedabad", "Jaipur", "Surat", "Lucknow", "Kanpur", "Nagpur", "Indore",
    "Thane", "Bhopal", "Visakhapatnam", "Patna", "Vadodara", "Ghaziabad",
    "Ludhiana", "Agra", "Nashik", "Faridabad", "Meerut", "Rajkot", "Varanasi",
    "Srinagar", "Amritsar", "Chandigarh", "Jodhpur", "Raipur", "Allahabad",
    "Coimbatore", "Jabalpur", "Gwalior", "Vijayawada", "Madurai", "Guwahati"
]

# Product categories and names
product_categories = [
    "Electronics", "Clothing", "Home & Kitchen", "Books", "Sports & Outdoors",
    "Beauty & Personal Care", "Toys & Games", "Automotive", "Health & Fitness",
    "Grocery", "Furniture", "Jewelry", "Shoes", "Watches", "Bags & Luggage"
]

product_names = {
    "Electronics": ["Smartphone", "Laptop", "Tablet", "Headphones", "Smart Watch", "Bluetooth Speaker", "Power Bank", "USB Cable", "Wireless Mouse", "Keyboard"],
    "Clothing": ["T-Shirt", "Jeans", "Shirt", "Dress", "Kurta", "Saree", "Jacket", "Sweater", "Shorts", "Leggings"],
    "Home & Kitchen": ["Cookware Set", "Dinner Set", "Coffee Maker", "Blender", "Microwave", "Air Fryer", "Pressure Cooker", "Cutlery Set", "Storage Container", "Water Bottle"],
    "Books": ["Novel", "Textbook", "Biography", "Cookbook", "Comic Book", "Dictionary", "Atlas", "Poetry Book", "Self-Help", "History Book"],
    "Sports & Outdoors": ["Cricket Bat", "Football", "Badminton Racket", "Yoga Mat", "Dumbbells", "Tennis Ball", "Cycling Helmet", "Running Shoes", "Gym Bag", "Water Bottle"],
    "Beauty & Personal Care": ["Face Cream", "Shampoo", "Soap", "Perfume", "Lipstick", "Sunscreen", "Hair Oil", "Toothpaste", "Face Wash", "Body Lotion"],
    "Toys & Games": ["Action Figure", "Board Game", "Puzzle", "Remote Car", "Doll", "Building Blocks", "Chess Set", "Playing Cards", "Rubik's Cube", "Soft Toy"],
    "Automotive": ["Car Cover", "Floor Mat", "Car Charger", "Air Freshener", "Tyre Pressure Gauge", "Jump Starter", "Car Vacuum", "Dashboard Camera", "Seat Cover", "Steering Cover"],
    "Health & Fitness": ["Protein Powder", "Vitamins", "Weighing Scale", "Blood Pressure Monitor", "Thermometer", "First Aid Kit", "Massage Oil", "Knee Support", "Wrist Band", "Resistance Bands"],
    "Grocery": ["Rice", "Wheat Flour", "Sugar", "Salt", "Cooking Oil", "Tea", "Coffee", "Biscuits", "Chocolate", "Spices"],
    "Furniture": ["Chair", "Table", "Sofa", "Bed", "Wardrobe", "Bookshelf", "Dining Set", "Office Desk", "Stool", "Cabinet"],
    "Jewelry": ["Gold Ring", "Silver Necklace", "Earrings", "Bracelet", "Anklet", "Pendant", "Bangle", "Chain", "Nose Pin", "Toe Ring"],
    "Shoes": ["Running Shoes", "Casual Shoes", "Formal Shoes", "Sneakers", "Sandals", "Flip Flops", "Boots", "Sports Shoes", "Canvas Shoes", "Loafers"],
    "Watches": ["Analog Watch", "Digital Watch", "Smart Watch", "Sports Watch", "Luxury Watch", "Chronograph", "Fitness Tracker", "Wall Clock", "Alarm Clock", "Pocket Watch"],
    "Bags & Luggage": ["Backpack", "Handbag", "Suitcase", "Laptop Bag", "Travel Bag", "Wallet", "Purse", "Tote Bag", "Messenger Bag", "Duffel Bag"]
}

payment_methods = ["Credit Card", "Debit Card", "UPI", "Net Banking", "Cash on Delivery", "Wallet"]
payment_statuses = ["Completed", "Pending", "Failed", "Refunded"]
order_statuses = ["Pending", "Processing", "Shipped", "Delivered", "Cancelled", "Returned"]

# Generate Products
def generate_products(num_products=120):
    products = []
    product_id = 1
    
    for category in product_categories:
        category_products = product_names[category]
        for product_name in category_products:
            for variant in range(1, (num_products // len(product_categories) // len(category_products)) + 2):
                if product_id > num_products:
                    break
                
                base_price = random.randint(100, 50000)
                discount = random.choice([0, 0, 0, 0, 5, 10, 15, 20, 25])  # Some products have discounts
                price = base_price - (base_price * discount // 100)
                
                stock_quantity = random.choice([
                    random.randint(0, 5),      # Low stock (edge case)
                    random.randint(6, 20),     # Medium stock
                    random.randint(21, 100),   # High stock
                    random.randint(0, 0)       # Out of stock (edge case)
                ])
                
                products.append({
                    "product_id": product_id,
                    "product_name": f"{product_name} {variant}" if variant > 1 else product_name,
                    "category": category,
                    "price": price,
                    "stock_quantity": stock_quantity,
                    "description": f"High quality {product_name.lower()} in {category.lower()} category"
                })
                product_id += 1
                if product_id > num_products:
                    break
    
    return products[:num_products]

# Generate Customers
def generate_customers(num_customers=200):
    customers = []
    
    for customer_id in range(1, num_customers + 1):
        first_name = random.choice(indian_first_names)
        last_name = random.choice(indian_last_names)
        email = f"{first_name.lower()}.{last_name.lower()}{customer_id}@email.com"
        phone = f"+91{random.randint(7000000000, 9999999999)}"
        city = random.choice(indian_cities)
        state = random.choice(["Maharashtra", "Delhi", "Karnataka", "Tamil Nadu", "West Bengal", 
                               "Gujarat", "Rajasthan", "Uttar Pradesh", "Punjab", "Haryana"])
        pincode = random.randint(100000, 999999)
        
        # Registration date in last 2 years
        days_ago = random.randint(0, 730)
        registration_date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
        
        customers.append({
            "customer_id": customer_id,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "phone": phone,
            "city": city,
            "state": state,
            "pincode": pincode,
            "registration_date": registration_date
        })
    
    return customers

# Generate Orders
def generate_orders(num_orders=500, customers: List[Dict] = None):
    orders = []
    start_date = datetime.now() - timedelta(days=365)  # Last year
    
    for order_id in range(1, num_orders + 1):
        customer_id = random.randint(1, len(customers))
        
        # Order date
        days_ago = random.randint(0, 365)
        order_date = (start_date + timedelta(days=days_ago)).strftime("%Y-%m-%d")
        
        # Order status with edge cases
        status_weights = [("Delivered", 60), ("Shipped", 15), ("Processing", 10), 
                         ("Pending", 5), ("Cancelled", 7), ("Returned", 3)]
        order_status = random.choices(
            [s[0] for s in status_weights],
            weights=[s[1] for s in status_weights]
        )[0]
        
        # Shipping address (can be different from customer address)
        shipping_city = random.choice(indian_cities)
        shipping_state = random.choice(["Maharashtra", "Delhi", "Karnataka", "Tamil Nadu", "West Bengal"])
        shipping_pincode = random.randint(100000, 999999)
        
        orders.append({
            "order_id": order_id,
            "customer_id": customer_id,
            "order_date": order_date,
            "status": order_status,
            "shipping_city": shipping_city,
            "shipping_state": shipping_state,
            "shipping_pincode": shipping_pincode
        })
    
    return orders

# Generate Order Items
def generate_order_items(num_items=1000, orders: List[Dict] = None, products: List[Dict] = None):
    order_items = []
    item_id = 1
    
    # Create a mapping of order_id to number of items
    order_item_counts = {}
    for order in orders:
        # Some orders have 1 item, some have multiple (realistic)
        num_items_in_order = random.choices([1, 2, 3, 4, 5], weights=[30, 35, 20, 10, 5])[0]
        order_item_counts[order["order_id"]] = num_items_in_order
    
    # Distribute items across orders
    total_items_needed = sum(order_item_counts.values())
    if total_items_needed < num_items:
        # Add more items to random orders
        while total_items_needed < num_items:
            order_id = random.randint(1, len(orders))
            order_item_counts[order_id] = order_item_counts.get(order_id, 0) + 1
            total_items_needed += 1
    
    for order_id, count in order_item_counts.items():
        if item_id > num_items:
            break
        
        # Select random products for this order
        selected_products = random.sample(products, min(count, len(products)))
        
        for product in selected_products:
            if item_id > num_items:
                break
            
            quantity = random.choices([1, 2, 3, 4], weights=[60, 25, 10, 5])[0]
            unit_price = product["price"]
            total_price = unit_price * quantity
            
            order_items.append({
                "item_id": item_id,
                "order_id": order_id,
                "product_id": product["product_id"],
                "quantity": quantity,
                "unit_price": unit_price,
                "total_price": total_price
            })
            item_id += 1
    
    return order_items[:num_items]

# Generate Payments
def generate_payments(orders: List[Dict] = None, order_items: List[Dict] = None):
    payments = []
    payment_id = 1
    
    # Calculate order totals from order_items
    order_totals = {}
    for item in order_items:
        order_id = item["order_id"]
        order_totals[order_id] = order_totals.get(order_id, 0) + item["total_price"]
    
    # Create payment records for orders
    for order in orders:
        order_id = order["order_id"]
        order_total = order_totals.get(order_id, random.randint(500, 50000))
        
        # Some orders might not have payments (pending/cancelled)
        # Some orders might have multiple payment attempts (failed then succeeded)
        if order["status"] in ["Cancelled", "Pending"]:
            # Some cancelled orders might have failed payments
            if random.random() < 0.3:
                payment_date = order["order_date"]
                payment_method = random.choice(payment_methods)
                payment_status = random.choice(["Failed", "Refunded"])
                
                payments.append({
                    "payment_id": payment_id,
                    "order_id": order_id,
                    "payment_date": payment_date,
                    "payment_method": payment_method,
                    "amount": order_total,
                    "status": payment_status
                })
                payment_id += 1
        else:
            # Successful orders have payments
            payment_date = order["order_date"]
            payment_method = random.choice(payment_methods)
            
            # Some payments might have failed initially
            if random.random() < 0.1:  # 10% chance of failed payment attempt
                payments.append({
                    "payment_id": payment_id,
                    "order_id": order_id,
                    "payment_date": payment_date,
                    "payment_method": payment_method,
                    "amount": order_total,
                    "status": "Failed"
                })
                payment_id += 1
                payment_date = (datetime.strptime(payment_date, "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d")
            
            # Final payment (successful)
            payment_status = random.choices(
                ["Completed", "Pending"],
                weights=[95, 5]
            )[0]
            
            payments.append({
                "payment_id": payment_id,
                "order_id": order_id,
                "payment_date": payment_date,
                "payment_method": payment_method,
                "amount": order_total,
                "status": payment_status
            })
            payment_id += 1
    
    return payments

# Main execution
if __name__ == "__main__":
    print("Generating products...")
    products = generate_products(120)
    
    print("Generating customers...")
    customers = generate_customers(200)
    
    print("Generating orders...")
    orders = generate_orders(500, customers)
    
    print("Generating order items...")
    order_items = generate_order_items(1000, orders, products)
    
    print("Generating payments...")
    payments = generate_payments(orders, order_items)
    
    # Write to CSV files
    print("Writing products.csv...")
    with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["product_id", "product_name", "category", "price", "stock_quantity", "description"])
        writer.writeheader()
        writer.writerows(products)
    
    print("Writing customers.csv...")
    with open("data/customers.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["customer_id", "first_name", "last_name", "email", "phone", "city", "state", "pincode", "registration_date"])
        writer.writeheader()
        writer.writerows(customers)
    
    print("Writing orders.csv...")
    with open("data/orders.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["order_id", "customer_id", "order_date", "status", "shipping_city", "shipping_state", "shipping_pincode"])
        writer.writeheader()
        writer.writerows(orders)
    
    print("Writing order_items.csv...")
    with open("data/order_items.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["item_id", "order_id", "product_id", "quantity", "unit_price", "total_price"])
        writer.writeheader()
        writer.writerows(order_items)
    
    print("Writing payments.csv...")
    with open("data/payments.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["payment_id", "order_id", "payment_date", "payment_method", "amount", "status"])
        writer.writeheader()
        writer.writerows(payments)
    
    print("\nData generation complete!")
    print(f"Products: {len(products)}")
    print(f"Customers: {len(customers)}")
    print(f"Orders: {len(orders)}")
    print(f"Order Items: {len(order_items)}")
    print(f"Payments: {len(payments)}")

```

Running the script to generate the CSV files:


Verifying the generated files and checking samples:


Checking for edge cases (low stock, cancelled orders, failed payments):


Checking for low stock items with a different pattern:


Creating a verification script to check the data:


```python
import csv

# Check products for low stock
with open("data/products.csv", "r", encoding="utf-8") as f:
    products = list(csv.DictReader(f))
    low_stock = [p for p in products if int(p['stock_quantity']) <= 5]
    out_of_stock = [p for p in products if int(p['stock_quantity']) == 0]
    
    print("Products Summary:")
    print(f"  Total products: {len(products)}")
    print(f"  Low stock (<=5): {len(low_stock)}")
    print(f"  Out of stock (0): {len(out_of_stock)}")
    if low_stock:
        print(f"  Sample low stock: {low_stock[0]['product_name']} (Stock: {low_stock[0]['stock_quantity']})")

# Check orders
with open("data/orders.csv", "r", encoding="utf-8") as f:
    orders = list(csv.DictReader(f))
    cancelled = [o for o in orders if o['status'] == 'Cancelled']
    returned = [o for o in orders if o['status'] == 'Returned']
    
    print("\nOrders Summary:")
    print(f"  Total orders: {len(orders)}")
    print(f"  Cancelled: {len(cancelled)}")
    print(f"  Returned: {len(returned)}")

# Check payments
with open("data/payments.csv", "r", encoding="utf-8") as f:
    payments = list(csv.DictReader(f))
    failed = [p for p in payments if p['status'] == 'Failed']
    refunded = [p for p in payments if p['status'] == 'Refunded']
    
    print("\nPayments Summary:")
    print(f"  Total payments: {len(payments)}")
    print(f"  Failed: {len(failed)}")
    print(f"  Refunded: {len(refunded)}")

# Check customers
with open("data/customers.csv", "r", encoding="utf-8") as f:
    customers = list(csv.DictReader(f))
    print(f"\nCustomers: {len(customers)}")

# Check order items
with open("data/order_items.csv", "r", encoding="utf-8") as f:
    order_items = list(csv.DictReader(f))
    print(f"Order Items: {len(order_items)}")

# Verify date format
print("\nDate Format Check:")
sample_order = orders[0]
print(f"  Sample order date: {sample_order['order_date']} (format: yyyy-mm-dd)")

# Verify referential integrity
print("\nReferential Integrity Check:")
order_ids = set(o['order_id'] for o in orders)
customer_ids = set(c['customer_id'] for c in customers)
product_ids = set(p['product_id'] for p in products)

with open("data/order_items.csv", "r", encoding="utf-8") as f:
    order_items = list(csv.DictReader(f))
    invalid_orders = [item for item in order_items if item['order_id'] not in order_ids]
    invalid_products = [item for item in order_items if item['product_id'] not in product_ids]

with open("data/orders.csv", "r", encoding="utf-8") as f:
    orders = list(csv.DictReader(f))
    invalid_customers = [o for o in orders if o['customer_id'] not in customer_ids]

with open("data/payments.csv", "r", encoding="utf-8") as f:
    payments = list(csv.DictReader(f))
    invalid_payment_orders = [p for p in payments if p['order_id'] not in order_ids]

print(f"  Invalid order references in order_items: {len(invalid_orders)}")
print(f"  Invalid product references in order_items: {len(invalid_products)}")
print(f"  Invalid customer references in orders: {len(invalid_customers)}")
print(f"  Invalid order references in payments: {len(invalid_payment_orders)}")

if len(invalid_orders) == 0 and len(invalid_products) == 0 and len(invalid_customers) == 0 and len(invalid_payment_orders) == 0:
    print("  ✓ All referential integrity checks passed!")

```

All requirements are met. Cleaning up temporary scripts:


Verifying the final state of the data directory:


Created 5 CSV files with synthetic ecommerce data. Summary:

## Generated Files (in `data/` directory):

1. **products.csv** - 120 products
   - Categories: Electronics, Clothing, Home & Kitchen, Books, etc.
   - Edge cases: 62 low stock items (≤5), 34 out of stock items
   - Prices in INR (₹100 to ₹50,000)

2. **customers.csv** - 200 customers
   - Indian names (Rajesh Kumar, Priya Sharma, etc.)
   - Indian cities (Mumbai, Delhi, Bangalore, etc.)
   - Registration dates in yyyy-mm-dd format

3. **orders.csv** - 500 orders
   - Edge cases: 33 cancelled orders, 20 returned orders
   - Statuses: Pending, Processing, Shipped, Delivered, Cancelled, Returned
   - Dates in yyyy-mm-dd format

4. **order_items.csv** - 1,000 order items
   - Links orders to products
   - Multiple items per order (1-5 items)
   - Quantity and pricing included

5. **payments.csv** - 507 payment records
   - Edge cases: 41 failed payments, 12 refunded payments
   - Payment methods: Credit Card, Debit Card, UPI, Net Banking, Cash on Delivery, Wallet
   - Statuses: Completed, Pending, Failed, Refunded

## Requirements met:
- CSV format with headers
- Referential integrity maintained (all foreign keys valid)
- Edge cases included (low stock, cancelled orders, failed payments)
- Dates in yyyy-mm-dd format (SQLite compatible)
- Prices in INR
- Indian names and cities
- All files saved in the `data/` directory

The `generate_data.py` script remains if you need to regenerate the data with different parameters.

---

**User**

Now since the data is generated, create a python script to ingest all the 5 csv files from @data into a SQLite Databse
1.create a Databse file in the database directory 
2. create appropriate schema  with the tables for each csv file and make sure the realtionship between them work like indended 
3. insert all the datas into their respective tables 
4.handle any missing or null values appriotely 
5. also show progress for how many datas has been inserted in the database

---

**Cursor**

Reviewing the CSV files to understand their structure, then creating a Python script to ingest them into SQLite with proper relationships.


Creating a Python script to ingest the CSV files into SQLite with proper relationships:


```python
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

```

Running the ingestion script:


Verifying the database file was created and checking for issues:


Running a quick test to verify the database works correctly:


Creating a simple test script to verify the database:


```python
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

```

Removing the temporary test file:


## Created files

1. **`ingest_data.py`** — Main ingestion script with:
   - Database schema creation with foreign key relationships
   - Data insertion from all 5 CSV files
   - Null/missing value handling
   - Progress tracking during insertion
   - Data verification and referential integrity checks

2. **`database/ecommerce.db`** — SQLite database file containing all ingested data

## Database schema

The script creates 5 tables with relationships:

1. **products** (Primary Key: `product_id`)
   - Fields: product_id, product_name, category, price, stock_quantity, description

2. **customers** (Primary Key: `customer_id`)
   - Fields: customer_id, first_name, last_name, email, phone, city, state, pincode, registration_date

3. **orders** (Primary Key: `order_id`, Foreign Key: `customer_id` → customers)
   - Fields: order_id, customer_id, order_date, status, shipping_city, shipping_state, shipping_pincode

4. **order_items** (Primary Key: `item_id`, Foreign Keys: `order_id` → orders, `product_id` → products)
   - Fields: item_id, order_id, product_id, quantity, unit_price, total_price

5. **payments** (Primary Key: `payment_id`, Foreign Key: `order_id` → orders)
   - Fields: payment_id, order_id, payment_date, payment_method, amount, status

## Features

- Foreign key constraints enabled
- Data validation (CHECK constraints)
- Indexes on frequently queried columns
- Null/missing value handling with defaults
- Progress tracking during insertion
- Referential integrity verification
- Error handling for data insertion issues

## Results

- 120 products inserted
- 200 customers inserted
- 500 orders inserted
- 1,000 order items inserted
- 507 payments inserted
- Total: 2,327 records
- All referential integrity checks passed

The database is ready to use. You can query it using SQLite tools or Python's `sqlite3` module.

---

**User**

Generate 5 SQL Queries which might be used in Real Life to Analyze the Data in the Database and store it in sql file, 
Give queries with joining multiple tables , Make sure each query gives approriate and meaningful output for a person to analyze the database, Mention the why that query is used in comment line and also create a python script to run those sql commands and show the output 

---

**Cursor**

Creating 5 SQL queries for real-life analysis, storing them in a SQL file, and writing a Python script to run them and display the results.


```sql
-- ===================================================
-- E-COMMERCE DATA ANALYSIS QUERIES
-- ===================================================
-- These queries are designed for real-world business analysis
-- Each query joins multiple tables to provide meaningful insights
-- ===================================================

-- Query 1: Sales Performance by Product Category
-- Purpose: Analyze which product categories generate the most revenue
-- Business Use: Helps identify top-performing categories for inventory planning and marketing focus
-- Tables Joined: products, order_items, orders
SELECT 
    p.category,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    SUM(oi.quantity) AS total_units_sold,
    SUM(oi.total_price) AS total_revenue,
    AVG(oi.unit_price) AS avg_product_price,
    ROUND(SUM(oi.total_price) * 100.0 / (SELECT SUM(total_price) FROM order_items), 2) AS revenue_percentage
FROM 
    products p
    INNER JOIN order_items oi ON p.product_id = oi.product_id
    INNER JOIN orders o ON oi.order_id = o.order_id
WHERE 
    o.status NOT IN ('Cancelled', 'Returned')
GROUP BY 
    p.category
ORDER BY 
    total_revenue DESC;

-- Query 2: Top Customers by Total Spending (Customer Lifetime Value)
-- Purpose: Identify high-value customers for loyalty programs and personalized marketing
-- Business Use: Customer segmentation, VIP customer identification, retention strategies
-- Tables Joined: customers, orders, order_items
SELECT 
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.city,
    c.state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.total_price) AS total_spent,
    AVG(oi.total_price) AS avg_order_value,
    MIN(o.order_date) AS first_order_date,
    MAX(o.order_date) AS last_order_date
FROM 
    customers c
    INNER JOIN orders o ON c.customer_id = o.customer_id
    INNER JOIN order_items oi ON o.order_id = oi.order_id
WHERE 
    o.status NOT IN ('Cancelled', 'Returned')
GROUP BY 
    c.customer_id, c.first_name, c.last_name, c.city, c.state
ORDER BY 
    total_spent DESC
LIMIT 20;

-- Query 3: Order Status Analysis with Payment Status
-- Purpose: Analyze order fulfillment and payment success rates
-- Business Use: Identify bottlenecks in order processing, payment issues, and operational efficiency
-- Tables Joined: orders, payments
SELECT 
    o.status AS order_status,
    p.status AS payment_status,
    COUNT(DISTINCT o.order_id) AS order_count,
    SUM(p.amount) AS total_amount,
    ROUND(AVG(p.amount), 2) AS avg_order_amount,
    ROUND(COUNT(DISTINCT o.order_id) * 100.0 / (SELECT COUNT(*) FROM orders), 2) AS percentage_of_orders
FROM 
    orders o
    LEFT JOIN payments p ON o.order_id = p.order_id
GROUP BY 
    o.status, p.status
ORDER BY 
    order_status, payment_status;

-- Query 4: Monthly Sales Trends and Growth
-- Purpose: Track sales performance over time to identify trends and seasonal patterns
-- Business Use: Business planning, inventory forecasting, marketing campaign timing
-- Tables Joined: orders, order_items
SELECT 
    strftime('%Y-%m', o.order_date) AS month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT o.customer_id) AS unique_customers,
    SUM(oi.quantity) AS total_items_sold,
    SUM(oi.total_price) AS total_revenue,
    ROUND(AVG(oi.total_price), 2) AS avg_order_value,
    COUNT(DISTINCT oi.product_id) AS unique_products_sold
FROM 
    orders o
    INNER JOIN order_items oi ON o.order_id = oi.order_id
WHERE 
    o.status NOT IN ('Cancelled', 'Returned')
GROUP BY 
    strftime('%Y-%m', o.order_date)
ORDER BY 
    month;

-- Query 5: Low Stock Products with High Demand (Inventory Alert)
-- Purpose: Identify products that are running low on stock but have high sales demand
-- Business Use: Inventory management, reorder alerts, preventing stockouts
-- Tables Joined: products, order_items, orders
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    p.stock_quantity AS current_stock,
    SUM(oi.quantity) AS total_units_sold,
    COUNT(DISTINCT oi.order_id) AS times_ordered,
    p.price AS unit_price,
    SUM(oi.total_price) AS total_revenue_generated,
    CASE 
        WHEN p.stock_quantity = 0 THEN 'OUT OF STOCK'
        WHEN p.stock_quantity <= 5 THEN 'CRITICAL'
        WHEN p.stock_quantity <= 10 THEN 'LOW'
        ELSE 'OK'
    END AS stock_status
FROM 
    products p
    INNER JOIN order_items oi ON p.product_id = oi.product_id
    INNER JOIN orders o ON oi.order_id = o.order_id
WHERE 
    o.status NOT IN ('Cancelled', 'Returned')
    AND p.stock_quantity <= 10
GROUP BY 
    p.product_id, p.product_name, p.category, p.stock_quantity, p.price
HAVING 
    SUM(oi.quantity) >= 5  -- Only show products with significant demand
ORDER BY 
    p.stock_quantity ASC, total_units_sold DESC;

```

```python
import sqlite3
import pandas as pd
from pathlib import Path

# Configuration
DATABASE_FILE = "database/ecommerce.db"
SQL_FILE = "analysis_queries.sql"

def read_sql_queries(sql_file):
    """Read SQL queries from file, splitting by semicolons and comments"""
    with open(sql_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split by query delimiter (semicolon followed by newline or end of file)
    queries = []
    current_query = []
    current_comment = []
    
    lines = content.split('\n')
    
    for line in lines:
        stripped = line.strip()
        
        # Collect comments
        if stripped.startswith('--'):
            current_comment.append(stripped)
            continue
        
        # Skip empty lines
        if not stripped:
            continue
        
        current_query.append(line)
        
        # Check if line ends with semicolon (end of query)
        if stripped.endswith(';'):
            query_text = '\n'.join(current_query)
            comment_text = '\n'.join(current_comment) if current_comment else ''
            
            if query_text.strip():
                queries.append({
                    'comment': comment_text,
                    'query': query_text
                })
            
            current_query = []
            current_comment = []
    
    return queries

def format_output(df, query_num, comment):
    """Format and display query results"""
    print("\n" + "="*80)
    print(f"QUERY {query_num}")
    print("="*80)
    
    if comment:
        print("\nPurpose:")
        for line in comment.split('\n'):
            if line.strip().startswith('--'):
                # Remove comment markers and display
                clean_line = line.replace('--', '').strip()
                if clean_line:
                    print(f"  {clean_line}")
    
    print(f"\nResults ({len(df)} rows):")
    print("-"*80)
    
    # Display dataframe with proper formatting
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    pd.set_option('display.max_colwidth', 50)
    pd.set_option('display.float_format', lambda x: f'{x:,.2f}' if pd.notna(x) else '')
    
    print(df.to_string(index=False))
    
    # Show summary statistics for numeric columns
    numeric_cols = df.select_dtypes(include=['number']).columns
    if len(numeric_cols) > 0 and len(df) > 0:
        print("\nSummary Statistics:")
        print("-"*80)
        for col in numeric_cols:
            if df[col].dtype in ['int64', 'float64']:
                print(f"  {col}:")
                print(f"    Sum: {df[col].sum():,.2f}" if df[col].sum() != 0 else f"    Sum: {df[col].sum()}")
                print(f"    Avg: {df[col].mean():,.2f}" if df[col].mean() != 0 else f"    Avg: {df[col].mean()}")
                print(f"    Min: {df[col].min():,.2f}" if df[col].min() != 0 else f"    Min: {df[col].min()}")
                print(f"    Max: {df[col].max():,.2f}" if df[col].max() != 0 else f"    Max: {df[col].max()}")

def run_analysis():
    """Run all SQL queries and display results"""
    # Check if files exist
    if not Path(DATABASE_FILE).exists():
        print(f"❌ Error: Database file not found at {DATABASE_FILE}")
        return
    
    if not Path(SQL_FILE).exists():
        print(f"❌ Error: SQL file not found at {SQL_FILE}")
        return
    
    # Connect to database
    try:
        conn = sqlite3.connect(DATABASE_FILE)
        print("="*80)
        print("E-COMMERCE DATA ANALYSIS")
        print("="*80)
        print(f"\nDatabase: {DATABASE_FILE}")
        print(f"SQL File: {SQL_FILE}\n")
        
        # Read queries from SQL file
        queries = read_sql_queries(SQL_FILE)
        
        if not queries:
            print("❌ No queries found in SQL file")
            return
        
        print(f"Found {len(queries)} queries to execute\n")
        
        # Execute each query
        for idx, query_data in enumerate(queries, 1):
            try:
                query = query_data['query']
                comment = query_data['comment']
                
                # Execute query and fetch results
                df = pd.read_sql_query(query, conn)
                
                # Display results
                format_output(df, idx, comment)
                
            except Exception as e:
                print(f"\n❌ Error executing Query {idx}:")
                print(f"   {str(e)}")
                print(f"\n   Query was:")
                print(f"   {query[:200]}..." if len(query) > 200 else f"   {query}")
                continue
        
        print("\n" + "="*80)
        print("✓ ANALYSIS COMPLETE")
        print("="*80)
        
    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    # Check if pandas is available
    try:
        import pandas as pd
    except ImportError:
        print("❌ Error: pandas is required. Install it using: pip install pandas")
        exit(1)
    
    run_analysis()

```

Testing the analysis script to ensure it works correctly:


Checking for linting issues and verifying the files:


## Created files

1. **`analysis_queries.sql`** — Contains 5 SQL queries with comments explaining their purpose
2. **`run_analysis.py`** — Python script to execute the queries and display formatted results

## The 5 analysis queries

### Query 1: Sales Performance by Product Category
- Purpose: Identify top-performing categories by revenue
- Tables: `products`, `order_items`, `orders`
- Output: Revenue, units sold, and percentage by category

### Query 2: Top Customers by Total Spending (Customer Lifetime Value)
- Purpose: Identify high-value customers for loyalty programs
- Tables: `customers`, `orders`, `order_items`
- Output: Top 20 customers with total spending, order count, and average order value

### Query 3: Order Status Analysis with Payment Status
- Purpose: Analyze order fulfillment and payment success rates
- Tables: `orders`, `payments`
- Output: Order and payment status breakdown to identify bottlenecks

### Query 4: Monthly Sales Trends and Growth
- Purpose: Track sales performance over time for trend analysis
- Tables: `orders`, `order_items`
- Output: Monthly metrics including revenue, orders, customers, and products sold

### Query 5: Low Stock Products with High Demand (Inventory Alert)
- Purpose: Identify products needing restocking
- Tables: `products`, `order_items`, `orders`
- Output: Products with low/zero stock that have high sales demand

## Features

- Multiple table joins for comprehensive analysis
- Business-focused insights
- Comments explaining purpose and business use
- Formatted output with summary statistics
- Progress tracking during execution
- Error handling for robust execution

## Usage

Run the analysis script:
```bash
python run_analysis.py
```

The script will:
- Read queries from `analysis_queries.sql`
- Execute each query against the database
- Display formatted results with statistics
- Show the purpose of each query

All queries are production-ready and provide actionable insights for e-commerce business analysis.

```shellscript
python run_analysis.py
```

---

**User**

mention in my readme file that the prompting chat with cursor is uploaded in chat_cursor.md and can be view if required to see the actions done

---

**Cursor**

Reading README.md, then adding a note about the chat log.


Updating README.md to mention the chat log in `chat_cursor.md`.


```markdown
# A-SDLC Exercise - Ecommerce Data Pipeline

## Context

This project was completed as part of a **guest lecture on Agentic SDLC (A-SDLC)** conducted by the **Diligent team**. The exercise demonstrates the use of Cursor IDE for developing a complete data pipeline using AI-assisted development.

## Exercise Overview

**Duration:** 30 minutes

**Tool:** Develop with Cursor (A-SDLC)

### Task Requirements

1. ✅ Use a GitHub account to push this code
2. ✅ Write a prompt to generate synthetic ecommerce data (around 5 files)
3. ✅ Write a prompt to ingest the data into a database (SQLite)
4. ✅ Write a prompt to generate a SQL query that joins multiple tables and generates an output

## Prompts Used

### 1. Prompt for Generating Synthetic Ecommerce Data

```
Create 5 CSV files with synthetic ecommerce data for an online store, u can use the below example for generating
Example 5 csv file :
1. products.csv - 100+ products 
2. customers.csv - 200+ customers 
3. orders.csv - 500+ orders 
4. order_items.csv - 1000+ order items 
5. payments.csv - payment records

Requirements:
1.CSV format with headers
2. Maintain referential integrity between files
3. Realistic data with proper relationships
4. Include edge cases (like low stock, cancelled orders, failed payments etc)
5. Dates should be in yyyy-mm-dd formate since sqlite can parse it easily
6. Price Amount to be in INR 
7. Use Indian Names for customers and indian cities for locations
6. Save all 5 files in the data directory
```

### 2. Prompt for Ingesting Data into SQLite Database

```
Now since the data is generated, create a python script to ingest all the 5 csv files from @data into a SQLite Databse
1.create a Databse file in the database directory 
2. create appropriate schema  with the tables for each csv file and make sure the realtionship between them work like indended 
3. insert all the datas into their respective tables 
4.handle any missing or null values appriotely 
5. also show progress for how many datas has been inserted in the database
```

### 3. Prompt for Generating SQL Query with Joins

```
Generate 5 SQL Queries which might be used in Real Life to Analyze the Data in the Database and store it in sql file
Give queries with joining multiple tables
Make sure each query gives approriate and meaningful output for a person to analyze the database
Mention why that query is used in comment line and also create a python script to run those sql commands and show the output 
```

## Conversation History

The complete prompting chat with Cursor IDE, including all prompts, responses, and actions performed, is documented in the [`chat_cursor.md`](chat_cursor.md) file and can be viewed if required to see the actions done.



```

Updated README.md to mention that the prompting chat with Cursor is documented in `chat_cursor.md` and can be viewed to see the actions performed. The update is in the "Conversation History" section at the end of the file.

