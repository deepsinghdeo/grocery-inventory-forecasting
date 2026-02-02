import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

DB_USER = "root"
DB_PASSWORD = "dA@sher42"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "grocery_inventory_db"

CSV_PATH = "data/processed/cleaned_sales_data.csv"

def load_sales():
    print("Reading cleaned CSV...")
    df = pd.read_csv(CSV_PATH)

    # keep only required columns
    df = df[["sale_date", "product_id", "units_sold"]]

    print("Creating database connection...")
    url = URL.create(
        drivername="mysql+pymysql",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
    )

    engine = create_engine(url)

    print("Loading data into MySQL (sales table)...")
    df.to_sql(
        name="sales",
        con=engine,
        if_exists="append",
        index=False
    )

    print("✅ Sales loaded successfully")

if __name__ == "__main__":
    load_sales()
