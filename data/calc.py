# calc.py
import math

class Calculator:

    @staticmethod
    def add(a: float, b: float) -> float:
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        if b == 0:
            raise TypeError("Division para cero")
        return a / b

    @staticmethod
    def power(base: float, exponent: float) -> float:
        try:
            result = math.pow(base, exponent)
            return result
        except ValueError as e:
            raise TypeError(f"Error matematico: {e}")

    @staticmethod
    def sqrt(a: float) -> float:
        if a < 0:
            raise TypeError("Error no se puede de valor negativo.")
        return math.sqrt(a)

    @staticmethod
    def log10(a: float) -> float:
        if a <= 0:
            raise TypeError("No se puede log de un numero negativo.")
        return math.log10(a)