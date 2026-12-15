# Класс с бизнес-логикой для тестированияь.
class Calculator:
    # Сложение двух чисел.
    def add(self, a, b):
        return a + b

    # Вычитание двух чисел.
    def subtract(self, a, b):
        return a - b

    # Умножение двух чисел.
    def multiply(self, a, b):
        return a * b

    # Деление двух чисел с проверкой деления на ноль.
    def divide(self, a, b):
        if b == 0:
            # Если делитель равен нулю, выбрасываем исключение.
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b

    # Проверка, является ли число простым.
    def is_prime_number(self, n):
        if n < 2:
            return False
        # Проверяем делители от 2 до корня из n.
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True