import sqlite3
import random
import time
import pandas as pd
from datetime import datetime
import os

db_path = r"C:\Users\sonu kumar jha\Desktop\real-time sales analysis\sales.db"
csv_path = r"C:\Users\sonu kumar jha\Desktop\real-time sales analysis\sales_live.csv"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("🚀 Running real-time generator...")

while True:
    product = random.choice(["Laptop","Mobile","Chair","Table","Shoes"])
    category = random.choice(["Electronics","Furniture","Fashion"])
    region = random.choice(["North","South","East","West"])

    quantity = random.randint(1,5)
    price = random.randint(1000,50000)
    total = quantity * price
    order_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Insert data
    cursor.execute("""
        INSERT INTO sales (order_time, product, category, region, quantity, price, total)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (order_time, product, category, region, quantity, price, total))

    conn.commit()

    # Export only latest data (faster)
    df = pd.read_sql_query("""
        SELECT * FROM sales 
        ORDER BY order_time DESC 
        LIMIT 1000
    """, conn)

    # Safe write (avoid file lock issue)
    temp_file = csv_path + ".tmp"
    df.to_csv(temp_file, index=False)
    

    print("Inserted:", product, total)

    time.sleep(5)