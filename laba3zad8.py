class Counter:
    def __init__(self, value=0):
        self.value = value

    def increment(self):
        self.value += 1

    def decrement(self):
        self.value -= 1

counter = Counter()
print(f"Начальное значение: {counter.value}")

counter.increment()
print(f"После увеличения: {counter.value}")

counter.increment()
print(f"После второго увеличения: {counter.value}")

counter.decrement()
print(f"После уменьшения: {counter.value}")
