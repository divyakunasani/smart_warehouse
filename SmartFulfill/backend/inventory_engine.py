def inventory_overview(inventory):
    total_sku = len(inventory)
    low_stock_count = 0
    total_units = 0

    for item in inventory:
        total_units += item["quantity"]
        if item["quantity"] <= item["reorder_point"]:
            low_stock_count += 1

    return {
        "total_sku": total_sku,
        "total_units": total_units,
        "low_stock_count": low_stock_count,
        "health": "Stable" if low_stock_count <= 2 else "Watchlist",
    }


def stock_status(item):
    if item["quantity"] <= item["reorder_point"]:
        return "Reorder"
    if item["quantity"] < item["reorder_point"] * 1.5:
        return "At Risk"
    return "Healthy"
