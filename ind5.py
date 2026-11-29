from random import choice
from typing import Callable


def key_quicksort(lst: list, key: Callable = lambda x: x) -> list:
    # если длина списка <= 1, то он очевидно отсортирован
    if len(lst) <= 1:
        return lst

    elem = choice(lst)
    result = [[], [], []]

    # делим список на три части -- меньше опорного элемента, равные ему, и больше него
    for i in lst:
        if key(i) < key(elem):
            result[0].append(i)
        elif key(i) == key(elem):
            result[1].append(i)
        else:
            result[2].append(i)

    left = result[0]
    elems = result[1]
    right = result[2]

    # рекурсивно сортируем левую и правую части
    left = key_quicksort(left, key)
    right = key_quicksort(right, key)

    return left + elems + right


def main():
    while True:
        print("Выберите режим работы:")
        print("1. Сортировка по длине строки;")
        print("2. Сортировка в алфавитном порядке;")
        print("3. Выход.")
        user_choice = input("Ваш выбор: ")
        while user_choice not in ("1", "2", "3"):
            print("Некорректный выбор")
            user_choice = input("Ваш выбор: ")

        if user_choice == "3":
            return

        lst = input("Введите элементы списка через пробел: ").split()
        while not lst:
            print("Некорректный ввод")
            lst = input("Введите элементы списка через пробел: ").split()

        match user_choice:
            case "1":
                result = key_quicksort(lst, key=lambda x: len(x))
            case "2":
                result = key_quicksort(lst)

        print(f"Отсортированный список {result}")
        print()


if __name__ == "__main__":
    main()
