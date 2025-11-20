class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - {self.price} руб."


class Cart:
    def __init__(self):
        self.items = []  # список товаров в корзине

    def add_product(self, product, quantity=1):
        for _ in range(quantity):
            self.items.append(product)

    def remove_product(self, product):
        if product in self.items:
            self.items.remove(product)

    def get_total_price(self):
        return sum(product.price for product in self.items)

    def display_cart(self):
        if not self.items:
            print("Корзина пуста")
            return

        print("Содержимое корзины:")
        unique_items = {}
        for item in self.items:
            if item.name in unique_items:
                unique_items[item.name]['quantity'] += 1
            else:
                unique_items[item.name] = {'product': item, 'quantity': 1}

        for item_name, data in unique_items.items():
            product = data['product']
            quantity = data['quantity']
            total_price = product.price * quantity
            print(f"{item_name} - {product.price} руб. × {quantity} = {total_price} руб.")

        print(f"Общая сумма: {self.get_total_price()} руб.")


product1 = Product("Ноутбук", 50000)
product2 = Product("Мышь", 1500)
product3 = Product("Клавиатура", 3000)

cart = Cart()

cart.add_product(product1)
cart.add_product(product2)
cart.add_product(product2)
cart.add_product(product3)

cart.display_cart()

print("\nУдаляем мышь из корзины:")
cart.remove_product(product2)
cart.display_cart()

print("\nДобавляем ноутбук в количестве 2 шт:")
cart.add_product(product1, 2)
cart.display_cart()