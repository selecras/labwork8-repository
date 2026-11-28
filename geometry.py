from math import pi


def circle_area(radius: float) -> float:
    return pi * radius * radius


def rectangle_area(a: float, b: float) -> float:
    return a * b


def triangle_area(a: float, b: float, c: float) -> float:
    p = (a + b + c) / 2
    return (p * (p - a) * (p - b) * (p - c)) ** 0.5
