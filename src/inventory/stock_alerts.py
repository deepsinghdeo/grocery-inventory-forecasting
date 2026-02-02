def classify_stock_risk(
    predicted_demand,
    available_stock,
    threshold=0.2
):
    """
    threshold = tolerance level (20%)
    """

    if available_stock < predicted_demand * (1 - threshold):
        return "UNDERSTOCK ⚠"

    elif available_stock > predicted_demand * (1 + threshold):
        return "OVERSTOCK ⚠"

    return "SAFE ✅"
