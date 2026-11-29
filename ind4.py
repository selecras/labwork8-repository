import time
from functools import lru_cache
from sys import setrecursionlimit

setrecursionlimit(9999)


@lru_cache(maxsize=256)
def fib(n: int) -> int:
    if not isinstance(n, int):
        raise TypeError("Аргумент должен быть целым числом")
    if n < 0:
        raise ValueError("Число должно быть неотрицательным")
    if n <= 1:
        return n

    return fib(n - 1) + fib(n - 2)


if __name__ == "__main__":
    start = time.perf_counter()
    fib(1000)
    end1 = time.perf_counter()
    fib(1000)
    end2 = time.perf_counter()

    print(f"До кэширования: {end1 - start:.12f}")
    print(f"После кэширования: {end2 - end1:.12f}")
