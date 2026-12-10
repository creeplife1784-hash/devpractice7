product = {
    "sku": "A101",
    "name": "Монитор",
    "price": 15000,
    "quantity": 8
}

new_price = product["price"] * 0.9
product["price"] = int(new_price)
product["quantity"] += 5
product["category"] = "Электроника"
del product["sku"]
for key, value in product.items():
    print(f"{key}: {value}")