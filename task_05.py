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

#Объявление функций
#Создание
def create_product(products, sku, name, price, quantity):
    if sku not in products:
        products[sku] = {
            "name": name,
            "price": price,
            "quantity": quantity
        }
        print(f"Товар {sku} успешно добавлен")
    else:
        print(f"Артикул {sku} занят")

#Получение
def get_product(products, sku):
    if sku in products:
        return products[sku]
    else:
        return None

#Обновление
def update_product(products, sku, price):
    if sku in products:
        products[sku]["price"] = price
        print(f"Стоимость товара {sku} изменена")
    else:
        print(f"Товар {sku} отсутствует")

#Удаление
def delete_product(products, sku):
    if sku in products:
        del products[sku]
        print(f"Товар {sku} удалён")
    else:
        print(f"Товар {sku} отсутствует")

#Вызов функций
#Создание
print("----------Create---------")
create_product(products, "A103", "Мышь", 2000, 10)
#Тест функции create_product
print("=======TestCreate========")
create_product(products, "A102", "Мышь", 2000, 10)

#Получение
print("-----------Get-----------")
sku = "A103"
product = get_product(products, sku)
if product is not None:
    print(f"Название: {product['name']} \nЦена: {product['price']} \nКоличество: {product['quantity']}")
else:
    print(f"Товар {sku} отсутствует")
#Тест функции get_product
print("=========TestGet=========")
sku = "A104"
product = get_product(products, sku)
if product is not None:
    print(f"Название: {product['name']} \nЦена: {product['price']} \nКоличество: {product['quantity']}")
else:
    print(f"Товар {sku} отсутствует")

#Обновление
print("-----------Upd-----------")
update_product(products, "A101", 14500)


#Тест функции update_product
print("=========TestUpd=========")
update_product(products, "A104", 14500)

#Удаление
print("-----------Del-----------")
delete_product(products, "A102")

#Тест функции delete_product
print("=========TestDel=========")
delete_product(products, "A104")

print("\nТекущий каталог:")
for sku, product in products.items():
    print(f"{sku} - {product['name']}, {product['price']} руб., {product['quantity']} шт.")