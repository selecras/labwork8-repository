from math import pi


def circle_area(radius: float | int) -> float | int:
    return pi * radius * radius


def rectangle_area(a: float | int, b: float | int) -> float | int:
    return a * b


def triangle_area(a: float | int, b: float | int, c: float | int) -> float | int:
    p = (a + b + c) / 2
    return (p * (p - a) * (p - b) * (p - c)) ** 0.5
