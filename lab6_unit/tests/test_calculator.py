"""Модульные тесты класса Calculator (pytest, параметризация, проверка исключений)."""
import pytest
from calculator import Calculator


@pytest.fixture
def calc():
    """Новый экземпляр калькулятора для каждого теста — тесты изолированы."""
    return Calculator()


# ---------- add ----------

@pytest.mark.parametrize('a, b, expected', [
    (2, 3, 5),
    (-2, -3, -5),
    (-2, 3, 1),
    (0, 0, 0),
    (1_000_000_000, 1_000_000_000, 2_000_000_000),
    (0.1, 0.2, 0.3),          # двоичная погрешность — сравнение через approx
    (2.5, -0.5, 2.0),
], ids=['positive', 'negative', 'mixed-signs', 'zeros', 'large', 'floats', 'float-negative'])
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize('a, b', [(3, 7), (-4, 9), (1.5, 2.25)])
def test_add_is_commutative(calc, a, b):
    assert calc.add(a, b) == calc.add(b, a)


def test_add_integers_returns_int(calc):
    result = calc.add(2, 3)
    assert result == 5 and isinstance(result, int)


# ---------- subtract ----------

@pytest.mark.parametrize('a, b, expected', [
    (10, 4, 6),
    (4, 10, -6),
    (-5, -5, 0),
    (0, 7, -7),
    (0.3, 0.1, 0.2),
], ids=['positive', 'negative-result', 'same-negative', 'from-zero', 'floats'])
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == pytest.approx(expected)


# ---------- multiply ----------

@pytest.mark.parametrize('a, b, expected', [
    (3, 4, 12),
    (-3, 4, -12),
    (-3, -4, 12),
    (123456, 0, 0),
    (2.5, 4, 10.0),
    (0.1, 3, 0.3),
], ids=['positive', 'one-negative', 'two-negative', 'by-zero', 'float-int', 'float-precision'])
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == pytest.approx(expected)


# ---------- divide ----------

@pytest.mark.parametrize('a, b, expected', [
    (10, 2, 5),
    (7, 2, 3.5),
    (-9, 3, -3),
    (-9, -3, 3),
    (0, 5, 0),
    (1, 3, 0.3333333333),
    (5, -0.5, -10),
], ids=['exact', 'fraction', 'negative', 'two-negative', 'zero-dividend',
        'periodic', 'by-negative-float'])
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == pytest.approx(expected)


def test_divide_always_returns_float(calc):
    result = calc.divide(4, 2)
    assert result == 2.0 and isinstance(result, float)


@pytest.mark.parametrize('a, b', [(1, 0), (0, 0), (-5, 0.0), (2.5, -0.0)],
                         ids=['int-zero', 'zero-by-zero', 'float-zero', 'negative-zero'])
def test_divide_by_zero_raises(calc, a, b):
    """Деление на ноль должно вызывать исключение с понятным сообщением."""
    with pytest.raises(ZeroDivisionError, match='Деление на ноль невозможно'):
        calc.divide(a, b)


# ---------- power ----------

@pytest.mark.parametrize('base, exponent, expected', [
    (2, 10, 1024),
    (2, -1, 0.5),
    (9, 0.5, 3.0),
    (-2, 3, -8),
    (-2, 2.0, 4.0),
    (0, 0, 1),
    (5, 0, 1),
], ids=['positive', 'negative-exponent', 'square-root', 'negative-odd',
        'negative-float-integer', 'zero-zero', 'zero-exponent'])
def test_power(calc, base, exponent, expected):
    assert calc.power(base, exponent) == pytest.approx(expected)


def test_power_zero_negative_exponent_raises(calc):
    with pytest.raises(ZeroDivisionError, match='отрицательную степень'):
        calc.power(0, -1)


def test_power_negative_base_fractional_exponent_raises(calc):
    with pytest.raises(ValueError, match='дробную степень'):
        calc.power(-8, 1 / 3)


# ---------- is_prime_number ----------

@pytest.mark.parametrize('n', [2, 3, 5, 7, 11, 13, 97, 7919, 1_000_000_007])
def test_is_prime_true(calc, n):
    assert calc.is_prime_number(n) is True


@pytest.mark.parametrize('n', [4, 6, 9, 15, 25, 49, 91, 9409, 1_000_000_000])
def test_is_prime_false_for_composite(calc, n):
    """9409 = 97², 91 = 7·13 — проверка границы цикла делителей."""
    assert calc.is_prime_number(n) is False


@pytest.mark.parametrize('n', [-7, -1, 0, 1])
def test_is_prime_false_below_two(calc, n):
    assert calc.is_prime_number(n) is False


@pytest.mark.parametrize('value', [7.0, '7', True, None],
                         ids=['float', 'str', 'bool', 'none'])
def test_is_prime_rejects_non_integers(calc, value):
    with pytest.raises(TypeError, match='только для целых чисел'):
        calc.is_prime_number(value)


# ---------- проверка типов аргументов во всех арифметических методах ----------

@pytest.mark.parametrize('method', ['add', 'subtract', 'multiply', 'divide', 'power'])
@pytest.mark.parametrize('bad', ['2', None, True, [1]],
                         ids=['str', 'none', 'bool', 'list'])
def test_arithmetic_rejects_non_numbers(calc, method, bad):
    operation = getattr(calc, method)
    with pytest.raises(TypeError, match='Ожидалось число'):
        operation(bad, 1)
    with pytest.raises(TypeError, match='Ожидалось число'):
        operation(1, bad)
