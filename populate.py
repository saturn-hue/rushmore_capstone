from faker import Faker
import random
from datetime import datetime
import psycopg2

fake = Faker()

# Testing Faker()
# for i in range(11):
#     print(fake.name())

# Values
rushmore_orders = 5000
rushmore_menu_Items = 40
rushmore_ingredients = 40
rushmore_stores = 3
rushmore_customers = 1000
rushmore_avg_items_per_order = 3


# Connection to Database(PgAdmin)
conn = psycopg2.connect(
    dbname="rush_more_pizzer",
    user="postgres",
    password="Emuejevoke",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

#   Creating Customers
customer_ids = []
for i in range(1, 1001):
    cur.execute("""
        INSERT INTO Customers(first_name, last_name, email, phone_number)  
        VALUES (%s, %s, %s, %s)
        RETURNING  Customer_id;      
    """, (
        fake.first_name(),
        fake.last_name(),
        fake.email(),
        fake.phone_number()
    ))
    customer_ids.append(cur.fetchone()[0])
print(f"Inserted {len(customer_ids)} customers")

    

# Ingredients
ingredients_ids = [] 
for i in range(1, 41):
    cur.execute("""
            INSERT INTO ingredients(name, stock_quantity, unit)
            VALUES (%s, %s, %s)
            RETURNING ingredients_id;    
                """, (
                    fake.word().title(),
                    round(random.uniform(10, 200), 2),
                    random.choice(["kg", "liters", "unit"])
                ))
    ingredients_ids.append(cur.fetchone()[0])
print(f"Inserted {len(ingredients_ids)} ingredients")

# Menu_Items
menu_item_ids = []
categories = ["Pizza", "Drink", "Side"]
sizes = ["Small", "Medium", "Large", "500ml", "1L", "N/A"]

for i in range(1, 41):
    cur.execute("""
            INSERT INTO Menu_Items(name, category, size)
            VALUES (%s, %s, %s)
            RETURNING item_id;                
                """, (
            fake.catch_phrase(),
            random.choice(categories),
            random.choice(sizes)      
           ))
    menu_item_ids.append(cur.fetchone()[0])
print(f"Inserted {len(menu_item_ids)} menu items")  

# Stores
store_ids = []
for _ in range(1, 3):
    cur.execute("""
        INSERT INTO Stores (address, city, phone_number, opened_at)
        VALUES (%s, %s, %s, %s)
        RETURNING store_id;
    """, (
        fake.street_address(),
        fake.city(),
        fake.phone_number(),
        fake.date_time_this_decade()
    ))
    store_ids.append(cur.fetchone()[0])

print(f"Inserted {len(store_ids)} stores")

# MENU ITEM INGREDIENTS (recipes)

for item_id in menu_item_ids:
    num_ingredients = random.randint(1, 6)
    chosen_ingredients = random.sample(ingredient_id, num_ingredients)

    for i in chosen_ingredients:
        cur.execute("""
            INSERT INTO Menu_Item_Ingredients (item_id, ingredient_id, quantity)
            VALUES (%s, %s, %s);
        """, (
            item_id,
            i,
            round(random(10, 2)
        ))

print("Inserted menu item ingredient mappings")


# MENU ITEM INGREDIENTS (recipes)

for item_id in menu_item_ids:
    num_ingredients = random.randint(2, 6)
    chosen_ingredients = random.sample(ingredient_ids, num_ingredients)

    for ing in chosen_ingredients:
        cur.execute("""
            INSERT INTO Menu_Item_Ingredients (item_id, ingredient_id, quantity)
            VALUES (%s, %s, %s);
        """, (
            item_id,
            ing,
            round(random.uniform(0.1, 1.0), 2)
        ))

print("Inserted menu item ingredient mappings")



 
# INSERT ORDER ITEMS

order_item_count = 0

for order_id in order_ids:
    num_items = random.randint(1,  + 2)
    chosen_items = random.sample(menu_item_ids, num_items)

    for item_id in chosen_items:
        cur.execute("""
            INSERT INTO Order_Items (order_id, item_id, quantity, price_each)
            VALUES (%s, %s, %s, %s);
        """, (
            order_id,
            item_id,
            random.randint(1, 3),
            round(random.uniform(5, 25), 2)
        ))
        order_item_count += 1

print(f"Inserted {order_item_count} order items")

# INSERT ORDERS

order_ids = []
for _ in range(1, 5001):
    cur.execute("""
        INSERT INTO Orders (customer_id, store_id, order_timestamp, total_amount)
        VALUES (%s, %s, %s, %s)
        RETURNING order_id;
    """, (
        random.choice(customer_ids),
        random.choice(store_ids),
        fake.date_time_this_year(),
        round(random.uniform(5, 60), 2)
    ))
    order_ids.append(cur.fetchone()[0])

print(f"Inserted {len(order_ids)} orders")


conn.commit()
cur.close()
conn.close()
