"""Учебный калькулятор с бизнес-логикой для модульного тестирования (ЛР 6)."""
from numbers import Real


class Calculator:
    """Арифметические операции над числами int и float."""

    @staticmethod
    def _check_numbers(*values):
        """Разрешены только числа; bool формально является int, но отклоняется."""
        for value in values:
            if isinstance(value, bool) or not isinstance(value, Real):
                raise TypeError(
                    f'Ожидалось число, получено значение типа {type(value).__name__}')

    def add(self, a, b):
        """Сумма a + b."""
        self._check_numbers(a, b)
        return a + b

    def subtract(self, a, b):
        """Разность a - b."""
        self._check_numbers(a, b)
        return a - b

    def multiply(self, a, b):
        """Произведение a * b."""
        self._check_numbers(a, b)
        return a * b

    def divide(self, a, b):
        """Частное a / b; при b == 0 — ZeroDivisionError."""
        self._check_numbers(a, b)
        if b == 0:
            raise ZeroDivisionError('Деление на ноль невозможно')
        return a / b

    def power(self, base, exponent):
        """Возведение base в степень exponent (результат — действительное число)."""
        self._check_numbers(base, exponent)
        if base == 0 and exponent < 0:
            raise ZeroDivisionError('Ноль нельзя возводить в отрицательную степень')
        if base < 0 and not float(exponent).is_integer():
            raise ValueError('Отрицательное число нельзя возводить в дробную степень')
        return base ** exponent

    def is_prime_number(self, n):
        """True, если n — простое число. Определено только для целых n."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError('Проверка на простоту определена только для целых чисел')
        if n < 2:
            return False
        if n < 4:
            return True
        if n % 2 == 0:
            return False
        divisor = 3
        while divisor * divisor <= n:
            if n % divisor == 0:
                return False
            divisor += 2
        return True
