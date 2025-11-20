import unittest

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - {self.price} руб."


class Cart:
    def __init__(self):
        self.items = []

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
            return "Корзина пуста"

        result = "Содержимое корзины:\n"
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
            result += f"{item_name} - {product.price} руб. × {quantity} = {total_price} руб.\n"

        result += f"Общая сумма: {self.get_total_price()} руб."
        return result


class TestProduct(unittest.TestCase):
    def test_product_creation(self):
        product = Product("Телефон", 10000)
        self.assertEqual(product.name, "Телефон")
        self.assertEqual(product.price, 10000)

    def test_product_string_representation(self):
        product = Product("Наушники", 2000)
        self.assertEqual(str(product), "Наушники - 2000 руб.")

class TestCart(unittest.TestCase):
    def setUp(self):
        self.product1 = Product("Книга", 500)
        self.product2 = Product("Ручка", 50)
        self.cart = Cart()

    def test_empty_cart(self):
        self.assertEqual(self.cart.get_total_price(), 0)
        self.assertEqual(self.cart.display_cart(), "Корзина пуста")

    def test_add_product(self):
        self.cart.add_product(self.product1)
        self.assertEqual(len(self.cart.items), 1)
        self.assertEqual(self.cart.items[0].name, "Книга")

    def test_add_multiple_products(self):
        self.cart.add_product(self.product1, 2)
        self.cart.add_product(self.product2)
        self.assertEqual(len(self.cart.items), 3)

    def test_remove_product(self):
        self.cart.add_product(self.product1)
        self.cart.add_product(self.product2)
        self.cart.remove_product(self.product1)
        self.assertEqual(len(self.cart.items), 1)
        self.assertEqual(self.cart.items[0].name, "Ручка")

    def test_total_price(self):
        self.cart.add_product(self.product1, 2)
        self.cart.add_product(self.product2, 3)
        self.assertEqual(self.cart.get_total_price(), 1150)

    def test_display_cart(self):
        self.cart.add_product(self.product1, 2)
        self.cart.add_product(self.product2)

        display_result = self.cart.display_cart()
        self.assertIn("Книга - 500 руб. × 2 = 1000 руб.", display_result)
        self.assertIn("Ручка - 50 руб. × 1 = 50 руб.", display_result)
        self.assertIn("Общая сумма: 1050 руб.", display_result)


class TestCounter(unittest.TestCase):
    def test_counter_initialization(self):
        counter = Counter()
        self.assertEqual(counter.value, 0)

        counter_with_value = Counter(10)
        self.assertEqual(counter_with_value.value, 10)

    def test_counter_increment(self):
        counter = Counter()
        counter.increment()
        self.assertEqual(counter.value, 1)

        counter.increment()
        self.assertEqual(counter.value, 2)

    def test_counter_decrement(self):
        counter = Counter(5)
        counter.decrement()
        self.assertEqual(counter.value, 4)

        counter.decrement()
        self.assertEqual(counter.value, 3)


class Counter:
    def __init__(self, value=0):
        self.value = value

    def increment(self):
        self.value += 1

    def decrement(self):
        self.value -= 1



unittest.main(verbosity=2)