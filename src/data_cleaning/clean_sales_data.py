import pandas as pd

RAW_DATA_PATH = "data/raw/Grocery_Inventory_and_Sales_Dataset.csv"
CLEAN_DATA_PATH = "data/processed/cleaned_sales_data.csv"

def clean_sales_data():
    print("Reading raw grocery sales data...")
    df = pd.read_csv(RAW_DATA_PATH)

    print("Original columns:", list(df.columns))

    # --- Rename columns from your dataset to standard names ---
    df = df.rename(columns={
        "Product_ID": "product_id",
        "Sales_Volume": "units_sold",
        "Last_Order_Date": "sale_date"
    })

    # --- Select only required columns ---
    df = df[["sale_date", "product_id", "units_sold"]]

    # --- Clean data ---
    df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")
    df = df.dropna()
    df = df[df["units_sold"] > 0]

    # --- Aggregate daily sales per product ---
    df = (
        df.groupby(["sale_date", "product_id"], as_index=False)
        .agg({"units_sold": "sum"})
    )

    # --- Save cleaned file ---
    df.to_csv(CLEAN_DATA_PATH, index=False)

    print("✅ Cleaned sales data created successfully!")
    print("Final columns:", list(df.columns))
    print("Total rows:", len(df))


if __name__ == "__main__":
    clean_sales_data()
