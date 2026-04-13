import pandas as pd
import duckdb
import os
import logging
from datetime import datetime

LOG_FILE = 'ecommerce_etl/logs/etl_execution.log'
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

RAW_DIR = 'ecommerce_etl/data/raw'
DB_PATH = 'ecommerce_etl/data/ecommerce_analytics.duckdb'

def extract():
    try:
        customers = pd.read_csv(f"{RAW_DIR}/customers.csv")
        products = pd.read_csv(f"{RAW_DIR}/products.csv")
        orders = pd.read_csv(f"{RAW_DIR}/orders.csv")
        order_items = pd.read_csv(f"{RAW_DIR}/order_items.csv")
        return customers, products, orders, order_items
    except Exception as e:
        logger.error(f"Erro na extração: {e}")
        raise

def transform(customers, products, orders, order_items):
    try:
        customers['signup_date'] = pd.to_datetime(customers['signup_date'])
        orders['order_date'] = pd.to_datetime(orders['order_date'])
        customers['customer_name'] = customers['customer_name'].fillna('Unknown')
        order_items['total_item_price'] = order_items['quantity'] * order_items['unit_price']
        df_items_prod = order_items.merge(products, on='product_id', how='left')
        df_orders_items = df_items_prod.merge(orders, on='order_id', how='left')
        df_consolidated = df_orders_items.merge(customers, on='customer_id', how='left')
        df_consolidated['order_month'] = df_consolidated['order_date'].dt.to_period('M').astype(str)
        return df_consolidated
    except Exception as e:
        logger.error(f"Erro na transformação: {e}")
        raise

def load(customers, products, orders, order_items, df_consolidated):
    try:
        con = duckdb.connect(DB_PATH)
        con.execute("CREATE OR REPLACE TABLE raw_orders AS SELECT * FROM orders")
        con.execute("CREATE OR REPLACE TABLE dim_customers AS SELECT * FROM customers")
        con.execute("CREATE OR REPLACE TABLE dim_products AS SELECT * FROM products")
        con.execute("CREATE OR REPLACE TABLE fact_order_items AS SELECT * FROM order_items")
        con.execute("CREATE OR REPLACE TABLE analytics_consolidated AS SELECT * FROM df_consolidated")
        con.close()
    except Exception as e:
        logger.error(f"Erro na carga: {e}")
        raise

def run_pipeline():
    cust, prod, ords, items = extract()
    df_final = transform(cust, prod, ords, items)
    load(cust, prod, ords, items, df_final)

if __name__ == "__main__":
    run_pipeline()
