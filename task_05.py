products = {
    "A101": {
        "name": "Монитор",
        "price": 15000,
        "quantity": 8
    },
    "A102": {
        "name": "Клавиатура",
        "price": 3500,
        "quantity": 15
    }
}

def create_product(sku, name, price, quantity):
    if sku not in products:
        products[sku] = {
            "name": name,
            "price": price,
            "quantity": quantity
        }
        print(f"Товар {sku} успешно добавлен")
    else:
        print(f"Артикул {sku} занят")

create_product("A103", "Мышь", 2000, 10)
print()
def get_product(sku):
    if sku in products:
        print(f"Название: {products[sku]['name']}")
        print(f"Цена: {products[sku]['price']}")
        print(f"Количество: {products[sku]['quantity']}")
    else:
        print(f"Товар {sku} отсутствует")
get_product("A103")
print()

def update_product(sku, price):
    if sku in products:
        products[sku]["price"] = price
        print(f"Стоимость товара {sku} изменена")
    else:
        print(f"Товар {sku} отсутствует")
update_product("A101", 14500)
def delete_product(sku):
    if sku in products:
        del products[sku]
        print(f"Товар {sku} удалён")
    else:
        print(f"Товар {sku} отсутствует")
delete_product("A102")
print()
print(f"Текущий каталог:")
for sku, product in products.items():
    print(f"{sku} - {product['name']}, {product['price']} руб., {product['quantity']} шт.")