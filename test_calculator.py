# Импортируем pytest для запуска тестов и параметризации.
import pytest
# Импортируем класс Calculator из файла calculator.py.
from calculator import Calculator

# Создаём один экземпляр калькулятора, чтобы использовать его во всех тестах.
calc = Calculator()

# ========== ТЕСТЫ ДЛЯ add ==========
# Параметризация: тест запустится несколько раз с разными наборами данных.
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),        # положительные
    (-1, 1, 0),       # отрицательное + положительное
    (0, 0, 0),        # нули
    (-5, -3, -8),     # два отрицательных
])
def test_add(a, b, expected):
    # Проверяем, что результат сложения совпадает с ожидаемым.
    assert calc.add(a, b) == expected


# ========== ТЕСТЫ ДЛЯ subtract ==========
@pytest.mark.parametrize("a, b, expected", [
    (10, 4, 6),
    (3, 5, -2),
    (0, 0, 0),
])
def test_subtract(a, b, expected):
    assert calc.subtract(a, b) == expected


# ========== ТЕСТЫ ДЛЯ multiply ==========
@pytest.mark.parametrize("a, b, expected", [
    (6, 7, 42),
    (5, 0, 0),
    (-2, 3, -6),
    (0.5, 4, 2.0),
])
def test_multiply(a, b, expected):
    assert calc.multiply(a, b) == expected


# ========== ТЕСТЫ ДЛЯ divide ==========
@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (7, 2, 3.5),
    (-6, 3, -2),
])
def test_divide(a, b, expected):
    assert calc.divide(a, b) == expected


# Проверка исключения при делении на ноль.
def test_divide_by_zero():
    # pytest.raises проверяет, что код внутри блока выбросит исключение ZeroDivisionError.
    with pytest.raises(ZeroDivisionError):
        calc.divide(5, 0)


# ========== ТЕСТЫ ДЛЯ is_prime_number ==========
@pytest.mark.parametrize("n, expected", [
    (2, True),
    (3, True),
    (17, True),
    (4, False),
    (1, False),
    (0, False),
    (-5, False),
])
def test_is_prime_number(n, expected):
    assert calc.is_prime_number(n) == expected