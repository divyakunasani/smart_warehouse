def prioritize_orders(orders, inventory):
    inventory_map = {item["sku"]: item for item in inventory}
    prioritized = []

    for order in orders:
        item = inventory_map.get(order["sku"])
        available = item["quantity"] if item else 0
        risk = 0

        if order["priority"] == "Urgent":
            risk += 40
        elif order["priority"] == "High":
            risk += 25
        elif order["priority"] == "Medium":
            risk += 15

        if available < order["quantity"]:
            risk += 30
        if order["status"] == "Hold":
            risk += 20
        if order["status"] == "Ready":
            risk += 10

        score = min(100, max(0, risk + 15))
        order_copy = dict(order)
        order_copy["priority_score"] = score
        order_copy["inventory_status"] = "Available" if available >= order["quantity"] else "Short"
        prioritized.append(order_copy)

    return sorted(prioritized, key=lambda order: order["priority_score"], reverse=True)
