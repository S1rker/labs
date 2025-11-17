def circle(num):
    try:
        value = float(num)
    except (TypeError, ValueError):
        raise ValueError("numeric input required")

    if value <= 0:
        raise TypeError("value must be positive")

    pi = 3.14159265359
    return pi * (value ** 2)

def square(num):
    try:
        value = float(num)
    except (TypeError, ValueError):
        raise ValueError("numeric input required")

    if value <= 0:
        raise TypeError("value must be positive")

    return value ** 2
    

def rectangle(num1, num2):
    try:
        v1 = float(num1)
        v2 = float(num2)
    except (TypeError, ValueError):
        raise ValueError("numeric input required")

    if v1 <= 0 or v2 <= 0:
        raise TypeError("values must be positive")

    return v1 * v2

def triangle(num1, num2):
    try:
        v1 = float(num1)
        v2 = float(num2)
    except (TypeError, ValueError):
        raise ValueError("numeric input required")

    if v1 <= 0 or v2 <= 0:
        raise TypeError("values must be positive")

    return 0.5 * (v1 * v2)