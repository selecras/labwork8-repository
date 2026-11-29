from sys import setrecursionlimit

from geometry import circle_area, rectangle_area, triangle_area
from ind2 import power_recursion, power_iteration
from list_utils import quicksort, binary_search as b_search_list, filtration
from math_utils import gcd, lcm, is_perfect
from task1 import is_prime
from task2 import factorial_recursive, factorial_iter
from task4 import (
    sum_digits,
    reverse_string,
    is_palindrome,
    binary_search as b_search_recursive,
)

setrecursionlimit(999999)


def get_choice(correct: list | tuple | set, prompt: str) -> str:
    choice = input(prompt)
    while choice not in correct:
        print("Некорректный ввод")
        choice = input(prompt)
    return choice


def read_value(type_in: type, prompt: str = "", cond: str = ""):
    while True:
        try:
            result = type_in(input(prompt))
            if cond == ">0":
                if result <= 0:
                    raise ValueError
            elif cond == "<0":
                if result >= 0:
                    raise ValueError
            elif cond == ">=0":
                if result < 0:
                    raise ValueError
            elif cond == "<=0":
                if result > 0:
                    raise ValueError
            return result
        except ValueError:
            print("Некорректный ввод")


def read_list(
    type_in: type = int, prompt: str = "Введите элементы списка через пробел: "
):
    while True:
        try:
            return list(map(type_in, input(prompt).split()))
        except ValueError:
            print("Некорректный ввод")


def geometry():
    print("===== ГЕОМЕТРИЯ =====")
    print("1. Площадь круга")
    print("2. Площадь прямоугольника")
    print("3. Площадь треугольника")
    print("0. Назад")
    choice = get_choice(("1", "2", "3", "0"), "Выберите фигуру: ")

    match choice:
        case "1":
            while True:
                try:
                    radius = read_value(float, "Введите радиус круга: ", ">0")
                    result = circle_area(radius)
                    break
                except TypeError:
                    print("Неверное значение")
                except ValueError:
                    print("Радиус круга должен быть больше 0")

        case "2":
            while True:
                try:
                    a = read_value(int, "Введите сторону a: ", ">0")
                    b = read_value(int, "Введите сторону b: ", ">0")
                    result = rectangle_area(a, b)
                    break
                except TypeError:
                    print("Неверные значение")
                except ValueError:
                    print("Стороны прямоугольника должны быть больше 0")
        case "3":
            while True:
                try:
                    a = read_value(int, "Введите сторону a: ", ">0")
                    b = read_value(int, "Введите сторону b: ", ">0")
                    c = read_value(int, "Введите сторону c: ", ">0")
                    result = triangle_area(a, b, c)
                    break
                except TypeError:
                    print("Неверные значения")
                except ValueError:
                    print("Треугольник невырожденный")
        case _:
            return

    print(f"Площадь фигуры: {result}\n")


def math_funcs():
    print("===== МАТЕМАТИКА =====")
    print("1. НОД")
    print("2. НОК")
    print("3. Совершенное ли число")
    print("4. Простое ли число")
    print("5. Факториал (рекурсивно)")
    print("6. Факториал (итеративно)")
    print("0. Назад")
    choice = get_choice(
        ("1", "2", "3", "4", "5", "6", "0"), "Выберите операцию/проверку: "
    )

    match choice:
        case "1":
            a = read_value(int, "Введите число a: ", ">0")
            b = read_value(int, "Введите число b: ", ">0")
            print(f"НОД({a}, {b}) = {gcd(a, b)}")
        case "2":
            a = read_value(int, "Введите число a: ", ">0")
            b = read_value(int, "Введите число b: ", ">0")
            print(f"НОК({a}, {b}) = {lcm(a, b)}")
        case "3":
            a = read_value(int, "Введите число: ", ">0")
            if is_perfect(a):
                print(f"Число {a} совершенно...")
            else:
                print(f"Число {a} несовершенно. Никто не идеален.")
        case "4":
            a = read_value(int, "Введите число: ", ">0")
            if is_prime(a):
                print(f"Число {a} -- простое")
            else:
                print(f"Число {a} -- составное")
        case "5":
            a = read_value(int, "Введите число: ", ">=0")
            print(f"{a}! = {factorial_recursive(a)}")
        case "6":
            a = read_value(int, "Введите число: ", ">=0")
            print(f"{a}! = {factorial_iter(a)}")
        case _:
            return


