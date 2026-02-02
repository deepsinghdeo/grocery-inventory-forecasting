import joblib

def load_model():
    return joblib.load("models_saved/xgboost_inventory_model.pkl")
