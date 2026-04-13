import pandas as pd
from faker import Faker
import random
import os
from datetime import datetime, timedelta

fake = Faker('pt_BR')
Faker.seed(42)
random.seed(42)

OUTPUT_DIR = 'ecommerce_etl/data/raw'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_customers(n=3000):
    customers = []
    for i in range(1, n + 1):
        customers.append({
            'customer_id': i,
            'customer_name': fake.name(),
            'city': fake.city(),
            'state': fake.state_abbr(),
            'signup_date': fake.date_between(start_date='-2y', end_date='today')
        })
    df = pd.DataFrame(customers)
    df.to_csv(f"{OUTPUT_DIR}/customers.csv", index=False)
    return df

def generate_products(n=300):
    categories = ['Eletrônicos', 'Vestuário', 'Casa e Decoração', 'Beleza', 'Esportes', 'Livros']
    products = []
    for i in range(1, n + 1):
        products.append({
            'product_id': i,
            'product_name': f"Produto {fake.word().capitalize()} {i}",
            'category': random.choice(categories),
            'price': round(random.uniform(10.0, 5000.0), 2)
        })
    df = pd.DataFrame(products)
    df.to_csv(f"{OUTPUT_DIR}/products.csv", index=False)
    return df

def generate_orders(customers_df, n=10000):
    statuses = ['delivered', 'shipped', 'processing', 'cancelled']
    orders = []
    customer_ids = customers_df['customer_id'].tolist()
    for i in range(1, n + 1):
        orders.append({
            'order_id': i,
            'customer_id': random.choice(customer_ids),
            'order_date': fake.date_time_between(start_date='-1y', end_date='now'),
            'status': random.choices(statuses, weights=[0.8, 0.1, 0.05, 0.05])[0]
        })
    df = pd.DataFrame(orders)
    df.to_csv(f"{OUTPUT_DIR}/orders.csv", index=False)
    return df

def generate_order_items(orders_df, products_df, n=20000):
    order_items = []
    order_ids = orders_df['order_id'].tolist()
    product_data = products_df[['product_id', 'price']].to_dict('records')
    for order_id in order_ids:
        prod = random.choice(product_data)
        order_items.append({
            'order_item_id': len(order_items) + 1,
            'order_id': order_id,
            'product_id': prod['product_id'],
            'quantity': random.randint(1, 5),
            'unit_price': prod['price']
        })
    remaining = n - len(order_items)
    if remaining > 0:
        for i in range(remaining):
            order_id = random.choice(order_ids)
            prod = random.choice(product_data)
            order_items.append({
                'order_item_id': len(order_items) + 1,
                'order_id': order_id,
                'product_id': prod['product_id'],
                'quantity': random.randint(1, 3),
                'unit_price': prod['price']
            })
    df = pd.DataFrame(order_items)
    df.to_csv(f"{OUTPUT_DIR}/order_items.csv", index=False)
    return df

if __name__ == "__main__":
    cust_df = generate_customers(3000)
    prod_df = generate_products(300)
    ord_df = generate_orders(cust_df, 10000)
    generate_order_items(ord_df, prod_df, 20000)
