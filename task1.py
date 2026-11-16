def is_prime(n: int) -> bool:
    """Проверяет, является ли число n простым."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    for num in range(1, 20):
        if is_prime(num):
            print(num, end=" ")
    # 2 3 5 7 11 13 17 19
