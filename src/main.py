import joblib
import pandas as pd
from sqlalchemy import create_engine, text
from datetime import date
from sqlalchemy.engine import URL


# ---------------- DB CONFIG ----------------
DB_USER = "root"
DB_PASSWORD = "dA@sher42"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "grocery_inventory_db"

db_url = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,   # <-- safe even with @
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(db_url)

# ---------------- LOAD MODEL ----------------
model = joblib.load("models_saved/xgboost_inventory_model.pkl")

# ---------------- FETCH DATA ----------------
def fetch_product_sales(product_id):
    query = text("""
        SELECT sale_date, units_sold
        FROM sales
        WHERE product_id = :pid
        ORDER BY sale_date
    """)
    return pd.read_sql(query, engine, params={"pid": product_id})

# ---------------- FEATURE PREP ----------------
def prepare_features(df):
    df["sale_date"] = pd.to_datetime(df["sale_date"])
    df["day_of_week"] = df["sale_date"].dt.dayofweek
    df["month"] = df["sale_date"].dt.month
    df["lag_1"] = df["units_sold"].shift(1)
    df["rolling_7"] = df["units_sold"].rolling(7).mean()
    df = df.dropna()
    return df

# ---------------- PREDICT ----------------
def predict_inventory_risk(product_id):
    df = fetch_product_sales(product_id)

    # fallback for very low data
    if len(df) < 8:
        avg_demand = int(df["units_sold"].mean())
        current_stock = 100
        risk = "UNDERSTOCK" if avg_demand > current_stock else "OVERSTOCK"
        return avg_demand, current_stock, risk

    df = prepare_features(df)
    X = df[["day_of_week", "month", "lag_1", "rolling_7"]]

    predicted_demand = int(model.predict(X.tail(1))[0])
    current_stock = 100
    risk = "UNDERSTOCK" if predicted_demand > current_stock else "OVERSTOCK"

    return predicted_demand, current_stock, risk


# ---------------- SAVE TO DB ----------------
def save_prediction(product_id, predicted_demand, current_stock, risk):
    query = text("""
        INSERT INTO inventory_predictions
        (product_id, prediction_date, predicted_demand, current_stock, risk_status)
        VALUES (:pid, :pdate, :pdemand, :stock, :risk)
    """)
    with engine.begin() as conn:
        conn.execute(query, {
            "pid": product_id,
            "pdate": date.today(),
            "pdemand": predicted_demand,
            "stock": current_stock,
            "risk": risk
        })

# ---------------- RUN ----------------
if __name__ == "__main__":
    product_id = input("Enter Product ID: ")

    result = predict_inventory_risk(product_id)

    if result is None:
        print("❌ Not enough data for this product")
    else:
        predicted_demand, current_stock, risk = result

        print("\n📊 Prediction Result")
        print("Product ID:", product_id)
        print("Predicted Demand:", predicted_demand)
        print("Current Stock:", current_stock)
        print("Risk Status:", risk)

        save_prediction(product_id, predicted_demand, current_stock, risk)
        print("✅ Prediction saved to database")
