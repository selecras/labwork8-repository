def sum_digits(n: int) -> int:
    """Сумма цифр числа."""
    n = abs(n)
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


def reverse_string(s: str) -> str:
    """Переворот строки."""
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]


def is_palindrome(s: str) -> bool:
    """Проверка палиндрома."""
    s = s.lower().replace(" ", "")
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])


def binary_search(arr, target, low=0, high=None) -> int:
    """Бинарный поиск."""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)
    else:
        return binary_search(arr, target, low, mid - 1)


if __name__ == "__main__":
    # Тесты
    print(sum_digits(12345))  # 15
    print(reverse_string("Python"))  # nohtyP
    print(is_palindrome("racecar"))  # True
    print(binary_search([1, 2, 3, 4, 5], 3))  # 2
