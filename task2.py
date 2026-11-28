def factorial_recursive(n: int) -> int:
    """Вычисляет факториал числа n рекурсивно."""
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


def factorial_iter(n: int) -> int:
    """Итеративная версия."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    print(factorial_recursive(5))  # 120
    print(factorial_iter(5))  # 120
