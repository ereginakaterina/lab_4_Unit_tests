import math

e = "Некорректные значения"

def area(r):
    """
    Возвращает площадь круга.

    Параметры: 
        r (float): радиус круга

    Возвращаемые значения:
        area (float): площадь квадрата

    Пример:
        >>> area(7)
        153.93804002589985
    """

    if r > 0:
        return math.pi * r * r
    else: 
        return e

def perimeter(r):
    """
    Возвращает периметр круга.

    Параметры: 
        r (float): радиус круга

    Возвращаемые значения:
        perimeter (float): периметр круга

    Пример:
        >>> perimeter(7)
        43.982297150257104
    """

    if r > 0: 
        return 2 * math.pi * r
    else: 
        return e