def recursive_algorithms():
    print("===== РЕКУРСИВНЫЕ АЛГОРИТМЫ =====")
    print("1. Сумма цифр числа")
    print("2. Переворот строки")
    print("3. Палиндром ли")
    print("4. Бинарный поиск")
    print("0. Назад")

    choice = get_choice(("1", "2", "3", "4", "0"), "Выберите алгоритм: ")
    match choice:
        case "1":
            a = read_value(int, "Введите число: ", ">0")
            print(f"Сумма цифр числа {a} = {sum_digits(a)}")
        case "2":
            s = read_value(str, "Введите строку: ")
            print(f"{s} наоборот -- {reverse_string(s)}")
        case "3":
            s = read_value(str, "Введите строку")
            if is_palindrome(s):
                print(f"{s} -- палиндром")
            else:
                print(f"{s} -- не палиндром")
        case "4":
            lst = quicksort(read_list(type_in=float))
            target = read_value(float, "Число для поиска: ")
            result = b_search_recursive(lst, target)
            if result != -1:
                print(f"Число {target} находится под индексом {result}")
            else:
                print(f"Список не содержит числа {target}")
        case _:
            return


def list_algorithms():
    print("===== РАБОТА СО СПИСКАМИ =====")
    print("1. Быстрая сортировка (quicksort)")
    print("2. Бинарный поиск")
    print("3. Фильтрация")
    print("0. Назад")

    choice = get_choice(("1", "2", "3", "0"), "Выберите алгоритм: ")
    if choice == "0":
        return
    lst = read_list(type_in=float)
    match choice:
        case "1":
            print(quicksort(lst))
        case "2":
            lst = quicksort(lst)
            target = read_value(float, "Введите число для поиска: ")
            result = b_search_list(lst, target)
            if result != -1:
                print(f"Число {target} находится под индексом {result}")
            else:
                print(f"Список не содержит числа {target}")
        case "3":
            whitelist = ("even", "odd", "positive", "zero", "negative", "float", "int")
            condition = get_choice(whitelist, "Введите критерий: ")
            result = filtration(lst, condition)
            print(f"Результат: {result}")


def power_algorithms():
    print("===== ВОЗВЕДЕНИЕ В СТЕПЕНЬ =====")
    print("1. Рекурсивно")
    print("2. Итеративно")
    print("0. Назад")

    choice = get_choice(("1", "2", "0"), "Выберите способ: ")
    if choice == "0":
        return
    num = read_value(int, "Введите число для возведения: ", ">0")
    power = read_value(int, "Введите степень: ", ">0")
    while num > 100000 or power > 100000:
        print("Некорректный выбор")
        num = read_value(int, "Введите число для возведения: ", ">0")
        power = read_value(int, "Введите степень: ", ">0")

    match choice:
        case "1":
            result = power_recursion(num, power)
        case "2":
            result = power_iteration(num, power)

    print(f"{num}^{power} = {result}")


def main():
    while True:
        print()
        print("===== ЛАБОРАТОРНАЯ РАБОТА № 8 =====")
        print("1. Геометрия (geometry.py)")
        print("2. Математические функции (math_utils.py, task1.py, task2.py)")
        print("3. Рекурсивные алгоритмы (task4.py)")
        print("4. Работа со списками (list_utils.py)")
        print("5. Возведение в степень (ind2.py)")
        print("0. Выход")

        choice = get_choice(("1", "2", "3", "4", "5", "0"), "Выберите раздел: ")
        print()
        match choice:
            case "1":
                geometry()
            case "2":
                math_funcs()
            case "3":
                recursive_algorithms()
            case "4":
                list_algorithms()
            case "5":
                power_algorithms()
            case _:
                break


if __name__ == "__main__":
    main()
