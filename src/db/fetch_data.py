import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

DB_USER = "root"
DB_PASSWORD = "dA@sher42"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "grocery_inventory_db"

def fetch_sales():
    url = URL.create(
        drivername="mysql+pymysql",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
    )

    engine = create_engine(url)

    query = """
    SELECT
        sale_date,
        product_id,
        units_sold
    FROM sales
    ORDER BY sale_date;
    """

    df = pd.read_sql(query, engine)
    return df


# Run this file directly ONLY to test
if __name__ == "__main__":
    df = fetch_sales()
    print(df.head())
    print("Total rows:", len(df))
