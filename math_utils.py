"""Модуль математических функций."""


def gcd(a: int, b: int) -> int:
    """НОД двух чисел (алгоритм Евклида)."""
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """НОК двух чисел."""
    return abs(a * b) // gcd(a, b)


def is_perfect(n: int) -> bool:
    """Проверяет, является ли число совершенным."""
    if n < 2:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum == n
