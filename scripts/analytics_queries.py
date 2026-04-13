import duckdb
import pandas as pd

DB_PATH = 'ecommerce_etl/data/ecommerce_analytics.duckdb'

def run_queries():
    con = duckdb.connect(DB_PATH)
    queries = {
        "1. Faturamento total por mês": """
            SELECT order_month, SUM(total_item_price) as faturamento
            FROM analytics_consolidated
            GROUP BY order_month
            ORDER BY order_month
        """,
        "2. Faturamento por categoria": """
            SELECT category, SUM(total_item_price) as faturamento
            FROM analytics_consolidated
            GROUP BY category
            ORDER BY faturamento DESC
        """,
        "3. Quantidade de pedidos por estado": """
            SELECT state, COUNT(DISTINCT order_id) as total_pedidos
            FROM analytics_consolidated
            GROUP BY state
            ORDER BY total_pedidos DESC
        """,
        "4. Ticket médio por cliente": """
            SELECT customer_id, customer_name, AVG(total_item_price) as ticket_medio
            FROM analytics_consolidated
            GROUP BY customer_id, customer_name
            ORDER BY ticket_medio DESC
            LIMIT 10
        """,
        "5. Top 10 produtos mais vendidos": """
            SELECT product_name, SUM(quantity) as total_vendido
            FROM analytics_consolidated
            GROUP BY product_name
            ORDER BY total_vendido DESC
            LIMIT 10
        """
    }
    for title, sql in queries.items():
        print(f"--- {title} ---")
        df = con.execute(sql).df()
        print(df.to_string(index=False))
        print("\n")
    con.close()

if __name__ == "__main__":
    run_queries()
