import numpy as np

def calculate_inventory_metrics(
    forecast,
    current_stock,
    lead_time_days=7,
    service_factor=1.65
):
    avg_daily_demand = np.mean(forecast)
    safety_stock = service_factor * avg_daily_demand * (lead_time_days ** 0.5)
    reorder_point = (avg_daily_demand * lead_time_days) + safety_stock
    reorder_quantity = max(0, reorder_point - current_stock)

    return {
        "avg_daily_demand": round(avg_daily_demand, 2),
        "safety_stock": round(safety_stock, 2),
        "reorder_point": round(reorder_point, 2),
        "reorder_quantity": round(reorder_quantity, 2)
    }
