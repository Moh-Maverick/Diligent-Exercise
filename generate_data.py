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

