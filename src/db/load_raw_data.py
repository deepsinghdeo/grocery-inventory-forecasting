import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

DB_USER = "root"
DB_PASSWORD = "dA@sher42"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "grocery_inventory_db"

CSV_PATH = "data/raw/Grocery_Inventory_and_Sales_Dataset.csv"

def load_raw_data():
    print("📥 Reading raw CSV file...")
    df = pd.read_csv(CSV_PATH)

    # Fix column typo
    df.rename(columns={"Catagory": "Category"}, inplace=True)
    df.rename(columns={"Sales_Volume": "Units_Sold"}, inplace=True)

    # Clean Unit_Price ($ → float)
    df["Unit_Price"] = (
        df["Unit_Price"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.strip()
        .astype(float)
    )

    # Convert Sale_Date to proper date
    df["Sale_Date"] = pd.to_datetime(df["Last_Order_Date"], errors="coerce")

    # 🚨 KEEP ONLY COLUMNS THAT EXIST IN raw_sales_data
    df = df[
        [
            "Product_ID",
            "Product_Name",
            "Category",
            "Supplier_ID",
            "Supplier_Name",
            "Stock_Quantity",
            "Reorder_Level",
            "Reorder_Quantity",
            "Unit_Price",
            "Sale_Date",
            "Units_Sold",
        ]
    ]

    print("🔌 Connecting to MySQL...")
    url = URL.create(
        drivername="mysql+pymysql",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
    )

    engine = create_engine(url)

    print("⬆ Inserting data into raw_sales_data table...")
    df.to_sql(
        name="raw_sales_data",
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"✅ Raw data loaded successfully | Rows inserted: {len(df)}")

if __name__ == "__main__":
    load_raw_data()
