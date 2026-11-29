from math import pi


def circle_area(radius: float | int) -> float:
    if not isinstance(radius, (float, int)):
        raise TypeError("Radius must be integer or float")
    if radius <= 0:
        raise ValueError("Circle radius must be greater than 0")

    return pi * radius * radius


def rectangle_area(a: float | int, b: float | int) -> float:
    if not isinstance(a, (float, int)) or not isinstance(b, (float, int)):
        raise TypeError("Rectangle sides must be integer or float")
    if a <= 0 or b <= 0:
        raise ValueError("Rectangle sides must be greater than 0")

    return a * b


def triangle_area(a: float | int, b: float | int, c: float | int) -> float:
    if (
        not isinstance(a, (float, int))
        or not isinstance(b, (float, int))
        or not isinstance(c, (float, int))
    ):
        raise TypeError("Triangle sides must be integer or float")
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError("Triangle sides must be greater than 0")
    if not (a + b > c and a + c > b and b + c > a):
        raise ValueError("Triangle does not exist")

    p = (a + b + c) / 2
    return (p * (p - a) * (p - b) * (p - c)) ** 0.5
