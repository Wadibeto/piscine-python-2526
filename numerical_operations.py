def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def power(a, b):
    return a ** b


def square(a):
    return a ** 2


def modulo(a, b):
    try:
        return a % b
    except ZeroDivisionError:
        return 0


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return 0


def integer_division(a, b):
    try:
        return a // b
    except ZeroDivisionError:
        return 0