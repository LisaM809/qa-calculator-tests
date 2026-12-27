from math import isqrt


class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        return a / b

    @staticmethod
    def is_prime_number(n):
        if n < 2:
            return False
        return all(n % d != 0 for d in range(2, isqrt(n) + 1))
