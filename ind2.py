import sys
from datetime import datetime


def power_recursion(num: float, power: int) -> float:
    if power < 0:
        raise ValueError
    if power == 0:
        return 1
    if power <= 1:
        return num

    result = num * power_recursion(num, power - 1)
    return result


def power_iteration(num: float, power: int) -> float:
    if power < 0:
        raise ValueError
    result = 1
    for _ in range(power):
        result *= num
    return result


if __name__ == "__main__":
    sys.setrecursionlimit(9999999)
    time = datetime.now()
    result_recursion = power_recursion(97595, 99999)
    print(f"Времени затрачено (рекурсия): {datetime.now() - time}")

    time = datetime.now()
    result_iteration = power_iteration(97595, 99999)
    print(f"Времени затрачено (итеративно): {datetime.now() - time}")

    time = datetime.now()
    result_builtin = 97595**99999
    print(f"Времени затрачено (встроенная): {datetime.now() - time}")
